"""Synthetic offline release guard regression tests. No network or external effects."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from debo_r31_decision_router import Task, decide, batch
from debo_r19_continuity import new_capsule
from debo_r19_continuity_guard import build_plan

class ReleaseGuardTests(unittest.TestCase):
    def test_invalid_retry_values(self):
        for value in (float("nan"), .5, True, "1", None, -1, 2):
            with self.subTest(value=value):
                self.assertEqual(decide(Task("task", "retry_read_only", retries=value), set(), set())[0], "BLOCKED")
    def test_one_safe_retry(self):
        self.assertEqual(decide(Task("task", "retry_read_only", retries=1), set(), set())[0], "AUTO")
    def test_failed_dependency_even_if_completed(self):
        self.assertEqual(decide(Task("task", "read_source", ("source",)), {"source"}, {"source"})[0], "BLOCKED")
    def test_conflicting_completion_and_failure(self):
        self.assertEqual(len(batch([Task("task", "read_source")], {"task"}, {"task"})["blocked"]), 1)
    def test_owner_gate(self):
        self.assertEqual(len(batch([Task("task", "release")], {"task"}, set())["approval"]), 1)
    def test_independent_task(self):
        self.assertEqual(decide(Task("task", "read_source"), {"other"}, {"other"})[0], "AUTO")
    def test_failed_dependency_invalidates_completed_chain(self):
        result = batch([
            Task("verify", "run_local_tests", ("summary",)),
            Task("summary", "read_source", ("input",)),
            Task("unrelated", "read_source"),
        ], {"summary"}, {"input"})
        self.assertEqual([record["task_id"] for record in result["auto"]], ["unrelated"])
        self.assertEqual({record["task_id"] for record in result["blocked"]}, {"summary", "verify"})

    def test_failed_cycle_terminates_without_releasing_dependents(self):
        result = batch([
            Task("first", "read_source", ("second",)),
            Task("second", "read_source", ("first",)),
            Task("verify", "run_local_tests", ("second",)),
        ], {"first", "second"}, {"first"})
        self.assertEqual(result["auto"], [])
        self.assertEqual({record["task_id"] for record in result["blocked"]}, {"first", "second", "verify"})

    def test_healthy_completed_chain_still_allows_followup(self):
        result = batch([
            Task("summary", "read_source", ("input",)),
            Task("verify", "run_local_tests", ("summary",)),
        ], {"input", "summary"}, set())
        self.assertEqual([record["task_id"] for record in result["auto"]], ["verify"])
        self.assertEqual(result["blocked"], [])

    def test_failed_chain_does_not_bypass_owner_gate(self):
        result = batch([
            Task("summary", "read_source", ("input",)),
            Task("release", "release", ("summary",)),
        ], {"summary", "release"}, {"input"})
        self.assertEqual([record["task_id"] for record in result["approval"]], ["release"])
        self.assertEqual(result["auto"], [])

    def capsule(self, time, label):
        c = new_capsule("DEBO", "SYNTHETIC", "Review", "PROPOSED", label, "Verify")
        c["as_of_utc"] = time
        return c
    def test_reversed_chronology_across_unknown(self):
        a = self.capsule("2026-12-04T19:00:00Z", "a")
        b = self.capsule(None, "b")
        c = self.capsule("2026-12-04T18:00:00Z", "c")
        with self.assertRaises(ValueError): build_plan([a,b,c], datetime(2026,12,4,21,tzinfo=timezone.utc))
    def test_unknown_latest_requires_reverification(self):
        a = self.capsule("2026-12-04T19:00:00Z", "a")
        b = self.capsule(None, "b")
        self.assertEqual(build_plan([a,b], datetime(2026,12,4,21,tzinfo=timezone.utc))["resume"]["decision"], "REVERIFY_SOURCE")

if __name__ == "__main__": unittest.main()

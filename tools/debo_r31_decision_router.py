"""DEBO R31: deterministic, fail-closed action routing. No external side effects."""
from dataclasses import dataclass
from typing import Literal

Decision = Literal["AUTO", "APPROVAL", "BLOCKED"]
AUTO_ACTIONS = frozenset({
    "read_source", "compare_fingerprints", "run_local_tests",
    "fix_nonproduction_code", "write_dev_checkpoint", "verify_readback",
    "prepare_migration", "prepare_mapping_review", "retry_read_only",
})
APPROVAL_ACTIONS = frozenset({
    "spend", "public_deploy", "production_write", "delete_data",
    "change_access", "contact_customer", "schema_migration",
    "approve_mapping", "release", "modify_owner_hold",
})
@dataclass(frozen=True)
class Task:
    task_id: str
    action: str
    dependencies: tuple[str, ...] = ()
    retries: int = 0

def decide(task: Task, completed: set[str], failed: set[str]) -> tuple[Decision, str]:
    if not task.task_id or type(task.retries) is not int or task.retries < 0:
        return "BLOCKED", "invalid task"
    if task.action in APPROVAL_ACTIONS:
        return "APPROVAL", "specific owner approval required"
    if task.action not in AUTO_ACTIONS:
        return "BLOCKED", "action not allowlisted"
    if task.retries > 1:
        return "BLOCKED", "retry limit exceeded"
    if set(task.dependencies) & failed:
        return "BLOCKED", "failed dependencies"
    if task.task_id in failed:
        return "BLOCKED", "failed; inspect before retry"
    if not set(task.dependencies).issubset(completed):
        return "BLOCKED", "unmet dependencies"
    return "AUTO", "authorized reversible action"

def batch(tasks: list[Task], completed: set[str], failed: set[str]) -> dict:
    ids = [t.task_id for t in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate task IDs")
    dependents: dict[str, list[str]] = {}
    for t in tasks:
        for dependency in t.dependencies:
            dependents.setdefault(dependency, []).append(t.task_id)

    # Stale completion markers must not hide failures upstream. Visit each
    # affected task once, so traversal is independent of task order and cycles.
    effective_failed = set(failed)
    pending = list(effective_failed)
    while pending:
        for task_id in dependents.get(pending.pop(), ()):
            if task_id not in effective_failed:
                effective_failed.add(task_id)
                pending.append(task_id)

    result = {"auto": [], "approval": [], "blocked": []}
    for t in tasks:
        # Never let a completion marker bypass an owner approval decision.
        if t.task_id in completed and t.task_id not in effective_failed and t.action not in APPROVAL_ACTIONS:
            continue
        decision, reason = decide(t, completed, effective_failed)
        result[{"AUTO":"auto","APPROVAL":"approval","BLOCKED":"blocked"}[decision]].append(
            {"task_id": t.task_id, "action": t.action, "reason": reason}
        )
    return result

"""Source-only contract tests for the Celtic Wrestling Academy project skill pack.

Uses DEBO's existing canonical metadata validator. This does not register,
install, activate, or promote any skill.
"""
import unittest
from pathlib import Path

from tools.debo_skill_delta import validate_skill_contract


ROOT = Path(__file__).resolve().parents[1]
PROJECT_SKILLS = (
    "celtic-athlete-privacy-and-data-governance",
    "celtic-brand-and-media-production",
    "celtic-coach-command",
    "celtic-family-hub",
    "celtic-integrations-research",
    "celtic-release-and-qa",
    "celtic-site-operations",
    "celtic-tournament-intelligence",
)


class CelticProjectSkillContractTests(unittest.TestCase):
    def test_all_eight_celtic_project_skills_pass_canonical_contract(self):
        self.assertEqual(len(PROJECT_SKILLS), 8)
        for skill_name in PROJECT_SKILLS:
            with self.subTest(skill=skill_name):
                skill_file = (
                    ROOT / "projects" / "celtic-wrestling-academy"
                    / "skills" / skill_name / "SKILL.md"
                )
                self.assertTrue(skill_file.is_file(), f"Missing {skill_file}")
                result = validate_skill_contract(
                    skill_file.read_text(encoding="utf-8"),
                    skill_file.parent.name,
                )
                self.assertEqual(result["status"], "PASS", result)


if __name__ == "__main__":
    unittest.main()

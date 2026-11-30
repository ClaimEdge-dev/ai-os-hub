"""Source-only contract tests for the Celtic Wrestling Academy skill pack.

Uses DEBO's existing canonical metadata validator. This does not register,
install, activate, or promote any skill.
"""
import unittest
from pathlib import Path

from tools.debo_skill_delta import validate_skill_contract


ROOT = Path(__file__).resolve().parents[1]
CELTIC_SKILLS = (
    "celtic-athlete-privacy-and-data-governance",
    "celtic-brand-and-media-production",
    "celtic-coach-command",
    "celtic-family-hub",
    "celtic-integrations-research",
    "celtic-release-and-qa",
    "celtic-site-operations",
    "celtic-tournament-intelligence",
)


class CelticSkillPackContractTests(unittest.TestCase):
    def test_all_eight_celtic_skills_pass_canonical_contract(self):
        self.assertEqual(len(CELTIC_SKILLS), 8)
        for skill_name in CELTIC_SKILLS:
            with self.subTest(skill=skill_name):
                skill_file = ROOT / "skills" / skill_name / "SKILL.md"
                self.assertTrue(skill_file.is_file(), f"Missing {skill_file}")
                result = validate_skill_contract(
                    skill_file.read_text(encoding="utf-8"),
                    skill_file.parent.name,
                )
                self.assertEqual(result["status"], "PASS", result)


if __name__ == "__main__":
    unittest.main()

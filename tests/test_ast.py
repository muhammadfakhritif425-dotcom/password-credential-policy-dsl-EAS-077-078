
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ast_nodes import Policy


class TestPolicyAST(unittest.TestCase):

    def test_complete_policy(self):
        policy = Policy(
            name="StrongPassword",
            min_length=8,
            max_length=20,
            requirements=["UPPERCASE", "LOWERCASE", "DIGIT"],
            forbidden=["COMMON_PASSWORD"]
        )

        self.assertEqual(policy.name, "StrongPassword")
        self.assertEqual(policy.min_length, 8)
        self.assertEqual(policy.max_length, 20)
        self.assertIn("UPPERCASE", policy.requirements)
        self.assertIn("COMMON_PASSWORD", policy.forbidden)

    def test_empty_policy(self):
        policy = Policy(name="SimplePolicy")

        self.assertIsNone(policy.min_length)
        self.assertIsNone(policy.max_length)
        self.assertEqual(policy.requirements, [])
        self.assertEqual(policy.forbidden, [])

    def test_list_independence(self):
        policy1 = Policy(name="PolicyOne")
        policy2 = Policy(name="PolicyTwo")

        policy1.requirements.append("SYMBOL")

        self.assertIn("SYMBOL", policy1.requirements)
        self.assertNotIn("SYMBOL", policy2.requirements)


if __name__ == "__main__":
    unittest.main(verbosity=2)

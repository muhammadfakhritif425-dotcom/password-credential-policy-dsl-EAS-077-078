
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from lark_frontend import parse_policy, PolicySyntaxError


class TestLarkFrontend(unittest.TestCase):

    def test_valid_policy(self):
        source = '''POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH 20
REQUIRE UPPERCASE
REQUIRE LOWERCASE
REQUIRE DIGIT
REQUIRE SYMBOL
FORBID COMMON_PASSWORD
FORBID REPEATED_CHARACTERS
END
'''

        policy = parse_policy(source)

        self.assertEqual(policy.name, "StrongPassword")
        self.assertEqual(policy.min_length, 8)
        self.assertEqual(policy.max_length, 20)
        self.assertEqual(
            policy.requirements,
            ["UPPERCASE", "LOWERCASE", "DIGIT", "SYMBOL"]
        )
        self.assertEqual(
            policy.forbidden,
            ["COMMON_PASSWORD", "REPEATED_CHARACTERS"]
        )

    def test_missing_policy(self):
        source = 'MIN_LENGTH 8\nEND\n'

        with self.assertRaises(PolicySyntaxError):
            parse_policy(source)

    def test_missing_number(self):
        source = 'POLICY "StrongPassword"\nMAX_LENGTH\nEND\n'

        with self.assertRaises(PolicySyntaxError):
            parse_policy(source)

    def test_invalid_require(self):
        source = 'POLICY "StrongPassword"\nREQUIRE NUMBER\nEND\n'

        with self.assertRaises(PolicySyntaxError):
            parse_policy(source)

    def test_missing_end(self):
        source = 'POLICY "StrongPassword"\nMIN_LENGTH 8\n'

        with self.assertRaises(PolicySyntaxError):
            parse_policy(source)

    def test_unknown_keyword(self):
        source = 'POLICY "StrongPassword"\nUNKNOWN_RULE 10\nEND\n'

        with self.assertRaises(PolicySyntaxError):
            parse_policy(source)


if __name__ == "__main__":
    unittest.main(verbosity=2)

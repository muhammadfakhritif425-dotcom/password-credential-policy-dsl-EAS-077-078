
import unittest
from pathlib import Path

from lark import Lark
from lark.exceptions import UnexpectedInput


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = (ROOT / "grammar.lark").read_text(encoding="utf-8")

parser = Lark(GRAMMAR, parser="lalr")


class TestLarkGrammar(unittest.TestCase):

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
        tree = parser.parse(source)

        self.assertIsNotNone(tree)
        self.assertEqual(tree.data, "start")

    def test_unknown_rule_rejected(self):
        source = '''POLICY "Test"
SPECIAL_RULE 10
END
'''
        with self.assertRaises(UnexpectedInput):
            parser.parse(source)

    def test_comments_ignored(self):
        source = '''# Komentar policy
POLICY "Test"
# Komentar aturan
END
'''
        tree = parser.parse(source)

        self.assertIsNotNone(tree)


if __name__ == "__main__":
    unittest.main(verbosity=2)

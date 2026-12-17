
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from lexer import Lexer, LexerError
from parser import Parser, ParserError


class TestParser(unittest.TestCase):

    def parse_source(self, source):
        tokens = Lexer(source).tokenize()
        return Parser(tokens).parse()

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
        policy = self.parse_source(source)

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

    def test_missing_max_length_number(self):
        source = '''POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH
END
'''
        with self.assertRaises(ParserError):
            self.parse_source(source)

    def test_missing_policy(self):
        with self.assertRaises((LexerError, ParserError)):
            self.parse_source('MIN_LENGTH 8\nEND\n')

    def test_unknown_rule(self):
        with self.assertRaises((LexerError, ParserError)):
            self.parse_source(
                'POLICY "Test"\nUNKNOWN_RULE 10\nEND\n'
            )

    def test_invalid_require(self):
        with self.assertRaises((LexerError, ParserError)):
            self.parse_source(
                'POLICY "Test"\nREQUIRE NUMBER\nEND\n'
            )

    def test_invalid_forbid(self):
        with self.assertRaises((LexerError, ParserError)):
            self.parse_source(
                'POLICY "Test"\nFORBID WEAK_PASSWORD\nEND\n'
            )

    def test_missing_end(self):
        with self.assertRaises((LexerError, ParserError)):
            self.parse_source(
                'POLICY "Test"\nMIN_LENGTH 8\n'
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)

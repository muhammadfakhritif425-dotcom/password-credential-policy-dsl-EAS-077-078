
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from lexer import Lexer, LexerError
from tokens import TokenType


class TestLexer(unittest.TestCase):

    def test_valid_dsl(self):
        source = '''POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH 20
REQUIRE UPPERCASE
END
'''
        tokens = Lexer(source).tokenize()

        self.assertEqual(tokens[0].type, TokenType.KEYWORD)
        self.assertEqual(tokens[0].value, "POLICY")
        self.assertEqual(tokens[-1].type, TokenType.EOF)

    def test_comments_are_ignored(self):
        source = '''# Ini komentar
POLICY "Test"
END
'''
        tokens = Lexer(source).tokenize()

        self.assertTrue(
            all(token.value != "# Ini komentar" for token in tokens)
        )

    def test_unknown_keyword(self):
        with self.assertRaises(LexerError):
            Lexer("UNKNOWN").tokenize()


if __name__ == "__main__":
    unittest.main(verbosity=2)


import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tokens import Token, TokenType, KEYWORDS


class TestTokens(unittest.TestCase):

    def test_create_keyword_token(self):
        token = Token(TokenType.KEYWORD, "POLICY", 1, 1)

        self.assertEqual(token.type, TokenType.KEYWORD)
        self.assertEqual(token.value, "POLICY")
        self.assertEqual(token.line, 1)
        self.assertEqual(token.column, 1)

    def test_required_keywords_exist(self):
        self.assertIn("POLICY", KEYWORDS)
        self.assertIn("END", KEYWORDS)

    def test_keyword_collection_not_empty(self):
        self.assertGreater(len(KEYWORDS), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

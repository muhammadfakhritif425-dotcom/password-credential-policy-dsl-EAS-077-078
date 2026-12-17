
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lexer import Lexer, LexerError
from tokens import TokenType


# Pengujian 1: Program DSL valid
source = '''POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH 20
REQUIRE UPPERCASE
END
'''

lexer = Lexer(source)
tokens = lexer.tokenize()

print("=== PENGUJIAN 1: DSL VALID ===")

for token in tokens:
    print(token)

# Pastikan token pertama dan terakhir benar
assert tokens[0].type == TokenType.KEYWORD
assert tokens[0].value == "POLICY"

assert tokens[-1].type == TokenType.EOF

print("Pengujian 1 berhasil!")


# Pengujian 2: Komentar diabaikan
source_comment = '''# Ini komentar
POLICY "Test"
END
'''

tokens_comment = Lexer(source_comment).tokenize()

assert all(token.value != "# Ini komentar" for token in tokens_comment)

print("\n=== PENGUJIAN 2: KOMENTAR ===")
print("Komentar berhasil diabaikan.")


# Pengujian 3: Keyword tidak dikenal
source_invalid = "UNKNOWN"

print("\n=== PENGUJIAN 3: KEYWORD TIDAK DIKENAL ===")

try:
    Lexer(source_invalid).tokenize()
    raise AssertionError("Seharusnya LexerError terjadi.")
except LexerError as error:
    print("Error berhasil dideteksi:")
    print(error)

print("\nSemua pengujian berhasil!")

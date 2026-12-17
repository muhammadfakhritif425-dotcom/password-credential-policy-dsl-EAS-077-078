
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lexer import Lexer, LexerError
from parser import Parser, ParserError


# Pengujian 1: Program DSL valid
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

tokens = Lexer(source).tokenize()
policy = Parser(tokens).parse()

print("=== PENGUJIAN 1: PARSING BERHASIL ===")
print(policy)

assert policy.name == "StrongPassword"
assert policy.min_length == 8
assert policy.max_length == 20
assert policy.requirements == [
    "UPPERCASE",
    "LOWERCASE",
    "DIGIT",
    "SYMBOL"
]
assert policy.forbidden == [
    "COMMON_PASSWORD",
    "REPEATED_CHARACTERS"
]

print("Pengujian 1 berhasil!")


# Pengujian 2: MAX_LENGTH tidak memiliki angka
invalid_source = '''POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH
END
'''

print("\n=== PENGUJIAN 2: SINTAKS TIDAK VALID ===")

try:
    tokens = Lexer(invalid_source).tokenize()
    Parser(tokens).parse()
    raise AssertionError("Seharusnya ParserError terjadi.")
except ParserError as error:
    print("Kesalahan sintaks berhasil dideteksi:")
    print(error)


def test_invalid_syntax(source, description):
    print(f"\n=== {description} ===")

    try:
        tokens = Lexer(source).tokenize()
        Parser(tokens).parse()

        raise AssertionError("Seharusnya error terjadi.")

    except (LexerError, ParserError) as error:
        print("Berhasil mendeteksi kesalahan:")
        print(error)


test_invalid_syntax(
    'MIN_LENGTH 8\nEND\n',
    "PENGUJIAN 3: POLICY TIDAK ADA"
)

test_invalid_syntax(
    'POLICY "Test"\nUNKNOWN_RULE 10\nEND\n',
    "PENGUJIAN 4: ATURAN TIDAK VALID"
)

test_invalid_syntax(
    'POLICY "Test"\nREQUIRE NUMBER\nEND\n',
    "PENGUJIAN 5: REQUIRE TIDAK VALID"
)

test_invalid_syntax(
    'POLICY "Test"\nFORBID WEAK_PASSWORD\nEND\n',
    "PENGUJIAN 6: FORBID TIDAK VALID"
)

test_invalid_syntax(
    'POLICY "Test"\nMIN_LENGTH 8\n',
    "PENGUJIAN 7: END TIDAK ADA"
)

print("\nSeluruh pengujian Parser berhasil!")
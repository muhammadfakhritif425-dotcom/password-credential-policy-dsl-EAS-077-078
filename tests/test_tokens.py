
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tokens import Token, TokenType, KEYWORDS


token = Token(TokenType.KEYWORD, "POLICY", 1, 1)

print(token)
print("Jumlah keyword:", len(KEYWORDS))
print("POLICY terdaftar:", "POLICY" in KEYWORDS)
print("END terdaftar:", "END" in KEYWORDS)

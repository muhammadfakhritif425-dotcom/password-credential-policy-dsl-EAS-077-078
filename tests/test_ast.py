
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ast_nodes import Policy


# Pengujian 1: Membuat objek Policy lengkap
policy = Policy(
    name="StrongPassword",
    min_length=8,
    max_length=20,
    requirements=["UPPERCASE", "LOWERCASE", "DIGIT"],
    forbidden=["COMMON_PASSWORD"]
)

print("=== PENGUJIAN 1: POLICY LENGKAP ===")
print(policy)

assert policy.name == "StrongPassword"
assert policy.min_length == 8
assert policy.max_length == 20
assert "UPPERCASE" in policy.requirements
assert "COMMON_PASSWORD" in policy.forbidden

print("Pengujian 1 berhasil!")


# Pengujian 2: Policy tanpa aturan panjang
policy2 = Policy(name="SimplePolicy")

print("\n=== PENGUJIAN 2: POLICY KOSONG ===")
print(policy2)

assert policy2.min_length is None
assert policy2.max_length is None
assert policy2.requirements == []
assert policy2.forbidden == []

print("Pengujian 2 berhasil!")


# Pengujian 3: Memastikan list setiap objek terpisah
policy.requirements.append("SYMBOL")

assert "SYMBOL" not in policy2.requirements

print("\n=== PENGUJIAN 3: INDEPENDENSI LIST ===")
print("List antarobjek tidak saling memengaruhi.")

print("\nSemua pengujian AST berhasil!")

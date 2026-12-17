
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from lark_frontend import parse_policy, PolicySyntaxError


def main():
    if len(sys.argv) != 2:
        print("Penggunaan: python main.py <file_policy>")
        return

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path}")
        return

    source = file_path.read_text(encoding="utf-8")

    try:
        policy = parse_policy(source)
        print("=== POLICY BERHASIL DIPARSING ===")
        print(policy)

    except PolicySyntaxError as error:
        print("=== KESALAHAN SINTAKS ===")
        print(error)


if __name__ == "__main__":
    main()

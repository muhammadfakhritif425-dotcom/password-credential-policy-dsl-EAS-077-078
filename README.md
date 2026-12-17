# Password & Credential Policy DSL

## Deskripsi

Password & Credential Policy DSL merupakan Domain-Specific Language (DSL) untuk mendefinisikan aturan kebijakan password menggunakan sintaks yang sederhana dan mudah dibaca.

Proyek ini dikembangkan menggunakan Python dan library Lark untuk melakukan analisis sintaks serta menghasilkan Abstract Syntax Tree (AST).

## Fitur

- Mendefinisikan nama kebijakan password.
- Menentukan panjang minimum dan maksimum password.
- Menentukan persyaratan karakter.
- Menentukan aturan karakter atau pola yang dilarang.
- Mendeteksi kesalahan sintaks.
- Menghasilkan representasi AST dari kebijakan yang valid.

## Teknologi

- Python
- Lark Parser

## Instalasi

Pastikan Python sudah terpasang, kemudian instal dependensi:

```bash
pip install lark
```

## Struktur Proyek

```text
password-policy-dsl/
├── README.md
├── grammar.lark
├── main.py
├── DSL_SPECIFICATION.md
├── policies/
├── src/
├── tests/
├── test_cases/
└── docs/
```

## Contoh DSL

```text
POLICY "StrongPassword"

MIN_LENGTH 8
MAX_LENGTH 20
REQUIRE UPPERCASE
REQUIRE LOWERCASE
REQUIRE DIGIT
REQUIRE SYMBOL
FORBID COMMON_PASSWORD
FORBID REPEATED_CHARACTERS

END
```

## Cara Menjalankan

Jalankan policy yang ingin diproses:

```bash
python main.py policies/example.policy
```

Jika sintaks valid, program akan menampilkan hasil parsing dalam bentuk AST.

Jika sintaks tidak valid, program akan menampilkan pesan kesalahan sintaks.

## Pengujian

Jalankan pengujian menggunakan:

```bash
python -m unittest discover -s tests -v
```

## Dokumentasi

Dokumentasi rancangan DSL tersedia pada `docs/rancangan-dsl.md`.

Daftar skenario pengujian tersedia pada `test_cases/test_cases.md`.

# Password & Credential Policy DSL

## 1. Deskripsi

Password & Credential Policy DSL merupakan Domain-Specific Language (DSL) untuk mendefinisikan aturan keamanan password secara deklaratif.

DSL ini memungkinkan pengguna menentukan kebijakan password melalui sintaks yang sederhana dan mudah dibaca.

Proyek dikembangkan menggunakan Python dan library Lark untuk melakukan analisis sintaks serta menghasilkan Abstract Syntax Tree (AST).

## 2. Struktur Program

Setiap program DSL terdiri dari:
1. Satu deklarasi POLICY.
2. Nama kebijakan yang ditulis menggunakan tanda kutip.
3. Kumpulan aturan kebijakan.
4. Keyword END sebagai penutup.

Satu file hanya diperbolehkan memiliki satu deklarasi POLICY.

Baris kosong dan komentar diperbolehkan.

## 3. Keywords

| Keyword | Fungsi |
|---|---|
| POLICY | Mendefinisikan kebijakan |
| MIN_LENGTH | Menentukan panjang minimum password |
| MAX_LENGTH | Menentukan panjang maksimum password |
| REQUIRE | Menentukan persyaratan karakter |
| UPPERCASE | Huruf kapital |
| LOWERCASE | Huruf kecil |
| DIGIT | Angka |
| SYMBOL | Simbol |
| FORBID | Menentukan aturan yang dilarang |
| COMMON_PASSWORD | Melarang password umum |
| REPEATED_CHARACTERS | Melarang karakter berulang |
| END | Mengakhiri deklarasi kebijakan |

Keyword menggunakan huruf kapital.

## 4. Token Types

Implementasi lexer manual menggunakan jenis token berikut:

- KEYWORD
- STRING
- NUMBER
- NEWLINE
- EOF

Parser Lark menggunakan terminal dan aturan yang didefinisikan dalam `grammar.lark`.

## 5. Aturan Sintaks

1. Satu file hanya memiliki satu POLICY.
2. Nama POLICY harus berupa STRING dengan tanda kutip.
3. MIN_LENGTH harus diikuti angka.
4. MAX_LENGTH harus diikuti angka.
5. REQUIRE harus diikuti jenis karakter yang valid.
6. FORBID harus diikuti jenis larangan yang valid.
7. END wajib digunakan untuk menutup kebijakan.
8. Baris kosong diperbolehkan.
9. Komentar dimulai dengan tanda `#`.
10. Keyword menggunakan huruf kapital.

## 6. Contoh Program Valid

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

## 7. Contoh Program Tidak Valid

```text
POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH
REQUIRE UPPERCASE
END
```

Kesalahan: MAX_LENGTH tidak diikuti angka.

## 8. Pembagian Pekerjaan

### Orang Pertama — Frontend DSL

- Definisi token.
- Lexer.
- Grammar.
- Abstract Syntax Tree (AST).
- Parser.
- Penanganan kesalahan sintaks.
- Pengujian frontend.

### Orang Kedua — Backend DSL

- Semantic Analyzer.
- Validasi konsistensi kebijakan.
- Password Policy Evaluator.
- Pengujian password.
- Unit testing semantic analyzer dan evaluator.

### Integrasi Bersama

- Penyelarasan struktur AST.
- Integrasi frontend dan backend.
- Pengujian end-to-end.
- Dokumentasi dan laporan akhir.

## 9. Notasi EBNF Konseptual

Notasi berikut menggambarkan struktur bahasa secara konseptual. Implementasi grammar yang digunakan oleh parser Lark terdapat pada file `grammar.lark` di direktori utama proyek.

```text
program =
    NEWLINE*,
    policy_declaration,
    NEWLINE*,
    EOF ;

policy_declaration =
    "POLICY", STRING, NEWLINE,
    NEWLINE*,
    { rule_line },
    "END",
    [NEWLINE] ;

rule_line =
    rule, NEWLINE,
    NEWLINE* ;

rule =
      length_rule
    | require_rule
    | forbid_rule ;

length_rule =
    ("MIN_LENGTH" | "MAX_LENGTH"), NUMBER ;

require_rule =
    "REQUIRE", character_type ;

forbid_rule =
    "FORBID", forbidden_type ;

character_type =
      "UPPERCASE"
    | "LOWERCASE"
    | "DIGIT"
    | "SYMBOL" ;

forbidden_type =
      "COMMON_PASSWORD"
    | "REPEATED_CHARACTERS" ;
```

## 10. Implementasi Grammar

Grammar formal yang digunakan oleh Lark disimpan dalam `grammar.lark`.

File tersebut menjadi sumber aturan sintaks utama bagi frontend parser Lark.

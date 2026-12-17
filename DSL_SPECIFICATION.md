
# Password & Credential Policy DSL

## 1. Deskripsi
Password & Credential Policy DSL adalah bahasa khusus untuk mendefinisikan aturan keamanan password secara deklaratif.

## 2. Struktur Program
Setiap program terdiri dari satu deklarasi POLICY, kumpulan aturan, dan END sebagai penutup.

## 3. Keywords
- POLICY
- MIN_LENGTH
- MAX_LENGTH
- REQUIRE
- UPPERCASE
- LOWERCASE
- DIGIT
- SYMBOL
- FORBID
- COMMON_PASSWORD
- REPEATED_CHARACTERS
- END

## 4. Token Types
- KEYWORD
- STRING
- NUMBER
- NEWLINE
- EOF

## 5. Aturan Sintaks
1. Satu file hanya memiliki satu POLICY.
2. Nama POLICY harus berupa STRING dengan tanda kutip.
3. MIN_LENGTH harus diikuti NUMBER.
4. MAX_LENGTH harus diikuti NUMBER.
5. REQUIRE harus diikuti jenis karakter.
6. FORBID harus diikuti jenis larangan.
7. END wajib digunakan untuk menutup kebijakan.
8. Baris kosong diperbolehkan.
9. Komentar dimulai dengan tanda #.
10. Keyword menggunakan huruf kapital.

## 6. Contoh Program Valid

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

## 7. Contoh Program Tidak Valid

POLICY "StrongPassword"
MIN_LENGTH 8
MAX_LENGTH
REQUIRE UPPERCASE
END

Kesalahan: MAX_LENGTH tidak diikuti angka.

## 8. Pembagian Pekerjaan

### Orang Pertama
- Token dan Lexer
- Grammar
- AST
- Parser
- Syntax Error Handling
- Unit Testing Lexer dan Parser

### Orang Kedua
- Semantic Analyzer
- Validasi konsistensi kebijakan
- Password Policy Evaluator
- Pengujian password
- Unit Testing Semantic Analyzer dan Evaluator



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


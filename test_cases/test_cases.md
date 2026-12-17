
# Test Cases — Password & Credential Policy DSL

## 1. Pengujian Valid

| ID | Skenario | Hasil yang Diharapkan |
|---|---|---|
| TC-01 | Policy lengkap | Parsing berhasil dan menghasilkan AST |
| TC-02 | Policy tanpa aturan tambahan | Parsing berhasil |
| TC-03 | Komentar dan baris kosong | Parsing berhasil |

## 2. Pengujian Tidak Valid

| ID | Skenario | Hasil yang Diharapkan |
|---|---|---|
| TC-04 | Keyword POLICY tidak ada | Kesalahan sintaks |
| TC-05 | Nilai MIN_LENGTH tidak ada | Kesalahan sintaks |
| TC-06 | Tipe REQUIRE tidak dikenal | Kesalahan sintaks |
| TC-07 | Keyword END tidak ada | Kesalahan sintaks |
| TC-08 | Keyword tidak dikenal | Kesalahan sintaks |

## 3. Hasil Pengujian

Pengujian otomatis dilakukan menggunakan Python unittest.

Hasil eksekusi terakhir menunjukkan 25 pengujian berhasil dijalankan tanpa kegagalan.

Pengujian mencakup pembentukan AST, token, lexer, parser manual, grammar Lark, dan frontend Lark.

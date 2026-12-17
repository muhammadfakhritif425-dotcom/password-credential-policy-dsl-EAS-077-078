
from tokens import Token, TokenType, KEYWORDS


class LexerError(Exception):
    """Exception untuk kesalahan saat proses lexical analysis."""
    pass


class Lexer:
    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1

    def current_char(self):
        if self.position >= len(self.source):
            return None
        return self.source[self.position]

    def peek(self):
        next_position = self.position + 1

        if next_position >= len(self.source):
            return None

        return self.source[next_position]

    def advance(self):
        char = self.current_char()

        if char is not None:
            self.position += 1
            self.column += 1

        return char

    def skip_whitespace(self):
        while self.current_char() in (" ", "\t"):
            self.advance()

    def skip_comment(self):
        while self.current_char() not in (None, "\n", "\r"):
            self.advance()

    def read_string(self):
        start_line = self.line
        start_column = self.column

        self.advance()  # Lewati tanda kutip pembuka
        value = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char == '"':
                self.advance()
                return Token(
                    TokenType.STRING,
                    value,
                    start_line,
                    start_column
                )

            if char in ("\n", "\r"):
                raise LexerError(
                    f"String tidak ditutup pada baris {start_line}, "
                    f"kolom {start_column}"
                )

            value += self.advance()

        raise LexerError(
            f"String tidak ditutup pada baris {start_line}, "
            f"kolom {start_column}"
        )

    def read_number(self):
        start_line = self.line
        start_column = self.column
        value = ""

        while self.current_char() is not None and self.current_char().isdigit():
            value += self.advance()

        return Token(
            TokenType.NUMBER,
            value,
            start_line,
            start_column
        )

    def read_keyword(self):
        start_line = self.line
        start_column = self.column
        value = ""

        while (
            self.current_char() is not None
            and (
                self.current_char().isalnum()
                or self.current_char() == "_"
            )
        ):
            value += self.advance()

        if value not in KEYWORDS:
            raise LexerError(
                f"Keyword tidak dikenal '{value}' "
                f"pada baris {start_line}, kolom {start_column}"
            )

        return Token(
            TokenType.KEYWORD,
            value,
            start_line,
            start_column
        )

    def tokenize(self):
        tokens = []

        while self.current_char() is not None:
            char = self.current_char()

            # Abaikan spasi dan tab
            if char in (" ", "\t"):
                self.skip_whitespace()
                continue

            # Abaikan komentar
            if char == "#":
                self.skip_comment()
                continue

            # Baca pergantian baris
            if char in ("\n", "\r"):
                start_line = self.line
                start_column = self.column

                if char == "\r" and self.peek() == "\n":
                    self.position += 2
                else:
                    self.position += 1

                tokens.append(
                    Token(
                        TokenType.NEWLINE,
                        "\n",
                        start_line,
                        start_column
                    )
                )

                self.line += 1
                self.column = 1
                continue

            # Baca string
            if char == '"':
                tokens.append(self.read_string())
                continue

            # Baca angka
            if char.isdigit():
                tokens.append(self.read_number())
                continue

            # Baca keyword
            if char.isalpha() or char == "_":
                tokens.append(self.read_keyword())
                continue

            raise LexerError(
                f"Karakter tidak dikenal '{char}' "
                f"pada baris {self.line}, kolom {self.column}"
            )

        tokens.append(
            Token(
                TokenType.EOF,
                "",
                self.line,
                self.column
            )
        )

        return tokens

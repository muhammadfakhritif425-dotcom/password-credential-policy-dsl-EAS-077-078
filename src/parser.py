
from tokens import TokenType
from ast_nodes import Policy


class ParserError(Exception):
    """Exception untuk kesalahan sintaks."""
    pass


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        if self.position >= len(self.tokens):
            return self.tokens[-1]

        return self.tokens[self.position]

    def advance(self):
        token = self.current_token()

        if token.type != TokenType.EOF:
            self.position += 1

        return token

    def check_keyword(self, keyword):
        token = self.current_token()

        return (
            token.type == TokenType.KEYWORD
            and token.value == keyword
        )

    def expect_keyword(self, keyword):
        token = self.current_token()

        if not self.check_keyword(keyword):
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Diharapkan keyword '{keyword}', "
                f"tetapi ditemukan '{token.value}'"
            )

        return self.advance()

    def expect_type(self, token_type, description):
        token = self.current_token()

        if token.type != token_type:
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Diharapkan {description}, "
                f"tetapi ditemukan '{token.value}'"
            )

        return self.advance()

    def skip_newlines(self):
        while self.current_token().type == TokenType.NEWLINE:
            self.advance()

    def expect_newline(self):
        self.expect_type(TokenType.NEWLINE, "akhir baris")

    def parse(self):
        self.skip_newlines()

        policy = self.parse_policy()

        self.skip_newlines()

        self.expect_type(TokenType.EOF, "akhir file")

        return policy

    def parse_policy(self):
        self.expect_keyword("POLICY")

        name_token = self.expect_type(
            TokenType.STRING,
            "nama kebijakan berupa STRING"
        )

        self.expect_newline()
        self.skip_newlines()

        policy = Policy(name=name_token.value)

        while not self.check_keyword("END"):
            if self.current_token().type == TokenType.EOF:
                token = self.current_token()
                raise ParserError(
                    f"Baris {token.line}, kolom {token.column}: "
                    "Kebijakan belum ditutup dengan END"
                )

            self.parse_rule(policy)
            self.skip_newlines()

        self.expect_keyword("END")

        # NEWLINE setelah END bersifat opsional.
        if self.current_token().type == TokenType.NEWLINE:
            self.advance()

        return policy

    def parse_rule(self, policy):
        token = self.current_token()

        if token.type != TokenType.KEYWORD:
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Aturan tidak valid: '{token.value}'"
            )

        if token.value in ("MIN_LENGTH", "MAX_LENGTH"):
            self.parse_length_rule(policy)

        elif token.value == "REQUIRE":
            self.parse_require_rule(policy)

        elif token.value == "FORBID":
            self.parse_forbid_rule(policy)

        else:
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Keyword '{token.value}' tidak valid sebagai aturan"
            )

        self.expect_newline()

    def parse_length_rule(self, policy):
        keyword = self.advance()
        number_token = self.expect_type(
            TokenType.NUMBER,
            "angka untuk aturan panjang password"
        )

        value = int(number_token.value)

        if keyword.value == "MIN_LENGTH":
            policy.min_length = value
        else:
            policy.max_length = value

    def parse_require_rule(self, policy):
        self.expect_keyword("REQUIRE")

        token = self.expect_type(
            TokenType.KEYWORD,
            "jenis karakter"
        )

        allowed_types = {
            "UPPERCASE",
            "LOWERCASE",
            "DIGIT",
            "SYMBOL",
        }

        if token.value not in allowed_types:
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Jenis karakter '{token.value}' tidak valid"
            )

        policy.requirements.append(token.value)

    def parse_forbid_rule(self, policy):
        self.expect_keyword("FORBID")

        token = self.expect_type(
            TokenType.KEYWORD,
            "jenis larangan"
        )

        allowed_types = {
            "COMMON_PASSWORD",
            "REPEATED_CHARACTERS",
        }

        if token.value not in allowed_types:
            raise ParserError(
                f"Baris {token.line}, kolom {token.column}: "
                f"Jenis larangan '{token.value}' tidak valid"
            )

        policy.forbidden.append(token.value)

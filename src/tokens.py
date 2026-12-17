
from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    KEYWORD = auto()
    STRING = auto()
    NUMBER = auto()
    NEWLINE = auto()
    EOF = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

    def __repr__(self):
        return (
            f"Token({self.type.name}, {self.value!r}, "
            f"line={self.line}, column={self.column})"
        )


KEYWORDS = {
    "POLICY",
    "MIN_LENGTH",
    "MAX_LENGTH",
    "REQUIRE",
    "UPPERCASE",
    "LOWERCASE",
    "DIGIT",
    "SYMBOL",
    "FORBID",
    "COMMON_PASSWORD",
    "REPEATED_CHARACTERS",
    "END",
}


from pathlib import Path

from lark import Lark, Transformer, v_args
from lark.exceptions import UnexpectedInput

from ast_nodes import Policy


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR_PATH = ROOT / "grammar.lark"

grammar = GRAMMAR_PATH.read_text(encoding="utf-8")

parser = Lark(
    grammar,
    parser="lalr"
)


class PolicySyntaxError(Exception):
    """Exception untuk kesalahan sintaks DSL."""
    pass


class PolicyTransformer(Transformer):

    def start(self, items):
        return items[0]

    def min_length_rule(self, items):
        return ("MIN_LENGTH", int(items[0]))

    def max_length_rule(self, items):
        return ("MAX_LENGTH", int(items[0]))

    def require_rule(self, items):
        return ("REQUIRE", str(items[0]))

    def forbid_rule(self, items):
        return ("FORBID", str(items[0]))

    @v_args(inline=True)
    def policy(self, name, *rules):
        policy = Policy(name=str(name)[1:-1])

        for rule_type, value in rules:
            if rule_type == "MIN_LENGTH":
                policy.min_length = value
            elif rule_type == "MAX_LENGTH":
                policy.max_length = value
            elif rule_type == "REQUIRE":
                policy.requirements.append(value)
            elif rule_type == "FORBID":
                policy.forbidden.append(value)

        return policy


def parse_policy(source):
    try:
        tree = parser.parse(source)
        return PolicyTransformer().transform(tree)

    except UnexpectedInput as error:
        context = error.get_context(source).strip()

        raise PolicySyntaxError(
            f"Kesalahan sintaks pada baris {error.line}, "
            f"kolom {error.column}:\n{context}"
        ) from error

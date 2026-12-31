
"""Hand-written recursive-descent parser for MiniLang.

No parser generator or parsing library is used.
"""

from .ast_nodes import (
    Num,
    Bool,
    Var,
    BinOp,
    Not,
    Let,
    If,
    FunDef,
    Call,
)
from .errors import ParseError
from .lexer import tokenize


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def advance(self):
        token = self.peek()

        if token.kind != "EOF":
            self.pos += 1

        return token

    def check(self, kind, value=None):
        token = self.peek()

        return (
            token.kind == kind
            and (value is None or token.value == value)
        )

    def match(self, kind, value=None):
        if self.check(kind, value):
            self.advance()
            return True

        return False

    def expect(self, kind, value=None):
        if self.check(kind, value):
            return self.advance()

        token = self.peek()
        expected = value if value is not None else kind.lower()

        raise ParseError(token.line, token.col, expected)

    def kw(self, value):
        return self.match("KEYWORD", value)

    def op(self, value):
        return self.match("OP", value)

    def parse_program(self):
        node = self.parse_expr()
        self.expect("EOF")
        return node

    def parse_expr(self):
        if self.kw("let"):
            return self.parse_let()

        if self.kw("if"):
            return self.parse_if()

        return self.parse_or()

    def parse_let(self):
        if self.kw("fun"):
            name = self.expect("IDENT").value

            self.expect("OP", "(")
            parameter = self.expect("IDENT").value
            self.expect("OP", ")")
            self.expect("OP", "=")

            function_body = self.parse_expr()

            self.expect("KEYWORD", "in")
            rest = self.parse_expr()

            return FunDef(name, parameter, function_body, rest)

        name = self.expect("IDENT").value

        self.expect("OP", "=")
        value = self.parse_expr()

        self.expect("KEYWORD", "in")
        body = self.parse_expr()

        return Let(name, value, body)

    def parse_if(self):
        condition = self.parse_expr()

        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()

        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()

        return If(condition, then_branch, else_branch)

    def chain(self, sub_parser, operators):
        node = sub_parser()

        while (
            self.peek().kind == "OP"
            and self.peek().value in operators
        ):
            operator = self.advance().value
            right = sub_parser()

            node = BinOp(operator, node, right)

        return node

    # Operator precedence, from lowest to highest:
    # or, xor, and, not, comparison, + -, * / %, ^

    def parse_or(self):
        node = self.parse_xor()

        while self.kw("or"):
            node = BinOp("or", node, self.parse_xor())

        return node

    def parse_xor(self):
        node = self.parse_and()

        while self.kw("xor"):
            node = BinOp("xor", node, self.parse_and())

        return node

    def parse_and(self):
        node = self.parse_not()

        while self.kw("and"):
            node = BinOp("and", node, self.parse_not())

        return node

    def parse_not(self):
        if self.kw("not"):
            return Not(self.parse_not())

        return self.parse_compare()

    def parse_compare(self):
        """Parse at most one comparison operator."""
        node = self.parse_add()

        if self.check("OP", "<") or self.check("OP", "=="):
            operator = self.advance().value
            right = self.parse_add()

            node = BinOp(operator, node, right)

        return node

    def parse_add(self):
        return self.chain(self.parse_mul, {"+", "-"})

    def parse_mul(self):
        return self.chain(self.parse_power, {"*", "/", "%"})

    def parse_power(self):
        # The ^ operator is left-associative in this MiniLang variant.
        return self.chain(self.parse_primary, {"^"})

    def parse_primary(self):
        if self.check("INT"):
            token = self.advance()
            return Num(int(token.value))

        if self.kw("true"):
            return Bool(True)

        if self.kw("false"):
            return Bool(False)

        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node

        if self.check("IDENT"):
            name = self.advance().value

            if self.match("OP", "("):
                argument = self.parse_expr()
                self.expect("OP", ")")

                return Call(name, argument)

            return Var(name)

        token = self.peek()
        raise ParseError(token.line, token.col, "expression")


def parse(source):
    """Tokenize and parse a MiniLang source program."""
    tokens = tokenize(source)
    parser = Parser(tokens)

    return parser.parse_program()

"""Hand-written recursive-descent parser for MiniLang (no parser generator)."""
from .ast_nodes import Num, Bool, Var, BinOp, Not, Let, If, FunDef, Call
from .errors import ParseError
from .lexer import Token, tokenize

class Parser:
    def __init__(self, tokens): self.tokens, self.pos = tokens, 0
    def peek(self): return self.tokens[self.pos]
    def advance(self):
        t=self.peek()
        if t.kind != "EOF": self.pos += 1
        return t
    def check(self, kind, value=None):
        t=self.peek(); return t.kind==kind and (value is None or t.value==value)
    def match(self, kind, value=None):
        if self.check(kind,value): self.advance(); return True
        return False
    def expect(self, kind, value=None):
        if self.check(kind,value): return self.advance()
        t=self.peek(); raise ParseError(t.line,t.col,value if value is not None else kind.lower())
    def kw(self, value): return self.match("KEYWORD",value)
    def op(self, value): return self.match("OP",value)
    def parse_program(self):
        n=self.parse_expr(); self.expect("EOF"); return n
    def parse_expr(self):
        if self.kw("let"):
            if self.kw("fun"):
                name=self.expect("IDENT").value; self.expect("OP","("); param=self.expect("IDENT").value; self.expect("OP",")"); self.expect("OP","=")
                body=self.parse_expr(); self.expect("KEYWORD","in"); rest=self.parse_expr(); return FunDef(name,param,body,rest)
            name=self.expect("IDENT").value; self.expect("OP","="); value=self.parse_expr(); self.expect("KEYWORD","in"); body=self.parse_expr(); return Let(name,value,body)
        if self.kw("if"):
            c=self.parse_expr(); self.expect("KEYWORD","then"); a=self.parse_expr(); self.expect("KEYWORD","else"); b=self.parse_expr(); return If(c,a,b)
        return self.parse_or()
    def chain(self, sub, ops):
        n=sub()
        while self.peek().value in ops and self.peek().kind=="OP":
            o=self.advance().value; n=BinOp(o,n,sub())
        return n
    # Precedence, lowest first: or, xor, and, not, comparison, + -, * / %, ^
    def parse_or(self):
        n=self.parse_xor()
        while self.kw("or"): n=BinOp("or",n,self.parse_xor())
        return n
    def parse_xor(self):
        n=self.parse_and()
        while self.kw("xor"): n=BinOp("xor",n,self.parse_and())
        return n
    def parse_and(self):
        n=self.parse_not()
        while self.kw("and"): n=BinOp("and",n,self.parse_not())
        return n
    def parse_not(self):
        if self.kw("not"): return Not(self.parse_not())
        return self.parse_compare()
    def parse_compare(self):  # non-associative: at most one comparison
        n=self.parse_add()
        if self.check("OP","<") or self.check("OP","=="):
            o=self.advance().value; n=BinOp(o,n,self.parse_add())
        return n
    def parse_add(self): return self.chain(self.parse_mul,{"+","-"})
    def parse_mul(self): return self.chain(self.parse_power,{"*","/","%"})
    def parse_power(self): return self.chain(self.parse_primary,{"^"})  # variant: left associative
    def parse_primary(self):
        if self.match("INT"): return Num(int(self.tokens[self.pos-1].value))
        if self.kw("true"): return Bool(True)
        if self.kw("false"): return Bool(False)
        if self.match("OP","("):
            n=self.parse_expr(); self.expect("OP",")"); return n
        if self.check("IDENT"):
            name=self.advance().value
            if self.match("OP","("):
                arg=self.parse_expr(); self.expect("OP",")"); return Call(name,arg)
            return Var(name)
        t=self.peek(); raise ParseError(t.line,t.col,"expression")

def parse(source): return Parser(tokenize(source)).parse_program()

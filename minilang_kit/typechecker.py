"""Static type checker; env is inherited, returned type is synthesised."""
from .ast_nodes import Num,Bool,Var,BinOp,Not,Let,If,FunDef,Call
from .errors import TypeCheckError
INT, BOOL = "int", "bool"

def type_of(node, env):
    if isinstance(node,Num): return INT
    if isinstance(node,Bool): return BOOL
    if isinstance(node,Var):
        if node.name not in env: raise TypeCheckError(f"undefined variable '{node.name}'")
        if env[node.name] not in (INT,BOOL): raise TypeCheckError(f"function '{node.name}' cannot be used as a value")
        return env[node.name]
    if isinstance(node,BinOp):
        a,b=type_of(node.left,env),type_of(node.right,env); op=node.op
        if op in {"+","-","*","/","^","%"}:
            if a!=INT or b!=INT: raise TypeCheckError(f"operator '{op}' requires int operands")
            return INT
        if op in {"<","=="}:
            if a!=INT or b!=INT: raise TypeCheckError(f"operator '{op}' requires int operands")
            return BOOL
        if op in {"and","or","xor"}:
            if a!=BOOL or b!=BOOL: raise TypeCheckError(f"operator '{op}' requires bool operands")
            return BOOL
        raise TypeCheckError(f"unknown operator '{op}'")
    if isinstance(node,Not):
        if type_of(node.expr,env)!=BOOL: raise TypeCheckError("not requires a bool operand")
        return BOOL
    if isinstance(node,Let):
        t=type_of(node.value,env); e=dict(env); e[node.name]=t; return type_of(node.body,e)
    if isinstance(node,If):
        if type_of(node.cond,env)!=BOOL: raise TypeCheckError("if condition must be bool")
        a,b=type_of(node.then_branch,env),type_of(node.else_branch,env)
        if a!=b: raise TypeCheckError("if branches must have the same type")
        return a
    if isinstance(node,FunDef):
        e=dict(env); e[node.param]=INT
        if type_of(node.body,e)!=INT: raise TypeCheckError("function body must be int")
        e2=dict(env); e2[node.name]="int -> int"; return type_of(node.rest,e2)
    if isinstance(node,Call):
        if node.name not in env or env[node.name]!="int -> int": raise TypeCheckError(f"'{node.name}' is not a function")
        if type_of(node.arg,env)!=INT: raise TypeCheckError("function argument must be int")
        return INT
    raise TypeCheckError("unsupported expression")
def check(node): return type_of(node,{})

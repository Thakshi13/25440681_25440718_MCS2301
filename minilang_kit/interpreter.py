"""Evaluator supporting lexical (static) and dynamic scoping."""
from dataclasses import dataclass
from .ast_nodes import Num,Bool,Var,BinOp,Not,Let,If,FunDef,Call
from .errors import RuntimeErrorML
@dataclass
class Closure:
    param: str
    body: object
    env: dict

def trunc_div(a,b):
    if b==0: raise RuntimeErrorML("division by zero")
    q=abs(a)//abs(b)
    return -q if (a<0) != (b<0) else q

def evaluate(node, env, scope):
    if isinstance(node,Num): return node.value
    if isinstance(node,Bool): return node.value
    if isinstance(node,Var):
        if node.name not in env: raise RuntimeErrorML(f"undefined variable '{node.name}'")
        return env[node.name]
    if isinstance(node,Let):
        v=evaluate(node.value,env,scope); e=dict(env); e[node.name]=v; return evaluate(node.body,e,scope)
    if isinstance(node,FunDef):
        e=dict(env); closure=Closure(node.param,node.body,dict(env) if scope=="static" else {}); e[node.name]=closure
        return evaluate(node.rest,e,scope)
    if isinstance(node,Call):
        if node.name not in env or not isinstance(env[node.name],Closure): raise RuntimeErrorML(f"'{node.name}' is not a function")
        fn=env[node.name]; arg=evaluate(node.arg,env,scope)
        call_env=dict(fn.env if scope=="static" else env); call_env[fn.param]=arg
        return evaluate(fn.body,call_env,scope)
    if isinstance(node,If): return evaluate(node.then_branch if evaluate(node.cond,env,scope) else node.else_branch,env,scope)
    if isinstance(node,Not): return not evaluate(node.expr,env,scope)
    if isinstance(node,BinOp):
        a=evaluate(node.left,env,scope); b=evaluate(node.right,env,scope); op=node.op
        if op=="+": return a+b
        if op=="-": return a-b
        if op=="*": return a*b
        if op=="/": return trunc_div(a,b)
        if op=="%":
            if b==0: raise RuntimeErrorML("modulo by zero")
            return a - b*trunc_div(a,b)
        if op=="^":
            if b<0: raise RuntimeErrorML("negative exponent")
            return a**b
        if op=="<": return a<b
        if op=="==": return a==b
        if op=="and": return bool(a and b)
        if op=="or": return bool(a or b)
        if op=="xor": return bool(a) != bool(b)
    raise RuntimeErrorML("unsupported expression")
def format_value(value): return ("true" if value else "false") if isinstance(value,bool) else str(value)

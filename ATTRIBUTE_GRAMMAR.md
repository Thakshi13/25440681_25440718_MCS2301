# Attribute grammar

`env` is inherited, `type` is synthesised.

| Production | Semantic rules |
|---|---|
| integer / Boolean literal | type = int / bool |
| x | x in env, env(x) is int or bool; type = env(x) |
| e1 op e2, op in + - * / % ^ | both int; type = int |
| e1 < e2, e1 == e2 | both int; type = bool |
| e1 and/or/xor e2 | both bool; type = bool |
| not e1 | e1 bool; type = bool |
| if e1 then e2 else e3 | e1 bool, e2 and e3 same type; type = e2.type |
| let x = e1 in e2 | e2.env = env[x -> e1.type]; type = e2.type |
| let fun f(x) = e1 in e2 | e1.env = env[x -> int], e1 int; e2.env = env[f -> int -> int]; type = e2.type |
| f(e1) | env(f) = int -> int, e1 int; type = int |

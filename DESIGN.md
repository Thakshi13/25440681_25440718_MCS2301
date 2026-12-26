# Design notes

- Hand-written recursive descent, one method per precedence level.
- Repetition loops give left associativity; comparison accepts one operator.
- Type checking is a separate pass; environments are copied at each binding.
- Static scoping uses the defining environment; dynamic scoping uses the caller's.
- Functions are not recursive.
- Limitation: the type checker follows static scope, so it is not sound for dynamic scoping.

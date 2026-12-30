# MCS2301 MiniLang

- Imesh Tharinda Peiris, 25440681
- Thakshila Navodani Jayasekara, 25440718

Video (unlisted): [YouTube URL]

Variant: d1 = 1, d2 = 8 (left-associative `^`, modulo `%`, exclusive or `xor`).

Python 3.10 or later, standard library only. Extends the MCS2301 Python starter kit.

## Run all tests

    python run_tests.py

## Run each test

```
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic
python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic
python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml
python minilang.py ast tests/public/05_parse_error.ml
python minilang.py ast tests/variant/06_modulo.ml
python minilang.py check tests/variant/06_modulo.ml
python minilang.py run tests/variant/06_modulo.ml --scope=static
python minilang.py run tests/variant/06_modulo.ml --scope=dynamic
python minilang.py ast tests/variant/07_xor.ml
python minilang.py check tests/variant/07_xor.ml
python minilang.py run tests/variant/07_xor.ml --scope=static
python minilang.py run tests/variant/07_xor.ml --scope=dynamic
python minilang.py ast tests/variant/08_left_assoc_power.ml
python minilang.py check tests/variant/08_left_assoc_power.ml
python minilang.py run tests/variant/08_left_assoc_power.ml --scope=static
python minilang.py run tests/variant/08_left_assoc_power.ml --scope=dynamic
python minilang.py ast tests/variant/09_xor_type_error.ml
python minilang.py check tests/variant/09_xor_type_error.ml
python minilang.py ast tests/variant/10_modulo_zero.ml
python minilang.py check tests/variant/10_modulo_zero.ml
python minilang.py run tests/variant/10_modulo_zero.ml --scope=static
python minilang.py run tests/variant/10_modulo_zero.ml --scope=dynamic
python minilang.py ast tests/variant/11_function.ml
python minilang.py check tests/variant/11_function.ml
python minilang.py run tests/variant/11_function.ml --scope=static
python minilang.py run tests/variant/11_function.ml --scope=dynamic
python minilang.py ast tests/variant/12_boolean_precedence.ml
python minilang.py check tests/variant/12_boolean_precedence.ml
python minilang.py run tests/variant/12_boolean_precedence.ml --scope=static
python minilang.py run tests/variant/12_boolean_precedence.ml --scope=dynamic
python minilang.py ast tests/variant/13_sentence_power.ml
python minilang.py check tests/variant/13_sentence_power.ml
python minilang.py run tests/variant/13_sentence_power.ml --scope=static
python minilang.py run tests/variant/13_sentence_power.ml --scope=dynamic
python minilang.py ast tests/variant/14_sentence_modulo.ml
python minilang.py check tests/variant/14_sentence_modulo.ml
python minilang.py run tests/variant/14_sentence_modulo.ml --scope=static
python minilang.py run tests/variant/14_sentence_modulo.ml --scope=dynamic
python minilang.py ast tests/variant/15_sentence_xor.ml
python minilang.py check tests/variant/15_sentence_xor.ml
python minilang.py run tests/variant/15_sentence_xor.ml --scope=static
python minilang.py run tests/variant/15_sentence_xor.ml --scope=dynamic
python minilang.py ast tests/variant/16_scope_adder.ml
python minilang.py check tests/variant/16_scope_adder.ml
python minilang.py run tests/variant/16_scope_adder.ml --scope=static
python minilang.py run tests/variant/16_scope_adder.ml --scope=dynamic
python minilang.py ast tests/variant/17_scope_nested.ml
python minilang.py check tests/variant/17_scope_nested.ml
python minilang.py run tests/variant/17_scope_nested.ml --scope=static
python minilang.py run tests/variant/17_scope_nested.ml --scope=dynamic
python minilang.py ast tests/variant/18_parse_missing.ml
python minilang.py ast tests/variant/19_parse_chain.ml
python minilang.py ast tests/variant/20_type_body.ml
python minilang.py check tests/variant/20_type_body.ml
python minilang.py ast tests/variant/21_negative_modulo.ml
python minilang.py check tests/variant/21_negative_modulo.ml
python minilang.py run tests/variant/21_negative_modulo.ml --scope=static
python minilang.py run tests/variant/21_negative_modulo.ml --scope=dynamic
python minilang.py ast tests/variant/22_not_precedence.ml
python minilang.py check tests/variant/22_not_precedence.ml
python minilang.py run tests/variant/22_not_precedence.ml --scope=static
python minilang.py run tests/variant/22_not_precedence.ml --scope=dynamic
python minilang.py ast tests/variant/23_type_bool_arg.ml
python minilang.py check tests/variant/23_type_bool_arg.ml
python minilang.py ast tests/variant/24_type_undeclared.ml
python minilang.py check tests/variant/24_type_undeclared.ml
```


## Parser Implementation

MiniLang uses a hand-written recursive descent parser.

### Lexical Analysis
The lexer tracks token positions, skips comments and recognises
the xor keyword and modulo operator.

### Operator Precedence
The precedence levels from lowest to highest are:
- OR
- XOR
- AND
- NOT
- Comparison
- Addition and subtraction
- Multiplication, division and modulo
- Exponentiation

### Associativity
Our variant uses left-associative exponentiation.
Therefore, 2 ^ 3 ^ 2 evaluates to 64.

### Syntax Error Handling
The parser reports the first unexpected token with its
line number, column number and expected token.
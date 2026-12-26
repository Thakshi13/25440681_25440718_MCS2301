# expect ast: (or true (xor (and false false) true))
# expect check: OK
# expect static: true
# expect dynamic: true
true or false and false xor true

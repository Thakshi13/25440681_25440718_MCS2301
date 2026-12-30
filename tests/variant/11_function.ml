# expect ast: (fun square n (* n n) (call square 5))
# expect check: OK
# expect static: 25
# expect dynamic: 25
let fun square(n) = n * n in square(5)

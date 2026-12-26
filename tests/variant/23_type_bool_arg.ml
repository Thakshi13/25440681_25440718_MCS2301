# expect ast: (fun f x (+ x 1) (call f true))
# expect check: TYPE ERROR: function argument must be int
let fun f(x) = x + 1 in f(true)

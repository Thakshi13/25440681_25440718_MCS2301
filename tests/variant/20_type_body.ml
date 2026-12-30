# expect ast: (fun f x true (call f 1))
# expect check: TYPE ERROR: function body must be int
let fun f(x) = true in f(1)

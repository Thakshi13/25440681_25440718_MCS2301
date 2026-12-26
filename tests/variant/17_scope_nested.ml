# expect ast: (let x 2 (fun g n (* n x) (fun h x (call g (+ x 1)) (call h 4))))
# expect check: OK
# expect static: 10
# expect dynamic: 20
let x = 2 in
let fun g(n) = n * x in
let fun h(x) = g(x + 1) in
h(4)

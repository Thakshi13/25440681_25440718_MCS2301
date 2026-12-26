# expect ast: (let k 1 (fun add n (+ n k) (let k 100 (call add 5))))
# expect check: OK
# expect static: 6
# expect dynamic: 105
let k = 1 in
let fun add(n) = n + k in
let k = 100 in
add(5)

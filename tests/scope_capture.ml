# expect ast: (let k 10 (fun add n (+ n k) (fun g k (call add 1) (call g 100))))
# expect check: OK
# expect static: 11
# expect dynamic: 101
# add must see k where defined (10) or where called (100)
let k = 10 in
let fun add(n) = n + k in
let fun g(k) = add(1) in
g(100)

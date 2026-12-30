# expect ast: (fun f x (+ x 1) (fun h y (* (call f y) 2) (fun f x (* x 10) (call h 3))))
# expect check: OK
# expect static: 8
# expect dynamic: 60
# h calls f, and f is redefined before h is called
let fun f(x) = x + 1 in
let fun h(y) = f(y) * 2 in
let fun f(x) = x * 10 in
h(3)

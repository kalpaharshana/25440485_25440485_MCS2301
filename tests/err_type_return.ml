# expect ast: (fun f x (< x 1) (call f 0))
# expect check: TYPE ERROR: body of function 'f' expects int, got bool
let fun f(x) = x < 1 in f(0)

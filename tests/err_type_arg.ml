# expect ast: (fun f a a (call f true))
# expect check: TYPE ERROR: argument of 'f' expects int, got bool
let fun f(a) = a in f(true)

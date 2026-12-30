# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 5))
# expect check: OK
# expect static: 55
# expect dynamic: 55
2 ^ 3 ^ 2 - 4 - 1 * 5

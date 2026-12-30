# expect ast: (/ (- 0 7) 2)
# expect check: OK
# expect static: -3
# expect dynamic: -3
# division rounds toward zero
(0 - 7) / 2

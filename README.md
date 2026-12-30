# MiniLang (MCS2301)

- Name: M.M.K.H. Somarathne
- Index number: 25440485
- Video: https://youtu.be/uN_pHbDaLv4
- Variant: d1 = 5, d2 = 4 (left-associative ^, unary minus, <= and !=)

Python 3.10 or later, standard library only. No build step.

## Run all tests (writes results.txt)

    python run_tests.py

## Run one test

Replace FILE with a path from the list below.

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

## Tests: all four commands

    tests/public/01_arithmetic.ml
    tests/public/02_let_if.ml
    tests/public/03_scoping.ml
    tests/t1_pow_sub.ml
    tests/t1_neg_pow.ml
    tests/t1_cmp_logic.ml
    tests/t2_div_negative.ml
    tests/scope_capture.ml
    tests/scope_redefine.ml
    tests/err_div_zero.ml        (runtime error)
    tests/err_neg_exponent.ml    (runtime error)

## Tests: ast and check (type errors)

    tests/public/04_type_error.ml
    tests/err_type_arg.ml
    tests/err_type_unbound.ml
    tests/err_type_return.ml

## Tests: ast only (parse errors)

    tests/public/05_parse_error.ml
    tests/err_parse_cmp.ml
    tests/err_parse_eof.ml
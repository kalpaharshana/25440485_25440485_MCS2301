"""Interpreter for MiniLang (Task 4).

scope is 'static' or 'dynamic'. 'and' and 'or' short-circuit.

The type checker follows static scoping, so under dynamic scoping a name can
be bound to a value of another type at run time. Every operation therefore
checks its operands and raises RuntimeErrorML.
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import RuntimeErrorML


@dataclass
class Closure:
    param: str
    body: Node
    env: dict  # defining environment, used only under static scoping


def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, (Num, Bool)):
        return node.value

    if isinstance(node, Var):
        return lookup(env, node.name)

    if isinstance(node, Neg):
        return -integer(evaluate(node.expr, env, scope))

    if isinstance(node, Not):
        return not boolean(evaluate(node.expr, env, scope))

    if isinstance(node, BinOp):
        return binary(node, env, scope)

    if isinstance(node, If):
        cond = boolean(evaluate(node.cond, env, scope))
        branch = node.then_branch if cond else node.else_branch
        return evaluate(branch, env, scope)

    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: value}, scope)

    if isinstance(node, FunDef):
        closure = Closure(node.param, node.body, env)
        return evaluate(node.rest, {**env, node.name: closure}, scope)

    if isinstance(node, Call):
        function = lookup(env, node.name)
        if not isinstance(function, Closure):
            raise RuntimeErrorML(f"'{node.name}' is not a function")
        arg = evaluate(node.arg, env, scope)
        base = function.env if scope == "static" else env
        return evaluate(function.body, {**base, function.param: arg}, scope)

    raise RuntimeErrorML(f"unsupported node {type(node).__name__}")


def binary(node: BinOp, env: dict, scope: str):
    op = node.op
    left = evaluate(node.left, env, scope)

    if op in ("and", "or"):
        left = boolean(left)
        if left == (op == "or"):
            return left
        return boolean(evaluate(node.right, env, scope))

    right = evaluate(node.right, env, scope)

    if op in ("==", "!="):
        if type(left) is not type(right) or isinstance(left, Closure):
            raise RuntimeErrorML(f"'{op}' needs two ints or two bools")
        return (left == right) == (op == "==")

    a, b = integer(left), integer(right)
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise RuntimeErrorML("division by zero")
        quotient = abs(a) // abs(b)          # round toward zero
        return quotient if (a < 0) == (b < 0) else -quotient
    if op == "^":
        if b < 0:
            raise RuntimeErrorML("negative exponent")
        return a ** b
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    raise RuntimeErrorML(f"unknown operator '{op}'")


def lookup(env: dict, name: str):
    if name not in env:
        raise RuntimeErrorML(f"unbound identifier '{name}'")
    return env[name]


def integer(value) -> int:
    if type(value) is not int:          # bool is a subclass of int in Python
        raise RuntimeErrorML("expected an int")
    return value


def boolean(value) -> bool:
    if type(value) is not bool:
        raise RuntimeErrorML("expected a bool")
    return value


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)

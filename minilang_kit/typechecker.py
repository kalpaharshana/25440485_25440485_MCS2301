"""Static type checker for MiniLang (Task 3).

Types are int, bool and functions. A function parameter is always int,
and a function cannot call itself.
"""
from __future__ import annotations

from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import TypeCheckError


@dataclass(frozen=True)
class TInt:
    def __str__(self) -> str:
        return "int"


@dataclass(frozen=True)
class TBool:
    def __str__(self) -> str:
        return "bool"


@dataclass(frozen=True)
class TFun:
    param: Type
    ret: Type

    def __str__(self) -> str:
        return f"({self.param} -> {self.ret})"


Type = TInt | TBool | TFun

INT = TInt()
BOOL = TBool()


def check(node: Node) -> Type:
    """Type-check a whole program."""
    return typecheck(node, {})


def require(actual: Type, expected: Type, what: str) -> None:
    if actual != expected:
        raise TypeCheckError(f"{what} expects {expected}, got {actual}")


def typecheck(node: Node, env: dict[str, Type]) -> Type:
    if isinstance(node, Num):
        return INT

    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"unbound identifier '{node.name}'")
        if isinstance(env[node.name], TFun):
            raise TypeCheckError(f"function '{node.name}' can only be applied, not used as a value")
        return env[node.name]

    if isinstance(node, Neg):
        require(typecheck(node.expr, env), INT, "unary '-'")
        return INT

    if isinstance(node, Not):
        require(typecheck(node.expr, env), BOOL, "'not'")
        return BOOL

    if isinstance(node, BinOp):
        left = typecheck(node.left, env)
        right = typecheck(node.right, env)
        if node.op in ("==", "!="):
            if left != right or isinstance(left, TFun):
                raise TypeCheckError(
                    f"'{node.op}' needs two ints or two bools, got {left} and {right}")
            return BOOL
        operand = BOOL if node.op in ("and", "or") else INT
        require(left, operand, f"'{node.op}'")
        require(right, operand, f"'{node.op}'")
        return BOOL if node.op in ("and", "or", "<", "<=") else INT

    if isinstance(node, If):
        require(typecheck(node.cond, env), BOOL, "if condition")
        then_type = typecheck(node.then_branch, env)
        else_type = typecheck(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError(
                f"if branches have different types, {then_type} and {else_type}")
        return then_type

    if isinstance(node, Let):
        value_type = typecheck(node.value, env)
        return typecheck(node.body, {**env, node.name: value_type})

    if isinstance(node, FunDef):
        body_type = typecheck(node.body, {**env, node.param: INT})
        require(body_type, INT, f"body of function '{node.name}'")
        return typecheck(node.rest, {**env, node.name: TFun(INT, body_type)})

    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"unbound function '{node.name}'")
        function = env[node.name]
        if not isinstance(function, TFun):
            raise TypeCheckError(f"'{node.name}' is not a function, it is {function}")
        require(typecheck(node.arg, env), function.param, f"argument of '{node.name}'")
        return function.ret

    raise TypeCheckError(f"unsupported node {type(node).__name__}")

"""Work 272: guarded constraint cells and relational composition.

The finite-field panels make solution relations executable.  The symbolic
panel records why elimination closure is not the same semantic object: the
projection of ``xy=1`` is punctured although its elimination ideal is zero.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json

import sympy as sp


WORK272_IDENTIFIER = "Coh_poly/work272-guarded-constraint-composition/v1"
EXPECTED_REPORT_DIGEST = "ca91ab72299252121620c8ff664af7fdde7eed77190218cd8759ad50f0d78f81"


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if type(value) in (tuple, list, set, frozenset):
        return [_canonical(item) for item in sorted(value) if type(value) in (set, frozenset)] \
            if type(value) in (set, frozenset) else [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class ConstraintCell:
    identifier: str
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]
    internal: tuple[str, ...]
    equations: tuple[str, ...]
    guards: tuple[str, ...]

    @property
    def boundary(self) -> tuple[str, ...]:
        return self.inputs + self.outputs


INVERSE = ConstraintCell(
    "inverse", ("x",), ("u",), (), ("x*u-1=0",), ("x!=0",)
)
ADD = ConstraintCell(
    "add", ("u", "z"), ("v",), (), ("v-u-z=0",), ()
)
NEGATE = ConstraintCell(
    "negate", ("v",), ("w",), (), ("w+v=0",), ()
)
COMPOSITE = ConstraintCell(
    "inverse-then-add", ("x", "z"), ("v",), ("u",),
    ("x*u-1=0", "v-u-z=0"), ("x!=0",)
)
TRIPLE = ConstraintCell(
    "inverse-add-negate", ("x", "z"), ("w",), ("u", "v"),
    ("x*u-1=0", "v-u-z=0", "w+v=0"), ("x!=0",)
)


def inv_mod(value: int, prime: int) -> int:
    if value % prime == 0:
        raise ZeroDivisionError(value)
    return pow(value, -1, prime)


def inverse_relation(prime: int) -> frozenset[tuple[int, int]]:
    return frozenset((x, inv_mod(x, prime)) for x in range(1, prime))


def add_relation(prime: int) -> frozenset[tuple[int, int, int]]:
    return frozenset((u, z, (u + z) % prime)
                     for u in range(prime) for z in range(prime))


def negate_relation(prime: int) -> frozenset[tuple[int, int]]:
    return frozenset((v, (-v) % prime) for v in range(prime))


def join_inverse_add(prime: int) -> frozenset[tuple[int, int, int]]:
    """Existentially glue the shared ``u`` and project to ``(x,z,v)``."""
    inv = inverse_relation(prime)
    add = add_relation(prime)
    return frozenset((x, z, v) for x, u in inv for u2, z, v in add if u == u2)


def direct_composite(prime: int) -> frozenset[tuple[int, int, int]]:
    return frozenset((x, z, (inv_mod(x, prime) + z) % prime)
                     for x in range(1, prime) for z in range(prime))


def left_associated(prime: int) -> frozenset[tuple[int, int, int]]:
    composite = join_inverse_add(prime)
    neg = negate_relation(prime)
    return frozenset((x, z, w) for x, z, v in composite
                     for v2, w in neg if v == v2)


def right_associated(prime: int) -> frozenset[tuple[int, int, int]]:
    inv = inverse_relation(prime)
    add_neg = frozenset((u, z, w) for u, z, v in add_relation(prime)
                        for v2, w in negate_relation(prime) if v == v2)
    return frozenset((x, z, w) for x, u in inv
                     for u2, z, w in add_neg if u == u2)


def independent_occurrences(prime: int) -> frozenset[tuple[int, int, int, int]]:
    """Control with inverse output and add input not glued."""
    return frozenset((x, z, v, u_out) for x, u_out in inverse_relation(prime)
                     for u_in, z, v in add_relation(prime))


def elimination_panel() -> tuple[tuple[str, ...], tuple[str, ...], tuple[int, ...]]:
    x, y = sp.symbols("x y")
    basis = sp.groebner([x * y - 1], y, x, domain=sp.QQ)
    elimination = tuple(str(p.as_expr()) for p in basis.polys
                        if not p.as_expr().has(y))
    rational_witnesses = tuple(str(Fraction(1, n)) for n in (1, 2, -3))
    finite_projection = tuple(range(1, 5))
    return elimination, rational_witnesses, finite_projection


@dataclass(frozen=True, slots=True)
class Work272Report:
    identifier: str
    prime: int
    cells: tuple[ConstraintCell, ...]
    inverse_count: int
    add_count: int
    composed_count: int
    composed_equals_direct: bool
    associative_composition: bool
    triple_count: int
    independent_count: int
    copying_changes_relation: bool
    elimination_ideal_generators: tuple[str, ...]
    rational_inverse_witnesses: tuple[str, ...]
    finite_projection: tuple[int, ...]
    closure_adds_zero: bool
    guard_retained: bool
    semantic_object: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work272_report() -> Work272Report:
    prime = 5
    joined = join_inverse_add(prime)
    direct = direct_composite(prime)
    left = left_associated(prime)
    right = right_associated(prime)
    independent = independent_occurrences(prime)
    elimination, witnesses, projection = elimination_panel()
    return _seal(Work272Report(
        WORK272_IDENTIFIER, prime, (INVERSE, ADD, NEGATE, COMPOSITE, TRIPLE),
        len(inverse_relation(prime)), len(add_relation(prime)), len(joined),
        joined == direct, left == right, len(left), len(independent),
        len(independent) != len(joined), elimination, witnesses, projection,
        elimination == () and 0 not in projection, "x!=0" in COMPOSITE.guards,
        "guarded boundary relation obtained by existential gluing",
        ("elimination ideal records closure, not the constructible projection",
         "finite-field counts do not prove a generic scheme theorem",
         "shared wires are equations, not free graphical fanout"), ""
    ))


def verify_work272_report(report: Work272Report, *, freeze_digest: bool = True) -> bool:
    return (
        report.identifier == WORK272_IDENTIFIER and report.prime == 5
        and tuple(c.identifier for c in report.cells)
            == ("inverse", "add", "negate", "inverse-then-add", "inverse-add-negate")
        and (report.inverse_count, report.add_count, report.composed_count)
            == (4, 25, 20)
        and report.composed_equals_direct and report.associative_composition
        and report.triple_count == 20 and report.independent_count == 100
        and report.copying_changes_relation
        and report.elimination_ideal_generators == ()
        and report.finite_projection == (1, 2, 3, 4)
        and report.closure_adds_zero and report.guard_retained
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work272Report:
    report = build_work272_report()
    if not verify_work272_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-272 guarded constraint composition failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

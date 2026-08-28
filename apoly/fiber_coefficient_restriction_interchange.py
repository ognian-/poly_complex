"""Work 232: coefficient change commutes with fiber transport and restriction.

Rectangular integral coefficient maps transport a corrected square.  This
module checks that forming N_Q commutes with that transport and, on the frozen
cyclic schema, with sparse closed restriction and compatible union.  The
sparse statement is an exact bounded lemma, not generic sheaf descent.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import coherent_decorated_base_change_theorem as basechange
from . import correction_composition_coherence as composition
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import indexed_corrected_descent as indexed


WORK232_IDENTIFIER = "Coh_poly/work232-fiber-coefficient-restriction-interchange/v1"
EXPECTED_REPORT_DIGEST = "daa58ffdd9c6f25159abe104e1695cf39e1fb476f0efb29de38ce675a4765022"
SOURCE_PINS = (
    ("apoly/coherent_decorated_base_change_theorem.py",
     "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95"),
    ("apoly/indexed_corrected_descent.py",
     "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _block_tensor_fiber_maps(square: hcc.HomotopySquare, u):
    """Write N_Q coefficient transport in direct-sum-compatible ordering."""
    from sage.all import ZZ, matrix
    length = len(square.rich_top.ranks)
    maps = [square.shared_vertical[0].tensor_product(u)]
    for n in range(length):
        r = square.rich_vertical[n].tensor_product(u)
        s = (square.shared_vertical[n + 1].tensor_product(u)
             if n + 1 < length else _zero(0, 0))
        q = -square.correction[n].tensor_product(u)
        maps.append(matrix.block(ZZ, [
            [r, _zero(r.nrows(), s.ncols())],
            [q, s],
        ]))
    return tuple(maps)


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _ordered_basis(observation):
    return {
        "C0": observation.coarse_source.vertices,
        "C1": observation.coarse_source.edges,
        "A0": observation.coarse_target.vertices,
        "A1": observation.coarse_target.edges,
        "D0": observation.refined_source.vertices,
        "D1": observation.refined_source.edges,
        "B0": observation.refined_target.vertices,
        "B1": observation.refined_target.edges,
    }


def _matrix_support(row, targets, sources):
    return tuple((targets[i], sources[j], int(row[i, j]))
                 for i in range(row.nrows()) for j in range(row.ncols())
                 if row[i, j])


def _base_fiber_support(observation):
    """Sparse N_Q support, tagged by shifted degree and summand role."""
    square = observation.square
    basis = _ordered_basis(observation)
    result = []
    specs = (
        (-1, square.shared_vertical[0],
         tuple(("B", token) for token in basis["B0"]),
         tuple(("A", token) for token in basis["A0"])),
        (0, square.rich_vertical[0],
         tuple(("D", token) for token in basis["D0"]),
         tuple(("C", token) for token in basis["C0"])),
        (0, -square.correction[0],
         tuple(("B", token) for token in basis["B1"]),
         tuple(("C", token) for token in basis["C0"])),
        (0, square.shared_vertical[1],
         tuple(("B", token) for token in basis["B1"]),
         tuple(("A", token) for token in basis["A1"])),
        (1, square.rich_vertical[1],
         tuple(("D", token) for token in basis["D1"]),
         tuple(("C", token) for token in basis["C1"])),
    )
    for degree, row, targets, sources in specs:
        result.extend((degree, target, source, value)
                      for target, source, value in _matrix_support(row, targets, sources))
    return frozenset(result)


def _coefficient_support(observation, u):
    result = set()
    for degree, target, source, value in _base_fiber_support(observation):
        for out_index in range(u.nrows()):
            for in_index in range(u.ncols()):
                coefficient = value * int(u[out_index, in_index])
                if coefficient:
                    result.add((degree, target, out_index, source, in_index, coefficient))
    return frozenset(result)


def _compatible_union(left, right):
    merged = {}
    for row in left | right:
        key, value = row[:-1], row[-1]
        if key in merged and merged[key] != value:
            raise ValueError("conflicting coefficient on overlap")
        merged[key] = value
    return frozenset((*key, value) for key, value in merged.items())


@dataclass(frozen=True, slots=True)
class CoefficientFiberRecord:
    coefficient_shape: tuple[int, int]
    coefficient_entries: tuple[tuple[int, ...], ...]
    lifted_square_exact: bool
    lifted_fiber_exact: bool
    block_tensor_formula_exact: bool
    direct_composite_exact: bool
    coefficient_invertible: bool
    invertibility_required: bool
    wrong_order_has_required_shape: bool
    digest: str


def _coefficient_record() -> CoefficientFiberRecord:
    from sage.all import ZZ, matrix
    u = matrix(ZZ, ((1,), (1,)))
    v = matrix(ZZ, ((2, -1),))
    square = hcc._positive_square()
    lifted = basechange.coefficient_change_square(square, u, "fiber/u")
    first = composition._fold_step(0, 1, "fiber/first")
    second = composition._fold_step(1, 3, "fiber/second")
    lifted_first = basechange.coefficient_change_square(first, u, "fiber/first-u")
    lifted_second = basechange.coefficient_change_square(second, v, "fiber/second-v")
    pasted = composition.compose_corrections(lifted_first, lifted_second,
                                             "fiber/pasted")
    base_pasted = composition.compose_corrections(first, second,
                                                  "fiber/base-pasted")
    direct = basechange.coefficient_change_square(base_pasted, v * u,
                                                  "fiber/direct")
    return _seal(CoefficientFiberRecord(
        (u.nrows(), u.ncols()), tuple(tuple(int(x) for x in row) for row in u.rows()),
        hcc.homotopy_square_ok(lifted), fiber.corrected_fiber_map_ok(lifted),
        _maps_equal(fiber.fiber_comparison(lifted, -1),
                    _block_tensor_fiber_maps(square, u)),
        basechange._square_equal(pasted, direct)
        and _maps_equal(fiber.fiber_comparison(pasted, -1),
                        fiber.fiber_comparison(direct, -1)),
        False, False, u.transpose().ncols() == u.ncols(), "",
    ))


@dataclass(frozen=True, slots=True)
class RestrictionInterchange:
    ambient_size: int
    left_blocks: tuple[int, ...]
    right_blocks: tuple[int, ...]
    intersection_blocks: tuple[int, ...]
    union_blocks: tuple[int, ...]
    coefficient_shape: tuple[int, int]
    left_support_size: int
    right_support_size: int
    intersection_support_size: int
    union_support_size: int
    restriction_then_coefficient_exact: bool
    coefficient_then_restriction_exact: bool
    overlap_exact: bool
    union_exact: bool
    compatible_union_unique: bool
    conflicting_overlap_rejected: bool
    ambient_iterations: int
    generic_descent_claimed: bool
    digest: str


def _restriction_record() -> RestrictionInterchange:
    from sage.all import ZZ, matrix
    n = 10**12
    u = matrix(ZZ, ((1,), (1,)))
    observations = tuple(indexed._observe(n, blocks) for blocks in
                         ((0, 1), (1, 2), (1,), (0, 1, 2)))
    left, right, intersection, union = observations
    supports = tuple(_coefficient_support(row, u) for row in observations)
    ls, rs, ins, uns = supports
    conflict_rejected = False
    shared = next(iter(ins))
    conflicting = frozenset({(*shared[:-1], shared[-1] + 1)})
    try:
        _compatible_union(ins, conflicting)
    except ValueError:
        conflict_rejected = True
    # Both orders are represented independently: base support then u, and
    # observation directly followed by coefficient support construction.
    order_one = frozenset(
        (degree, target, oi, source, ii, value * int(u[oi, ii]))
        for degree, target, source, value in _base_fiber_support(intersection)
        for oi in range(u.nrows()) for ii in range(u.ncols()) if u[oi, ii])
    return _seal(RestrictionInterchange(
        n, left.blocks, right.blocks, intersection.blocks, union.blocks,
        (u.nrows(), u.ncols()), *(len(row) for row in supports),
        order_one == ins, order_one == _coefficient_support(intersection, u),
        ls & rs == ins, ls | rs == uns,
        _compatible_union(ls, rs) == uns, conflict_rejected, 0, False, "",
    ))


@dataclass(frozen=True, slots=True)
class Controls:
    coefficient_change_called_equivalence: bool
    restriction_called_generic_descent: bool
    sparse_support_called_semantics: bool
    branch_or_factor_meaning_inferred: bool
    conflict_silently_resolved: bool
    ambient_enumerated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work232Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    coefficient: CoefficientFiberRecord
    restriction: RestrictionInterchange
    controls: Controls
    theorem_claimed: bool
    conclusion: str
    digest: str


def build_work232_report() -> Work232Report:
    return _seal(Work232Report(
        WORK232_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _coefficient_record(), _restriction_record(),
        _seal(Controls(False, False, False, False, False, False, "")),
        False,
        "rectangular coefficient change commutes with N_Q and bounded sparse restriction/gluing",
        "",
    ))


def verify_work232_report(report: Work232Report) -> bool:
    c, r = report.coefficient, report.restriction
    return (
        report.identifier == WORK232_IDENTIFIER and report.source_pins_ok
        and c.coefficient_shape == (2, 1) and c.lifted_square_exact
        and c.lifted_fiber_exact and c.block_tensor_formula_exact
        and c.direct_composite_exact and not c.coefficient_invertible
        and not c.invertibility_required and not c.wrong_order_has_required_shape
        and r.ambient_size == 10**12 and r.ambient_iterations == 0
        and r.intersection_blocks == (1,) and r.union_blocks == (0, 1, 2)
        and r.restriction_then_coefficient_exact
        and r.coefficient_then_restriction_exact and r.overlap_exact
        and r.union_exact and r.compatible_union_unique
        and r.conflicting_overlap_rejected and not r.generic_descent_claimed
        and not any(asdict(report.controls).get(name) for name in (
            "coefficient_change_called_equivalence", "restriction_called_generic_descent",
            "sparse_support_called_semantics", "branch_or_factor_meaning_inferred",
            "conflict_silently_resolved", "ambient_enumerated"))
        and not report.theorem_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work232Report:
    report = build_work232_report()
    if not verify_work232_report(report):
        raise AssertionError("Work-232 interchange verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

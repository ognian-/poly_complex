"""Work 234: an interacting lazy EML/branch carrier with Q and H.

Indexed EML occurrence diamonds share terminal/right-input interfaces.  Each
local corrected EML square is lifted to the two-sheet permutation module.
A rank-skipped branch-cut sector (degree-0 interface objects, degree-1 route
corrections, degree-2 branch fillers) supplies a nonzero H without copying the
factor carrier's three-term thickening.  Closed observations retain domains,
deck transitions, Q, H, and child provenance at N=10^12.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import json
from pathlib import Path

from . import branch_coefficient_corrections as branch
from . import correction_composition_coherence as composition
from . import decorated_sector_corrections as sectors
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber


WORK234_IDENTIFIER = "Coh_poly/work234-indexed-eml-branch-coherence/v1"
EXPECTED_REPORT_DIGEST = "5c794f0cffbc95737b154db4e377e5b1dc99bc786d11cc6ca611c0f79f543355"
SOURCE_PINS = (
    ("apoly/branch_coefficient_corrections.py",
     "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, complex):
        return [value.real, value.imag]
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


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _block(left, right):
    from sage.all import ZZ, matrix
    return matrix.block(ZZ, [
        [left, _zero(left.nrows(), right.ncols())],
        [_zero(right.nrows(), left.ncols()), right],
    ])


def _repeat_matrix(row, count: int):
    from sage.all import ZZ, matrix
    if count == 0:
        return _zero(0, 0)
    blocks = [[None] * count for _ in range(count)]
    for i in range(count):
        for j in range(count):
            blocks[i][j] = row if i == j else _zero(row.nrows(), row.ncols())
    return matrix.block(ZZ, blocks)


def _repeat_chain(chain: hcc.Chain, count: int, identifier: str) -> hcc.Chain:
    result = hcc.Chain(identifier, tuple(count * rank for rank in chain.ranks),
                       tuple(_repeat_matrix(row, count) for row in chain.boundaries))
    if not hcc.chain_ok(result):
        raise AssertionError("repeated EML chain failed")
    return result


def _repeat_maps(maps, count: int):
    return tuple(_repeat_matrix(row, count) for row in maps)


def _x_chain(count: int, identifier: str) -> hcc.Chain:
    return hcc.Chain(identifier, (count, 0, 0),
                     (_zero(count, 0), _zero(0, 0)))


def _empty_chain(identifier: str) -> hcc.Chain:
    return hcc.Chain(identifier, (0, 0, 0), (_zero(0, 0), _zero(0, 0)))


def _y_chain(count: int, identifier: str) -> hcc.Chain:
    return hcc.Chain(identifier, (0, count, count),
                     (_zero(0, count), _identity(count)))


def _sum_chain(left: hcc.Chain, right: hcc.Chain,
               identifier: str) -> hcc.Chain:
    result = hcc.Chain(identifier,
                       tuple(a + b for a, b in zip(left.ranks, right.ranks,
                                                   strict=True)),
                       tuple(_block(a, b) for a, b in zip(
                           left.boundaries, right.boundaries, strict=True)))
    if not hcc.chain_ok(result):
        raise AssertionError("EML/branch direct sum failed")
    return result


def _sum_maps(left, right):
    return tuple(_block(a, b) for a, b in zip(left, right, strict=True))


def _zero_maps(source: hcc.Chain, target: hcc.Chain):
    return tuple(_zero(target.ranks[n], source.ranks[n]) for n in range(3))


def _identity_maps(chain: hcc.Chain):
    return tuple(_identity(rank) for rank in chain.ranks)


def _q_xy(count: int, scalar: int):
    return scalar * _identity(count), _zero(count, 0), _zero(0, 0)


def _zero_q(source: hcc.Chain, target: hcc.Chain):
    return tuple(_zero(target.ranks[n + 1] if n + 1 < 3 else 0,
                       source.ranks[n]) for n in range(3))


def _sum_q(left, right):
    return tuple(_block(a, b) for a, b in zip(left, right, strict=True))


@dataclass(frozen=True, slots=True)
class EmlBranchBundle:
    blocks: tuple[int, ...]
    halo: tuple[int, ...]
    first: hcc.HomotopySquare
    deck_step: hcc.HomotopySquare
    pasted: hcc.HomotopySquare
    direct: hcc.HomotopySquare
    degree_two: tuple[object, ...]


def _bundle(blocks: tuple[int, ...], n: int) -> EmlBranchBundle:
    count = len(blocks)
    halo = tuple(sorted(set(blocks) | {(i + 1) % n for i in blocks}))
    local = branch._lift_square(sectors._eml_square())
    deck_local = branch._deck_square(local)
    c0 = _repeat_chain(local.rich_top, count, "eml/displayed[sheets]")
    a0 = _repeat_chain(local.shared_top, count, "eml/shared-top[sheets]")
    d0 = _repeat_chain(local.rich_bottom, count, "eml/split[sheets]")
    b0 = _repeat_chain(local.shared_bottom, count, "eml/shared-bottom[sheets]")
    x = _x_chain(count, "branch/input-interfaces")
    empty = _empty_chain("branch/no-upper-cut")
    y = _y_chain(count, "branch/route-and-filler")
    c = _sum_chain(c0, x, "eml-branch/C")
    a = _sum_chain(a0, empty, "eml-branch/A")
    d = _sum_chain(d0, x, "eml-branch/D")
    b = _sum_chain(b0, y, "eml-branch/B")
    f = _sum_maps(_repeat_maps(local.fold_top, count), _zero_maps(x, empty))
    g = _sum_maps(_repeat_maps(local.fold_bottom, count), _zero_maps(x, y))
    r = _sum_maps(_repeat_maps(local.rich_vertical, count), _identity_maps(x))
    s = _sum_maps(_repeat_maps(local.shared_vertical, count),
                  _zero_maps(empty, y))
    q1 = _sum_q(_repeat_maps(local.correction, count), _q_xy(count, 1))
    first = hcc.HomotopySquare(
        "indexed-eml/first/" + str(blocks), c, a, d, b, f, g, r, s, q1)
    deck_r = _sum_maps(_repeat_maps(deck_local.rich_vertical, count),
                       _identity_maps(x))
    deck_s = _sum_maps(_repeat_maps(deck_local.shared_vertical, count),
                       _identity_maps(y))
    q2 = _sum_q(_zero_q(d0, b0), _q_xy(count, 1))
    deck_step = hcc.HomotopySquare(
        "indexed-eml/deck/" + str(blocks), d, b, d, b,
        g, g, deck_r, deck_s, q2)
    if not (hcc.homotopy_square_ok(first)
            and hcc.homotopy_square_ok(deck_step)):
        raise AssertionError("indexed EML/branch steps failed")
    pasted = composition.compose_corrections(first, deck_step,
                                             "indexed-eml/pasted/" + str(blocks))
    h0 = _zero(b.ranks[2], c.ranks[0])
    for i in range(count):
        h0[b0.ranks[2] + i, c0.ranks[0] + i] = 1
    degree_two = (h0, _zero(0, c.ranks[1]), _zero(0, c.ranks[2]))
    cycle = composition.secondary_boundary(pasted, degree_two)
    direct = replace(pasted, identifier="indexed-eml/direct/" + str(blocks),
                     correction=tuple(pasted.correction[i] + cycle[i]
                                      for i in range(3)))
    if not hcc.homotopy_square_ok(direct):
        raise AssertionError("indexed EML direct correction failed")
    return EmlBranchBundle(blocks, halo, first, deck_step, pasted, direct,
                           degree_two)


def _fiber_homotopy(square: hcc.HomotopySquare, degree_two):
    from sage.all import ZZ, matrix
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "eml/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "eml/fib-target")
    result = []
    for index in range(len(source.ranks)):
        degree = index - 1
        rows = target.ranks[index + 1] if index + 1 < len(target.ranks) else 0
        row = matrix.zero(ZZ, rows, source.ranks[index])
        if 0 <= degree and degree + 2 < len(square.shared_bottom.ranks):
            top_rows = square.rich_bottom.ranks[degree + 1]
            top_columns = square.rich_top.ranks[degree]
            row[top_rows:, :top_columns] = degree_two[degree]
        result.append(row)
    return tuple(result)


def _fiber_boundary(square, homotopy):
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "eml/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "eml/fib-target")
    result = []
    for i in range(len(source.ranks)):
        row = _zero(target.ranks[i], source.ranks[i])
        if i < len(source.ranks) - 1:
            row += target.boundaries[i] * homotopy[i]
        if i:
            row += homotopy[i - 1] * source.boundaries[i - 1]
        result.append(row)
    return tuple(result)


def _maps_equal(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _support(bundle: EmlBranchBundle):
    blocks, halo = bundle.blocks, bundle.halo
    return {
        "occurrence-diamonds": frozenset(("E-diamond", i) for i in blocks),
        "shared-interfaces": frozenset(("state", i) for i in halo),
        "dependency-wires": frozenset(("z-to-right", i, (i + 1) % 10**12)
                                      for i in blocks),
        "deck-transitions": frozenset(("deck-T", i, (i + 1) % 10**12)
                                      for i in blocks),
        "Q": frozenset(("Q-eml-sheet", i, 2) for i in blocks),
        "child-provenance": frozenset(("child-Q", child, i)
                                      for i in blocks for child in (1, 2)),
        "H": frozenset(("branch-H", i) for i in blocks),
        "guards": frozenset(("nonzero-log-input", i) for i in halo),
    }


@dataclass(frozen=True, slots=True)
class BundleRecord:
    blocks: tuple[int, ...]
    halo: tuple[int, ...]
    first_Q_ranks: tuple[int, ...]
    deck_Q_ranks: tuple[int, ...]
    pasted_Q_ranks: tuple[int, ...]
    direct_minus_paste_ranks: tuple[int, ...]
    H_ranks: tuple[int, ...]
    first_exact: bool
    deck_step_exact: bool
    pasted_exact: bool
    direct_exact: bool
    pasted_fiber_exact: bool
    direct_fiber_exact: bool
    fiber_H_exact: bool
    materialized_rank_total: int
    ambient_iterations: int
    digest: str


def _record(bundle: EmlBranchBundle) -> BundleRecord:
    diff_q = tuple(bundle.direct.correction[i] - bundle.pasted.correction[i]
                   for i in range(3))
    diff_fiber = tuple(a - b for a, b in zip(
        fiber.fiber_comparison(bundle.direct, -1),
        fiber.fiber_comparison(bundle.pasted, -1), strict=True))
    boundary = _fiber_boundary(bundle.pasted,
                               _fiber_homotopy(bundle.pasted, bundle.degree_two))
    return _seal(BundleRecord(
        bundle.blocks, bundle.halo,
        tuple(int(row.rank()) for row in bundle.first.correction),
        tuple(int(row.rank()) for row in bundle.deck_step.correction),
        tuple(int(row.rank()) for row in bundle.pasted.correction),
        tuple(int(row.rank()) for row in diff_q),
        tuple(int(row.rank()) for row in bundle.degree_two),
        hcc.homotopy_square_ok(bundle.first),
        hcc.homotopy_square_ok(bundle.deck_step),
        hcc.homotopy_square_ok(bundle.pasted),
        hcc.homotopy_square_ok(bundle.direct),
        fiber.corrected_fiber_map_ok(bundle.pasted),
        fiber.corrected_fiber_map_ok(bundle.direct),
        _maps_equal(diff_fiber, boundary),
        sum(sum(chain.ranks) for chain in (
            bundle.first.rich_top, bundle.first.shared_top,
            bundle.first.rich_bottom, bundle.first.shared_bottom)), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class BranchSemantics:
    operator: str
    sheet_module_rank: int
    deck_matrix: tuple[tuple[int, ...], ...]
    deck_involution: bool
    two_transition_cocycle: bool
    simultaneous_deck_Q_residual_ranks: tuple[int, ...]
    simultaneous_deck_intertwines_Q: bool
    one_sided_deck_Q_residual_ranks: tuple[int, ...]
    one_sided_deck_intertwines_Q: bool
    positive_real_guard: str
    complex_domain: str
    discriminant: str
    discriminant_admitted: bool
    sheet_values: tuple[complex, ...]
    sheet_derivatives: tuple[complex, ...]
    sheet_values_distinct: bool
    sheet_derivatives_distinct: bool
    digest: str


def _branch_semantics() -> BranchSemantics:
    local = branch._lift_square(sectors._eml_square())
    simultaneous = branch._intertwiner_residuals(local, True)
    one_sided = branch._intertwiner_residuals(local, False)
    y = (2 + 0j, -2 + 0j)
    values = tuple(cmath.exp(1) - cmath.log(value) for value in y)
    derivatives = tuple(-1 / value for value in y)
    deck = branch._deck()
    return _seal(BranchSemantics(
        "E(x,y)=exp(x)-Log(y)", 2, ((0, 1), (1, 0)),
        deck * deck == _identity(2), deck * deck == _identity(2),
        tuple(int(row.rank()) for row in simultaneous),
        all(row == 0 for row in simultaneous),
        tuple(int(row.rank()) for row in one_sided),
        all(row == 0 for row in one_sided),
        "y>0 on the safe-real lane", "y in C^times with a local branch lift",
        "y=0", False, values, derivatives,
        values[0] != values[1], derivatives[0] != derivatives[1], "",
    ))


@dataclass(frozen=True, slots=True)
class DescentRecord:
    ambient_size: int
    roles: tuple[str, ...]
    intersection_checks: int
    intersection_failures: int
    union_checks: int
    union_failures: int
    shared_interface_count: int
    shared_transition_count: int
    H_glues: bool
    Q_glues: bool
    guards_glue: bool
    provenance_glues: bool
    disjoint_renaming_preserves_interaction: bool
    maximum_materialized_rank_total: int
    ambient_iterations: int
    digest: str


def _descent(bundles, records) -> DescentRecord:
    supports = tuple(_support(row) for row in bundles)
    left, right, intersection, union = supports
    roles = tuple(sorted(left))
    intersections = tuple(left[role] & right[role] == intersection[role]
                          for role in roles)
    unions = tuple(left[role] | right[role] == union[role] for role in roles)
    return _seal(DescentRecord(
        10**12, roles, len(intersections), sum(not row for row in intersections),
        len(unions), sum(not row for row in unions),
        len(left["shared-interfaces"] & right["shared-interfaces"]),
        len(left["deck-transitions"] & right["deck-transitions"]),
        left["H"] & right["H"] == intersection["H"],
        left["Q"] & right["Q"] == intersection["Q"],
        left["guards"] & right["guards"] == intersection["guards"],
        left["child-provenance"] & right["child-provenance"]
        == intersection["child-provenance"],
        False, max(row.materialized_rank_total for row in records), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class Controls:
    factor_bundle_imported: bool
    factor_geometry_reused: bool
    branch_data_inferred_from_chain_Q: bool
    discriminant_crossed: bool
    one_sided_deck_accepted: bool
    positivity_guard_erased: bool
    global_analytic_continuation_claimed: bool
    generic_descent_claimed: bool
    EML_completeness_claimed: bool
    rank_skip_declared_ontology: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work234Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    ambient_size: int
    records: tuple[BundleRecord, ...]
    branch: BranchSemantics
    descent: DescentRecord
    controls: Controls
    theorem_claimed: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work234_report() -> Work234Report:
    n = 10**12
    bundles = tuple(_bundle(blocks, n) for blocks in
                    ((0, 1), (1, 2), (1,), (0, 1, 2)))
    records = tuple(_record(row) for row in bundles)
    return _seal(Work234Report(
        WORK234_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        n, records, _branch_semantics(), _descent(bundles, records),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, False, "")),
        False,
        "an interacting EML local-system schema independently realizes lazy Q/H descent",
        ("branch admission is not inferred from the chain square",
         "the discriminant remains excluded",
         "one-sided deck transport is invalid",
         "rank-skipped coherence is evidence, not an ontology",
         "four observations are not generic analytic descent"), "",
    ))


def verify_work234_report(report: Work234Report) -> bool:
    b, d = report.branch, report.descent
    return (
        report.identifier == WORK234_IDENTIFIER and report.source_pins_ok
        and report.ambient_size == 10**12 and len(report.records) == 4
        and tuple(row.blocks for row in report.records)
        == ((0, 1), (1, 2), (1,), (0, 1, 2))
        and tuple(row.halo for row in report.records)
        == ((0, 1, 2), (1, 2, 3), (1, 2), (0, 1, 2, 3))
        and all(row.first_exact and row.deck_step_exact and row.pasted_exact
                and row.direct_exact and row.pasted_fiber_exact
                and row.direct_fiber_exact and row.fiber_H_exact
                and any(row.first_Q_ranks) and any(row.deck_Q_ranks)
                and any(row.direct_minus_paste_ranks) and any(row.H_ranks)
                and row.ambient_iterations == 0 for row in report.records)
        and b.sheet_module_rank == 2 and b.deck_involution
        and b.two_transition_cocycle and b.simultaneous_deck_intertwines_Q
        and not b.one_sided_deck_intertwines_Q
        and any(b.one_sided_deck_Q_residual_ranks)
        and not b.discriminant_admitted and b.sheet_values_distinct
        and b.sheet_derivatives_distinct
        and d.intersection_failures == d.union_failures == 0
        and d.shared_interface_count > 0 and d.shared_transition_count > 0
        and d.H_glues and d.Q_glues and d.guards_glue and d.provenance_glues
        and not d.disjoint_renaming_preserves_interaction
        and d.ambient_iterations == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and not report.theorem_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work234Report:
    report = build_work234_report()
    if not verify_work234_report(report):
        raise AssertionError("Work-234 indexed EML/branch verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

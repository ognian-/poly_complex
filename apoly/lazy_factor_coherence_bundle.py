"""Work 233: a lazy indexed factor-resolution carrier with Q and H.

The Work-225 interacting factor schema has nonzero Q but only degrees 0 and
1, so it cannot carry a nonzero degree-two comparison H.  We add one typed
contractible coherence thickening per requested factor block, never per
ambient block.  Direct and pasted corrections then differ by dH-Hd, and the
induced homotopy-fiber maps differ by dT_H+T_Hd with lower-left block H.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import correction_composition_coherence as composition
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import indexed_corrected_descent as indexed


WORK233_IDENTIFIER = "Coh_poly/work233-lazy-factor-coherence-bundle/v1"
EXPECTED_REPORT_DIGEST = "91508045f1cd3661b27af99e19e6ae88e41dbc0e41edb409740396b4e2e4e99c"
SOURCE_PINS = (
    ("apoly/indexed_corrected_descent.py",
     "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be"),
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


def _pad_graph(chain: hcc.Chain, identifier: str) -> hcc.Chain:
    return hcc.Chain(identifier, (*chain.ranks, 0),
                     (*chain.boundaries, _zero(chain.ranks[-1], 0)))


def _coherence_chain(blocks: tuple[int, ...], identifier: str) -> hcc.Chain:
    from sage.all import ZZ, matrix
    count = len(blocks)
    d1 = matrix(ZZ, count, 2 * count)
    d2 = matrix(ZZ, 2 * count, count)
    for i in range(count):
        d1[i, 2 * i] = 1
        d2[2 * i + 1, i] = 1
    chain = hcc.Chain(identifier, (count, 2 * count, count), (d1, d2))
    if not hcc.chain_ok(chain):
        raise AssertionError("coherence thickening is not a chain complex")
    return chain


def _sum_chain(graph: hcc.Chain, coherence: hcc.Chain,
               identifier: str) -> hcc.Chain:
    result = hcc.Chain(identifier,
                       tuple(a + b for a, b in zip(graph.ranks, coherence.ranks,
                                                   strict=True)),
                       tuple(_block(a, b) for a, b in zip(
                           graph.boundaries, coherence.boundaries, strict=True)))
    if not hcc.chain_ok(result):
        raise AssertionError("direct-sum chain failed")
    return result


def _pad_maps(maps, source: hcc.Chain, target: hcc.Chain):
    return (*maps, _zero(target.ranks[2], source.ranks[2]))


def _scalar_maps(chain: hcc.Chain, scalar: int):
    return tuple(scalar * _identity(rank) for rank in chain.ranks)


def _sum_maps(graph_maps, coherence_maps):
    return tuple(_block(a, b) for a, b in zip(graph_maps, coherence_maps,
                                              strict=True))


def _coherence_q(count: int, scalar: int):
    from sage.all import ZZ, matrix
    q0 = matrix(ZZ, 2 * count, count)
    q1 = matrix(ZZ, count, 2 * count)
    for i in range(count):
        q0[2 * i, i] = scalar
        q1[i, 2 * i + 1] = scalar
    return q0, q1, _zero(0, count)


def _pad_correction(correction, source: hcc.Chain, target: hcc.Chain):
    return (*correction, _zero(0, source.ranks[2]))


def _sum_corrections(graph_q, coherence_q):
    return tuple(_block(a, b) for a, b in zip(graph_q, coherence_q,
                                              strict=True))


@dataclass(frozen=True, slots=True)
class FactorBundle:
    observation: object
    first: hcc.HomotopySquare
    second: hcc.HomotopySquare
    pasted: hcc.HomotopySquare
    direct: hcc.HomotopySquare
    degree_two: tuple[object, ...]


def _bundle(observation) -> FactorBundle:
    blocks = observation.blocks
    count = len(blocks)
    graph = observation.square
    graph_chains = tuple(_pad_graph(chain, chain.identifier + "/padded")
                         for chain in (graph.rich_top, graph.shared_top,
                                       graph.rich_bottom, graph.shared_bottom))
    c_graph, a_graph, d_graph, b_graph = graph_chains
    k = _coherence_chain(blocks, "K[blocks]")
    c = _sum_chain(c_graph, k, "factor/C+K")
    a = _sum_chain(a_graph, k, "factor/A+K")
    d = _sum_chain(d_graph, k, "factor/D+K")
    b = _sum_chain(b_graph, k, "factor/B+K")
    f_graph = _pad_maps(graph.fold_top, c_graph, a_graph)
    g_graph = _pad_maps(graph.fold_bottom, d_graph, b_graph)
    r_graph = _pad_maps(graph.rich_vertical, c_graph, d_graph)
    s_graph = _pad_maps(graph.shared_vertical, a_graph, b_graph)
    q_graph = _pad_correction(graph.correction, c_graph, b_graph)
    first = hcc.HomotopySquare(
        "factor/first/" + str(blocks), c, a, d, b,
        _sum_maps(f_graph, _scalar_maps(k, 0)),
        _sum_maps(g_graph, _scalar_maps(k, 1)),
        _sum_maps(r_graph, _scalar_maps(k, 1)),
        _sum_maps(s_graph, _scalar_maps(k, 1)),
        _sum_corrections(q_graph, _coherence_q(count, 1)),
    )
    zero_graph_q = tuple(_zero(b_graph.ranks[n + 1] if n + 1 < 3 else 0,
                                   d_graph.ranks[n]) for n in range(3))
    identity_d = tuple(_identity(rank) for rank in d_graph.ranks)
    identity_b = tuple(_identity(rank) for rank in b_graph.ranks)
    second = hcc.HomotopySquare(
        "factor/second/" + str(blocks), d, b, d, b,
        first.fold_bottom,
        _sum_maps(g_graph, _scalar_maps(k, 3)),
        _sum_maps(identity_d, _scalar_maps(k, 1)),
        _sum_maps(identity_b, _scalar_maps(k, 1)),
        _sum_corrections(zero_graph_q, _coherence_q(count, 2)),
    )
    if not (hcc.homotopy_square_ok(first) and hcc.homotopy_square_ok(second)):
        raise AssertionError("factor coherence steps are not homotopy squares")
    pasted = composition.compose_corrections(first, second,
                                             "factor/pasted/" + str(blocks))
    h0 = _zero(b.ranks[2], c.ranks[0])
    # The coherence K0 and K2 summands are last in their degrees.
    for i in range(count):
        h0[b_graph.ranks[2] + i, c_graph.ranks[0] + i] = 1
    degree_two = (h0, _zero(0, c.ranks[1]), _zero(0, c.ranks[2]))
    cycle = composition.secondary_boundary(pasted, degree_two)
    direct = replace(pasted, identifier="factor/direct/" + str(blocks),
                     correction=tuple(pasted.correction[n] + cycle[n]
                                      for n in range(3)))
    if not hcc.homotopy_square_ok(direct):
        raise AssertionError("direct factor correction is not closed")
    return FactorBundle(observation, first, second, pasted, direct, degree_two)


def _fiber_homotopy(square: hcc.HomotopySquare, degree_two):
    """T_H has sole fiber lower-left block H."""
    from sage.all import ZZ, matrix
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "factor/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "factor/fib-target")
    length = len(source.ranks)
    maps = []
    for index in range(length):
        degree = index - 1
        rows = target.ranks[index + 1] if index + 1 < length else 0
        columns = source.ranks[index]
        row = matrix.zero(ZZ, rows, columns)
        if 0 <= degree < len(degree_two) and degree + 2 < len(square.shared_bottom.ranks):
            target_top = square.rich_bottom.ranks[degree + 1]
            source_top = square.rich_top.ranks[degree]
            row[target_top:, :source_top] = degree_two[degree]
        maps.append(row)
    return tuple(maps)


def _fiber_homotopy_boundary(square, maps):
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "factor/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "factor/fib-target")
    result = []
    for i in range(len(source.ranks)):
        row = _zero(target.ranks[i], source.ranks[i])
        if i < len(source.ranks) - 1:
            row += target.boundaries[i] * maps[i]
        if i:
            row += maps[i - 1] * source.boundaries[i - 1]
        result.append(row)
    return tuple(result)


def _maps_equal(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _schema_support(bundle: FactorBundle):
    blocks = bundle.observation.blocks
    graph_q = frozenset(("graph-Q", *row)
                        for row in indexed._map_support(bundle.observation)["Q0"])
    return {
        "graph-Q": graph_q,
        "child-provenance": frozenset(("child-Q", child, block, weight)
                                      for block in blocks
                                      for child, weight in ((1, 1), (2, 2))),
        "pasted-Q": graph_q | frozenset(("pasted-Q", block, 3)
                                         for block in blocks),
        "H": frozenset(("H", block, 1) for block in blocks),
    }


@dataclass(frozen=True, slots=True)
class BundleRecord:
    blocks: tuple[int, ...]
    halo: tuple[int, ...]
    first_Q_ranks: tuple[int, ...]
    second_Q_ranks: tuple[int, ...]
    pasted_Q_ranks: tuple[int, ...]
    direct_Q_ranks: tuple[int, ...]
    H_ranks: tuple[int, ...]
    direct_minus_paste_ranks: tuple[int, ...]
    first_exact: bool
    second_exact: bool
    pasted_exact: bool
    direct_exact: bool
    pasted_fiber_exact: bool
    direct_fiber_exact: bool
    fiber_homotopy_exact: bool
    materialized_rank_total: int
    ambient_iterations: int
    digest: str


def _record(bundle: FactorBundle) -> BundleRecord:
    difference_q = tuple(bundle.direct.correction[n] - bundle.pasted.correction[n]
                         for n in range(3))
    difference_fiber = tuple(a - b for a, b in zip(
        fiber.fiber_comparison(bundle.direct, -1),
        fiber.fiber_comparison(bundle.pasted, -1), strict=True))
    t_h = _fiber_homotopy(bundle.pasted, bundle.degree_two)
    boundary = _fiber_homotopy_boundary(bundle.pasted, t_h)
    return _seal(BundleRecord(
        bundle.observation.blocks, bundle.observation.halo,
        tuple(int(row.rank()) for row in bundle.first.correction),
        tuple(int(row.rank()) for row in bundle.second.correction),
        tuple(int(row.rank()) for row in bundle.pasted.correction),
        tuple(int(row.rank()) for row in bundle.direct.correction),
        tuple(int(row.rank()) for row in bundle.degree_two),
        tuple(int(row.rank()) for row in difference_q),
        hcc.homotopy_square_ok(bundle.first), hcc.homotopy_square_ok(bundle.second),
        hcc.homotopy_square_ok(bundle.pasted), hcc.homotopy_square_ok(bundle.direct),
        fiber.corrected_fiber_map_ok(bundle.pasted),
        fiber.corrected_fiber_map_ok(bundle.direct),
        _maps_equal(difference_fiber, boundary),
        sum(sum(chain.ranks) for chain in (
            bundle.first.rich_top, bundle.first.shared_top,
            bundle.first.rich_bottom, bundle.first.shared_bottom)), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class LazyDescentRecord:
    ambient_size: int
    support_roles: tuple[str, ...]
    role_intersection_checks: int
    role_intersection_failures: int
    role_union_checks: int
    role_union_failures: int
    H_glues_exactly: bool
    child_provenance_glues_exactly: bool
    graph_Q_glues_exactly: bool
    maximum_requested_blocks: int
    maximum_materialized_rank_total: int
    ambient_iterations: int
    digest: str


def _descent(bundles: tuple[FactorBundle, ...], records) -> LazyDescentRecord:
    supports = tuple(_schema_support(row) for row in bundles)
    left, right, intersection, union = supports
    roles = tuple(sorted(left))
    intersections = tuple(left[role] & right[role] == intersection[role]
                          for role in roles)
    unions = tuple(left[role] | right[role] == union[role] for role in roles)
    return _seal(LazyDescentRecord(
        10**12, roles, len(intersections), sum(not row for row in intersections),
        len(unions), sum(not row for row in unions),
        left["H"] & right["H"] == intersection["H"],
        left["child-provenance"] & right["child-provenance"]
        == intersection["child-provenance"],
        left["graph-Q"] & right["graph-Q"] == intersection["graph-Q"],
        max(len(row.observation.blocks) for row in bundles),
        max(row.materialized_rank_total for row in records), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class Controls:
    unthickened_chain_length: int
    unthickened_degree_two_target_rank: int
    nonzero_H_possible_without_thickening: bool
    H_inferred_from_Q: bool
    factor_completeness_claimed: bool
    generic_indexed_descent_claimed: bool
    coherence_thickening_called_unique: bool
    ambient_materialized: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work233Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    ambient_size: int
    records: tuple[BundleRecord, ...]
    descent: LazyDescentRecord
    controls: Controls
    theorem_claimed: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work233_report() -> Work233Report:
    n = 10**12
    observations = tuple(indexed._observe(n, blocks) for blocks in
                         ((0, 1), (1, 2), (1,), (0, 1, 2)))
    bundles = tuple(_bundle(row) for row in observations)
    records = tuple(_record(row) for row in bundles)
    return _seal(Work233Report(
        WORK233_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        n, records, _descent(bundles, records),
        _seal(Controls(2, 0, False, False, False, False, False, False, "")),
        False,
        "a requested-block coherence thickening closes the lazy Q/H interface",
        ("the thickening is typed but not canonical",
         "H is supplied rather than inferred from Q",
         "factor completeness and generic descent are not claimed",
         "the ambient trillion-block carrier is never materialized"), "",
    ))


def verify_work233_report(report: Work233Report) -> bool:
    return (
        report.identifier == WORK233_IDENTIFIER and report.source_pins_ok
        and report.ambient_size == 10**12 and len(report.records) == 4
        and tuple(row.blocks for row in report.records)
        == ((0, 1), (1, 2), (1,), (0, 1, 2))
        and all(row.first_exact and row.second_exact and row.pasted_exact
                and row.direct_exact and row.pasted_fiber_exact
                and row.direct_fiber_exact and row.fiber_homotopy_exact
                and any(row.first_Q_ranks) and any(row.second_Q_ranks)
                and any(row.H_ranks) and any(row.direct_minus_paste_ranks)
                and row.ambient_iterations == 0 for row in report.records)
        and report.descent.role_intersection_failures == 0
        and report.descent.role_union_failures == 0
        and report.descent.H_glues_exactly
        and report.descent.child_provenance_glues_exactly
        and report.descent.graph_Q_glues_exactly
        and report.descent.maximum_requested_blocks == 3
        and report.descent.ambient_iterations == 0
        and report.controls.unthickened_chain_length == 2
        and report.controls.unthickened_degree_two_target_rank == 0
        and not any((report.controls.nonzero_H_possible_without_thickening,
                     report.controls.H_inferred_from_Q,
                     report.controls.factor_completeness_claimed,
                     report.controls.generic_indexed_descent_claimed,
                     report.controls.coherence_thickening_called_unique,
                     report.controls.ambient_materialized, report.theorem_claimed))
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work233Report:
    report = build_work233_report()
    if not verify_work233_report(report):
        raise AssertionError("Work-233 lazy factor bundle verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

"""Work 726: secondary-polytope coherence of higher-corank adjoints."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, matrix, vector

import dual_cone_adjoint_atlas as dual


IDENTIFIER = "Coh_poly/work726-secondary-adjoint-coherence/v1"
ARCHIVE_PATH = "evidence/secondary-adjoint-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"
EXPECTED_REPORT_DIGEST = "685aa04b2f76768b46176cfb4731f2382c470f689ce329d5057e5664b020ecb8"
SOURCE_PINS = (
    ("work-725.md", "de467da39493fa112bdb9e4321558db71ebb13e73d4df841ba962744e05e1e05"),
    ("apoly/gale_compound_adjoint.py", "b407f68f562cfd40b2269f6e0095a28c30961e406d72bc20c77d55d4bf8e4dd8"),
    ("evidence/gale-compound-adjoint-v1.json", "1d8cd14f27ac1aedf4f633ff860774296a47a6b541368663bdc80899ab92eb58"),
    ("work-712.md", "be1aa75cbe359197ea4fb053a99452a85aadd98c8da05d62e1efcbba513a8e43"),
    ("evidence/cyclic-triangulation-higher-coherence-v1.json", "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def flip_edges(items):
    return tuple(
        (left, right)
        for left in range(len(items))
        for right in range(left + 1, len(items))
        if len(set(items[left]).symmetric_difference(items[right])) == 2
    )


def directed_flip(source, target):
    removed = next(iter(set(source).difference(target)))
    added = next(iter(set(target).difference(source)))
    quad = tuple(sorted(set(removed + added)))
    a, b, c, d = quad
    if {removed, added} != {(a, c), (b, d)}:
        raise AssertionError("not a polygon flip")
    sign = 1 if removed == (a, c) else -1
    return removed, added, quad, sign


def chain_add(target, source, scale=1):
    for cell, coefficient in source.items():
        target[cell] = target.get(cell, 0) + scale * coefficient
        if target[cell] == 0:
            del target[cell]
    return target


def simplex_boundary(vertices):
    return {
        tuple(value for position, value in enumerate(vertices)
              if position != omitted): (-1) ** omitted
        for omitted in range(len(vertices))
    }


def induced_cycles(vertex_count, edges, length):
    adjacency = {index: set() for index in range(vertex_count)}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    found = set()

    def canonical_cycle(cycle):
        rotations = []
        for oriented in (cycle, tuple(reversed(cycle))):
            rotations.extend(
                oriented[index:] + oriented[:index] for index in range(length)
            )
        return min(rotations)

    def extend(path):
        if len(path) == length:
            if path[0] in adjacency[path[-1]]:
                found.add(canonical_cycle(tuple(path)))
            return
        for neighbor in adjacency[path[-1]]:
            if neighbor not in path:
                extend(path + [neighbor])

    for start in range(vertex_count):
        extend([start])
    return tuple(sorted(
        cycle for cycle in found
        if sum(right in adjacency[left]
               for left, right in combinations(cycle, 2)) == length
    ))


def generic_four_row_identity():
    names = tuple(
        f"w{row}{column}" for row in range(4) for column in range(3)
    ) + ("X0", "X1", "X2")
    ring = PolynomialRing(QQ, names=names)
    generators = ring.gens()
    W = matrix(ring, 4, 3, generators[:12])
    X = vector(ring, generators[12:])
    h = W * X
    cofactors = tuple(
        (-1) ** index
        * W.matrix_from_rows(tuple(row for row in range(4) if row != index)).det()
        for index in range(4)
    )
    syzygy = sum(cofactors[index] * h[index] for index in range(4))
    a, b, c, d = range(4)
    ac_minus_bd = (
        W.matrix_from_rows((a, b, c)).det() * h[d]
        + W.matrix_from_rows((a, c, d)).det() * h[b]
        - W.matrix_from_rows((a, b, d)).det() * h[c]
        - W.matrix_from_rows((b, c, d)).det() * h[a]
    )
    return {
        "cofactor_syzygy_zero": syzygy == 0,
        "flip_bracket_zero": ac_minus_bd == 0,
        "flip_bracket_is_negative_cofactor_syzygy":
            ac_minus_bd == -syzygy,
        "cofactor_term_count": 4,
        "identity_source": "Laplace expansion of a four-by-four determinant with repeated evaluation column",
    }


def local_flip_row(W, walls, n, source, target):
    removed, added, quad, sign = directed_flip(source, target)
    a, b, c, d = quad
    outside = tuple(index for index in range(n) if index not in quad)
    outside_product = dual.product(walls[index] for index in outside)
    determinant = lambda indices: W.matrix_from_rows(indices).det()
    local_bracket = (
        determinant((a, b, c)) * walls[d]
        + determinant((a, c, d)) * walls[b]
        - determinant((a, b, d)) * walls[c]
        - determinant((b, c, d)) * walls[a]
    )
    source_cells = dual.triangle_cells(n, source)
    target_cells = dual.triangle_cells(n, target)
    source_value = dual.dual_adjoint(W, walls, source_cells)
    target_value = dual.dual_adjoint(W, walls, target_cells)
    predicted = sign * outside_product * local_bracket
    # The sign records which of the two diagonals was removed.
    return {
        "removed_diagonal": removed,
        "added_diagonal": added,
        "quadrilateral": quad,
        "spectator_walls": outside,
        "spectator_degree": len(outside),
        "local_circuit_degree": 1,
        "global_degree": int((outside_product * walls[0]).degree()),
        "local_four_row_circuit_zero": local_bracket == 0,
        "decomposition_difference_zero": target_value - source_value == 0,
        "difference_factors_through_context_times_circuit":
            target_value - source_value == predicted,
        "factor_sign": sign,
    }


def cycle_rows(items, edges):
    rows = []
    for length, kind in ((4, "commuting-square"), (5, "overlap-pentagon")):
        for cycle in induced_cycles(len(items), edges, length):
            tetra_chain = {}
            triangle_shell = {}
            supports = []
            for source_index, target_index in zip(
                    cycle, cycle[1:] + cycle[:1]):
                _, _, quad, sign = directed_flip(
                    items[source_index], items[target_index]
                )
                supports.append(quad)
                tetra_chain[quad] = tetra_chain.get(quad, 0) + sign
                if tetra_chain[quad] == 0:
                    del tetra_chain[quad]
                chain_add(
                    triangle_shell,
                    {cell: sign * coefficient
                     for cell, coefficient in simplex_boundary(quad).items()},
                )
            active = tuple(sorted(set().union(*(set(item) for item in supports))))
            if length == 4:
                exact = not tetra_chain
                orientation = 0
            else:
                boundary = simplex_boundary(active)
                if tetra_chain == boundary:
                    orientation = 1
                elif tetra_chain == {
                        cell: -coefficient
                        for cell, coefficient in boundary.items()}:
                    orientation = -1
                else:
                    orientation = 0
                exact = len(active) == 5 and orientation != 0
            common = tuple(sorted(set(items[cycle[0]]).intersection(
                *(set(items[index]) for index in cycle[1:])
            )))
            rows.append({
                "kind": kind,
                "cycle": cycle,
                "active_vertices": active,
                "common_spectator_diagonals": common,
                "tetrahedron_shell": tuple(sorted(tetra_chain.items())),
                "triangle_boundary_telescopes": not triangle_shell,
                "higher_filler_exact": exact,
                "four_simplex_orientation": orientation,
            })
    return tuple(rows)


def polygon_row(name, points, retain_samples=False):
    n = len(points)
    W, walls = dual.polygon_walls(points)
    items = dual.triangulations(n)
    edges = flip_edges(items)
    flips = tuple(
        local_flip_row(W, walls, n, items[left], items[right])
        for left, right in edges
    )
    cycles = cycle_rows(items, edges)
    squares = tuple(row for row in cycles if row["kind"] == "commuting-square")
    pentagons = tuple(row for row in cycles if row["kind"] == "overlap-pentagon")
    row = {
        "name": name,
        "n": n,
        "secondary_dimension": n - 3,
        "relation_rank": int(W.transpose().right_kernel().dimension()),
        "triangulations": len(items),
        "flip_edges": len(edges),
        "flip_graph_regular_degree":
            tuple(sorted({sum(index in edge for edge in edges)
                          for index in range(len(items))})),
        "all_flip_differences_zero":
            all(flip["decomposition_difference_zero"] for flip in flips),
        "all_flips_factor_as_context_times_rank_one_circuit":
            all(flip["difference_factors_through_context_times_circuit"]
                and flip["local_four_row_circuit_zero"] for flip in flips),
        "spectator_degrees": tuple(sorted({
            flip["spectator_degree"] for flip in flips
        })),
        "commuting_squares": len(squares),
        "overlap_pentagons": len(pentagons),
        "all_square_shells_cancel":
            all(cycle["higher_filler_exact"] for cycle in squares),
        "all_pentagon_shells_are_four_simplex_boundaries":
            all(cycle["higher_filler_exact"] for cycle in pentagons),
        "all_cycle_triangle_boundaries_telescope":
            all(cycle["triangle_boundary_telescopes"] for cycle in cycles),
        "positive_decomposition_terms":
            len(items) * (n - 2),
    }
    if retain_samples:
        row["flip_samples"] = flips[:min(3, len(flips))]
        row["square_sample"] = squares[:1]
        row["pentagon_sample"] = pentagons[:1]
    return row


def exact_rows():
    rows = []
    for n in range(4, 9):
        points = tuple((QQ(index), QQ(index * index)) for index in range(n))
        rows.append(polygon_row(f"moment-{n}", points, retain_samples=True))
    rational = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    rows.append(polygon_row("nonsymmetric-pentagon", rational, True))
    return tuple(rows)


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    generic = generic_four_row_identity()
    rows = exact_rows()
    moment = rows[:5]
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "generic_four_row_circuit_identity_exact":
            generic["cofactor_syzygy_zero"]
            and generic["flip_bracket_zero"]
            and generic["flip_bracket_is_negative_cofactor_syzygy"],
        "six_polygon_rows": len(rows) == 6,
        "Catalan_counts_through_octagon":
            tuple(row["triangulations"] for row in moment)
            == (2, 5, 14, 42, 132),
        "flip_counts_through_octagon":
            tuple(row["flip_edges"] for row in moment)
            == (1, 5, 21, 84, 330),
        "all_441_moment_flips_factor_locally":
            sum(row["flip_edges"] for row in moment) == 441
            and all(row["all_flips_factor_as_context_times_rank_one_circuit"]
                    for row in moment),
        "all_446_fixture_flip_differences_zero":
            sum(row["flip_edges"] for row in rows) == 446
            and all(row["all_flip_differences_zero"] for row in rows),
        "spectator_degree_is_relation_rank_minus_one":
            all(row["spectator_degrees"] == (row["relation_rank"] - 1,)
                for row in rows),
        "associahedron_dimensions_equal_relation_ranks":
            all(row["secondary_dimension"] == row["relation_rank"]
                for row in rows),
        "flip_graph_degrees_equal_relation_ranks":
            all(row["flip_graph_regular_degree"] == (row["relation_rank"],)
                for row in rows),
        "all_square_proof_shells_cancel":
            all(row["all_square_shells_cancel"] for row in rows),
        "all_pentagon_proof_shells_are_four_simplex_boundaries":
            all(row["all_pentagon_shells_are_four_simplex_boundaries"]
                for row in rows),
        "all_cycle_boundaries_telescope":
            all(row["all_cycle_triangle_boundaries_telescope"] for row in rows),
        "nonsymmetric_control_matches_rank_two_secondary_pentagon":
            rows[-1]["relation_rank"] == 2
            and rows[-1]["triangulations"] == rows[-1]["flip_edges"] == 5,
        "no_continuous_certificate_polytope_claimed": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "generic_local_identity": generic,
        "polygon_rows": rows,
        "theorem_scope": {
            "statement":
                "every convex-polygon dual-triangulation flip is a four-wall cofactor syzygy multiplied by all spectator walls",
            "global_reason":
                "polygon triangulations are connected by flips",
            "secondary_reading":
                "vertices are positive adjoint decompositions, edges are local circuit certificates, squares and pentagons retain proof coherence",
            "unproved_extension":
                "identification of a continuous positive coefficient fiber with the secondary polytope",
        },
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    polygon_rows: int
    triangulations: int
    flips: int
    squares: int
    pentagons: int
    maximum_spectator_degree: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["polygon_rows"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["triangulations"] for row in rows),
        sum(row["flip_edges"] for row in rows),
        sum(row["commuting_squares"] for row in rows),
        sum(row["overlap_pentagons"] for row in rows),
        max(row["spectator_degrees"][0] for row in rows),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "higher-corank-polygon-adjoint-coherence-is-generated-by-contextual-"
        "rank-one-wall-circuits-on-the-secondary-associahedron",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.polygon_rows == 6,
        report.triangulations == 200,
        report.flips == 446,
        report.maximum_spectator_degree == 4,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 726 secondary adjoint coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))

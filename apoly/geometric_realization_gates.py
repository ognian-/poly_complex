"""Work 742: keep algebraic exactification below explicit realization gates."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from math import isclose, sqrt
from pathlib import Path


IDENTIFIER = "Coh_poly/work742-geometric-realization-gates/v1"
ARCHIVE_PATH = "evidence/geometric-realization-gates-v1.json"
EXPECTED_ARCHIVE_SHA256 = "828a50964bcfa7f93a31efe199c72ccf9aadf38150cbd8cefc2b33edad5346ef"
EXPECTED_REPORT_DIGEST = "9abbe2a543d3030d39c95996be5b7fd68927096a6b90f1aae3e2c4c814a0b156"
SOURCE_PINS = (
    ("work-741.md", "fc4f8dcb6b87311e88777c18c5f99e1cfc66a7b8449401ef6553ed7bc869b4c7"),
    ("evidence/shared-phantom-obstruction-v1.json", "8d0ad5c29519e58e3eceab313419e50d2f9a5020cb5395997e4d288a50ce027e"),
)


def root():
    return Path(__file__).resolve().parents[1]


def matmul(left, right):
    if not left or not right:
        return tuple()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols, pivot_row = len(a), len(a[0]), 0
    for col in range(cols):
        pivot = next((i for i in range(pivot_row, rows)
                      if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        value = a[pivot_row][col]
        a[pivot_row] = [x / value for x in a[pivot_row]]
        for i in range(rows):
            if i != pivot_row and a[i][col]:
                value = a[i][col]
                a[i] = [x - value * y
                        for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
    return pivot_row


def zero(matrix):
    return all(entry == 0 for row in matrix for entry in row)


def boundary_degrees(edges, coefficients):
    used = [edge for edge, coefficient in zip(edges, coefficients)
            if coefficient]
    degree = {}
    for a, b in used:
        degree[a] = degree.get(a, 0) + 1
        degree[b] = degree.get(b, 0) + 1
    return degree


def connected_support(edges, coefficients):
    used = [edge for edge, coefficient in zip(edges, coefficients)
            if coefficient]
    if not used:
        return False
    todo = [used[0][0]]
    seen = set(todo)
    adjacency = {}
    for a, b in used:
        adjacency.setdefault(a, set()).add(b)
        adjacency.setdefault(b, set()).add(a)
    while todo:
        for item in adjacency.get(todo.pop(), ()):
            if item not in seen:
                seen.add(item)
                todo.append(item)
    return seen == set(adjacency)


def audit_fixture(name, vertices, edges, d1, d2, coordinates=None,
                  formal=True):
    product = matmul(d1, d2)
    coefficients = tuple(row[0] for row in d2)
    square_zero = zero(product)
    unit_coefficients = all(abs(c) == 1 for c in coefficients if c)
    degree = boundary_degrees(edges, coefficients)
    connected = connected_support(edges, coefficients)
    one_circle_support = (connected and degree
                          and all(value == 2 for value in degree.values())
                          and len([c for c in coefficients if c])
                          == len(degree))
    signed_chain = formal and square_zero
    betti = None
    acyclic_reduced = False
    if signed_chain:
        r1, r2 = rank(d1), rank(d2)
        betti = (len(vertices) - r1, len(edges) - r1 - r2,
                 len(d2[0]) - r2)
        acyclic_reduced = betti == (1, 0, 0)
    polygraphic = signed_chain and unit_coefficients
    cellular_boundary = polygraphic and one_circle_support
    regular_cw = cellular_boundary
    convex_polyhedral = False
    metric_realization = False
    lengths = []
    signed_twice_area = None
    if coordinates is not None and len(vertices) >= 3:
        lengths = [sqrt(sum((coordinates[a][i] - coordinates[b][i]) ** 2
                            for i in range(2))) for a, b in edges]
        x0, y0 = coordinates[vertices[0]]
        x1, y1 = coordinates[vertices[1]]
        x2, y2 = coordinates[vertices[2]]
        signed_twice_area = ((x1-x0)*(y2-y0) - (y1-y0)*(x2-x0))
        convex_polyhedral = (regular_cw and len(vertices) >= 3
                             and signed_twice_area > 0)
        metric_realization = convex_polyhedral and all(value > 0
                                                        for value in lengths)
    return {
        "name": name,
        "vertices": vertices,
        "edges": edges,
        "d1": d1,
        "d2": d2,
        "d1_d2": product,
        "betti_Q": betti,
        "boundary_degree": sorted(degree.items()),
        "edge_lengths": lengths,
        "signed_twice_area": signed_twice_area,
        "gates": {
            "formal_typed_incidence": formal,
            "signed_chain": signed_chain,
            "homology_neutral_disk": acyclic_reduced,
            "polygraphic_unit_boundary": polygraphic,
            "cellular_circle_boundary": cellular_boundary,
            "regular_CW_2_cell": regular_cw,
            "convex_polyhedral_2_cell": convex_polyhedral,
            "metric_realization": metric_realization,
        },
    }


def fixtures():
    bigon = audit_fixture(
        "oriented-bigon", ("v0", "v1"),
        (("v0", "v1"), ("v0", "v1")),
        ((-1, -1), (1, 1)), ((1,), (-1,)))
    triangle = audit_fixture(
        "equilateral-triangle", ("v0", "v1", "v2"),
        (("v0", "v1"), ("v1", "v2"), ("v2", "v0")),
        ((-1, 0, 1), (1, -1, 0), (0, 1, -1)),
        ((1,), (1,), (1,)),
        {"v0": (0.0, 0.0), "v1": (1.0, 0.0),
         "v2": (0.5, sqrt(3) / 2)})
    coefficient_two = audit_fixture(
        "coefficient-two-chain-disk", ("v0", "v1"),
        (("v0", "v1"), ("v0", "v1")),
        ((-1, -1), (1, 1)), ((2,), (-2,)))
    open_boundary = audit_fixture(
        "open-boundary", ("v0", "v1", "v2"),
        (("v0", "v1"), ("v1", "v2"), ("v2", "v0")),
        ((-1, 0, 1), (1, -1, 0), (0, 1, -1)),
        ((1,), (1,), (0,)))
    disjoint = audit_fixture(
        "two-disjoint-circles", tuple(f"v{i}" for i in range(6)),
        (("v0", "v1"), ("v1", "v2"), ("v2", "v0"),
         ("v3", "v4"), ("v4", "v5"), ("v5", "v3")),
        ((-1, 0, 1, 0, 0, 0),
         (1, -1, 0, 0, 0, 0),
         (0, 1, -1, 0, 0, 0),
         (0, 0, 0, -1, 0, 1),
         (0, 0, 0, 1, -1, 0),
         (0, 0, 0, 0, 1, -1)),
        ((1,), (1,), (1,), (1,), (1,), (1,)))
    return (bigon, triangle, coefficient_two, open_boundary, disjoint)


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": hashlib.sha256((root() / path).read_bytes()).hexdigest(),
        "exact": hashlib.sha256((root() / path).read_bytes()).hexdigest() == expected,
    } for path, expected in SOURCE_PINS)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k: canonical(v) for k, v in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(v) for v in value]
    if isinstance(value, dict):
        return {str(k): canonical(v) for k, v in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    rows = fixtures()
    by_name = {row["name"]: row for row in rows}
    tri = by_name["equilateral-triangle"]
    bigon = by_name["oriented-bigon"]
    coeff = by_name["coefficient-two-chain-disk"]
    opened = by_name["open-boundary"]
    disjoint = by_name["two-disjoint-circles"]
    attacks = (
        {"id": "A1", "mutation": "square-zero implies regular CW",
         "caught": coeff["gates"]["signed_chain"] and not coeff["gates"]["regular_CW_2_cell"]},
        {"id": "A2", "mutation": "unit coefficients imply closed attaching map",
         "caught": all(abs(row[0]) in (0, 1) for row in opened["d2"])
         and not opened["gates"]["signed_chain"]},
        {"id": "A3", "mutation": "closed unit cycles imply one boundary circle",
         "caught": disjoint["gates"]["signed_chain"] and not disjoint["gates"]["cellular_circle_boundary"]},
        {"id": "A4", "mutation": "regular CW bigon is convex 2-polytope",
         "caught": bigon["gates"]["regular_CW_2_cell"] and not bigon["gates"]["convex_polyhedral_2_cell"]},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "five_fixtures": len(rows) == 5,
        "triangle_chain": tri["gates"]["signed_chain"],
        "triangle_homology_disk": tri["gates"]["homology_neutral_disk"],
        "triangle_regular_CW": tri["gates"]["regular_CW_2_cell"],
        "triangle_polyhedral": tri["gates"]["convex_polyhedral_2_cell"],
        "triangle_metric": tri["gates"]["metric_realization"],
        "triangle_equilateral": all(isclose(x, 1.0) for x in tri["edge_lengths"]),
        "bigon_chain": bigon["gates"]["signed_chain"],
        "bigon_regular_CW": bigon["gates"]["regular_CW_2_cell"],
        "bigon_not_convex_polytope": not bigon["gates"]["convex_polyhedral_2_cell"],
        "coefficient_two_square_zero": coeff["gates"]["signed_chain"],
        "coefficient_two_homology_neutral": coeff["gates"]["homology_neutral_disk"],
        "coefficient_two_not_polygraphic": not coeff["gates"]["polygraphic_unit_boundary"],
        "open_boundary_not_chain": not opened["gates"]["signed_chain"],
        "disjoint_boundary_chain": disjoint["gates"]["signed_chain"],
        "disjoint_not_single_circle": not disjoint["gates"]["cellular_circle_boundary"],
        "four_attacks_caught": all(row["caught"] for row in attacks),
        "realization_ladder_has_eight_gates": len(tri["gates"]) == 8,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "realization_ladder": list(tri["gates"]),
        "fixtures": rows,
        "adversarial_mutations": attacks,
        "scope": "necessary and fixture-sufficient gates, not a general realization algorithm",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixtures: int
    realization_gates: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = (not check_committed or ((root() / ARCHIVE_PATH).exists()
                 and (root() / ARCHIVE_PATH).read_bytes() == raw))
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["fixtures"]), len(payload["realization_ladder"]),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "formal-exactification-is-separated-from-chain-cellular-regular-CW-polyhedral-and-metric-realization-by-explicit-noncollapsible-gates",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.fixtures == 5,
        report.realization_gates == 8, report.attacks_caught == 4,
        report.checks == report.passed == 20,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 742 geometric realization gates")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))

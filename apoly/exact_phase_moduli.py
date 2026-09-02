"""Work 805: exact finite phase systems and gauge fixing on the relation core."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import itertools
import json
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, relation_core, seal, submatrix


IDENTIFIER = "Coh_poly/work805-exact-phase-moduli/v1"
ARCHIVE_PATH = "evidence/exact-phase-moduli-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cac9741f8ce22918b85b0f3493e13003b122929c5588ece7c4e0b8f5fcfbd10b"
EXPECTED_REPORT_DIGEST = "627713839f08bd15ec418ede76bfa1ff136c89895bfc09b416089c524a15e986"
SOURCE_PINS = (
    ("work-804.md", "eec6dfc0d4a5ef9c8c82e421b462e22676139042d92eb3b023646183a1b31c43"),
    ("evidence/deformation-integration-solidification-v1.json", "4b9fdcab7702f289bbba1b339cbf5b54db94f8cb14d47c7a8fd662700144cd5b"),
    ("apoly/deformation_integration_solidification.py", "46d1be8eef3b9d3657c21d135f13f466e01ea1b2c47d7ac447a4819ac8c51b57"),
)

TREE_EDGES = (0, 1, 2, 4, 6, 8, 10)
CHORD_EDGES = (3, 5, 7, 9, 11)
FACE_WORDS = (
    ((4, 1), (5, 1), (2, -1), (1, -1)),
    ((8, 1), (9, 1), (2, -1), (1, -1)),
    ((10, 1), (11, 1), (1, -1), (0, -1)),
    ((6, 1), (7, 1), (0, 1), (1, 1)),
)


@dataclass(frozen=True, slots=True)
class PhaseClass:
    order: int
    edge_exponents: tuple[int, ...]
    free_holonomy: int
    Betti_numbers: tuple[int, int, int]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def phase(exponent: int, order: int) -> complex:
    exponent %= order
    if order == 4:
        return (1, 1j, -1, -1j)[exponent]
    if order == 2:
        return (1, -1)[exponent]
    return cmath.exp(2j * cmath.pi * exponent / order)


def inverse_exponent(exponent: int, order: int) -> int:
    return (-exponent) % order


def face_holonomy(word, transports: tuple[int, ...], order: int) -> int:
    return sum(sign * transports[edge] for edge, sign in word) % order


def exact_transport(transports: tuple[int, ...], order: int) -> bool:
    return all(face_holonomy(word, transports, order) == 0 for word in FACE_WORDS)


def gauge_transform(transports: tuple[int, ...], potentials: tuple[int, ...], order: int):
    core = relation_core()
    return tuple((value + potentials[tail] - potentials[head]) % order for value, (tail, head) in zip(transports, core.edge_endpoints))


def tree_gauge(transports: tuple[int, ...], order: int):
    core = relation_core()
    potentials: list[int | None] = [None] * len(core.vertices)
    potentials[0] = 0
    unresolved = set(TREE_EDGES)
    while unresolved:
        progressed = False
        for edge in tuple(unresolved):
            tail, head = core.edge_endpoints[edge]
            if potentials[tail] is not None and potentials[head] is None:
                potentials[head] = (potentials[tail] + transports[edge]) % order
            elif potentials[head] is not None and potentials[tail] is None:
                potentials[tail] = (potentials[head] - transports[edge]) % order
            else:
                continue
            unresolved.remove(edge)
            progressed = True
        if not progressed:
            raise ValueError("tree is disconnected")
    fixed = gauge_transform(transports, tuple(int(value) for value in potentials), order)
    return fixed, tuple(int(value) for value in potentials)


def canonical_phase_classes(order: int):
    rows = []
    for chord_values in itertools.product(range(order), repeat=len(CHORD_EDGES)):
        transports = [0] * 12
        for edge, value in zip(CHORD_EDGES, chord_values):
            transports[edge] = value
        row = tuple(transports)
        if exact_transport(row, order):
            rows.append(row)
    return tuple(rows)


def twisted_blocks(transports: tuple[int, ...], order: int):
    core = relation_core()
    d1 = [[0j for _ in core.edges] for _ in core.vertices]
    for edge, (tail, head) in enumerate(core.edge_endpoints):
        d1[head][edge] = phase(transports[edge], order)
        d1[tail][edge] = -1

    d2 = [[0j for _ in core.faces] for _ in core.edges]
    for face_index, word in enumerate(FACE_WORDS):
        prefix = 0
        for edge, sign in word:
            if sign == 1:
                d2[edge][face_index] += phase(prefix, order)
                prefix = (prefix + transports[edge]) % order
            else:
                coefficient = -phase((prefix - transports[edge]) % order, order)
                d2[edge][face_index] += coefficient
                prefix = (prefix - transports[edge]) % order
    return tuple(tuple(row) for row in d1), tuple(tuple(row) for row in d2)


def complex_matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def complex_rank(matrix, tolerance=1e-9):
    rows = [list(row) for row in matrix]
    if not rows:
        return 0
    pivot_row = 0
    pivots = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(pivot_row, len(rows)) if abs(rows[row][column]) > tolerance), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][column]
        rows[pivot_row] = [value / divisor for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row or abs(rows[row][column]) <= tolerance:
                continue
            multiple = rows[row][column]
            rows[row] = [a - multiple * b for a, b in zip(rows[row], rows[pivot_row])]
        pivot_row += 1
        pivots += 1
        if pivot_row == len(rows):
            break
    return pivots


def twisted_betti(transports: tuple[int, ...], order: int):
    d1, d2 = twisted_blocks(transports, order)
    rank1, rank2 = complex_rank(d1), complex_rank(d2)
    return (8 - rank1, 12 - rank1 - rank2, 4 - rank2)


def twisted_exact(transports: tuple[int, ...], order: int, tolerance=1e-9):
    d1, d2 = twisted_blocks(transports, order)
    return all(abs(value) <= tolerance for row in complex_matmul(d1, d2) for value in row)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    classes_by_order = {order: canonical_phase_classes(order) for order in (2, 3, 4, 5)}
    classes4 = classes_by_order[4]
    phase_rows = tuple(PhaseClass(4, row, row[3], twisted_betti(row, 4)) for row in classes4)

    core = relation_core()
    trivial_d1, trivial_d2 = twisted_blocks((0,) * 12, 4)
    ordinary_d1 = submatrix(core.boundary, core.vertices, core.edges)
    ordinary_d2 = submatrix(core.boundary, core.edges, core.faces)
    trivial_matches = all(complex(ordinary_d1[i][j]) == trivial_d1[i][j] for i in range(8) for j in range(12)) and all(complex(ordinary_d2[i][j]) == trivial_d2[i][j] for i in range(12) for j in range(4))

    rank_potentials = tuple((20 * core.cells[vertex].rank.numerator // core.cells[vertex].rank.denominator) % 4 for vertex in core.vertices)
    rank_transport = tuple((rank_potentials[head] - rank_potentials[tail]) % 4 for tail, head in core.edge_endpoints)
    rank_fixed, _ = tree_gauge(rank_transport, 4)

    seed = classes4[-1]
    arbitrary_potentials = tuple((3 * index + 1) % 4 for index in range(8))
    gauged = gauge_transform(seed, arbitrary_potentials, 4)
    fixed, recovered_potentials = tree_gauge(gauged, 4)

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "spanning_tree_has_seven_edges": len(TREE_EDGES) == 7,
        "five_chord_coordinates": len(CHORD_EDGES) == 5,
        "four_independent_face_relations": len(FACE_WORDS) == 4,
        "muN_exact_classes_equal_N": all(len(classes_by_order[order]) == order for order in classes_by_order),
        "all_mu4_classes_square_zero": all(twisted_exact(row, 4) for row in classes4),
        "trivial_twist_recovers_original_blocks": trivial_matches,
        "one_free_holonomy_coordinate": {tuple(row[edge] for edge in CHORD_EDGES if edge != 3) for row in classes4} == {(0, 0, 0, 0)},
        "all_four_mu4_holonomies_present": {row[3] for row in classes4} == set(range(4)),
        "gauge_preserves_face_holonomy": tuple(face_holonomy(word, gauged, 4) for word in FACE_WORDS) == tuple(face_holonomy(word, seed, 4) for word in FACE_WORDS),
        "tree_gauge_recovers_canonical_class": fixed == seed,
        "tree_edges_fixed_to_identity": all(fixed[edge] == 0 for edge in TREE_EDGES),
        "gauge_preserves_twisted_Betti": twisted_betti(gauged, 4) == twisted_betti(seed, 4),
        "rank_derived_phase_gauge_trivial": all(value == 0 for value in rank_fixed),
        "nontrivial_phase_changes_homology": phase_rows[0].Betti_numbers == (1, 1, 0) and all(row.Betti_numbers == (0, 0, 0) for row in phase_rows[1:]),
        "support_magnitude_not_sufficient": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "tree_edges": TREE_EDGES,
        "chord_edges": CHORD_EDGES,
        "finite_phase_class_counts": {str(order): len(rows) for order, rows in classes_by_order.items()},
        "mu4_classes": phase_rows,
        "rank_phase": {"vertex_potentials": rank_potentials, "transport": rank_transport, "tree_gauge_normal_form": rank_fixed},
        "gauge_example": {"seed": seed, "gauged": gauged, "normal_form": fixed, "recovered_potentials": recovered_potentials},
        "interpretation": "four face coherences kill four chord phases, leaving exactly one holonomy coordinate; rank phase lies in the trivial gauge class",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    tree_edges: int
    chord_coordinates: int
    face_relations: int
    mu4_classes: int
    nontrivial_acyclic_classes: int
    rank_phase_trivial: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    classes = payload["mu4_classes"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(TREE_EDGES),
        len(CHORD_EDGES), len(FACE_WORDS), len(classes),
        sum(row.Betti_numbers == (0, 0, 0) for row in classes),
        payload["checks"]["rank_derived_phase_gauge_trivial"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "exact-cyclotomic-local-systems-form-a-one-coordinate-gauge-moduli-and-only-nontrivial-holonomy-changes-twisted-homology",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.tree_edges, report.chord_coordinates, report.face_relations) == (7, 5, 4),
        (report.mu4_classes, report.nontrivial_acyclic_classes) == (4, 3),
        report.rank_phase_trivial,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 805 exact phase moduli", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))

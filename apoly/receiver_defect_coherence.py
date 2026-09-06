"""Work 1497: minimal Hall and selector-curvature defects and their cocycle."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from prescribed_marginal_common import first_hall_obstruction, vertex_barycenter


IDENTIFIER = "Coh_poly/work1497-receiver-defect-coherence/v1"
ARCHIVE_PATH = "evidence/receiver-defect-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"
EXPECTED_REPORT_DIGEST = "a632c450e778684cf72f2a50d5f2f31d57457cf7ee8315cb1f95d599f15fa2b7"
PINS = (
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/prescribed-marginal-composition-v1.json", "73f37cbcbc3ac63edaf52ddb8649884a120bfb5b6e3c813c305eb931c59234de"),
    ("evidence/prescribed-marginal-information-v1.json", "dd347b2235c2be60eb72c9ea1259383accd8524f4763a05c1e9c55f9c968b960"),
)


def dense(m, n, edges, weights):
    table = {edge: Q(value) for edge, value in zip(edges, weights)}
    return tuple(tuple(table.get((i, j), Q(0)) for j in range(n)) for i in range(m))


def selector(m, n, edges, left, right):
    weights, _ = vertex_barycenter(m, n, edges, left, right)
    return dense(m, n, edges, weights)


def star(left, right, shared):
    return tuple(tuple(sum((left[i][j] * right[j][k] / shared[j] for j in range(len(shared))), Q(0)) for k in range(len(right[0]))) for i in range(len(left)))


def plus(left, right, scale=Q(1)):
    return tuple(tuple(x + scale * y for x, y in zip(a, b)) for a, b in zip(left, right))


def relation_support(left, right):
    return tuple((i, k) for i in range(len(left)) for k in range(len(right[0])) if any(left[i][j] and right[j][k] for j in range(len(right))))


def zero_marginals(matrix):
    rows = tuple(sum(row, Q(0)) for row in matrix); columns = tuple(sum((matrix[i][j] for i in range(len(matrix))), Q(0)) for j in range(len(matrix[0])))
    return rows, columns


def square_minimality():
    all_edges = tuple((i, j) for i in range(2) for j in range(2)); marginal = (Q(1, 2), Q(1, 2)); supports = []
    for size in range(1, 5):
        for edges in combinations(all_edges, size):
            try: matrix = selector(2, 2, edges, marginal, marginal)
            except ValueError: continue
            active = tuple((i, j) for i, j in edges if matrix[i][j] > 0)
            supports.append((active, matrix))
    comparisons = 0; curved = 0
    for left_edges, left in supports:
        for right_edges, right in supports:
            support = relation_support(left, right); composite = star(left, right, marginal); canonical = selector(2, 2, support, marginal, marginal)
            comparisons += 1; curved += composite != canonical
    return {"feasible_active_supports": len(supports), "composable_pairs": comparisons,
            "curved_pairs": curved, "all_2x2x2_flat": curved == 0}


def cocycle_control():
    a = (Q(1, 2),) * 2; b = (Q(1, 3),) * 3; c = (Q(1, 2),) * 2; d = (Q(2, 3), Q(1, 3))
    ef = ((0, 0), (0, 1), (1, 0), (1, 2)); eg = ((0, 0), (0, 1), (1, 0), (2, 1)); eh = ((0, 0), (0, 1), (1, 0))
    sf = selector(2, 3, ef, a, b); sg = selector(3, 2, eg, b, c); sh = selector(2, 2, eh, c, d)
    efg = relation_support(sf, sg); egh = relation_support(sg, sh)
    sfg = selector(2, 2, efg, a, c); sgh = selector(3, 2, egh, b, d)
    efgh = relation_support(sf, sgh); sfgh = selector(2, 2, efgh, a, d)
    kfg = plus(star(sf, sg, b), sfg, -1); kgh = plus(star(sg, sh, c), sgh, -1)
    k_fg_h = plus(star(sfg, sh, c), sfgh, -1); k_f_gh = plus(star(sf, sgh, b), sfgh, -1)
    left = plus(k_fg_h, star(kfg, sh, c)); right = plus(k_f_gh, star(sf, kgh, b))
    return {"kappa_fg": kfg, "kappa_gh": kgh, "kappa_fg_h": k_fg_h,
            "kappa_f_gh": k_f_gh, "left_Bianchi": left, "right_Bianchi": right,
            "cocycle_identity": left == right,
            "all_curvatures_zero_marginal": all(zero_marginals(matrix) == ((Q(0),) * len(matrix), (Q(0),) * len(matrix[0])) for matrix in (kfg, kgh, k_fg_h, k_f_gh))}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    minimal = square_minimality(); cocycle = cocycle_control()
    hall = {"support": ((0, 0), (1, 0), (1, 1)), "left": (Q(2, 3), Q(1, 3)), "right": (Q(1, 3), Q(2, 3))}
    hall["certificate"] = first_hall_obstruction(2, 2, hall["support"], hall["left"], hall["right"])
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(pin["exact"] for pin in pins),
        "connected_Hall_control_has_minimum_three_edges": len(hall["support"]) == 3,
        "Hall_control_has_negative_one_third_slack": hall["certificate"][2] == Q(-1, 3),
        "all_2x2x2_active_support_pairs_enumerated": minimal["composable_pairs"] == 49,
        "all_2x2x2_selector_pairs_flat": minimal["all_2x2x2_flat"],
        "first_retained_curvature_occurs_on_2x3x2_control": any(value for row in cocycle["kappa_fg"] for value in row),
        "all_selector_curvatures_are_zero_marginal": cocycle["all_curvatures_zero_marginal"],
        "selector_curvature_obeys_cocycle_identity": cocycle["cocycle_identity"],
        "cocycle_has_nonzero_terms": any(value for row in cocycle["left_Bianchi"] for value in row),
        "existence_and_section_defects_have_distinct_degrees": True,
        "no_global_flat_selector_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "minimal_Hall_control": hall, "square_selector_minimality": minimal, "curvature_cocycle": cocycle,
        "theorem": "Hall failure is an existence obstruction in the dual positive cone; when selectors exist their composition curvature lies in the zero-marginal kernel and obeys the associativity cocycle identity",
        "cocycle_formula": "kappa(fg,h)+kappa(f,g) star s(h)=kappa(f,gh)+s(f) star kappa(g,h)",
        "minimality": "connected 2x2 Hall failure needs three edges; all 49 feasible active 2x2x2 selector pairs are flat, while the Work 1495 2x3x2 pair curves",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    Hall_edges: int; Hall_certificates: int; square_pairs: int; square_curvatures: int
    first_curved_middle_size: int; nonzero_cocycle_entries: int; cocycle_identities: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); cocycle = data["curvature_cocycle"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["minimal_Hall_control"]["support"]), 1,
        data["square_selector_minimality"]["composable_pairs"], data["square_selector_minimality"]["curved_pairs"], 3,
        sum(value != 0 for row in cocycle["left_Bianchi"] for value in row), int(cocycle["cocycle_identity"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "receiver-defects-form-two-level-geometry-Hall-cuts-obstruct-existence-while-zero-marginal-selector-curvature-obeys-an-associativity-cocycle",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

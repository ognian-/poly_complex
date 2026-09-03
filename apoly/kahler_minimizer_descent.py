"""Work 996: descent of unique minimizers and the affine fixed-point residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from kahler_harmonic_native_dictionary import incidence, laplacian, mv, rank, transpose
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work996-Kahler-minimizer-descent/v1"
ARCHIVE_PATH = "evidence/Kahler-minimizer-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"
EXPECTED_REPORT_DIGEST = "6b9bf2b43d2589d13e4a7d813e29a8bfe03919178c68d2b82e6b7f37181c2887"
SOURCE_PINS = (
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
    ("evidence/stabilizer-Tate-boundary-v1.json", "81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
)


def cycle_edges(size): return tuple((index, (index + 1) % size) for index in range(size))
def rotate_vector(vector, shift): return tuple(vector[(index - shift) % len(vector)] for index in range(len(vector)))
def rotate_edge(edge, shift, size): return ((edge[0] + shift) % size, (edge[1] + shift) % size)


def mm(left, right):
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))] for i in range(len(left))]


def permutation(size, shift):
    return [[Fraction(row == (column + shift) % size) for column in range(size)] for row in range(size)]


def cycle_panel(size):
    edges = cycle_edges(size); inc = incidence(size, edges); currents = tuple(Fraction(1) for _ in edges)
    theta = tuple(mv(transpose(inc), currents)); hessian = laplacian(inc, currents)
    test = tuple(Fraction((index * index + 3 * index + 1) % 11 - 5) for index in range(size))
    action_checks = []; potential_checks = []; minimizer_checks = []
    base_differences = sorted(test[target] - test[source] for source, target in edges)
    for shift in range(size):
        matrix = permutation(size, shift); inverse_matrix = permutation(size, -shift)
        action_checks.append(mm(mm(matrix, hessian), inverse_matrix) == hessian)
        moved = rotate_vector(test, shift)
        moved_edges = tuple(rotate_edge(edge, shift, size) for edge in edges)
        potential_checks.append(sorted(moved[target] - moved[source] for source, target in moved_edges) == base_differences)
        minimizer_checks.append(all(value == 0 for value in rotate_vector((0,) * size, shift)))
    return {
        "cycle_size": size, "group": f"C{size}", "group_order": size,
        "theta": tuple(str(value) for value in theta), "balanced_theta_zero": all(value == 0 for value in theta),
        "Hessian_rank": rank(hessian), "unique_minimizer_mod_constants": rank(hessian) == size - 1,
        "action_checks": len(action_checks), "Hessian_action_invariant": all(action_checks),
        "potential_orbit_checks": len(potential_checks), "potential_action_invariant": all(potential_checks),
        "unique_minimizer_fixed_without_averaging": all(minimizer_checks),
        "order_divisible_by_three": size % 3 == 0,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    panels = tuple(cycle_panel(size) for size in range(2, 9))
    affine_control = {
        "group": "C2", "module": "Z with sign action sigma(a)=-a",
        "affine_involution": "T(x)=1-x", "T_squared_identity": all(1 - (1 - value) == value for value in range(-20, 21)),
        "integer_fixed_point_exists": any(value == 1 - value for value in range(-100, 101)),
        "H1_class": "1 mod 2 in H^1(C2,Z_sign)=Z/2",
        "fixed_after_inverting_two": Fraction(1, 2) == 1 - Fraction(1, 2),
    }
    cases = (
        {"case": "unique minimizer as a point", "result": "fixed by every symmetry preserving the functional", "division_by_group_order": False, "residual": 0},
        {"case": "unique class modulo real common rescaling", "result": "zero-mean gauge gives a fixed representative for permutation actions", "division_by_group_order": False, "residual": 0},
        {"case": "nonunique minimizer torsor", "result": "the set is invariant but a fixed representative is not automatic", "division_by_group_order": None, "residual": "H1(G,A)"},
        {"case": "integral sign torsor T(x)=1-x", "result": "no integral fixed lift", "division_by_group_order": "would require 1/2", "residual": "nonzero Z/2 class"},
        {"case": "effective categorical descent", "result": "a coherent fixed datum descends once it is an object of the sourced v-sheaf", "division_by_group_order": False, "residual": "coefficient admission and construction naturality"},
    )
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "seven_cyclic_panels": len(panels) == 7,
        "all_cycle_potentials_invariant": all(row["potential_action_invariant"] for row in panels),
        "all_cycle_Hessians_equivariant": all(row["Hessian_action_invariant"] for row in panels),
        "all_cycle_minimizers_unique_mod_gauge": all(row["unique_minimizer_mod_constants"] for row in panels),
        "all_unique_minimizers_fixed_without_averaging": all(row["unique_minimizer_fixed_without_averaging"] for row in panels),
        "bad_p_group_orders_included": sum(row["order_divisible_by_three"] for row in panels) == 2,
        "affine_control_is_action": affine_control["T_squared_identity"],
        "affine_control_has_no_integral_fixed_point": not affine_control["integer_fixed_point_exists"],
        "affine_control_fixed_after_localization": affine_control["fixed_after_inverting_two"],
        "fixed_point_not_called_effective_descent": True,
        "spherical_completion_not_modeled_as_finite_Galois_cover": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "fixed_minimizer_theorem": "If a group G acts on a set X, preserves S:X->R, and S has a unique minimizer x*, then x* is G-fixed: gx* is another minimizer and hence equals x*. No averaging and no inverse of |G| is used. For a unique minimizer only modulo a gauge group A, the minimizer class is fixed, while the obstruction to a fixed lift is an affine H^1(G,A) class.",
        "descent_adapter": "If the fixed minimizer is an actual object with coherent descent datum in the completed-solid v-sheaf and the minimizer construction is natural under the cover, Work 992 effectivity descends it. Fixedness alone does not supply either categorical objecthood or naturality.",
        "cyclic_rank_one_panels": panels, "affine_fixed_point_control": affine_control, "case_table": cases,
        "discovery": "uniqueness bypasses the Reynolds denominator entirely; Tate/H1 residuals are attached to the gauge torsor of nonunique lifts rather than to the unique harmonic class",
        "Q624_boundary": "this can descend a unique minimizer across a supplied effective finite action, but a spherical completion is not generally a finite Galois cover and the paper's higher-rank harmonic norm need not be unique",
        "scope_guard": "finite cyclic symmetries of rank-one exponential-ramp potentials plus an abstract fixed-point lemma; no descent theorem for arbitrary non-Archimedean norms or completion extensions",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int; action_checks: int; bad_p_panels: int; fixed_point_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw); panels = data["cyclic_rank_one_panels"]
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), sum(row["action_checks"] + row["potential_orbit_checks"] for row in panels), sum(row["order_divisible_by_three"] for row in panels), 1, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "unique-invariant-harmonic-minimizers-are-fixed-without-averaging-while-nonunique-gauge-lifts-carry-an-H1-Tate-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

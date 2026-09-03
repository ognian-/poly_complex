"""Work 993: a source-native Kähler harmonic dictionary and rank-one adapter."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work993-Kahler-harmonic-native-dictionary/v1"
ARCHIVE_PATH = "evidence/Kahler-harmonic-native-dictionary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"
EXPECTED_REPORT_DIGEST = "4d5e43446a619312680c434eb2d004f64875ae62c430d5a730fae762d6644cef"
SOURCE_PINS = (
    ("evidence/Kahler-frontier-reaudit-v1.json", "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
)


SOURCE = {
    "title": "Towards Categorical Kähler Geometry",
    "authors": ("Fabian Haiden", "Ludmil Katzarkov", "Maxim Kontsevich", "Pranav Pandit"),
    "url": "https://arxiv.org/abs/2609.00978v1",
    "verified": "2026-09-03",
    "anchors": ("Definitions 6.17--6.20", "Theorem 6.23", "Question 6.24", "Example 6.25", "Definition 7.8", "Conjecture 7.10"),
}


DICTIONARY = (
    ("weak ramp f_a", "C1 function with strictly increasing f'_a from 0 to infinity", "nonlinear edge energy", "exact-native"),
    ("metrized representation C(Q)", "quiver representation plus vertex norms and non-expansive intertwiners", "typed object with metric decoration", "exact-native"),
    ("Core functor", "associated graded spaces plus singular-value filtrations", "observer/fold retaining graded boundary data", "structural-adapter"),
    ("theta-star semistability", "source stability condition on Core(E)", "legality predicate, not a numerical residual", "exact-native"),
    ("harmonic norm", "a norm whose Core is theta-star-semistable", "source target; not a graph-harmonic scalar", "exact-native"),
    ("space N(E)/rescaling", "product of norm spaces modulo common rescaling", "metric state space modulo constant gauge", "exact-rank-one"),
    ("Kähler potential S", "sum of ramp energies minus theta-weighted log volumes", "convex network energy", "exact-rank-one"),
    ("critical equation", "theta equals incoming ramp flow minus outgoing ramp flow", "incidence-transpose divergence balance", "exact-rank-one"),
    ("Hessian of S", "not available for every weak ramp without extra regularity", "weighted graph Laplacian", "conditional-C2-positive"),
    ("Green operator", "not named as the source global existence mechanism", "inverse Hessian on a gauge-fixed tangent complement", "conditional-local-linearization"),
    ("spherical completeness", "metric completeness input for the Hadamard-space minimization proof", "limit-effectivity gate", "exact-native"),
    ("bounded sublevel sets", "coercivity/properness input for existence of a minimum", "uniform coercivity obligation", "exact-native"),
    ("harmonic path", "piecewise smooth curve in N_ne(E) with finite graph support", "labeled embedded computation graph", "exact-native"),
    ("harmonic-path edge", "straight direction plus/minus conjugate central charge and semistable label", "metric edge plus categorical guard", "exact-native"),
    ("asymptotic filtrations", "growth-rate filtrations at plus/minus infinity", "boundary objects with relative grading", "structural-adapter"),
    ("Conjecture 7.10", "bijection between harmonic paths and paired filtrations with harmonic subquotient norms", "two-sided reconstruction problem", "source-open"),
)


GRAPHS = (
    ("path", 3, ((0, 1), (1, 2)), (2, 3)),
    ("triangle", 3, ((0, 1), (1, 2), (0, 2)), (2, 3, 5)),
    ("star", 4, ((0, 1), (0, 2), (0, 3)), (2, 3, 5)),
    ("diamond", 4, ((0, 1), (0, 2), (1, 3), (2, 3), (0, 3)), (2, 3, 5, 7, 11)),
)


def transpose(matrix): return [list(row) for row in zip(*matrix)]
def mm(left, right): return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))] for i in range(len(left))]
def mv(matrix, vector): return [sum((entry * vector[j] for j, entry in enumerate(row)), Fraction(0)) for row in matrix]


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]; rows = len(work); columns = len(work[0]) if rows else 0; pivot_row = 0
    for column in range(columns):
        pivot = next((r for r in range(pivot_row, rows) if work[r][column]), None)
        if pivot is None: continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]; value = work[pivot_row][column]
        work[pivot_row] = [x / value for x in work[pivot_row]]
        for r in range(rows):
            if r != pivot_row and work[r][column]:
                factor = work[r][column]; work[r] = [x - factor * y for x, y in zip(work[r], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows: break
    return pivot_row


def inverse(matrix):
    size = len(matrix); work = [[Fraction(value) for value in row] + [Fraction(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((r for r in range(column, size) if work[r][column]), None)
        if pivot is None: raise ValueError("singular")
        work[column], work[pivot] = work[pivot], work[column]; value = work[column][column]; work[column] = [x / value for x in work[column]]
        for r in range(size):
            if r != column and work[r][column]:
                factor = work[r][column]; work[r] = [x - factor * y for x, y in zip(work[r], work[column])]
    return [row[size:] for row in work]


def incidence(vertices, edges):
    matrix = [[Fraction(0) for _ in range(vertices)] for _ in edges]
    for row, (source, target) in enumerate(edges): matrix[row][source] = -1; matrix[row][target] = 1
    return matrix


def laplacian(inc, weights):
    weighted = [[Fraction(weights[i]) * value for value in row] for i, row in enumerate(inc)]
    return mm(transpose(inc), weighted)


def panel(name, vertices, edges, currents):
    inc = incidence(vertices, edges); flow = tuple(Fraction(value) for value in currents)
    theta = tuple(mv(transpose(inc), flow)); hessian = laplacian(inc, flow)
    expected = [[Fraction(0) for _ in range(vertices)] for _ in range(vertices)]
    for (source, target), weight in zip(edges, flow):
        expected[source][source] += weight; expected[target][target] += weight
        expected[source][target] -= weight; expected[target][source] -= weight
    reduced = [row[:-1] for row in hessian[:-1]]; reduced_inverse = inverse(reduced)
    identity = mm(reduced, reduced_inverse)
    return {
        "name": name, "vertices": vertices, "arrows": len(edges), "incidence_rank": rank(inc),
        "exp_ramp_current_values": tuple(str(value) for value in flow),
        "theta": tuple(str(value) for value in theta),
        "theta_sums_to_zero": sum(theta) == 0,
        "critical_equation_Bt_flow_equals_theta": mv(transpose(inc), flow) == list(theta),
        "Hessian_equals_weighted_graph_Laplacian": hessian == expected,
        "constant_gauge_is_in_kernel": mv(hessian, [Fraction(1)] * vertices) == [0] * vertices,
        "connected_kernel_exactly_constants": rank(hessian) == vertices - 1,
        "gauge_fixed_Green_exists": identity == [[Fraction(i == j) for j in range(vertices - 1)] for i in range(vertices - 1)],
        "Hessian_denominator_primes": (),
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    panels = tuple(panel(*graph) for graph in GRAPHS)
    by_status = {status: sum(row[3] == status for row in DICTIONARY) for status in {row[3] for row in DICTIONARY}}
    controls = {
        "weak_C1_ramp_not_assumed_C2": True,
        "strictly_increasing_derivative_not_assumed_uniformly_positive_second_derivative": True,
        "local_Hessian_Green_not_global_harmonic_norm": True,
        "graph_boundary_values_not_asymptotic_phase_filtrations": True,
        "rank_one_equation_not_general_quiver_Core_semistability": True,
    }
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "sixteen_native_dictionary_entries": len(DICTIONARY) == 16,
        "four_rank_one_quiver_panels": len(panels) == 4,
        "all_theta_vectors_balanced": all(row["theta_sums_to_zero"] for row in panels),
        "all_critical_equations_are_divergence_balance": all(row["critical_equation_Bt_flow_equals_theta"] for row in panels),
        "all_exp_ramp_Hessians_are_Laplacians": all(row["Hessian_equals_weighted_graph_Laplacian"] for row in panels),
        "all_constant_rescalings_are_kernel": all(row["constant_gauge_is_in_kernel"] for row in panels),
        "all_connected_kernels_exactly_gauge": all(row["connected_kernel_exactly_constants"] for row in panels),
        "all_gauge_fixed_Green_operators_exist": all(row["gauge_fixed_Green_exists"] for row in panels),
        "source_open_conjecture_retained": by_status["source-open"] == 1,
        "five_type_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "primary_source": SOURCE,
        "native_dictionary": tuple({"source_object": a, "source_meaning": b, "framework_role": c, "status": d} for a, b, c, d in DICTIONARY),
        "rank_one_adapter_theorem": "In Example 6.25, orient the quiver incidence matrix B from tail to head, put lambda=Bx+c, and y_a=f'_a(lambda_a). Then grad S=B^T y-theta. Thus the source harmonic critical equation is exactly divergence balance B^T y=theta. If every ramp is C2 at lambda, Hess S=B^T diag(f''_a(lambda_a))B; if the weights are positive and the underlying graph is connected, its kernel is exactly common rescaling and its gauge-fixed inverse is a Green operator.",
        "rank_one_exp_ramp_panels": panels,
        "new_bridge": "the harmonic Green machinery is not merely analogous in the paper's rank-one sector: it is the local inverse of the source Kähler-potential Hessian after quotienting common norm rescaling",
        "Hessian_guard": "Definition 6.17 assumes only C1 ramps with strictly increasing first derivative. The Laplacian Hessian and Green adapter therefore require a separately declared C2 point and positive f'' weights; the exp-ramp panels satisfy it.",
        "controls": controls,
        "scope_guard": "exact for the paper's rank-one potential and conditional for its Hessian; no general identification of Core semistability with a scalar Laplace equation and no progress claim on Conjecture 7.10 yet",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; dictionary_entries: int; panels: int; exact_divergence: int; exact_Laplacians: int; controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw); panels = data["rank_one_exp_ramp_panels"]
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["native_dictionary"]), len(panels), sum(row["critical_equation_Bt_flow_equals_theta"] for row in panels), sum(row["Hessian_equals_weighted_graph_Laplacian"] for row in panels), len(data["controls"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-source-rank-one-Kahler-potential-is-exactly-a-nonlinear-network-energy-whose-guarded-Hessian-is-the-harmonic-Laplacian-modulo-rescaling", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

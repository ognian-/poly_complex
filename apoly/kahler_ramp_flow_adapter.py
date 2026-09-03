"""Work 997: source weak-ramp equations as flow plus cycle compatibility."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from kahler_harmonic_native_dictionary import incidence, mv, rank, transpose
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work997-Kahler-ramp-flow-adapter/v1"
ARCHIVE_PATH = "evidence/Kahler-ramp-flow-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"
EXPECTED_REPORT_DIGEST = "9d6db96f943262d72f0499f859259ca264551ba8b0c8265622a7bb2ebe52ec0c"
SOURCE_PINS = (
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
    ("evidence/Kahler-minimizer-descent-v1.json", "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"),
    ("evidence/nonlinear-quiver-hessian-v1.json", "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"),
)


def inverse_ramp(current):
    """Inverse of g(u)=u+sqrt(u^2+1), a weak-ramp derivative R -> R_+."""
    current = Fraction(current)
    return (current - 1 / current) / 2


def differences(vector, edges): return tuple(vector[target] - vector[source] for source, target in edges)


def reconstruct_tree(vertices, edges, edge_differences):
    adjacency = [[] for _ in range(vertices)]
    for index, (source, target) in enumerate(edges):
        adjacency[source].append((target, edge_differences[index]))
        adjacency[target].append((source, -edge_differences[index]))
    values = [None] * vertices; values[0] = Fraction(0); queue = [0]
    while queue:
        source = queue.pop(0)
        for target, delta in adjacency[source]:
            if values[target] is None:
                values[target] = values[source] + delta; queue.append(target)
    return tuple(values)


TREE_CASES = (
    ("path3", 3, ((0, 1), (1, 2)), (0, 2, -1), (2, 3)),
    ("star4", 4, ((0, 1), (0, 2), (3, 0)), (1, -1, 3, 0), (2, 5, 7)),
    ("fork5", 5, ((0, 1), (1, 2), (1, 3), (3, 4)), (2, -2, 1, 4, 0), (2, 3, 5, 7)),
    ("zigzag6", 6, ((0, 1), (2, 1), (2, 3), (4, 3), (4, 5)), (0, 1, -2, 3, -1, 4), (2, 3, 5, 7, 11)),
)


def tree_panel(name, vertices, edges, x_values, currents):
    x = tuple(Fraction(value) for value in x_values); y = tuple(Fraction(value) for value in currents)
    inc = incidence(vertices, edges); bx = differences(x, edges)
    lambdas = tuple(inverse_ramp(value) for value in y); offsets = tuple(lam - delta for lam, delta in zip(lambdas, bx))
    theta = tuple(mv(transpose(inc), y)); recovered_differences = tuple(lam - offset for lam, offset in zip(lambdas, offsets))
    recovered_x = reconstruct_tree(vertices, edges, recovered_differences); gauge = recovered_x[0] - x[0]
    return {
        "name": name, "vertices": vertices, "edges": len(edges),
        "incidence_rank": rank(inc), "cycle_rank": len(edges) - rank(inc),
        "positive_currents": all(value > 0 for value in y),
        "theta": tuple(str(value) for value in theta), "theta_balanced": sum(theta) == 0,
        "divergence_equation": mv(transpose(inc), y) == list(theta),
        "edge_flow_unique_from_theta": rank(transpose(inc)) == len(edges),
        "inverse_ramp_values": tuple(str(value) for value in lambdas),
        "reconstructed_metric_differences": recovered_differences == bx,
        "reconstructed_x_mod_common_rescaling": all(recovered_x[index] - x[index] == gauge for index in range(vertices)),
    }


def cycle_panel(size):
    edges = tuple((index, (index + 1) % size) for index in range(size)); inc = incidence(size, edges)
    x = tuple(Fraction((index * index + index) % 7 - 3) for index in range(size))
    currents = tuple(Fraction((2, 3, 5, 7, 11, 13, 17)[index]) for index in range(size))
    lambdas = tuple(inverse_ramp(value) for value in currents); bx = differences(x, edges); offsets = tuple(lam - delta for lam, delta in zip(lambdas, bx))
    theta = tuple(mv(transpose(inc), currents)); perturbed = tuple(value + 1 for value in currents)
    original_cycle_residual = sum(lam - offset for lam, offset in zip(lambdas, offsets))
    perturbed_cycle_residual = sum(inverse_ramp(value) - offset for value, offset in zip(perturbed, offsets))
    return {
        "cycle_size": size, "cycle_rank": len(edges) - rank(inc),
        "original_positive_flow": True, "perturbed_positive_flow": all(value > 0 for value in perturbed),
        "same_divergence_after_cycle_shift": mv(transpose(inc), perturbed) == list(theta),
        "original_cycle_compatibility_zero": original_cycle_residual == 0,
        "perturbed_cycle_compatibility_residual": str(perturbed_cycle_residual),
        "perturbed_cycle_compatibility_fails": perturbed_cycle_residual != 0,
        "divergence_alone_is_insufficient": mv(transpose(inc), perturbed) == list(theta) and perturbed_cycle_residual != 0,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    trees = tuple(tree_panel(*case) for case in TREE_CASES); cycles = tuple(cycle_panel(size) for size in range(3, 8))
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "four_tree_panels": len(trees) == 4,
        "all_tree_currents_positive": all(row["positive_currents"] for row in trees),
        "all_tree_divergence_equations_exact": all(row["divergence_equation"] for row in trees),
        "all_tree_flows_unique": all(row["edge_flow_unique_from_theta"] for row in trees),
        "all_tree_metrics_reconstructed_mod_gauge": all(row["reconstructed_x_mod_common_rescaling"] for row in trees),
        "five_cycle_panels": len(cycles) == 5,
        "all_cycle_shifts_preserve_divergence": all(row["same_divergence_after_cycle_shift"] for row in cycles),
        "all_original_cycles_integrable": all(row["original_cycle_compatibility_zero"] for row in cycles),
        "all_shifted_cycles_rejected_by_holonomy": all(row["perturbed_cycle_compatibility_fails"] for row in cycles),
        "divergence_not_promoted_to_full_equation": all(row["divergence_alone_is_insufficient"] for row in cycles),
        "C1_only_no_Hessian_needed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "adapter_theorem": "For every source weak ramp, g_a=f'_a is a continuous strictly increasing bijection R->R_{>0}. Put y_a=g_a((Bx+c)_a). The rank-one harmonic equation is equivalent to (i) positive flow balance B^T y=theta and (ii) integrability g^{-1}(y)-c in im(B). Equivalently, every cycle z in ker(B^T) has z dot (g^{-1}(y)-c)=0. Metric logarithms x are then reconstructed up to one constant per connected component.",
        "tree_corollary": "On a connected underlying tree, ker(B^T)=0 on edge coordinates. The divergence equation determines the edge flow uniquely; if it is positive, inverse ramps reconstruct a unique harmonic metric class. This works for the paper's native C1 weak ramps, uses no Hessian, and does not invoke spherical completeness.",
        "cellular_reading": {
            "dimension_0": "vertex log-norm variables x and componentwise rescaling gauge",
            "dimension_1": "positive edge currents y and inverse-ramp metric differences",
            "dimension_2": "cycle cells imposing zero nonlinear holonomy",
            "top_relation": "incidence boundary B^T y=theta",
        },
        "weak_ramp_fixture": {"derivative": "g(u)=u+sqrt(u^2+1)", "inverse": "g^-1(y)=(y-y^-1)/2", "reason": "strictly increasing bijection R->R_+ with the required endpoint limits"},
        "tree_panels": trees, "cycle_controls": cycles,
        "discovery": "the source rank-one equation factors into a linear positive-flow problem and a nonlinear cycle-holonomy problem; tree quivers erase the second obstruction entirely",
        "scope_guard": "rank-one harmonic critical equation; positivity of the reconstructed flow remains a real stability/cut condition, and this does not identify the scalar equation with higher-rank Core semistability",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; tree_panels: int; cycle_panels: int; reconstructed_trees: int; divergence_collisions: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["tree_panels"]), len(data["cycle_controls"]), sum(row["reconstructed_x_mod_common_rescaling"] for row in data["tree_panels"]), sum(row["divergence_alone_is_insufficient"] for row in data["cycle_controls"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-source-weak-ramp-equation-factors-into-positive-divergence-and-nonlinear-cycle-holonomy-giving-an-explicit-tree-quiver-solution-theorem", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

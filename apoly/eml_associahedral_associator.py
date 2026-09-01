"""Work 698: raw EML associators on the K5 parenthesization pentagon.

Associahedral incidence organizes evaluation orders; it does not declare a
nonassociative operation coherent.  The panel uses rigorous real balls for a
bounded safe-real four-input chart, plus exact symbolic and branch-period
witnesses.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import RealBallField
import sympy as sp

import associahedral_metric_atlas as a693


IDENTIFIER = "Coh_poly/work698-eml-associahedral-associator/v1"
ARCHIVE_PATH = "evidence/eml-associahedral-associator-v1.json"
EXPECTED_REPORT_DIGEST = "5766a99f01b1be33a5de50079bab5176a28dad6bd5bafbb9d982007defe76371"
SOURCE_PINS = (
    ("work-280.md", "958a2dce48c9d6309702943ace3e3d5f8914aece4e82cfb77e4cb7175bf05768"),
    ("apoly/eml_fold_forward_reverse_ad.py", "2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69"),
    ("work-507.md", "a6a1adafe2da3aef5506c736b20cdec2f6331c7d8e328c226c896a33920770bb"),
    ("apoly/eml_action_relative_coherence.py", "b0914d798e434a48a25f4764d237cf5e0f8e4a3742c78536f0527c19a67b043a"),
    ("work-695.md", "5c3f951bf87910f288d12cf31e3a3f467fe157534938b44ae41a6e9fb0ae56d2"),
    ("apoly/associahedral_fold_coherence.py", "2e99f9436aed444d9212aa5b8880266e9701c668ee7ab74eaf0b78f64bf7588a"),
    ("work-697.md", "5be49738271eaef1c236c03a182fdc5a2069464fb3dcd48e652ee72b2cd10eda"),
    ("apoly/associahedral_canonical_residue.py", "04a295f95d220c54b0d2466fbac59a75c41995d68c12586186fc6b53d69aa2f9"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
)


RBF = RealBallField(192)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def tree_label(tree) -> str:
    if isinstance(tree, int):
        return f"x{tree}"
    return f"E({tree_label(tree[0])},{tree_label(tree[1])})"


@dataclass(frozen=True, slots=True)
class Jet:
    value: object
    gradient: tuple[object, ...]
    guards: tuple[object, ...]


def eml_jet(tree, inputs: tuple[object, ...]) -> Jet:
    if isinstance(tree, int):
        gradient = tuple(RBF(int(i == tree)) for i in range(len(inputs)))
        return Jet(inputs[tree], gradient, ())
    left, right = eml_jet(tree[0], inputs), eml_jet(tree[1], inputs)
    if right.value.lower() <= 0:
        raise ValueError("safe-real EML right argument is not certified positive")
    exp_left = left.value.exp()
    value = exp_left - right.value.log()
    gradient = tuple(exp_left * left.gradient[i] - right.gradient[i] / right.value for i in range(len(inputs)))
    return Jet(value, gradient, left.guards + right.guards + (right.value,))


def gram(gradient: tuple[object, ...]):
    return tuple(tuple(left * right for right in gradient) for left in gradient)


def distinct_balls(left, right) -> bool:
    return not (left - right).contains_zero()


def distinct_vectors(left, right) -> bool:
    return any(distinct_balls(a, b) for a, b in zip(left, right))


def distinct_matrices(left, right) -> bool:
    return any(distinct_balls(left[i][j], right[i][j]) for i in range(len(left)) for j in range(len(left)))


@dataclass(frozen=True, slots=True)
class TreeObservation:
    tree: str
    cluster: tuple[tuple[int, int], ...]
    value_ball: str
    gradient_balls: tuple[str, ...]
    gram_trace_ball: str
    guard_count: int
    all_guards_positive: bool


def eml_tree_panel():
    trees = a693.binary_trees(0, 4)
    clusters = tuple(a693.tree_data(tree, (0, 4))[0] for tree in trees)
    edges = a693.flip_edges(clusters)
    jets = tuple(eml_jet(tree, tuple(RBF(1) for _ in range(4))) for tree in trees)
    observations = tuple(TreeObservation(
        tree=tree_label(tree),
        cluster=cluster,
        value_ball=str(jet.value),
        gradient_balls=tuple(str(value) for value in jet.gradient),
        gram_trace_ball=str(sum((value * value for value in jet.gradient), RBF(0))),
        guard_count=len(jet.guards),
        all_guards_positive=all(value.lower() > 0 for value in jet.guards),
    ) for tree, cluster, jet in zip(trees, clusters, jets))
    pairs = tuple(combinations(range(len(trees)), 2))
    grams = tuple(gram(jet.gradient) for jet in jets)
    edge_value_residuals = tuple(str(jets[i].value - jets[j].value) for i, j in edges)
    adjacency = {i: [] for i in range(len(trees))}
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    cycle = [0, min(adjacency[0])]
    while len(cycle) < len(trees):
        previous, current = cycle[-2], cycle[-1]
        cycle.append(next(vertex for vertex in adjacency[current] if vertex != previous and vertex not in cycle[:-1]))
    oriented_cycle = tuple(cycle)
    oriented_residual_balls = tuple(
        jets[oriented_cycle[(i + 1) % len(oriented_cycle)]].value - jets[oriented_cycle[i]].value
        for i in range(len(oriented_cycle))
    )
    cycle_sum = sum(oriented_residual_balls, RBF(0))
    return {
        "trees": trees,
        "clusters": clusters,
        "edges": edges,
        "jets": jets,
        "observations": observations,
        "pairwise_values_separated": sum(distinct_balls(jets[i].value, jets[j].value) for i, j in pairs),
        "pairwise_gradients_separated": sum(distinct_vectors(jets[i].gradient, jets[j].gradient) for i, j in pairs),
        "pairwise_pullback_grams_separated": sum(distinct_matrices(grams[i], grams[j]) for i, j in pairs),
        "edge_value_residuals": edge_value_residuals,
        "nonzero_edge_value_residuals": sum(distinct_balls(jets[i].value, jets[j].value) for i, j in edges),
        "oriented_cycle": oriented_cycle,
        "oriented_cycle_residuals": tuple(str(value) for value in oriented_residual_balls),
        "cycle_residual_sum_ball": str(cycle_sum),
        "cycle_residual_sum_contains_zero": cycle_sum.contains_zero(),
    }


def exact_ternary_associator():
    x, y, z = sp.symbols("x y z", positive=True)

    def E(left, right):
        return sp.exp(left) - sp.log(right)

    left = E(E(x, y), z)
    right = E(x, E(y, z))
    point = {x: 0, y: 1, z: 1}
    left_value = sp.simplify(left.subs(point))
    right_value = sp.simplify(right.subs(point))
    associator = sp.simplify(left_value - right_value)
    gradient = tuple(sp.simplify(sp.diff(left - right, variable).subs(point)) for variable in (x, y, z))
    return {
        "input": (0, 1, 1),
        "left_value": str(left_value),
        "right_value": str(right_value),
        "associator": str(associator),
        "associator_is_exp_one": sp.simplify(associator - sp.E) == 0,
        "associator_gradient": tuple(str(value) for value in gradient),
        "all_intermediate_right_arguments_positive": True,
    }


def addition_control(trees):
    def evaluate(tree):
        if isinstance(tree, int):
            gradient = tuple(int(i == tree) for i in range(4))
            return 1, gradient
        left_value, left_gradient = evaluate(tree[0])
        right_value, right_gradient = evaluate(tree[1])
        return left_value + right_value, tuple(a + b for a, b in zip(left_gradient, right_gradient))

    results = tuple(evaluate(tree) for tree in trees)
    grams = tuple(tuple(tuple(a * b for b in gradient) for a in gradient) for _, gradient in results)
    return {
        "values": tuple(value for value, _ in results),
        "gradients": tuple(gradient for _, gradient in results),
        "all_values_equal": len({value for value, _ in results}) == 1,
        "all_first_jets_equal": len(set(results)) == 1,
        "all_pullback_grams_equal": len(set(grams)) == 1,
        "pentagon_semantically_flat": len(set(results)) == 1,
    }


def branch_position_panel():
    # At E(1,1)=e, one logarithm-deck step shifts the output by -2*pi*i.
    u = sp.E
    shifted = u - 2 * sp.pi * sp.I
    left_difference = sp.simplify(sp.exp(shifted) - sp.exp(u))
    right_base = sp.E - sp.log(u)
    right_shifted = sp.E - sp.log(shifted)
    modulus_square_difference = sp.simplify(
        (sp.re(shifted) ** 2 + sp.im(shifted) ** 2) - u ** 2
    )
    return {
        "local_deck_action": "E_k(x,y)=E_0(x,y)-2*pi*i*k",
        "one_step_inner_value": str(shifted),
        "left_occurrence_outer_difference": str(left_difference),
        "left_occurrence_period_killed_by_exp": left_difference == 0,
        "right_occurrence_base": str(sp.simplify(right_base)),
        "right_occurrence_shifted": str(right_shifted),
        "right_occurrence_modulus_square_difference": str(modulus_square_difference),
        "right_occurrence_period_killed_by_log": modulus_square_difference == 0,
        "branch_response_depends_on_occurrence_role": left_difference == 0 and modulus_square_difference != 0,
    }


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    base_point: tuple[int, int, int, int]
    tree_observations: tuple[TreeObservation, ...]
    flip_edges: tuple[tuple[int, int], ...]
    flip_value_residuals: tuple[str, ...]
    pairwise_values_separated: int
    pairwise_gradients_separated: int
    pairwise_pullback_grams_separated: int
    nonzero_flip_value_residuals: int
    oriented_cycle: tuple[int, ...]
    oriented_cycle_residuals: tuple[str, ...]
    cycle_residual_sum_ball: str
    cycle_residual_sum_contains_zero: bool
    exact_ternary_associator: dict
    addition_control: dict
    branch_position_panel: dict
    raw_eml_reassociation_called_adapter: bool
    associahedral_incidence_called_semantic_coherence: bool
    pullback_jet_gram_called_intrinsic_input_metric: bool
    principal_branch_called_global: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 698 source pin changed: {path}")
    panel = eml_tree_panel()
    exact = exact_ternary_associator()
    addition = addition_control(panel["trees"])
    branch = branch_position_panel()
    observations = panel["observations"]
    checks = (
        len(observations) == 5 and len(panel["edges"]) == 5,
        all(row.guard_count == 3 and row.all_guards_positive for row in observations),
        panel["pairwise_values_separated"] == 10,
        panel["pairwise_gradients_separated"] == 10,
        panel["pairwise_pullback_grams_separated"] == 10,
        panel["nonzero_edge_value_residuals"] == 5,
        len(set(panel["oriented_cycle"])) == 5 and panel["cycle_residual_sum_contains_zero"],
        exact["associator_is_exp_one"],
        addition["all_values_equal"] and addition["all_first_jets_equal"] and addition["all_pullback_grams_equal"],
        branch["branch_response_depends_on_occurrence_role"],
        branch["right_occurrence_modulus_square_difference"] == "4*pi**2",
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        base_point=(1, 1, 1, 1),
        tree_observations=observations,
        flip_edges=panel["edges"],
        flip_value_residuals=panel["edge_value_residuals"],
        pairwise_values_separated=panel["pairwise_values_separated"],
        pairwise_gradients_separated=panel["pairwise_gradients_separated"],
        pairwise_pullback_grams_separated=panel["pairwise_pullback_grams_separated"],
        nonzero_flip_value_residuals=panel["nonzero_edge_value_residuals"],
        oriented_cycle=panel["oriented_cycle"],
        oriented_cycle_residuals=panel["oriented_cycle_residuals"],
        cycle_residual_sum_ball=panel["cycle_residual_sum_ball"],
        cycle_residual_sum_contains_zero=panel["cycle_residual_sum_contains_zero"],
        exact_ternary_associator=exact,
        addition_control=addition,
        branch_position_panel=branch,
        raw_eml_reassociation_called_adapter=False,
        associahedral_incidence_called_semantic_coherence=False,
        pullback_jet_gram_called_intrinsic_input_metric=False,
        principal_branch_called_global=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "the-associahedron-organizes-raw-EML-parenthesizations-but-all-"
            "five-safe-real-values-first-jets-and-pullback-Grams-are-distinct-"
            "so-reassociation-needs-a-derived-semantic-adapter-and-branch-"
            "period-response-must-retain-left-versus-right-occurrence-role"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "five_vertex_pentagon": len(report.tree_observations) == len(report.flip_edges) == 5,
        "safe_real_guards": all(row.all_guards_positive for row in report.tree_observations),
        "all_ten_values_separated": report.pairwise_values_separated == 10,
        "all_ten_first_jets_separated": report.pairwise_gradients_separated == 10,
        "all_ten_pullback_grams_separated": report.pairwise_pullback_grams_separated == 10,
        "every_flip_has_nonzero_value_residual": report.nonzero_flip_value_residuals == 5,
        "zero_cycle_sum_is_only_telescoping": report.cycle_residual_sum_contains_zero and report.nonzero_flip_value_residuals == 5,
        "exact_associator_witness": report.exact_ternary_associator["associator_is_exp_one"],
        "addition_control_flat": report.addition_control["pentagon_semantically_flat"],
        "branch_role_asymmetry_exact": report.branch_position_panel["branch_response_depends_on_occurrence_role"],
        "raw_reassociation_not_adapter": not report.raw_eml_reassociation_called_adapter,
        "incidence_not_semantics": not report.associahedral_incidence_called_semantic_coherence,
        "jet_gram_scope_explicit": not report.pullback_jet_gram_called_intrinsic_input_metric,
        "branch_scope_explicit": not report.principal_branch_called_global,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 698 EML associahedral associator")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))

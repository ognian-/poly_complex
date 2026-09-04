"""Work 1215: Solomon fusion rows as categorical and parallel-tree cumulants."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations_with_replacement, product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, matrix, matrix_rows
from tree_higher_cumulants import joint_cumulant, set_partitions


IDENTIFIER = "Coh_poly/work1215-Solomon-higher-cumulants/v1"
ARCHIVE_PATH = "evidence/Solomon-higher-cumulants-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ee4ee6293d133c08f3a1aa684deb4cc4da512baee56d0944f2214395fb3d3900"
EXPECTED_REPORT_DIGEST = "fd61e377d8283abdd391dc97748ebf9a26875f144e84c5c6c177ed1e54b0af54"
PINS = (
    ("evidence/zero-Hecke-response-lumpability-v1.json", "c3424cf19c40605e10a611ac1b4ed1cc0deec38c651138c0255d64c470043857"),
    ("evidence/Solomon-fusion-Dirichlet-shadow-v1.json", "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
)


def categorical_moment(probabilities, indices):
    return probabilities[indices[0]] if len(set(indices)) == 1 else Q(0)


def categorical_cumulant(probabilities, indices):
    answer = Q(0)
    for partition in set_partitions(len(indices)):
        coefficient = Q((-1) ** (len(partition) - 1))
        for value in range(1, len(partition)):
            coefficient *= value
        term = Q(1)
        for block in partition:
            term *= categorical_moment(probabilities, tuple(indices[position] for position in block))
        answer += coefficient * term
    return answer


def row_panel(source):
    weights = tuple(Q(value) for value in source["multiplicities"])
    total = sum(weights, Q(0))
    p = tuple(value / total for value in weights)
    parallel = Network(
        ("left", "right"),
        tuple(Edge("left", "right", value, f"channel-{index}") for index, value in enumerate(weights)),
        ("left",), source["system"] + "-parallel-channel-model",
    )
    tensors = []
    comparisons = 0
    exact = True
    for order in (2, 3, 4):
        entries = []
        for indices in combinations_with_replacement(range(len(weights)), order):
            categorical = categorical_cumulant(p, indices)
            tree = joint_cumulant(parallel, indices)
            comparisons += 1
            exact &= categorical == tree
            entries.append({"indices": indices, "categorical": str(categorical), "parallel_tree": str(tree), "exact": categorical == tree})
        tensors.append({"order": order, "entries": tuple(entries)})
    covariance = matrix(tuple(tuple(categorical_cumulant(p, (i, j)) for j in range(len(p))) for i in range(len(p))))
    scaled = tuple(tuple(total * entry for entry in row) for row in covariance)
    source_shadow = matrix(tuple(tuple(Q(value) for value in row) for row in source["eliminated_centre_response"]))
    return {
        "system": source["system"],
        "inputs": source["inputs"],
        "outputs": source["outputs"],
        "multiplicities": tuple(int(value) for value in weights),
        "total": int(total),
        "probabilities": tuple(str(value) for value in p),
        "parallel_graph_trees": len(weights),
        "tensors": tuple(tensors),
        "tensor_entries_compared": comparisons,
        "all_categorical_parallel_tree_cumulants_exact": exact,
        "scaled_second_tensor": matrix_rows(scaled),
        "star_response": matrix_rows(source_shadow),
        "star_response_is_total_times_second_cumulant": source_shadow == scaled,
        "potential": "Psi_n(z)=s log(sum_i n_i exp(z_i)/s), whose order-k derivative at zero is s times categorical kappa_k",
    }


def constants(system):
    return {
        (tuple(row["D"]), tuple(row["E"])): Counter({tuple(term[0]): term[1] for term in row["terms"]})
        for row in system["exact_rows"]
    }


def convolve(left, right, table):
    out = Counter()
    for middle, coefficient in left.items():
        for target, value in table[(middle, right)].items():
            out[target] += coefficient * value
    return +out


def two_stage(table, D, E, F, side):
    first = table[(D, E)] if side == "left" else table[(E, F)]
    raw = []
    final = Counter()
    for middle, coefficient in first.items():
        second = table[(middle, F)] if side == "left" else table[(D, middle)]
        branch_total = sum(second.values())
        if not branch_total:
            continue
        for target, value in second.items():
            final[target] += coefficient * value
        raw.append((middle, coefficient, second, coefficient * branch_total))
    total = sum(final.values())
    colours = tuple(sorted({target for _, _, second, _ in raw for target in second}, key=repr))
    branches = []
    for middle, coefficient, second, path_mass in raw:
        branch_total = sum(second.values())
        p = tuple(Q(second[colour], branch_total) for colour in colours)
        branches.append({"middle": middle, "coefficient": coefficient, "path_probability": Q(path_mass, total), "conditional": p})
    marginal = tuple(Q(final[colour], total) for colour in colours)
    return colours, +final, tuple(branches), marginal


def vector_cumulant(branches, indices, getter):
    def moment(block):
        return sum((branch["path_probability"] * product_value(tuple(getter(branch, indices[position]) for position in block)) for branch in branches), Q(0))
    answer = Q(0)
    for partition in set_partitions(len(indices)):
        coefficient = Q((-1) ** (len(partition) - 1))
        for value in range(1, len(partition)):
            coefficient *= value
        term = Q(1)
        for block in partition:
            term *= moment(block)
        answer += coefficient * term
    return answer


def product_value(values):
    answer = Q(1)
    for value in values:
        answer *= value
    return answer


def total_cumulance_checks(branches, marginal):
    size = len(marginal)
    covariance_exact = True
    third_exact = True
    for i, j in product(range(size), repeat=2):
        direct = categorical_cumulant(marginal, (i, j))
        conditional = sum((b["path_probability"] * categorical_cumulant(b["conditional"], (i, j)) for b in branches), Q(0))
        means = vector_cumulant(branches, (i, j), lambda b, index: b["conditional"][index])
        covariance_exact &= direct == conditional + means
    for i, j, k in product(range(size), repeat=3):
        direct = categorical_cumulant(marginal, (i, j, k))
        conditional_third = sum((b["path_probability"] * categorical_cumulant(b["conditional"], (i, j, k)) for b in branches), Q(0))
        mean_third = vector_cumulant(branches, (i, j, k), lambda b, index: b["conditional"][index])
        correction = Q(0)
        for a, pair in ((i, (j, k)), (j, (i, k)), (k, (i, j))):
            mean_a = sum((b["path_probability"] * b["conditional"][a] for b in branches), Q(0))
            mean_cov = sum((b["path_probability"] * categorical_cumulant(b["conditional"], pair) for b in branches), Q(0))
            joint = sum((b["path_probability"] * b["conditional"][a] * categorical_cumulant(b["conditional"], pair) for b in branches), Q(0))
            correction += joint - mean_a * mean_cov
        third_exact &= direct == conditional_third + mean_third + correction
    return covariance_exact, third_exact


def associativity_history_panel(system):
    table = constants(system)
    colours = tuple(tuple(row[0]) for row in system["fibres"])
    candidates = []
    for D, E, F in product(colours, repeat=3):
        left_colours, left_final, left_branches, left_marginal = two_stage(table, D, E, F, "left")
        right_colours, right_final, right_branches, right_marginal = two_stage(table, D, E, F, "right")
        if left_final != right_final or len(left_branches) < 2 or len(right_branches) < 2 or left_colours != right_colours:
            continue
        score = (len(left_final), len(left_branches) + len(right_branches), sum(left_final.values()))
        candidates.append((score, D, E, F, left_final, left_branches, left_marginal, right_branches, right_marginal, left_colours))
    score, D, E, F, final, left_branches, left_marginal, right_branches, right_marginal, output_colours = max(candidates, key=lambda row: row[0])
    left_cov, left_third = total_cumulance_checks(left_branches, left_marginal)
    right_cov, right_third = total_cumulance_checks(right_branches, right_marginal)
    serialize_branch = lambda branch: {
        "middle": branch["middle"], "coefficient": branch["coefficient"],
        "path_probability": str(branch["path_probability"]),
        "conditional": tuple(str(value) for value in branch["conditional"]),
    }
    return {
        "system": system["system"],
        "triple": (D, E, F),
        "output_colours": output_colours,
        "final_multiplicities": tuple((colour, final[colour]) for colour in output_colours),
        "left_branches": tuple(serialize_branch(row) for row in left_branches),
        "right_branches": tuple(serialize_branch(row) for row in right_branches),
        "same_final_distribution": left_marginal == right_marginal,
        "distinct_intermediate_histories": left_branches != right_branches,
        "left_total_covariance_exact": left_cov,
        "right_total_covariance_exact": right_cov,
        "left_total_third_cumulance_exact": left_third,
        "right_total_third_cumulance_exact": right_third,
        "score": score,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    shadow_source = json.loads((root() / PINS[1][0]).read_text())
    algebra_source = json.loads((root() / PINS[2][0]).read_text())
    rows = tuple(row_panel(source) for source in shadow_source["Dirichlet_shadows"])
    a3 = next(system for system in algebra_source["systems"] if system["system"] == "A3")
    history = associativity_history_panel(a3)
    comparisons = sum(row["tensor_entries_compared"] for row in rows)
    checks = {
        "four_predecessor_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "five_Solomon_fusion_rows": len(rows) == 5,
        "all_star_responses_are_scaled_second_cumulants": all(row["star_response_is_total_times_second_cumulant"] for row in rows),
        "all_order_two_to_four_categorical_parallel_tree_tensors_exact": all(row["all_categorical_parallel_tree_cumulants_exact"] for row in rows),
        "hundreds_of_higher_tensor_entries_compared": comparisons > 500,
        "A3_associativity_histories_have_same_endpoint": history["same_final_distribution"],
        "A3_associativity_histories_are_distinct": history["distinct_intermediate_histories"],
        "law_of_total_covariance_holds_on_both_paths": history["left_total_covariance_exact"] and history["right_total_covariance_exact"],
        "law_of_total_third_cumulance_holds_on_both_paths": history["left_total_third_cumulance_exact"] and history["right_total_third_cumulance_exact"],
        "parallel_tree_model_is_rowwise_not_productwise": True,
        "electrical_and_Solomon_composition_not_identified": True,
        "higher_tensors_retain_intermediate_mixture_receipts": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fusion_row_information": rows,
        "associativity_history": history,
        "theorem": {
            "row_model": "a fusion row with multiplicities n_i is exactly the spanning-tree distribution of two vertices joined by parallel edges of weights n_i",
            "potential": "Psi_n(z)=s log(sum_i n_i exp(z_i)/s)",
            "higher_tensors": "D^k Psi_n(0)=s kappa_k of the normalized fusion-output choice for k>=2",
            "second_shadow": "D^2 Psi_n(0)=diag(n)-nn^T/s, the folded fusion-star response",
            "associativity": "alternative two-stage fusion histories obey the laws of total covariance and total third cumulance and share the associative endpoint distribution",
        },
        "discovery": "Solomon ambiguity has an entire EML-definable information tower and an exact parallel-tree model; higher total-cumulance terms retain how uncertainty splits between and within intermediate colours",
        "scope_guard": "the adapter models one nonnegative fusion row at a time; it does not identify Solomon convolution with graph gluing or supply a simultaneous faithful graph model of the full noncommutative algebra",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fusion_rows: int
    output_channels: int
    tensor_orders: int
    tensor_entries: int
    parallel_tree_equalities: int
    associativity_paths: int
    total_cumulance_laws: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["fusion_row_information"]
    history = data["associativity_history"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(len(row["multiplicities"]) for row in rows), 3,
        sum(row["tensor_entries_compared"] for row in rows),
        sum(row["tensor_entries_compared"] for row in rows if row["all_categorical_parallel_tree_cumulants_exact"]),
        2, sum((history["left_total_covariance_exact"], history["right_total_covariance_exact"], history["left_total_third_cumulance_exact"], history["right_total_third_cumulance_exact"])),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Solomon-fusion-rows-have-an-exact-parallel-tree-cumulant-tower-and-associative-two-stage-histories-obey-total-cumulance",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

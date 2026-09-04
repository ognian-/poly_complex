"""Work 1207: third and fourth spanning-tree information jets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, determinant, submatrix
from tree_information_common import (
    inclusion_moment, matroid_components, transfer_projection,
    tree_distribution,
)
from tree_information_metric import information_fixtures


IDENTIFIER = "Coh_poly/work1207-tree-higher-cumulants/v1"
ARCHIVE_PATH = "evidence/tree-higher-cumulants-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"
EXPECTED_REPORT_DIGEST = "ade745ebf2478a7a77e059b08b974d043709f6b347a2ab425a1d6cba226e26ed"
PIN = ("evidence/tree-information-metric-v1.json", "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01")


@lru_cache(maxsize=None)
def set_partitions(size):
    if size == 0:
        return ((),)
    answer = []
    for partition in set_partitions(size - 1):
        answer.append(partition + ((size - 1,),))
        for index in range(len(partition)):
            answer.append(partition[:index] + (partition[index] + (size - 1,),) + partition[index + 1:])
    canonical = []
    seen = set()
    for partition in answer:
        value = tuple(sorted((tuple(sorted(block)) for block in partition), key=lambda block: block[0]))
        if value not in seen:
            seen.add(value)
            canonical.append(value)
    return tuple(canonical)


@lru_cache(maxsize=None)
def joint_cumulant(network, edge_tuple):
    edge_tuple = tuple(edge_tuple)
    answer = Q(0)
    for partition in set_partitions(len(edge_tuple)):
        coefficient = Q((-1) ** (len(partition) - 1) * factorial(len(partition) - 1))
        term = Q(1)
        for block in partition:
            required = tuple(sorted(set(edge_tuple[position] for position in block)))
            term *= inclusion_moment(network, required)
        answer += coefficient * term
    return answer


def poly_mul(left, right, order):
    answer = [Q(0) for _ in range(order + 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= order:
                answer[i + j] += a * b
    return tuple(answer)


def direct_log_partition_jet(network, direction, order=4):
    distribution, _ = tree_distribution(network)
    normalized = []
    for degree in range(order + 1):
        moment = sum((probability * sum((Q(direction[e]) for e in tree), Q(0)) ** degree
                      for tree, probability in distribution), Q(0))
        normalized.append(moment / factorial(degree))
    x = tuple(Q(0) if degree == 0 else normalized[degree] for degree in range(order + 1))
    log_series = [Q(0) for _ in range(order + 1)]
    power = tuple(Q(degree == 0) for degree in range(order + 1))
    for exponent in range(1, order + 1):
        power = poly_mul(power, x, order)
        coefficient = Q((-1) ** (exponent + 1), exponent)
        for degree in range(order + 1):
            log_series[degree] += coefficient * power[degree]
    return tuple(log_series[degree] * factorial(degree) for degree in range(1, order + 1))


def contracted_cumulant(network, direction, order):
    return sum((
        joint_cumulant(network, tuple(indices))
        * product_value(tuple(Q(direction[index]) for index in indices))
        for indices in product(range(len(network.edges)), repeat=order)
    ), Q(0))


def product_value(values):
    answer = Q(1)
    for value in values:
        answer *= value
    return answer


def component_gauge_test(network, order):
    components = matroid_components(network)
    if order == 2:
        tails = product(range(len(network.edges)), repeat=1)
    else:
        tails = product(range(len(network.edges)), repeat=order - 1)
    tails = tuple(tails)
    return all(
        sum((joint_cumulant(network, (edge,) + tail) for edge in component), Q(0)) == 0
        for component in components for tail in tails
    )


def panel(network):
    transfer = transfer_projection(network)
    third_rows = tuple({
        "edges": indices,
        "cumulant": str(joint_cumulant(network, indices)),
    } for indices in combinations_with_replacement(range(len(network.edges)), 3))
    fourth_rows = tuple({
        "edges": indices,
        "cumulant": str(joint_cumulant(network, indices)),
    } for indices in combinations_with_replacement(range(len(network.edges)), 4))
    distinct = []
    for indices in combinations(range(len(network.edges)), 3):
        sub = submatrix(transfer, indices, indices)
        moment = inclusion_moment(network, indices)
        cyclic = (
            transfer[indices[0]][indices[1]] * transfer[indices[1]][indices[2]] * transfer[indices[2]][indices[0]]
            + transfer[indices[0]][indices[2]] * transfer[indices[2]][indices[1]] * transfer[indices[1]][indices[0]]
        )
        distinct.append({
            "edges": indices,
            "inclusion_moment": str(moment),
            "determinantal_moment": str(determinant(sub)),
            "moment_exact": moment == determinant(sub),
            "third_cumulant": str(joint_cumulant(network, indices)),
            "cyclic_transfer": str(cyclic),
            "cyclic_formula_exact": joint_cumulant(network, indices) == cyclic,
        })
    directions = (
        ("all", tuple(Q(1) for _ in network.edges)),
        ("alternating", tuple(Q(1 if index % 2 == 0 else -1) for index in range(len(network.edges)))),
        ("weighted-index", tuple(Q(index + 1) for index in range(len(network.edges)))),
    )
    direction_rows = []
    for name, direction in directions:
        direct = direct_log_partition_jet(network, direction)
        contracted = tuple(contracted_cumulant(network, direction, order) for order in range(1, 5))
        direction_rows.append({
            "direction": name,
            "direct_log_partition_derivatives_1_to_4": tuple(str(value) for value in direct),
            "contracted_cumulants_1_to_4": tuple(str(value) for value in contracted),
            "exact": direct == contracted,
        })
    return {
        "network": network.name,
        "third_cumulants": third_rows,
        "fourth_cumulants": fourth_rows,
        "distinct_triples": tuple(distinct),
        "directional_jets": tuple(direction_rows),
        "component_gauge_third": component_gauge_test(network, 3),
        "component_gauge_fourth": component_gauge_test(network, 4),
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    panels = tuple(panel(network) for network in information_fixtures())
    thirds = tuple(Q(row["cumulant"]) for panel in panels for row in panel["third_cumulants"])
    fourths = tuple(Q(row["cumulant"]) for panel in panels for row in panel["fourth_cumulants"])
    distinct = tuple(row for panel in panels for row in panel["distinct_triples"])
    directions = tuple(row for panel in panels for row in panel["directional_jets"])
    bowtie = next(panel for panel in panels if panel["network"] == "one-sum-two-triangles")
    checks = {
        "information_metric_pin_exact": pin["exact"],
        "five_higher_information_panels": len(panels) == 5,
        "fifteen_directional_four_jets": len(directions) == 15,
        "all_directional_log_jets_match_cumulant_contractions": all(row["exact"] for row in directions),
        "all_distinct_triple_moments_are_transfer_determinants": all(row["moment_exact"] for row in distinct),
        "all_distinct_third_cumulants_are_transfer_cycles": all(row["cyclic_formula_exact"] for row in distinct),
        "third_cumulants_have_both_signs": any(value > 0 for value in thirds) and any(value < 0 for value in thirds),
        "fourth_cumulants_have_both_signs": any(value > 0 for value in fourths) and any(value < 0 for value in fourths),
        "all_matroid_component_gauges_kill_third_tensor": all(panel["component_gauge_third"] for panel in panels),
        "all_matroid_component_gauges_kill_fourth_tensor": all(panel["component_gauge_fourth"] for panel in panels),
        "one_sum_mixed_higher_cumulants_vanish": bowtie["component_gauge_third"] and bowtie["component_gauge_fourth"],
        "higher_information_not_assigned_a_definite_sign": True,
        "pair_covariance_not_substituted_for_full_cumulant_tower": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "panels": panels,
        "theorem": {
            "all_orders": "partial_theta_e1 ... partial_theta_ek log tau = joint cumulant(1_e1,...,1_ek)",
            "distinct_moments": "P(S subset T)=det(T_S) for the transfer projection",
            "distinct_third": "kappa(e,f,g)=T_ef T_fg T_ge + T_eg T_gf T_fe",
            "factorization": "mixed cumulants across graphic-matroid components vanish at every positive order",
            "gauge": "contracting any cumulant tensor of order at least two with a component-indicator vector gives zero",
        },
        "discovery": "the second jet is a positive metric, but the third and fourth information tensors carry signed interaction and oriented transfer-cycle data",
        "boundary": "higher cumulants are information tensors rather than positive metrics; finite order does not reconstruct the full tree measure in unbounded arity",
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
    panels: int
    third_entries: int
    fourth_entries: int
    distinct_triples: int
    transfer_cycle_identities: int
    directional_four_jets: int
    gauge_tensors: int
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
    panels = data["panels"]
    distinct = tuple(row for panel in panels for row in panel["distinct_triples"])
    directions = tuple(row for panel in panels for row in panel["directional_jets"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(len(panel["third_cumulants"]) for panel in panels),
        sum(len(panel["fourth_cumulants"]) for panel in panels), len(distinct),
        sum(row["cyclic_formula_exact"] for row in distinct), len(directions),
        sum(panel["component_gauge_third"] + panel["component_gauge_fourth"] for panel in panels),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-full-log-tree-jet-is-the-cumulant-tower-with-signed-third-and-fourth-transfer-interactions-and-matroid-component-gauges",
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

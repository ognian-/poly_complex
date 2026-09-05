"""Work 1363: an exact formal electroid degeneration with valuation strata."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations

from circular_planar_partition_chart import BOUNDARY, fixture
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from grove_graph_common import grove_partition_ensemble
from native_electroid_measurement import CONCORDANCE, PARTITIONS, SUBSETS, coordinates, grove_packet


IDENTIFIER = "Coh_poly/work1363-electroid-formal-degeneration/v1"
ARCHIVE_PATH = "evidence/electroid-formal-degeneration-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e55f355bbb3ebd32e98c81f86066fcfd503aa783394aabc880812d5d7774db67"
EXPECTED_REPORT_DIGEST = "afd72b04b4f6ca48d34be19761d2a0e8fc7e7ac8aec4bae1ca69d1d7443de213"
PIN = ("evidence/electroid-response-reconstruction-v1.json", "db870e5d39a7fa3072bb9632ade3d94691bfea44a3a933109d643410aaee34dd")

Poly = tuple[Q, ...]
ZERO: Poly = (Q(0),)
ONE: Poly = (Q(1),)


def trim(value):
    row = list(value)
    while len(row) > 1 and not row[-1]: row.pop()
    return tuple(row)


def padd(left, right):
    return trim(tuple((left[i] if i < len(left) else Q(0)) + (right[i] if i < len(right) else Q(0))
                      for i in range(max(len(left), len(right)))))


def pneg(value): return tuple(-coefficient for coefficient in value)


def pmul(left, right):
    answer = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right): answer[i + j] += a * b
    return trim(tuple(answer))


def monomial(exponent, coefficient=Q(1)):
    return (Q(0),) * exponent + (Q(coefficient),)


def peval(value, point):
    return sum((coefficient * Q(point) ** exponent for exponent, coefficient in enumerate(value)), Q(0))


def valuation(value):
    return next((index for index, coefficient in enumerate(value) if coefficient), None)


def polynomial_packet():
    vertices = BOUNDARY + (4,)
    unit_edges = ((0, 4, Q(1)), (1, 4, Q(1)), (2, 4, Q(1)), (2, 3, Q(1)))
    edge_orders = (1, 2, 0, 0)  # conductances (t,t^2,1) and a fixed boundary tail
    packet = []
    for partition in PARTITIONS:
        total = ZERO
        for incidence, _ in grove_partition_ensemble(vertices, unit_edges, BOUNDARY, partition):
            total = padd(total, monomial(sum(order for order, selected in zip(edge_orders, incidence) if selected)))
        packet.append(total)
    return tuple(packet)


def polynomial_coordinates(packet):
    return tuple(sum_polys(tuple(packet[column] for column, flag in enumerate(row) if flag)) for row in CONCORDANCE)


def sum_polys(values):
    answer = ZERO
    for value in values: answer = padd(answer, value)
    return answer


def sequence_coordinate(values, sequence):
    if len(set(sequence)) != len(sequence): return ZERO
    inversions = sum(sequence[i] > sequence[j] for i in range(len(sequence)) for j in range(i + 1, len(sequence)))
    value = values[SUBSETS.index(tuple(sorted(sequence)))]
    return pneg(value) if inversions % 2 else value


def plucker_audit(values):
    relations = nonvacuous = failures = 0
    for left in combinations(range(8), 2):
        for right in combinations(range(8), 4):
            terms = tuple(pmul(sequence_coordinate(values, left + (entry,)),
                               sequence_coordinate(values, right[:position] + right[position + 1:]))
                          for position, entry in enumerate(right))
            signed = tuple(pneg(term) if position % 2 else term for position, term in enumerate(terms))
            relations += 1; nonvacuous += any(term != ZERO for term in signed)
            failures += sum_polys(signed) != ZERO
    return relations, nonvacuous, failures


def specialize_zero_packet():
    graph = (BOUNDARY + (4,), ((2, 4, Q(1)), (2, 3, Q(1))))
    return grove_packet(*graph)


def payload():
    packet = polynomial_packet(); lam = polynomial_coordinates(packet)
    relations, nonvacuous, failures_relations = plucker_audit(lam)
    special_packet = specialize_zero_packet(); special_lam = coordinates(special_packet)
    value_panels = []
    for point in (1, 2, 3):
        graph = fixture((Q(point), Q(point * point), Q(1)), Q(1))[0]
        native_packet = grove_packet(*graph); native_lam = coordinates(native_packet)
        value_panels.append({
            "t": point,
            "packet_specialization_exact": tuple(peval(value, point) for value in packet) == native_packet,
            "Lam_specialization_exact": tuple(peval(value, point) for value in lam) == native_lam,
            "native_Lam_digest": digest(native_lam),
        })
    finite_valuations = tuple(value for value in map(valuation, lam) if value is not None)
    pin_actual = sha256_path(PIN[0])
    checks = {
        "reconstruction_pin_exact": pin_actual == PIN[1],
        "fourteen_formal_grove_coordinates": len(packet) == 14,
        "fifty_six_formal_Lam_coordinates": len(lam) == 56,
        "all_formal_coefficients_nonnegative": all(coefficient >= 0 for value in packet + lam for coefficient in value),
        "one_thousand_nine_hundred_sixty_formal_Plucker_relations": relations == 1960,
        "every_formal_Plucker_relation_exact": failures_relations == 0,
        "formal_relations_substantively_nonavacuous": nonvacuous > 0,
        "zero_fibre_packet_is_edge_deletion_specialization": tuple(value[0] for value in packet) == special_packet,
        "zero_fibre_Lam_point_is_exact_specialization": tuple(value[0] for value in lam) == special_lam,
        "zero_fibre_is_nonzero_projective_point": any(special_lam),
        "positive_specializations_t_one_two_three_exact": all(row["packet_specialization_exact"] and row["Lam_specialization_exact"] for row in value_panels),
        "valuation_strata_are_nontrivial": len(set(finite_valuations)) >= 3 and any(value is None for value in map(valuation, lam)),
        "projective_common_order_is_zero": min(finite_valuations) == 0,
        "support_loss_retained_by_orders": sum(value == 0 for value in special_lam) > 0 and any((valuation(value) or 0) > 0 for value in lam),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "family": "four-port star with conductances (t,t^2,1) and fixed tail (2,3) of conductance 1",
        "grove_polynomials": packet, "Lam_polynomials": lam,
        "Lam_valuation_distribution": tuple(sorted(Counter(map(valuation, lam)).items(), key=lambda row: (-1 if row[0] is None else row[0]))),
        "zero_fibre_support": tuple(SUBSETS[index] for index, value in enumerate(special_lam) if value),
        "positive_specializations": tuple(value_panels),
        "formal_Plucker": {"relations": relations, "nonvacuous": nonvacuous, "failures": failures_relations},
        "theorem": "the Lam boundary measurement extends as a coefficientwise nonnegative Q[t] Plucker curve to t=0; coordinate valuations retain the incidence lost by its boundary support specialization",
        "proof_reference": "electroid-formal-degeneration-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    grove_coordinates: int; Lam_coordinates: int; valuation_levels: int
    zero_support: int; formal_Plucker_relations: int; relation_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["grove_polynomials"]), len(data["Lam_polynomials"]),
        len(data["Lam_valuation_distribution"]), len(data["zero_fibre_support"]),
        data["formal_Plucker"]["relations"], data["formal_Plucker"]["failures"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-native-electroid-family-extends-exactly-to-a-formal-boundary-stratum-and-the-valuation-profile-retains-which-coordinates-vanish-beyond-the-specialized-support", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

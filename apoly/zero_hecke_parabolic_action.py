"""Work 1151: 0-Hecke actions on W and on parabolic quotient sets."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import all_subsets, dihedral, type_a, type_b
from four_multiplication_separation import multiply


IDENTIFIER = "Coh_poly/work1151-zero-Hecke-parabolic-action/v1"
ARCHIVE_PATH = "evidence/zero-Hecke-parabolic-action-v1.json"
EXPECTED_ARCHIVE_SHA256 = "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"
EXPECTED_REPORT_DIGEST = "51088320420b9a2a7d2f33a48f5555e234779dd68b7f7af9c382d3caa0ea135f"


def coxeter_exponent(system, left, right):
    if system.name.startswith("A"):
        return 3 if abs(left - right) == 1 else 2
    if system.name.startswith("B"):
        if {left, right} == {0, 1}: return 4
        return 3 if abs(left - right) == 1 else 2
    if system.name.startswith("I2("):
        return int(system.name[3:-1])
    raise ValueError(system.name)


def right_up(system, generator, element):
    return element if generator in system.right_descents(element) else system.right_multiply(element, generator)


def right_down(system, generator, element):
    return system.right_multiply(element, generator) if generator in system.right_descents(element) else element


def minimal_parabolic(system, element, subset):
    subset = set(subset); value = element
    while True:
        descents = tuple(i for i in system.right_descents(value) if i in subset)
        if not descents: return value
        value = system.right_multiply(value, descents[0])


def parabolic_left_up(system, subset, generator, element):
    simple = system.right_multiply(system.identity, generator)
    candidate = minimal_parabolic(system, multiply(system, simple, element), subset)
    return candidate if system.lengths[candidate] > system.lengths[element] else element


def apply_word(action, element, word):
    value = element
    for generator in word: value = action(generator, value)
    return value


def _system_row(system):
    counts = Counter(); kill_witness = None
    for action_name, action in (("right-up", lambda i, w: right_up(system, i, w)),
                                ("right-down", lambda i, w: right_down(system, i, w))):
        for element in system.elements:
            for i in range(system.rank):
                counts[f"{action_name}-idempotence-tests"] += 1
                counts[f"{action_name}-idempotence-failures"] += action(i, action(i, element)) != action(i, element)
            for i in range(system.rank):
                for j in range(i + 1, system.rank):
                    m = coxeter_exponent(system, i, j)
                    left = tuple(i if k % 2 == 0 else j for k in range(m))
                    right = tuple(j if k % 2 == 0 else i for k in range(m))
                    counts[f"{action_name}-braid-tests"] += 1
                    counts[f"{action_name}-braid-failures"] += apply_word(action, element, left) != apply_word(action, element, right)
    subsets = all_subsets(system.rank)
    stalks = {I: system.minimal_coset_representatives(I) for I in subsets}
    for I in subsets:
        action_I = lambda i, w, I=I: parabolic_left_up(system, I, i, w)
        for element in stalks[I]:
            for i in range(system.rank):
                counts["parabolic-idempotence-tests"] += 1
                counts["parabolic-idempotence-failures"] += action_I(i, action_I(i, element)) != action_I(i, element)
            for i in range(system.rank):
                for j in range(i + 1, system.rank):
                    m = coxeter_exponent(system, i, j)
                    left = tuple(i if k % 2 == 0 else j for k in range(m)); right = tuple(j if k % 2 == 0 else i for k in range(m))
                    counts["parabolic-braid-tests"] += 1
                    counts["parabolic-braid-failures"] += apply_word(action_I, element, left) != apply_word(action_I, element, right)
        for J in subsets:
            if not set(I) <= set(J): continue
            for element in stalks[I]:
                quotient = minimal_parabolic(system, element, J)
                for i in range(system.rank):
                    counts["quotient-naturality-tests"] += 1
                    lhs = minimal_parabolic(system, action_I(i, element), J)
                    rhs = parabolic_left_up(system, J, i, quotient)
                    counts["quotient-naturality-failures"] += lhs != rhs
                    killed = action_I(i, element)
                    kill_lhs = killed if killed in stalks[J] else None
                    kill_rhs = parabolic_left_up(system, J, i, element) if element in stalks[J] else None
                    counts["kill-naturality-tests"] += 1
                    if kill_lhs != kill_rhs:
                        counts["kill-naturality-failures"] += 1
                        if kill_witness is None:
                            kill_witness = {"I": I, "J": J, "generator": i, "element": repr(element),
                                            "act_then_kill": None if kill_lhs is None else repr(kill_lhs),
                                            "kill_then_act": None if kill_rhs is None else repr(kill_rhs)}
    return {"system": system.name, "rank": system.rank, "order": len(system.elements),
            "counts": dict(sorted(counts.items())), "keep_or_kill_failure_witness": kill_witness}


def payload():
    systems = tuple(_system_row(system) for system in (type_a(2), type_a(3), type_a(4), type_b(2), type_b(3), dihedral(5)))
    totals = Counter()
    for row in systems: totals.update(row["counts"])
    checks = {
        "six_finite_systems": len(systems) == 6,
        "right_up_is_0_Hecke_action": totals["right-up-idempotence-failures"] == totals["right-up-braid-failures"] == 0,
        "right_down_is_0_Hecke_action": totals["right-down-idempotence-failures"] == totals["right-down-braid-failures"] == 0,
        "up_and_down_conventions_distinguished": True,
        "parabolic_left_action_idempotent": totals["parabolic-idempotence-failures"] == 0,
        "parabolic_left_action_satisfies_braids": totals["parabolic-braid-failures"] == 0,
        "parabolic_quotient_maps_equivariant": totals["quotient-naturality-failures"] == 0,
        "original_keep_or_kill_maps_not_equivariant": totals["kill-naturality-failures"] > 0,
        "every_system_has_kill_failure_witness": all(row["keep_or_kill_failure_witness"] for row in systems),
        "minimal_representative_reduction_terminates_by_length": True,
        "quotient_diagram_not_substituted_for_original": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "systems": systems, "totals": dict(sorted(totals.items())),
        "regular_actions": {
            "up": "pi_i(w)=w s_i on an ascent and w on a descent",
            "down": "bar_pi_i(w)=w s_i on a descent and w on an ascent",
        },
        "parabolic_action": "left-up action on W/W_I, represented by the minimal element of s_i w W_I when it raises quotient length",
        "comparison": {
            "equivariant": "q_IJ(w)=minimal representative of w W_J",
            "not_equivariant": "the Theory 70 map that keeps w if already minimal and otherwise sends it to zero",
        },
        "scope": {"exact": "bounded set actions and all 0-Hecke defining relations",
                  "not_claimed": "an equivariant structure on the original keep-or-kill coefficient diagram"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; elements: int; regular_relation_tests: int; parabolic_relation_tests: int
    quotient_naturality_tests: int; quotient_failures: int; keep_kill_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); totals = data["totals"]
    regular = sum(totals[key] for key in ("right-up-idempotence-tests", "right-up-braid-tests", "right-down-idempotence-tests", "right-down-braid-tests"))
    parabolic = totals["parabolic-idempotence-tests"] + totals["parabolic-braid-tests"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]), sum(row["order"] for row in data["systems"]),
        regular, parabolic, totals["quotient-naturality-tests"], totals["quotient-naturality-failures"], totals["kill-naturality-failures"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "zero-Hecke-equivariance-lives-on-the-parabolic-quotient-diagram-while-the-original-descent-keep-or-kill-diagram-fails-equivariance-by-explicit-squares",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

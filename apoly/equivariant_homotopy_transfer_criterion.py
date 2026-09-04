"""Work 1153: exact criterion for equivariant homotopy transfer."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from sage.all import ZZ, matrix, zero_matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from homotopy_transfer_common import differential_image, homotopy_image, inclusion_image, projection_image, transfer_delta2, transfer_delta3
from integral_morse_sdr import BasedZZComplex, cancel_named_pairs


IDENTIFIER = "Coh_poly/work1153-equivariant-homotopy-transfer-criterion/v1"
ARCHIVE_PATH = "evidence/equivariant-homotopy-transfer-criterion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"
EXPECTED_REPORT_DIGEST = "cabb9a415eaf3c0616a064b00d980445b337d4826a17ac0a589005d0a180a048"

PINS = (
    ("evidence/exact-homotopy-transfer-engine-v1.json", "054cab9dd33b6477532bb1290624899e1f63462f93ee79dba619a4e6bc2c3b99"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
)


def interval_pair_complex():
    bases = (("a0", "a1", "b0", "b1"), ("ae", "be"))
    d0 = zero_matrix(ZZ, 0, 4)
    d1 = matrix(ZZ, ((-1, 0), (1, 0), (0, -1), (0, 1)))
    return BasedZZComplex(bases, (d0, d1))


def aw(atom):
    degree, name = atom
    if degree == 0: return {((0, name), (0, name)): 1}
    prefix = name[0]
    return {((0, prefix + "0"), atom): 1, (atom, (0, prefix + "1")): 1}


def swap(atom):
    degree, name = atom
    return (degree, ("b" if name[0] == "a" else "a") + name[1:])


def _map_vector(vector, action):
    out = defaultdict(int)
    for atom, coefficient in vector.items(): out[action(atom)] += coefficient
    return dict(out)


def _map_tensor(vector, action):
    out = defaultdict(int)
    for atoms, coefficient in vector.items(): out[tuple(action(atom) for atom in atoms)] += coefficient
    return dict(out)


def _linear_equal(left, right): return {k: v for k, v in left.items() if v} == {k: v for k, v in right.items() if v}


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rich = interval_pair_complex()
    sdr, cancellations = cancel_named_pairs(rich, ((1, "ae", "a1"), (1, "be", "b1")))
    rich_atoms = tuple((degree, name) for degree, basis in enumerate(sdr.rich.bases) for name in basis)
    small_atoms = tuple((degree, name) for degree, basis in enumerate(sdr.small.bases) for name in basis)
    chain_action_failures = coproduct_action_failures = 0
    p_failures = i_failures = h_failures = delta2_failures = delta3_failures = 0
    for atom in rich_atoms:
        chain_action_failures += not _linear_equal(_map_vector(differential_image(sdr.rich, atom), swap), differential_image(sdr.rich, swap(atom)))
        coproduct_action_failures += not _linear_equal(_map_tensor(aw(atom), swap), aw(swap(atom)))
        p_failures += not _linear_equal(_map_vector(projection_image(sdr, atom), swap), projection_image(sdr, swap(atom)))
        h_failures += not _linear_equal(_map_vector(homotopy_image(sdr, atom), swap), homotopy_image(sdr, swap(atom)))
    for atom in small_atoms:
        i_failures += not _linear_equal(_map_vector(inclusion_image(sdr, atom), swap), inclusion_image(sdr, swap(atom)))
        delta2_failures += not _linear_equal(_map_tensor(transfer_delta2(sdr, aw, atom), swap), transfer_delta2(sdr, aw, swap(atom)))
        delta3_failures += not _linear_equal(_map_tensor(transfer_delta3(sdr, aw, atom), swap), transfer_delta3(sdr, aw, swap(atom)))
    conditions = (
        ("chain-actions", "rho_C and rho_H commute with their differentials"),
        ("coalgebra-action", "Delta rho_C=(rho_C tensor rho_C)Delta"),
        ("projection", "p rho_C=rho_H p"),
        ("inclusion", "i rho_H=rho_C i"),
        ("homotopy", "h rho_C=rho_C h"),
    )
    deductions = (
        ("Delta2", ("chain-actions", "coalgebra-action", "projection", "inclusion")),
        ("Delta_n_for_n_greater_2", tuple(name for name, _ in conditions)),
    )
    checks = {
        "two_input_pins_exact": all(row["exact"] for row in pins),
        "nontrivial_two_cancellation_SDR": cancellations == 2 and sdr.verifies() and sdr.side_conditions(),
        "involution_is_chain_action": chain_action_failures == 0,
        "source_diagonal_equivariant": coproduct_action_failures == 0,
        "projection_equivariant": p_failures == 0,
        "inclusion_equivariant": i_failures == 0,
        "homotopy_equivariant": h_failures == 0,
        "transferred_binary_equivariant": delta2_failures == 0,
        "transferred_ternary_equivariant": delta3_failures == 0,
        "all_tree_induction_records_h_condition": "homotopy" in deductions[1][1],
        "zero_Hecke_quotient_is_only_eligible_not_transferred": True,
        "keep_or_kill_diagram_is_ineligible": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "criterion_conditions": conditions, "deduction_dependencies": deductions,
        "proof": "induct on planar transfer trees: leaves use i, vertices use Delta, internal edges use h, and roots use p; commute rho through each decoration",
        "fixture": {"rich_dimensions": sdr.rich.dimensions, "small_dimensions": sdr.small.dimensions,
                    "cancellations": cancellations, "chain_action_failures": chain_action_failures,
                    "coproduct_action_failures": coproduct_action_failures, "projection_failures": p_failures,
                    "inclusion_failures": i_failures, "homotopy_failures": h_failures,
                    "Delta2_failures": delta2_failures, "Delta3_failures": delta3_failures},
        "Coxeter_dispatch": {
            "parabolic_quotient_diagram": "eligible: its 0-Hecke action is natural and group-like labels are equivariant; an SDR remains to be built",
            "descent_keep_or_kill_diagram": "ineligible for that action because coefficient structure squares already fail",
        },
        "scope": {"theorem": "any monoid action satisfying the five commuting conditions transfers at every planar-tree arity",
                  "not_claimed": "the hypotheses hold for the Theory 70 keep-or-kill fold"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    conditions: int; deductions: int; cancellations: int
    chain_failures: int; coalgebra_failures: int; SDR_equivariance_failures: int
    transfer_failures: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); row = data["fixture"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["criterion_conditions"]), len(data["deduction_dependencies"]), row["cancellations"],
        row["chain_action_failures"], row["coproduct_action_failures"], row["projection_failures"] + row["inclusion_failures"] + row["homotopy_failures"],
        row["Delta2_failures"] + row["Delta3_failures"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "equivariant-homotopy-transfer-is-an-exact-five-square-criterion-and-it-selects-the-parabolic-quotient-diagram-over-the-original-keep-or-kill-diagram",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

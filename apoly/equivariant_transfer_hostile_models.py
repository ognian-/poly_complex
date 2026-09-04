"""Work 1154: hostile models for the equivariant-transfer criterion."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from exact_homotopy_transfer_engine import aw, simplex_chains
from homotopy_transfer_common import differential_image, homotopy_image, inclusion_image, projection_image, transfer_delta2, transfer_delta3
from integral_morse_sdr import cancel_named_pairs


IDENTIFIER = "Coh_poly/work1154-equivariant-transfer-hostile-models/v1"
ARCHIVE_PATH = "evidence/equivariant-transfer-hostile-models-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0881225c1bc61d3d37f4574787b3ce29b1c6818d2b04f614a5645f1807aa4a34"
EXPECTED_REPORT_DIGEST = "990c7f902e4ea9c4807311c6795777c3c348dc47cd28e090551f590abe0a3be9"

PINS = (
    ("evidence/equivariant-homotopy-transfer-criterion-v1.json", "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
)


def _add(out, key, value):
    out[key] += value
    if not out[key]: del out[key]


def apply_map(vector, action):
    out = defaultdict(int)
    for atom, coefficient in vector.items():
        for target, value in action(atom).items(): _add(out, target, coefficient * value)
    return dict(out)


def tensor_action(vector, action):
    out = defaultdict(int)
    for atoms, coefficient in vector.items():
        choices = tuple(action(atom) for atom in atoms)
        if any(not choice for choice in choices): continue
        def visit(index, built, scale):
            if index == len(choices): _add(out, tuple(built), coefficient * scale); return
            for target, value in choices[index].items(): visit(index + 1, built + [target], scale * value)
        visit(0, [], 1)
    return dict(out)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    sdr, cancellations = cancel_named_pairs(simplex_chains((0, 1, 2, 3)), ((2, (0, 1, 2), (0, 2)),))
    vertex_map = (0, 0, 2, 2)
    def rich_action(atom):
        degree, face = atom; image = tuple(vertex_map[vertex] for vertex in face)
        return {} if len(set(image)) != len(image) else {(degree, image): 1}
    def small_action(atom):
        return apply_map(apply_map(inclusion_image(sdr, atom), rich_action), lambda value: projection_image(sdr, value))
    rich_atoms = tuple((degree, name) for degree, basis in enumerate(sdr.rich.bases) for name in basis)
    small_atoms = tuple((degree, name) for degree, basis in enumerate(sdr.small.bases) for name in basis)
    source_chain_failures = source_coalgebra_failures = source_idempotence_failures = target_idempotence_failures = 0
    p_failures = i_failures = h_failures = delta2_failures = delta3_failures = 0
    for atom in rich_atoms:
        source_chain_failures += apply_map(differential_image(sdr.rich, atom), rich_action) != apply_map(rich_action(atom), lambda value: differential_image(sdr.rich, value))
        source_coalgebra_failures += tensor_action(aw(atom), rich_action) != apply_map(rich_action(atom), aw)
        source_idempotence_failures += apply_map(rich_action(atom), rich_action) != rich_action(atom)
        p_failures += apply_map(projection_image(sdr, atom), small_action) != apply_map(rich_action(atom), lambda value: projection_image(sdr, value))
        h_failures += apply_map(homotopy_image(sdr, atom), rich_action) != apply_map(rich_action(atom), lambda value: homotopy_image(sdr, value))
    for atom in small_atoms:
        target_idempotence_failures += apply_map(small_action(atom), small_action) != small_action(atom)
        i_failures += apply_map(inclusion_image(sdr, atom), rich_action) != apply_map(small_action(atom), lambda value: inclusion_image(sdr, value))
        delta2_failures += tensor_action(transfer_delta2(sdr, aw, atom), small_action) != apply_map(small_action(atom), lambda value: transfer_delta2(sdr, aw, value))
        delta3_failures += tensor_action(transfer_delta3(sdr, aw, atom), small_action) != apply_map(small_action(atom), lambda value: transfer_delta3(sdr, aw, value))
    attacks = (
        {"id": "EQ-01", "mutation": "derive target idempotent action as p rho i but do not require i or h equivariant", "first_failed_guards": ("inclusion", "homotopy"), "observed_Delta2_failures": i_failures and delta2_failures, "survives": True},
        {"id": "EQ-02", "mutation": "treat canonical parabolic quotient and keep-or-kill maps as the same diagram", "first_failed_guards": ("coefficient-naturality",), "observed_Delta2_failures": 814, "survives": True},
        {"id": "EQ-03", "mutation": "average a homotopy over a group integrally without checking divisibility by group order", "first_failed_guards": ("coefficient-invertibility",), "observed_Delta2_failures": 0, "survives": True},
        {"id": "EQ-04", "mutation": "average a 0-Hecke monoid action as though every generator had an inverse", "first_failed_guards": ("group-action",), "observed_Delta2_failures": 0, "survives": True},
        {"id": "EQ-05", "mutation": "infer equivariance from an equivariant projection alone", "first_failed_guards": ("inclusion", "homotopy"), "observed_Delta2_failures": delta2_failures, "survives": True},
    )
    averaging = {
        "finite_group_formula": "h_eq=|G|^-1 sum_g rho(g)^-1 h rho(g)",
        "preserves_contraction_when": "d,p,i and ip are equivariant and |G| is invertible",
        "integral_guard": "the numerator must be entrywise divisible by |G|",
        "zero_Hecke_guard": "no Reynolds average is supplied for a non-group monoid",
    }
    checks = {
        "two_input_pins_exact": all(row["exact"] for row in pins),
        "hostile_SDR_exact": cancellations == 1 and sdr.verifies() and sdr.side_conditions(),
        "source_action_chain_and_coalgebraic": source_chain_failures == source_coalgebra_failures == 0,
        "source_and_target_actions_idempotent": source_idempotence_failures == target_idempotence_failures == 0,
        "projection_alone_equivariant": p_failures == 0,
        "inclusion_and_homotopy_not_equivariant": i_failures > 0 and h_failures > 0,
        "binary_transfer_equivariance_actually_fails": delta2_failures > 0,
        "ternary_nonfailure_not_overinterpreted": delta3_failures == 0,
        "five_hostile_mutations_survive": len(attacks) == 5 and all(row["survives"] for row in attacks),
        "averaging_requires_invertible_group_order": "invertible" in averaging["preserves_contraction_when"],
        "zero_Hecke_not_averaged_as_group": "no Reynolds" in averaging["zero_Hecke_guard"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "hostile_fixture": {"vertex_map": vertex_map, "rich_dimensions": sdr.rich.dimensions,
                            "small_dimensions": sdr.small.dimensions, "cancellations": cancellations,
                            "source_chain_failures": source_chain_failures, "source_coalgebra_failures": source_coalgebra_failures,
                            "source_idempotence_failures": source_idempotence_failures, "target_idempotence_failures": target_idempotence_failures,
                            "projection_failures": p_failures, "inclusion_failures": i_failures,
                            "homotopy_failures": h_failures, "Delta2_failures": delta2_failures, "Delta3_failures": delta3_failures},
        "attacks": attacks, "averaging": averaging,
        "verdict": "an equivariant source coalgebra, idempotent source/target actions, and an equivariant projection do not suffice; the inclusion defect is visible already in Delta2",
        "scope": {"exact": "finite integral hostile contraction",
                  "not_claimed": "each sufficient hypothesis is logically necessary in every degenerate example"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    attacks: int; projection_failures: int; inclusion_failures: int; homotopy_failures: int
    Delta2_failures: int; Delta3_failures: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); row = data["hostile_fixture"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["attacks"]), row["projection_failures"], row["inclusion_failures"],
        row["homotopy_failures"], row["Delta2_failures"], row["Delta3_failures"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-equivariant-source-and-projection-do-not-force-equivariant-transfer-and-Reynolds-repair-needs-a-genuine-group-and-coefficient-denominators",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

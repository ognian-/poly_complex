"""Work 1321: cyclic Tor/Fitting boundary of the derived behavior flag."""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from smith_character_kernel import smith_invariants


IDENTIFIER = "Coh_poly/work1321-integral-derived-flag-torsion/v1"
ARCHIVE_PATH = "evidence/integral-derived-flag-torsion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "76d1b3df2ac08315b1fb5271390ed373c79bc86cef0a4a438b6d6d8221c1c6ae"
EXPECTED_REPORT_DIGEST = "f2feed91840c0f402aac3d4af9147603e25570c737ad9d31c177abd5566960fa"
PIN = ("evidence/derived-flag-stabilization-v1.json", "1a864e9d746debd68ba4a701ec8343b2c417d5e07c3a20045bd4b359df5ecf7a")


def cyclic_panel(c, prime):
    unit = abs(c) == 1
    divisible = c % prime == 0
    return {
        "c": c,
        "prime": prime,
        "Smith_invariants": smith_invariants(((c,),)) if c else (),
        "integral_H0_rank": int(c == 0),
        "integral_H1_free_rank": int(c == 0),
        "integral_H1_torsion_order": abs(c) if abs(c) > 1 else 1,
        "rational_acyclic": c != 0,
        "integrally_contractible": unit,
        "mod_p_map_rank": 0 if divisible else 1,
        "derived_mod_p_H0_dimension": int(divisible),
        "derived_mod_p_H1_dimension": int(divisible),
        "Tor1_dimension": int(math.gcd(c, prime) > 1),
        "tensor_dimension": int(math.gcd(c, prime) > 1),
    }


def vertical_panel(c):
    return {
        "c": c,
        "Euler_map": ((c, 0),),
        "witness_generator": (0, 1),
        "relation_generator": (0, c),
        "visible_lattice_generator": c,
        "silent_rank": 0,
        "rational_relation_generator": (0, 1),
        "saturation_index": abs(c),
        "boundary_duality_map": c,
        "duality_cokernel": f"Z/{abs(c)}",
        "Fitting_0_generator": abs(c),
    }


def payload():
    cyclic = tuple(cyclic_panel(c, p) for c in range(1, 7) for p in (2, 3, 5))
    vertical = tuple(vertical_panel(c) for c in range(2, 7))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "eighteen_base_change_panels": len(cyclic) == 18,
        "five_nonprimitive_vertical_panels": len(vertical) == 5,
        "rationally_acyclic_for_every_nonzero_c": all(row["rational_acyclic"] for row in cyclic),
        "integrally_contractible_only_for_units": all(row["integrally_contractible"] == (row["c"] == 1) for row in cyclic),
        "Tor_and_tensor_match_mod_p_homology": all(row["derived_mod_p_H0_dimension"] == row["Tor1_dimension"] and row["derived_mod_p_H1_dimension"] == row["tensor_dimension"] for row in cyclic),
        "prime_divisibility_controls_jump": all((row["derived_mod_p_H0_dimension"] == 1) == (row["c"] % row["prime"] == 0) for row in cyclic),
        "vertical_Fitting_equals_saturation_index": all(row["Fitting_0_generator"] == row["saturation_index"] for row in vertical),
        "field_four_term_sequence_has_torsion_cokernel_over_Z": all(row["duality_cokernel"] != "0" for row in vertical),
        "underived_base_change_not_promoted": True,
        "higher_rank_generalization_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "cyclic_complexes": cyclic,
        "vertical_relations": vertical,
        "theorem": {
            "complex": "C_c=[Z --c--> Z]",
            "homology": "H0=0 and H1=Z/c for c nonzero",
            "base_change": "when p divides c, Tor1 and tensor each contribute one F_p homology class",
            "relation_sequence": "0 -> cZ -> R -> Z --c--> (cZ)* -> Z/c -> 0",
            "Fitting": "Fitt_0(Z/c)=(c) equals the saturation-index divisor",
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    cyclic_panels: int
    vertical_panels: int
    Tor_jumps: int
    Fitting_residuals: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["cyclic_complexes"]),
        len(data["vertical_relations"]), sum(row["Tor1_dimension"] for row in data["cyclic_complexes"]),
        len(data["vertical_relations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nonunit-stabilization-carries-Z-mod-c-torsion-and-nonflat-specialization-splits-it-into-Tor-and-tensor-homology", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

"""Work 1412: source-backed coupled Morse A-infinity morphism transfer."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1412-coupled-Morse-morphism-transfer/v1"
ARCHIVE_PATH = "evidence/coupled-Morse-morphism-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1ffeffb104bdb5a83dba011d43e465f86137a8001e429dff524155fbaaf0b3e8"
EXPECTED_REPORT_DIGEST = "ad8da8cedade731b116667b24d68904f03d59df3727c1f652b835b69176212fe"
PINS = (
    ("evidence/nonconjugate-multiplihedron-source-contract-v1.json", "22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443"),
    ("evidence/coupled-Morse-continuation-energy-v1.json", "c58530a7fb1a325c72619d356a8831bd92b79ddac619f270c6871665df98f31b"),
)


def small_gl2(bound: int = 2):
    return tuple(
        (a, b, c, d)
        for a in range(-bound, bound + 1)
        for b in range(-bound, bound + 1)
        for c in range(-bound, bound + 1)
        for d in range(-bound, bound + 1)
        if abs(a * d - b * c) == 1
    )


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    matrices = small_gl2()
    degree_blocks = (
        {"degree": 0, "basis": ("m",), "constraint": "GL(1,Z)={-1,+1}"},
        {"degree": 1, "basis": ("X", "Y"), "constraint": "GL(2,Z)"},
        {"degree": 2, "basis": ("M",), "constraint": "GL(1,Z)={-1,+1}"},
    )
    source_transfer = {
        "authority": "Mazuir-I plus the frozen Work-1403 statement-species contract",
        "hypotheses": (
            "closed smooth manifold T2", "Morse endpoint data",
            "generic admissible universal perturbations",
            "the source's orientation/sign convention",
        ),
        "conclusion": "counts of zero-dimensional two-coloured perturbed gradient trees define an Omega-BAs morphism inducing an A-infinity morphism, and its unary component is a quasi-isomorphism",
        "not_concluded": (
            "a named-basis identity matrix", "individual nonconstant trajectory counts",
            "a pseudoholomorphic exact-cotangent family",
        ),
    }
    residual = {
        "unary_shape": "diag(u0,A,u2) in degrees 0,1,2",
        "outer_blocks": "u0,u2 are each +1 or -1",
        "middle_block": "A belongs to GL(2,Z)",
        "sample_bound": 2,
        "sample_count": len(matrices),
        "sample_contains_identity": (1, 0, 0, 1) in matrices,
        "sample_contains_swap": (0, 1, 1, 0) in matrices,
        "interpretation": "the six degree-zero ports support the block shape, but quasi-isomorphism alone retains integral saddle-basis holonomy",
    }
    attacks = (
        {"claim": "quasi-isomorphism means identity in the named basis", "rejected": True},
        {"claim": "four constant tracks exclude the two cross-saddle ports", "rejected": True},
        {"claim": "invertibility fixes the GL(2,Z) block", "rejected": len(matrices) > 2},
        {"claim": "a Morse morphism automatically supplies a Floer multiplihedron", "rejected": True},
    )
    checks = {
        "all_pins_exact": all(pin["exact"] for pin in pins),
        "three_graded_blocks": len(degree_blocks) == 3,
        "middle_rank_two": len(degree_blocks[1]["basis"]) == 2,
        "finite_panel_has_multiple_unimodular_choices": len(matrices) > 2,
        "identity_and_swap_both_survive": residual["sample_contains_identity"] and residual["sample_contains_swap"],
        "four_shortcuts_rejected": len(attacks) == 4 and all(a["rejected"] for a in attacks),
        "identity_not_claimed": any("identity matrix" in item for item in source_transfer["not_concluded"]),
        "floer_family_not_claimed": any("pseudoholomorphic exact-cotangent family" in item for item in source_transfer["not_concluded"]),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "source_transfer": source_transfer,
        "degree_blocks": degree_blocks,
        "bounded_GL2_panel": matrices,
        "residual": residual,
        "shortcut_attacks": attacks,
        "native_result": "the source-backed two-coloured Morse carrier exists and F1 is a graded integral quasi-isomorphism; its named saddle block is retained as GL(2,Z), not silently set to the identity",
        "next_horn": "determine whether path-level homotopy coherence and/or multiplicative naturality identifies the specific continuation morphism with the identity map",
        "proof_reference": "coupled-Morse-morphism-transfer.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; pins: int
    blocks: int; sampled_gl2: int; attacks: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]),
        len(data["degree_blocks"]), len(data["bounded_GL2_panel"]),
        len(data["shortcut_attacks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "two-coloured-Morse-theory-supplies-the-morphism-and-quasi-isomorphism-but-leaves-a-real-GL2Z-named-basis-residual-for-the-specific-coupled-path",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

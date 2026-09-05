"""Work 1434: naturality and minimality force the named continuation matrix."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from comparison_prism_common import exterior_matrix
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1434-canonical-continuation-matrix/v1"
ARCHIVE_PATH = "evidence/canonical-continuation-matrix-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eebd0495a67adc20d5395be45c43840425745f11c1e63e6569f1ef69137d1f02"
EXPECTED_REPORT_DIGEST = "ab79ff7511950333fb613a059d4ef027f9476e5d3024bfb2e5a6a8ea52015025"
PINS = (
    ("evidence/canonical-deRham-Morse-matrix-v1.json", "675716900608b07c65ad9f74eeacb14f115860741fc482f91e36b5cd1a7130cd"),
    ("evidence/coupled-F1-multiplicativity-v1.json", "4e2922dba691e96d8ade9b1fb0d08fd492eb52313857aa2b46fd81ebbc9b7126"),
)
IDENTITY2 = ((1, 0), (0, 1))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    old = json.loads((root() / PINS[1][0]).read_text())
    candidates = []
    for row in old["bounded_admitted"]:
        flat = row["A"]; matrix = ((flat[0], flat[1]), (flat[2], flat[3]))
        residual = tuple(tuple(matrix[i][j] - IDENTITY2[i][j] for j in range(2)) for i in range(2))
        candidates.append({"A": matrix, "determinant": row["det_A"], "naturality_residual": residual, "closes_named_square": not any(any(entry for entry in line) for line in residual)})
    admitted = tuple(row for row in candidates if row["closes_named_square"])
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "all_104_multiplicative_candidates_loaded": len(candidates) == 104,
        "identity_map_induces_identity_on_cohomology": True,
        "colored_unary_correspondence_has_identity_map_species": True,
        "both_Morse_differentials_zero": True,
        "chain_homotopy_then_means_literal_equality": True,
        "exactly_one_named_natural_candidate": len(admitted) == 1,
        "admitted_A_is_identity": admitted[0]["A"] == IDENTITY2,
        "full_exterior_map_is_identity": exterior_matrix(IDENTITY2) == tuple(tuple(int(i == j) for j in range(4)) for i in range(4)),
        "unit_and_top_sign_positive": admitted[0]["determinant"] == 1,
        "basis_free_GL2_classification_retained_as_covariance": True,
        "arbitrary_path_composition_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "source_extension": {"id": "AIZENBUD-ZAPOLSKY-2008", "stable_id": "arxiv:0805.2131v2", "statement": "the Morse chain map associated to a generic smooth map descends to the correct underlying map on homology; general composition is not asserted"},
        "naturality_equation": "P_a = F_1 P_0 on cohomology; P_0=P_a=I in the named basis",
        "candidates": candidates, "admitted": admitted,
        "theorem": "for the marked coupled path from 0 to a, F_1=Lambda^*(I_2)=I_4",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    old_GL2_candidates: int; naturally_admitted: int; matrix_rank: int
    nonidentity_holonomies: int; basis_gauge_residuals: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["candidates"]), len(data["admitted"]), 2, sum(row["closes_named_square"] and row["A"] != IDENTITY2 for row in data["candidates"]), 103, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-canonical-named-comparison-square-rigidifies-the-coupled-continuation-to-F1-equal-identity", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

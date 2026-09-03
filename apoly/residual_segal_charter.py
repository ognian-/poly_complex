"""Work 956: charter the residual Segal-fibration campaign.

This module pins the inherited public surface and validates only the new
campaign boundary.  It imports and executes no predecessor experiment.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work956-residual-segal-charter/v1"
ARCHIVE_PATH = "evidence/residual-segal-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "708d19ec94824cbcb02ce3606cb69d8a46b12148b41a12ac408d399968eefb92"
EXPECTED_REPORT_DIGEST = "25a5da397f996d8931ce2e138abf0f8e89371ebcd4965e2e9dcf1e1e49c6712e"

SOURCE_PINS = (
    ("theory-47.md", "ee7e2067d64d5c60f1604b500bd4c0e317b8d0986d6d2d0f8a2131ffeaa0a255"),
    ("theory-56.md", "fb9c668ec6ab154995b29e0ff47427d5e7303de21a6a8beadcd4d94b4a5df92b"),
    ("theory-58.md", "d2099e12216dd53d39515650dd56bedabacd9990d52c630b85cbbf1f9a4699e1"),
    ("theory-61.md", "3403033f62975a69cea746df88cb4ede996615c2d5efbab03300c1e7f7a7cfe5"),
    ("theory-62.md", "2353f772f64d3dfd8f25cfcbfc8363c6ae202a9a3c67e204f2783854e040775f"),
    ("theorem-ledger-62.json", "69bfcef261d225561fa22e2e3f2b4c1f545ba3fcc4bf0754a5ab2bdb8f0d89b6"),
    ("evidence/braided-associahedral-descent-theorem-v1.json", "4ca72bdc4d53dd982e09a47f093ed3ff51c807016dc35751eb56efa24d565097"),
    ("evidence/braided-associahedral-descent-capstone-v1.json", "de0b090b56b801e9c590017f638e1d05e3bf5ac82ec1944d1eb6cb14fb188533"),
    ("typed-complex.md", "e6096ace1e7d0e57312498071e0209132f2f84317d881adbc8a5d0d49b994844"),
    ("semantic-comparison-atlas.md", "4837384a7b13fce158893b498ba8333ee0898719bda24c5539cbc3561a888981"),
    ("work-955.md", "46a3e38f1a3d89411e37717035f64e7e20c3aeb481560daeb10bfbfd371222e1"),
)

WORK_SCOPES = (
    (956, "charter"),
    (957, "all-arity-operadic-associahedral-carrier"),
    (958, "residual-Segal-base"),
    (959, "native-Work2-section"),
    (960, "native-ETP-section"),
    (961, "curved-EML-section"),
    (962, "flat-curved-semantic-classification"),
    (963, "conditional-covariance-residual"),
    (964, "Schur-GKZ-comparison"),
    (965, "smooth-rank-strata"),
    (966, "factorwise-descent"),
    (967, "intrinsic-ramification-divisor"),
    (968, "typed-q-Cech-refinement-multicomplex"),
    (969, "nonabelian-action-groupoid-descent"),
    (970, "Witt-ghost-Catalan-adapter"),
    (971, "path-integral-transfer-dynamics"),
    (972, "harmonic-residual-norm"),
    (973, "guarded-Kahler-reaudit"),
    (974, "anonymous-reflection-corpus"),
    (975, "blind-grammar-search"),
    (976, "independent-reconstruction"),
    (977, "Lean-formal-spine"),
    (978, "Theory63-publication-capstone"),
)

PACKET_FIELDS = (
    "base", "fibres", "semantic_section", "observer", "residual",
    "connection", "curvature", "metric", "multidegree", "guards",
    "provenance",
)

SUCCESS_LAYERS = (
    "all-arity-operadic-carrier",
    "finite-residual-Segal-base",
    "native-proof-relevant-section",
    "flat-curved-classification",
    "compositional-metric-residual",
    "factorwise-ramification-decision",
    "multicomplex-and-descent-advance",
    "path-dynamics-and-harmonic-decision",
    "independently-reconstructed-new-relation",
)

INVALID_PROMOTIONS = (
    "finite-checks-prove-all-arity", "Catalan-counts-determine-incidence",
    "object-bijection-is-operad-map", "Segal-counts-fill-horns",
    "Work2-edge-is-invertible-braid", "ETP-boundary-has-constructor",
    "equal-endpoints-imply-flat-section", "numeric-pentagon-is-exact",
    "principal-branch-sample-controls-continuation",
    "local-Jacobian-rank-is-global-quotient",
    "equal-metric-observation-creates-arrow",
    "conditional-covariance-is-Schur-complement",
    "positive-Hessian-proves-categorical-Kahler",
    "stabilizer-jump-is-Cartier-divisor",
    "discriminant-alone-supplies-factor-descent",
    "total-product-descent-is-factorwise-descent",
    "root-of-unity-implies-total-N-nilpotence",
    "independent-degrees-collapse-without-law",
    "Reynolds-works-without-group-order-inverse",
    "ghost-map-is-always-conservative", "Teichmuller-is-additive",
    "Perron-positivity-controls-oscillatory-weights",
    "finite-harmonic-norm-is-source-Kahler-norm",
    "search-score-promotes-candidate",
)


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    works = tuple(number for number, _ in WORK_SCOPES)
    checks = {
        "eleven_source_pins_exact": len(SOURCE_PINS) == 11 and all(row["exact"] for row in source_rows()),
        "works_956_through_978_exact": works == tuple(range(956, 979)),
        "work_scopes_unique": len({scope for _, scope in WORK_SCOPES}) == len(WORK_SCOPES),
        "eleven_packet_fields": len(PACKET_FIELDS) == len(set(PACKET_FIELDS)) == 11,
        "nine_independent_success_layers": len(SUCCESS_LAYERS) == len(set(SUCCESS_LAYERS)) == 9,
        "twenty_four_invalid_promotions": len(INVALID_PROMOTIONS) == len(set(INVALID_PROMOTIONS)) == 24,
        "proof_provenance_guard": "ETP-boundary-has-constructor" in INVALID_PROMOTIONS,
        "metric_species_guard": "conditional-covariance-is-Schur-complement" in INVALID_PROMOTIONS,
        "ramification_guard": "stabilizer-jump-is-Cartier-divisor" in INVALID_PROMOTIONS,
        "multidegree_guard": "independent-degrees-collapse-without-law" in INVALID_PROMOTIONS,
        "Witt_guard": "ghost-map-is-always-conservative" in INVALID_PROMOTIONS,
        "Kahler_guard": "finite-harmonic-norm-is-source-Kahler-norm" in INVALID_PROMOTIONS,
        "reflection_has_no_authority": INVALID_PROMOTIONS[-1] == "search-score-promotes-candidate",
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "work_scopes": WORK_SCOPES,
        "packet_fields": PACKET_FIELDS,
        "success_layers": SUCCESS_LAYERS,
        "invalid_promotions": INVALID_PROMOTIONS,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    sources: int
    works: int
    controls: int
    success_layers: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(SOURCE_PINS),
        len(WORK_SCOPES), len(INVALID_PROMOTIONS), len(SUCCESS_LAYERS),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "one-residual-Segal-fibration-campaign-routes-proof-curvature-metric-factor-descent-and-harmonic-frontiers-through-independent-gates",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

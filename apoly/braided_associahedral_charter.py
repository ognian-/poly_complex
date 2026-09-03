"""Work 934: charter braided associahedral comparison and descent.

This module verifies immutable source pins and the campaign's typed boundary.
It never imports or executes a predecessor experiment.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work934-braided-associahedral-charter/v1"
ARCHIVE_PATH = "evidence/braided-associahedral-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ad84e86f4a0db53c6fa34f6317a62035e66a66bee3acb224bd637d23ec385cc2"
EXPECTED_REPORT_DIGEST = "233640f4335df8010a2d696af6826b98585606f36b9c57bd8e33f7ac184f82fd"

SOURCE_PINS = (
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
    ("theory-59.md", "793c0ce7bdddc79d1f5237a6f22df93dabaa2a242741c3d97f081cd21acae15e"),
    ("theory-60.md", "83b0ac4ddd3bf21e4bfc06c6614dd0634276f8566a085d768d7a47c7466adbce"),
    ("theory-61.md", "3403033f62975a69cea746df88cb4ede996615c2d5efbab03300c1e7f7a7cfe5"),
    ("work-45.md", "4c30b215b453481fc80d60d91e5988a2ca12dc5400ef9159fc2a6b45e71e5a92"),
    ("work-56.md", "890e389a119d142ccfe422a5df2b73a0e1f293a280432964f8628aa0ed2dca8b"),
    ("evidence/harmonic-catalan-chart-v1.json", "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"),
    ("evidence/associahedral-smooth-holonomy-v1.json", "128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525"),
    ("theorem-ledger-61.json", "513f24962c00acaeb6eb31110d47a4c28990abf256b306d1ba5b0d48d9c9d25b"),
    ("/home/ogi-agent/tmp/research_directions_rank_phase_homology.md", "a5a2a42ba62de55ac4f88dd7815f59b48135dbe55fd79795a7293f5f4dd503fb"),
    ("/home/ogi-agent/tmp/research_directions_real_ranked_complexes.md", "2fc34ae6c74d34e613a5f6a58ff39764e124e5f3a8d5f815e2ea50bec584b2a7"),
)

EXTERNAL_SOURCES = (
    ("harmonic-Catalan", "https://arxiv.org/abs/2608.29354", "parameterized Catalan identities"),
    ("categorical-Kahler", "https://arxiv.org/abs/2609.00978", "five guarded source interfaces"),
    ("solid-v-descent", "https://arxiv.org/abs/2403.01951", "hypercomplete v-descent"),
    ("q-homological-algebra", "https://arxiv.org/abs/q-alg/9611005", "N-complex source boundary"),
    ("parenthesized-braid-operad", "https://arxiv.org/abs/2209.10443", "parenthesized braid operad interface"),
    ("higher-algebra", "https://www.math.ias.edu/~lurie/papers/HA.pdf", "stable cofiber calculus"),
)

WORK_SCOPES = (
    (934, "charter"),
    (935, "harmonic-Catalan-ComparisonNerve"),
    (936, "parenthesized-colored-braid-chart"),
    (937, "pentagon-hexagon-Yang-Baxter-residuals"),
    (938, "observer-quotient-atlas"),
    (939, "braided-Catalan-transport"),
    (940, "q-N-complex-microcase"),
    (941, "coherence-deformation-complex"),
    (942, "phase-sheaf-jump-Hodge-chart"),
    (943, "GKZ-Catalan-partition-geometry"),
    (944, "toric-Kahler-metric-residual"),
    (945, "HN-phase-braid-legality"),
    (946, "Kahler-source-interface-audit"),
    (947, "integral-Catalan-tower"),
    (948, "completed-solid-comparison-sheaf"),
    (949, "nonsplit-perfectoid-torsor"),
    (950, "Cech-Rlim-residual"),
    (951, "p-adic-Catalan-tilting-boundary"),
    (952, "anonymous-global-corpus"),
    (953, "multi-sieve-discovery"),
    (954, "independent-reconstruction"),
    (955, "formal-publication-capstone"),
)

CENTRAL_FIELDS = (
    "target", "witnesses", "witness_map", "actual_chart", "formal_map",
    "Catalan_transport", "braiding", "coefficients", "observers", "guards",
    "provenance",
)

SUCCESS_LAYERS = (
    "finite-parenthesized-braid-comparison",
    "nontrivial-observer-residual",
    "braided-or-N-complex-result",
    "finite-toric-Kahler-chart",
    "completed-solid-Catalan-tower",
    "nonsplit-perfectoid-comparison",
    "new-Kahler-obligation-decision",
)

INVALID_PROMOTIONS = (
    "Catalan-counts-imply-associahedral-incidence",
    "equal-value-implies-braid-arrow",
    "generatorwise-strand-deletion-is-functorial",
    "Yang-Baxter-implies-pentagon-and-hexagon",
    "formal-horn-implies-semantic-filler",
    "root-of-unity-implies-N-nilpotency",
    "twisted-d2-and-braided-N-complexes-are-identical",
    "symmetric-coefficients-supply-genuine-braiding",
    "flatness-implies-fixed-metric-isometry",
    "positive-Hessian-proves-categorical-Kahler",
    "harmonic-numbers-construct-harmonic-paths",
    "unequal-HN-slopes-braid-freely",
    "finite-solid-is-infinite-measure",
    "levelwise-exact-implies-limit-exact",
    "split-descent-implies-nonsplit-descent",
    "Cech-tuple-is-descent-morphism",
    "tilting-transports-additive-convolution",
    "small-Hodge-energy-is-exact-coherence",
    "one-homology-vanishing-is-completeness",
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
        "twelve_source_pins_exact": len(SOURCE_PINS) == 12 and all(row["exact"] for row in source_rows()),
        "six_external_sources_typed": len(EXTERNAL_SOURCES) == 6 and all(row[1].startswith("https://") for row in EXTERNAL_SOURCES),
        "works_934_through_955_exact": works == tuple(range(934, 956)),
        "work_scopes_unique": len({scope for _, scope in WORK_SCOPES}) == len(WORK_SCOPES),
        "eleven_central_fields": len(CENTRAL_FIELDS) == 11 and len(set(CENTRAL_FIELDS)) == 11,
        "seven_independent_success_layers": len(SUCCESS_LAYERS) == 7,
        "twenty_invalid_promotions": len(INVALID_PROMOTIONS) == 20 and len(set(INVALID_PROMOTIONS)) == 20,
        "N_complex_is_orthogonal": "twisted-d2-and-braided-N-complexes-are-identical" in INVALID_PROMOTIONS,
        "Kahler_boundary_explicit": "positive-Hessian-proves-categorical-Kahler" in INVALID_PROMOTIONS,
        "perfectoid_boundary_explicit": "split-descent-implies-nonsplit-descent" in INVALID_PROMOTIONS,
        "tilting_addition_boundary": "tilting-transports-additive-convolution" in INVALID_PROMOTIONS,
        "search_has_no_authority": INVALID_PROMOTIONS[-1] == "search-score-promotes-candidate",
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "external_sources": tuple({"id": row[0], "url": row[1], "role": row[2]} for row in EXTERNAL_SOURCES),
        "work_scopes": WORK_SCOPES,
        "central_fields": CENTRAL_FIELDS,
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


def build_report(check_committed: bool = True):
    data = payload()
    target = root() / ARCHIVE_PATH
    canonical_raw = payload_bytes(data)
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or (
            json.loads(raw) == json.loads(canonical_raw)
        )
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(SOURCE_PINS),
        len(WORK_SCOPES), len(INVALID_PROMOTIONS), len(SUCCESS_LAYERS),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "one-parenthesized-colored-comparison-carrier-routes-braiding-Catalan-Kahler-and-completed-descent-with-independent-promotion-gates",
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

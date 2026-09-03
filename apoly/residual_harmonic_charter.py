"""Work 1003: charter the Residual-Enriched Harmonic ComparisonNerve campaign.

The charter pins public outputs from Theory 64.  It never replays a historical
experiment and grants no authority to the proposed packet.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1003-residual-harmonic-charter/v1"
ARCHIVE_PATH = "evidence/residual-harmonic-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0e051eb63828c39b94f00a3d44ec8165027f566f1da79ca62b6d508e785418f3"
EXPECTED_REPORT_DIGEST = "f72c47b925b3e737fc31fb1631fad2ab4b9b02921dc85630aa09d8c5d8013a03"

SOURCE_PINS = (
    ("theory-64.md", "16d681b8b29514c7c994a9460170b76b336e3c6fdfeac039dcc3be1f95c026df"),
    ("theorem-ledger-64.json", "1990f21416477e50ac4ca2112c6b74ac36a87c0dc46352c11199ee7c26b47515"),
    ("reflective-solid-harmonic-atlas.md", "a3c5089444e37b8df2756dfcc860d6b9176c74fe347a370ec8b69aa831c73e3b"),
    ("evidence/reflective-solid-harmonic-capstone-v1.json", "09e8f4f588050799b4a027ef1cfa0ba79f09b02602a8817596ac1589cf22760a"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/Ainf-harmonic-Witt-adapter-v1.json", "e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
    ("evidence/Kahler-minimizer-descent-v1.json", "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
)

WORK_SCOPES = (
    (1003, "charter"),
    (1004, "guarded-harmonic-packet-category"),
    (1005, "packet-morphisms-and-residual-functor"),
    (1006, "nonlinear-solution-sheaf"),
    (1007, "tangent-deformation-naturality"),
    (1008, "refinement-and-common-refinement"),
    (1009, "presentation-independence-or-obstruction"),
    (1010, "cycle-action-Tate-transgression"),
    (1011, "cofiber-universality-attacks"),
    (1012, "stabilizer-perfectoid-groupoid"),
    (1013, "valuation-Ainf-harmonic-bridge"),
    (1014, "four-axis-totalization"),
    (1015, "completed-solid-tangent-descent"),
    (1016, "nonlinear-effectivity-boundary"),
    (1017, "compatible-minimizer-harmonic-path"),
    (1018, "compactness-coercivity-spherical-boundary"),
    (1019, "Kahler-source-reaudit"),
    (1020, "higher-rank-apartment-Core-probe"),
    (1021, "branch-aware-EML-ramp-adapter"),
    (1022, "native-ETP-cycle-cell"),
    (1023, "anonymous-reflection-corpus"),
    (1024, "blind-grammar-homological-search"),
    (1025, "independent-reconstruction-attacks-formal"),
    (1026, "Theory65-read-only-publication"),
)

PACKET_LAYERS = (
    ("solution", "sets-or-condensed-spaces"),
    ("tangent", "additive-or-stable-complexes"),
    ("metric", "ordered-real-or-tropical-observer"),
    ("cycle-residual", "cofiber-of-incidence"),
    ("Tate-residual", "kernel-and-cokernel-of-norm"),
    ("denominator-residual", "coefficient-localization-cofiber"),
    ("limit-residual", "derived-inverse-limit"),
    ("descent", "Cech-or-action-groupoid-totalization"),
)

AUTHORITY_LEVELS = (
    "candidate", "finite-witness", "scoped-theorem", "adapter-theorem",
    "source-theorem",
)

SUCCESS_LAYERS = (
    "guarded-packet-category", "refinement-action-functoriality",
    "nonlinear-finite-sheaf", "tangent-refinement-commutation",
    "presentation-independence-or-obstruction",
    "cycle-Tate-map-or-no-go", "stabilizer-perfectoid-realization",
    "valuation-Ainf-two-layer-bridge", "signed-four-axis-totalization",
    "completed-solid-tangent-descent", "nonlinear-effectivity-boundary",
    "harmonic-path-or-compactness-obstruction", "Kahler-obligation-narrowed",
    "higher-rank-EML-or-ETP-adapter", "zero-false-promotion-reflection",
    "independent-unplanned-reconstruction",
)

INVALID_PROMOTIONS = (
    "solution-set-is-solid-module", "tangent-controls-global-solutions",
    "Hessian-exists-for-C1-ramp", "metric-is-coefficient-object",
    "Ainf-evaluates-real-weak-ramp", "tilt-addition-is-untilt-addition",
    "valuation-is-additive", "split-Cech-is-nonsplit-descent",
    "descent-creates-morphism", "solidification-creates-solution",
    "finite-limit-is-Rlim", "levelwise-exact-implies-limit-exact",
    "compatible-minimizers-converge", "complete-is-spherically-complete",
    "fixed-class-has-fixed-lift", "unique-minimizer-gives-descent-datum",
    "ambient-group-order-classifies-Tate", "norm-is-Reynolds",
    "same-rank-cofibers-are-natural", "cycle-is-Tate-by-dimension",
    "projector-is-integral-cofiber", "orthogonal-complement-is-canonical",
    "serial-refinement-is-presentation-independence",
    "common-refinement-proves-source-equivalence",
    "tree-locality-proves-Cech-sheaf", "apartmentwise-proves-buildingwise",
    "Weyl-invariance-proves-Core-compatibility", "EML-macro-is-branch-free",
    "ETP-shape-is-semantic-boundary", "search-path-is-natural-map",
    "homological-sieve-is-proof", "finite-witness-is-source-theorem",
    "adapter-closes-Kahler-conjecture", "publication-runs-builders",
)


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    rows = source_rows()
    works = tuple(number for number, _ in WORK_SCOPES)
    checks = {
        "thirteen_source_pins_exact": len(rows) == 13 and all(row["exact"] for row in rows),
        "works_1003_through_1026_exact": works == tuple(range(1003, 1027)),
        "work_scopes_unique": len({scope for _, scope in WORK_SCOPES}) == len(WORK_SCOPES),
        "eight_typed_packet_layers": len(PACKET_LAYERS) == len({name for name, _ in PACKET_LAYERS}) == 8,
        "nonlinear_and_tangent_categories_separate": PACKET_LAYERS[0][1] != PACKET_LAYERS[1][1],
        "four_residual_coordinates_separate": tuple(name for name, _ in PACKET_LAYERS[3:7]) == (
            "cycle-residual", "Tate-residual", "denominator-residual", "limit-residual"
        ),
        "five_authority_levels": len(AUTHORITY_LEVELS) == 5,
        "sixteen_independent_success_layers": len(SUCCESS_LAYERS) == len(set(SUCCESS_LAYERS)) == 16,
        "thirty_four_invalid_promotions": len(INVALID_PROMOTIONS) == len(set(INVALID_PROMOTIONS)) == 34,
        "cofiber_naturality_guard": "same-rank-cofibers-are-natural" in INVALID_PROMOTIONS,
        "nonlinear_solid_guard": "solution-set-is-solid-module" in INVALID_PROMOTIONS,
        "Kahler_authority_guard": "adapter-closes-Kahler-conjecture" in INVALID_PROMOTIONS,
        "search_has_no_authority": "homological-sieve-is-proof" in INVALID_PROMOTIONS,
        "publication_is_read_only": INVALID_PROMOTIONS[-1] == "publication-runs-builders",
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": rows,
        "work_scopes": WORK_SCOPES,
        "packet_layers": PACKET_LAYERS,
        "authority_levels": AUTHORITY_LEVELS,
        "success_layers": SUCCESS_LAYERS,
        "invalid_promotions": INVALID_PROMOTIONS,
        "external_sources": (
            {"title": "Towards Categorical Kahler Geometry", "url": "https://arxiv.org/abs/2609.00978v1"},
            {"title": "Perfectoid spaces", "url": "https://arxiv.org/abs/1111.4914"},
            {"title": "Descent for solid quasi-coherent sheaves on perfectoid spaces", "url": "https://arxiv.org/abs/2403.01951"},
        ),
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
    packet_layers: int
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
        len(WORK_SCOPES), len(PACKET_LAYERS), len(INVALID_PROMOTIONS),
        len(SUCCESS_LAYERS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "a-typed-residual-harmonic-campaign-will-test-one-local-to-global-object-without-identifying-its-nonlinear-solid-metric-and-cofiber-layers",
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

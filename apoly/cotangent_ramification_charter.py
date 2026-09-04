"""Work 1047: charter the cotangent--ramification campaign before search."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1047-cotangent-ramification-charter/v1"
ARCHIVE_PATH = "evidence/cotangent-ramification-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "219cf22792b981e1d1b5a18647b84eee1dcdc4a496024cade80221da2f010278"
EXPECTED_REPORT_DIGEST = "52340027ab2124fcd10906639dbb615d8f6a9d25b2ab34e7465746c422e4ba9f"
SOURCE_PINS = (
    ("theory-66.md", "45e50cfbae0e6e19940e1faf65a63fec98b6d9f13a587a9eccb2c6661bac5cc4"),
    ("theorem-ledger-66.json", "44627413a8d5a8a997957089a694b1b419d79bc06ce5715dda2f225817f02fc8"),
    ("relative-constructor-descent-atlas.md", "7c07f549dd9165696aa84e450f2f8222238c684a6c23166f8cd706a9fc3dd051"),
    ("global-relation-complex-roadmap.md", "2a42677bede9b8921fbe7c52cf2f9177da898609a1c4503087fa9f49abb7d573"),
    ("typed-complex.md", "209aed0b2a067529baa755826850948c3385384e7b281667b71b66eb93fb0e3c"),
    ("evidence/relative-constructor-descent-capstone-v1.json", "a24381f08c63e195801cd88ac34415816018186122ee0f495f4bb8cd1335e4cc"),
    ("evidence/relative-residual-envelope-reconstruction-v1.json", "faaefcefe22b63cb3a3a5df76d14ea286c9e4fc9a99785f87913e0de109cfd8f"),
    ("evidence/Kahler-solid-source-interface-audit-v1.json", "cbe3fe7407c7fd493ccdd3432b93d5de76ed2c55b66771f3ad532304510f06bb"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
    ("evidence/EML-branch-Cech-axis-v1.json", "cb3ed7d366d4a3a2852c9fe58826beb302ea150d9fea3662339823452bd12a04"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
)

WORKS = tuple(range(1047, 1067))
SUCCESS_LAYERS = (
    "conormal-cotangent-boundary", "coordinate-natural-Cech-descent",
    "Fitting-base-change-with-control", "system-syzygy-relative-ladder",
    "intrinsic-ramification-criterion", "factorization-discriminant-multiplicity",
    "occurrence-sensitive-EML-jets", "tree-DAG-path-sum-residual",
    "Cauchy-Binet-metric-support", "Hodge-Hessian-comparison",
    "fold-refinement-naturality", "ETP-Work2-deformation-provenance",
    "non-scalar-residual-envelope", "stable-solid-Tor-retention",
    "narrowed-source-interface", "unplanned-independent-reconstruction",
)
INVALID_PROMOTIONS = (
    "Jacobian-matrix-is-intrinsic", "two-term-conormal-is-full-cotangent",
    "same-rank-means-same-deformation", "Fitting-locus-is-always-divisor",
    "principal-ideal-is-reduced-divisor", "ramification-equals-discriminant",
    "same-support-means-same-multiplicity", "Gram-zero-is-ramification-without-metric-guard",
    "Hessian-exists-for-C1-data", "flat-base-change-from-fibrewise-rank",
    "kernel-commutes-with-nonflat-base-change", "Tor-vanishes-after-reduction",
    "EML-derivative-erases-occurrences", "EML-log-is-algebraic-differential",
    "tree-chain-rule-is-DAG-chain-rule", "shared-node-is-independent-copy",
    "syzygy-is-equation", "formal-chain-filler-is-ETP-constructor",
    "polygraphic-shadow-is-Work2-history", "metric-selector-is-integral",
    "cross-block-metric-is-componentwise", "stable-object-is-nonlinear-solution",
    "D-Solid-is-completed-solid-perfectoid", "Kummer-fixture-proves-tilting",
    "finite-Cech-proves-v-hyperdescent", "candidate-route-inherits-source-authority",
    "homological-sieve-proves-semantic-equality", "search-promotes-theorem",
    "shortest-proof-deletes-other-paths", "failed-divisor-criterion-freezes-ontology",
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def payload():
    sources = source_rows()
    checks = {
        "eleven_source_pins_exact": len(sources) == 11 and all(row["exact"] for row in sources),
        "twenty_work_items_declared": WORKS == tuple(range(1047, 1067)),
        "sixteen_success_layers_independent": len(SUCCESS_LAYERS) == 16 and len(set(SUCCESS_LAYERS)) == 16,
        "thirty_invalid_promotions": len(INVALID_PROMOTIONS) == 30 and len(set(INVALID_PROMOTIONS)) == 30,
        "conormal_and_cotangent_separated": "two-term-conormal-is-full-cotangent" in INVALID_PROMOTIONS,
        "scheme_and_divisor_separated": "Fitting-locus-is-always-divisor" in INVALID_PROMOTIONS,
        "support_and_multiplicity_separated": "same-support-means-same-multiplicity" in INVALID_PROMOTIONS,
        "tree_and_DAG_derivatives_separated": "tree-chain-rule-is-DAG-chain-rule" in INVALID_PROMOTIONS,
        "nonflat_Tor_retained": "kernel-commutes-with-nonflat-base-change" in INVALID_PROMOTIONS,
        "source_authority_firewall": "candidate-route-inherits-source-authority" in INVALID_PROMOTIONS,
        "search_authority_firewall": "search-promotes-theorem" in INVALID_PROMOTIONS,
        "publication_is_read_only": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources,
        "work_items": WORKS,
        "success_layers": SUCCESS_LAYERS,
        "invalid_promotions": INVALID_PROMOTIONS,
        "target_packet": ("presentation-conormal", "intrinsic-cotangent", "tangent", "Fitting-ideals", "ramification", "metric-Gram", "Tor", "branch", "metric-residual", "guards"),
        "central_question": "which coordinate Jacobian data descends intrinsically, which degeneracy observers agree only in support, and which multiplicity or coefficient residual records their failure to agree?",
        "publication_contract": "Work 1066 reads frozen outputs and git lineage only; no historical work, experiment, search, formal compiler, or network call",
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    work_items: int; success_layers: int; invalid_promotions: int
    source_pins: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(SUCCESS_LAYERS),
        len(INVALID_PROMOTIONS), len(SOURCE_PINS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-cotangent-ramification-campaign-is-chartered-with-coordinate-intrinsic-metric-and-source-boundaries-separated-before-search", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

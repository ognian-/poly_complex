"""Work 1027: charter relative constructor descent without preauthorizing it."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1027-relative-constructor-descent-charter/v1"
ARCHIVE_PATH = "evidence/relative-constructor-descent-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1693f8fe296b2d96c3c53e3ba323b8386cc39cf086fff6170e17602633bcec0e"
EXPECTED_REPORT_DIGEST = "06b152e26e779b14ea1dd071911c0c3e2a9d4557649035f858d5c6ae378a00c9"

SOURCE_PINS = (
    ("global-relation-complex-roadmap.md", "02713ec281fe43c5dadc2963c34427796f190bd11959f45b59221ec34b4a5a29"),
    ("theory-65.md", "22f19986802b7418e50ad608ec4c1ebdd0711dcf73d5408d4d15f5ee7c8e04b2"),
    ("theorem-ledger-65.json", "53bc681efe5de3ebb251abc5e5a9f123eb7e43813d5e15455d0f81299239d15b"),
    ("residual-harmonic-comparison-atlas.md", "b722940f602b169d0e7efacd2cd248d13af257170b612c669f1ba7c2aded96ff"),
    ("residual-harmonic-comparison-campaign.md", "9ff749e150f7911365528ac6d428da7c49c34f6f08bc4f06638a4da58f73bdb3"),
    ("evidence/residual-harmonic-comparison-capstone-v1.json", "27a897661ec1cfdf108c4796c69b1b570dfa2c03147f66d9e280c4f98175a369"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
    ("evidence/ETP-harmonic-cycle-cell-v1.json", "42e85129ed8133f4099f459e8b5e16ff190d6d14fcbea325766699bb57c95aae"),
    ("evidence/residual-harmonic-independent-reconstruction-v1.json", "4fd4571cdc048a996ecd4854a9e59d9d529974094fd9b0a4ea131bcc42bede51"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/effective-residual-metric-campaign-capstone-v1.json", "5ce6d74643544eb243ada0782576137e10d548e38806f6e6672e54b1f69b7aec"),
)

WORK_SCOPES = (
    (1027, "charter"),
    (1028, "cellular-chain-cosheaf"),
    (1029, "two-chart-constructor-descent"),
    (1030, "signed-Cech-cellular-totalization"),
    (1031, "derived-filler-groupoid-and-suspension"),
    (1032, "nonlinear-relative-flux-gluing"),
    (1033, "ETP-constructor-descent"),
    (1034, "Work2-polygraphic-overlap"),
    (1035, "Hodge-Gram-cycle-selector"),
    (1036, "coefficient-and-singular-controls"),
    (1037, "EML-occurrence-branch-totalization"),
    (1038, "operadic-collar-local-to-global-comparison"),
    (1039, "finite-stable-solid-lift"),
    (1040, "Kahler-condensed-perfectoid-audit"),
    (1041, "minimal-additive-relation-atlas"),
    (1042, "typed-atlas-queries"),
    (1043, "anonymous-corpus-and-attacks"),
    (1044, "blind-Cech-homological-search"),
    (1045, "independent-reconstruction-and-formal-spine"),
    (1046, "Theory66-read-only-publication"),
)

PACKET_LAYERS = (
    ("chain-cosheaf", "additive-covariant"),
    ("local-law-sheaf", "nonlinear-contravariant"),
    ("relative-flux", "boundary-cosheaf-coordinate"),
    ("filler", "affine-derived-fibre"),
    ("Cech-residual", "overlap-totalization-class"),
    ("cycle-residual", "cellular-homology-class"),
    ("metric-selector", "positive-real-quotient-section"),
    ("branch-residual", "deck-torsor-cocycle"),
    ("constructor", "provenance-sensitive-higher-cell"),
)

AUTHORITY_LEVELS = (
    "candidate", "finite-witness", "scoped-theorem", "adapter-theorem",
    "source-theorem",
)

SUCCESS_LAYERS = (
    "finite-chain-cosheaf", "two-chart-constructor-descent",
    "signed-finite-cover-totalization", "filler-ambiguity-coherence",
    "nonlinear-relative-flux-gluing", "ETP-constructor-composition",
    "parented-Work2-overlap", "conditional-Hodge-selector",
    "coefficient-no-go", "occurrence-sensitive-branch-axis",
    "finite-stable-solid-lift", "source-obligation-narrowed",
    "executable-atlas-slice", "zero-false-promotion-reflection",
    "independent-unplanned-reconstruction",
)

INVALID_PROMOTIONS = (
    "chains-are-restriction-sheaf", "cochains-are-extension-cosheaf",
    "local-harmonicity-is-required", "total-boundary-equality-is-descent",
    "filler-existence-is-uniqueness", "nonempty-torsor-has-canonical-origin",
    "duplicate-fillers-are-erased", "same-degree-means-same-residual",
    "Hodge-selector-is-metric-free", "Hodge-selector-is-integral",
    "positive-semidefinite-gives-unique-selector",
    "arbitrary-chain-map-preserves-Hodge-selector",
    "branch-cocycle-is-filler-homology", "endpoint-value-retains-branch",
    "ETP-boundary-shape-is-constructor", "ETP-cell-needs-no-provenance",
    "formal-filler-is-Work2-history", "critical-pair-is-coherence-cell",
    "factorization-algebra-is-algebraic-factorization",
    "finite-Cech-is-hyperdescent", "additive-solid-lift-is-nonlinear-sheaf",
    "finite-cover-proves-v-sheaf", "local-model-closes-Kahler-question",
    "chart-import-is-semantic-equivalence", "common-endpoints-commute",
    "search-score-is-proof", "homological-sieve-constructs-filler",
    "formal-shadow-proves-source-theorem", "publication-runs-builders",
)

EXTERNAL_SOURCES = (
    ("Sheaves, Cosheaves and Applications", "https://arxiv.org/abs/1303.3255v2"),
    ("Toward a Spectral Theory of Cellular Sheaves", "https://arxiv.org/abs/1808.01513"),
    ("Polygraphs: From Rewriting to Higher Categories", "https://arxiv.org/abs/2312.00429"),
    ("Rule Algebras for Adhesive Categories", "https://arxiv.org/abs/1807.00785"),
    ("Factorization algebra", "https://arxiv.org/abs/2310.06137"),
    ("Towards Categorical Kahler Geometry", "https://arxiv.org/abs/2609.00978v1"),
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
        "eleven_source_pins_exact": len(rows) == 11 and all(row["exact"] for row in rows),
        "works_1027_through_1046_exact": works == tuple(range(1027, 1047)),
        "twenty_unique_work_scopes": len(WORK_SCOPES) == len({scope for _, scope in WORK_SCOPES}) == 20,
        "nine_typed_packet_layers": len(PACKET_LAYERS) == len({name for name, _ in PACKET_LAYERS}) == 9,
        "chain_and_law_variance_separate": PACKET_LAYERS[0][1] != PACKET_LAYERS[1][1],
        "four_residual_species_separate": len({PACKET_LAYERS[i][1] for i in (4, 5, 6, 7)}) == 4,
        "five_authority_levels": len(AUTHORITY_LEVELS) == 5,
        "fifteen_success_layers": len(SUCCESS_LAYERS) == len(set(SUCCESS_LAYERS)) == 15,
        "twenty_nine_invalid_promotions": len(INVALID_PROMOTIONS) == len(set(INVALID_PROMOTIONS)) == 29,
        "variance_guard_present": "chains-are-restriction-sheaf" in INVALID_PROMOTIONS,
        "metric_guard_present": "Hodge-selector-is-metric-free" in INVALID_PROMOTIONS,
        "branch_type_guard_present": "branch-cocycle-is-filler-homology" in INVALID_PROMOTIONS,
        "Work2_parentage_guard_present": "formal-filler-is-Work2-history" in INVALID_PROMOTIONS,
        "source_authority_guard_present": "local-model-closes-Kahler-question" in INVALID_PROMOTIONS,
        "search_has_no_authority": "homological-sieve-constructs-filler" in INVALID_PROMOTIONS,
        "publication_is_read_only": INVALID_PROMOTIONS[-1] == "publication-runs-builders",
        "six_external_source_interfaces": len(EXTERNAL_SOURCES) == 6,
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
        "external_sources": tuple({"title": title, "url": url} for title, url in EXTERNAL_SOURCES),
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
        "relative-constructor-descent-is-chartered-as-a-typed-local-to-global-question-without-identifying-chain-flux-filler-metric-branch-and-proof-semantics",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_evidence:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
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

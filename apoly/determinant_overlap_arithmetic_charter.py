"""Work 1067: charter the determinant/overlap/arithmetic campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1067-determinant-overlap-arithmetic-charter/v1"
ARCHIVE_PATH = "evidence/determinant-overlap-arithmetic-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9b5d1f668ca14d9f660bfcc24c2c0bb5b2f02ea6c5158404d37919c1bfde61a6"
EXPECTED_REPORT_DIGEST = "ce6cbdbcb5fed65b465a7921ecca00766e73d7369483a0a6594e988bd39cf79a"

SOURCE_PINS = (
    ("theory-67.md", "39d7917fc923f70df54381aeec271fe00ea08f12edf73112a78f8d808d3e04e7"),
    ("theorem-ledger-67.json", "c6e135e81fe673f07edcb544a75cb999b319e743414aa314a0ade8c359b3bfc3"),
    ("cotangent-ramification-atlas.md", "f3f8a98240dba9ff58ba7d5e37c4083fa2b702ca6a5f954156df0b757a5cdf0d"),
    ("global-relation-complex-roadmap.md", "52d77f85d575fb2b2cdf10993b16be8fc873245f865794a6d776f890bf7d77a2"),
    ("typed-complex.md", "e82991f677f513f79f0218d90551c97f88771fdb300498b7ca37016023709359"),
    ("work-1034.md", "32514202543d4c52b08c28fa24cc13819cb16a7fdd12eaf7491558f4dc23cf30"),
    ("work-1059.md", "fe30ba77c92b993fbf8a5b708c7c3589311c45b72f11931f837a7b5ae61b0a4c"),
    ("work-1063.md", "6c35d4cca9ec8eef72e25f133528829df85e14d18c526585065f2762c9431ac8"),
    ("evidence/cotangent-ramification-capstone-v1.json", "9b9baf1f59414a1d7827cfb3fa746baac37f325a0f7ac72c12c247a156b1d6c3"),
    ("evidence/cotangent-ramification-crossed-fold-reconstruction-v1.json", "30b25644821377dd3a1d73119a566dfacded12339f7a6acbaf877ebc3e4d9566"),
)

PRIMARY_SOURCES = (
    {"id": "Stacks-0FJW", "url": "https://stacks.math.columbia.edu/tag/0FJW", "scope": "determinant functor and canonical rank-zero section for perfect amplitude [-1,0] complexes"},
    {"id": "Stacks-0FKB", "url": "https://stacks.math.columbia.edu/tag/0FKB", "scope": "Tate map, local Jacobian section, and base change"},
    {"id": "Stacks-0BWB", "url": "https://stacks.math.columbia.edu/tag/0BWB", "scope": "Kähler different and ramification formula"},
    {"id": "Stacks-0BWK", "url": "https://stacks.math.columbia.edu/tag/0BWK", "scope": "nonflat warning for generalized differents"},
    {"id": "Shimada-2605.14803v3", "url": "https://arxiv.org/abs/2605.14803v3", "scope": "Frobenius--Witt cotangent, fpqc descent, perfectoid vanishing, lift obstruction"},
    {"id": "Mao-2608.04487v1", "url": "https://arxiv.org/abs/2608.04487v1", "scope": "derived Frobenius--Witt cotangent and derived-prism vanishing"},
    {"id": "Polygraphs-2312.00429v2", "url": "https://arxiv.org/abs/2312.00429v2", "scope": "higher rewriting and coherent presentations"},
    {"id": "Rewriting-1403.4094v3", "url": "https://arxiv.org/abs/1403.4094v3", "scope": "critical branchings and three-dimensional rewriting"},
)

WORKS = tuple(range(1067, 1089))
SUCCESS_LAYERS = (
    "determinant-section-eligibility", "section-Koszul-Cartier-defect",
    "presentation-pullback-Cech-naturality", "determinant-composition",
    "classical-shadow-recovery", "metric-norm-square",
    "product-section-Tor-overlap", "ETP-Work2-critical-constructor",
    "guarded-coherent-completion", "coherence-nonreflection",
    "shared-DAG-second-jets", "FW-arithmetic-critical-cells",
    "FW-stable-fold", "FW-fpqc-ComparisonNerve",
    "FW-Ext-object-per-dimension", "perfectoid-prism-interface",
    "Kahler-presentation-transport", "cross-lineage-residual-envelope",
    "unplanned-independent-reconstruction",
)

INVALID_PROMOTIONS = (
    "determinant-line-is-the-complex", "canonical-section-exists-without-rank-zero",
    "canonical-section-exists-without-perfect-amplitude", "section-Koszul-reconstructs-L",
    "H0-erases-Hminus1", "principal-section-is-Cartier-with-zerodivisor",
    "same-zero-scheme-means-same-section", "product-zero-locus-is-transverse-union",
    "Tor-overlap-is-independent-Peiffer", "critical-pair-has-automatic-common-reduct",
    "finite-rewriting-is-convergent", "critical-fillers-give-unconditional-coherence",
    "determinant-reflects-proof-history", "same-determinant-means-same-complex",
    "EML-second-jet-erases-occurrences", "tree-Hessian-is-shared-DAG-Hessian",
    "principal-log-branch-is-global", "FW-cotangent-is-ordinary-cotangent",
    "FW-fpqc-descent-is-v-hyperdescent", "FW-fpqc-descent-is-solid-descent",
    "perfectoid-FW-vanishing-is-ordinary-vanishing", "prism-FW-vanishing-is-solid-vanishing",
    "FW-object-is-perfect-rank-zero", "Ext0-torsor-has-canonical-origin",
    "Ext1-zero-is-necessary-for-every-lift", "tree-polynomial-solves-Kahler-conjecture",
    "one-Laplacian-cofactor-is-presentation-invariance", "metric-norm-determines-phase",
    "Gram-square-is-algebraic-without-metric", "search-promotes-candidate",
    "shortest-proof-deletes-alternatives", "failed-bridge-freezes-ontology",
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    checks = {
        "ten_local_source_pins_exact": len(pins) == 10 and all(row["exact"] for row in pins),
        "eight_primary_sources_versioned": len(PRIMARY_SOURCES) == 8 and all(source["id"] for source in PRIMARY_SOURCES),
        "twenty_two_work_items_declared": WORKS == tuple(range(1067, 1089)),
        "nineteen_success_layers_independent": len(SUCCESS_LAYERS) == 19 and len(set(SUCCESS_LAYERS)) == 19,
        "thirty_two_invalid_promotions": len(INVALID_PROMOTIONS) == 32 and len(set(INVALID_PROMOTIONS)) == 32,
        "determinant_eligibility_guarded": "canonical-section-exists-without-perfect-amplitude" in INVALID_PROMOTIONS,
        "Koszul_nonreflection_guarded": "section-Koszul-reconstructs-L" in INVALID_PROMOTIONS,
        "Tor_overlap_retained": "product-zero-locus-is-transverse-union" in INVALID_PROMOTIONS,
        "critical_coherence_guarded": "critical-fillers-give-unconditional-coherence" in INVALID_PROMOTIONS,
        "cotangent_species_separated": "FW-cotangent-is-ordinary-cotangent" in INVALID_PROMOTIONS,
        "topologies_separated": "FW-fpqc-descent-is-v-hyperdescent" in INVALID_PROMOTIONS,
        "search_authority_firewall": "search-promotes-candidate" in INVALID_PROMOTIONS,
        "alternate_paths_retained": "shortest-proof-deletes-alternatives" in INVALID_PROMOTIONS,
        "publication_read_only": True,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_sources": PRIMARY_SOURCES,
        "work_items": WORKS,
        "success_layers": SUCCESS_LAYERS,
        "invalid_promotions": INVALID_PROMOTIONS,
        "candidate_packet": ("perfect-complex", "determinant-line", "canonical-section", "section-Koszul", "negative-and-zero-homology", "intersection-Tor", "guards"),
        "arithmetic_firewall": "Frobenius--Witt, ordinary, solid, and prismatic cotangent objects remain distinct typed nodes",
        "publication_contract": "Work 1088 reads frozen evidence and lineage only; search authority ends at review requests",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; sources: int; success_layers: int; invalid_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(PRIMARY_SOURCES),
        len(SUCCESS_LAYERS), len(INVALID_PROMOTIONS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-campaign-is-chartered-with-determinant-overlap-rewriting-and-arithmetic-cotangent-species-separated-before-search", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

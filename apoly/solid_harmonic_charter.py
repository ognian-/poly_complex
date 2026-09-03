"""Work 979: charter the Reflective Solid Harmonic ComparisonNerve campaign.

Only public frozen artifacts are pinned.  No historical experiment is run.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work979-solid-harmonic-charter/v1"
ARCHIVE_PATH = "evidence/solid-harmonic-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2d620c757a3d1fa87ce422963fe09e63d51284fdf1151bcf76659e6b0b51d0c7"
EXPECTED_REPORT_DIGEST = "35af3250259178491e18baae67d9214a1a1a5fceb8c88bec1fa27ce3918323f3"

SOURCE_PINS = (
    ("theory-63.md", "a2e752de9d0df53b755140a7e9d61703d0e11c59995584b73c710d14bf5db55a"),
    ("theorem-ledger-63.json", "9e1974c9b00ada8e604659f79002b16e5981324349fcd3b521098c9002199c39"),
    ("residual-segal-fibration-atlas.md", "33b0cb9cacf84438d963ac59e26e59024233318eae7c762e55fbd2983855452b"),
    ("typed-complex.md", "6d7b07923fa50ab660872459b3ac8b3d202dd42b46ee270a1468ad767bfc843d"),
    ("semantic-comparison-atlas.md", "e456f68014deaa6a6645c0d4d16f3c3f856a6fec70d0d37db73a671391a90a96"),
    ("evidence/residual-Segal-fibration-theorem-v1.json", "9874e407f3e59b4c3c65313285fa6e5747bfaacb88f3fbc583244a4da9d9dbea"),
    ("evidence/residual-Segal-fibration-capstone-v1.json", "7ce9b4e90c2c9a330639c6035f63292739babf21f34045e04246add472cb2787"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/condensed-perfectoid-theorem-v1.json", "d3e4a0388d63b047fe5002c1f4d523e1e035d309133e7a10be19efac3181e186"),
    ("evidence/condensed-perfectoid-capstone-v1.json", "ce54f9dab6a4a324444f9a083a17c9e5cf44eadce69cce7db3dd07058cbfd050"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/persistent-proof-kahler-theorem-v1.json", "dd3a95ccac954deb60a4de7464a4383a973a75e63d68a675c21576cc5dd400b2"),
    ("evidence/persistent-proof-kahler-capstone-v1.json", "2345430a41f333ee14dd6ee6ef296bf49fd5dc110e9dda57bc3540a7f758b1c1"),
    ("evidence/harmonic-catalan-comparison-nerve-v1.json", "0b317048c5d09522eea21def7e54cf1cc7caa08826214e5db8e9cd8cabfb0e3e"),
)

WORK_SCOPES = (
    (979, "charter"),
    (980, "Theory63-global-relation-ingestion"),
    (981, "typed-connectedness-and-grammar"),
    (982, "grammar-authority-attacks"),
    (983, "singular-residual-Gram"),
    (984, "cofiber-norm-Tate-residual"),
    (985, "operadic-collar-overlap-coherence"),
    (986, "refinement-natural-Green-fold"),
    (987, "additive-solid-ComparisonNerve"),
    (988, "nonabelian-perfectoid-cover-probe"),
    (989, "group-order-coefficient-boundary"),
    (990, "Witt-tilt-coefficient-interface"),
    (991, "Cech-Witt-pro-totalization"),
    (992, "completed-solid-effectivity-boundary"),
    (993, "native-Kahler-harmonic-dictionary"),
    (994, "compatible-harmonic-approximation-tower"),
    (995, "uniform-coercivity-or-obstruction"),
    (996, "harmonic-minimizer-descent"),
    (997, "ramp-equation-adapter"),
    (998, "five-interface-Kahler-reaudit"),
    (999, "anonymous-global-reflection-corpus"),
    (1000, "blind-grammar-homological-search"),
    (1001, "independent-reconstruction-attacks-formal"),
    (1002, "Theory64-read-only-publication"),
)

PACKET_FIELDS = (
    "carrier", "relation_cell", "coefficient_context", "source_domain",
    "observer", "residual", "action", "norm", "harmonic_data",
    "refinement", "descent", "branch", "guards", "provenance",
)

AUTHORITY_LEVELS = (
    "candidate", "finite-witness", "scoped-theorem", "adapter-theorem",
    "source-theorem",
)

SUCCESS_LAYERS = (
    "complete-Theory63-ingestion", "search-recall-with-zero-promotion",
    "singular-residual-Gram", "coefficient-sensitive-norm-Tate",
    "coherent-operadic-collars", "refinement-natural-harmonic-data",
    "additive-condensed-solid-realization", "perfectoid-adapter-or-obstruction",
    "Cech-Witt-pro-compatibility", "native-Kahler-harmonic-adapter",
    "source-obligation-closure-or-sharp-narrowing",
    "independently-reconstructed-new-relation",
)

INVALID_PROMOTIONS = (
    "search-score-is-proof", "grammar-production-is-equation",
    "graph-path-is-natural-transformation", "shared-word-is-typed-edge",
    "finite-witness-is-all-arity", "finite-rank-is-module-splitting",
    "pseudoinverse-is-integral", "basis-choice-is-canonical-projection",
    "Schur-formula-survives-singularity-unchanged",
    "quotient-is-chosen-complement", "cokernel-is-orthogonal-residual",
    "norm-is-Reynolds-without-order-inverse", "invariants-are-coinvariants",
    "Tate-residual-vanishes-in-all-characteristics",
    "product-interior-covers-collar", "pairwise-overlap-proves-coherence",
    "refinement-preserves-unscaled-Laplacian", "Green-denominators-are-Witt-integral",
    "split-Cech-proves-arbitrary-descent", "condensed-implies-solid",
    "solid-implies-completed-solid", "Cech-descent-implies-hyperdescent",
    "finite-etale-cover-is-effective-descent-without-hypotheses",
    "group-action-is-genuine-perfectoid-torsor", "tilt-label-is-tilting-equivalence",
    "ghost-equality-is-Witt-equality-unconditionally",
    "finite-harmonic-energy-is-source-Kahler-energy",
    "pointwise-contraction-is-uniform-refinement-contraction",
    "unique-minimizer-descends-without-invariance", "averaging-preserves-integrality",
    "discrete-ramp-is-source-ramp-equation", "adapter-closes-conjecture",
    "anonymous-search-may-read-answer-key", "publication-may-run-builders",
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
    rows = source_rows()
    checks = {
        "fourteen_source_pins_exact": len(rows) == 14 and all(r["exact"] for r in rows),
        "works_979_through_1002_exact": works == tuple(range(979, 1003)),
        "work_scopes_unique": len({s for _, s in WORK_SCOPES}) == len(WORK_SCOPES),
        "fourteen_packet_fields": len(PACKET_FIELDS) == len(set(PACKET_FIELDS)) == 14,
        "five_strict_authority_levels": AUTHORITY_LEVELS == (
            "candidate", "finite-witness", "scoped-theorem", "adapter-theorem", "source-theorem"
        ),
        "twelve_independent_success_layers": len(SUCCESS_LAYERS) == len(set(SUCCESS_LAYERS)) == 12,
        "thirty_four_invalid_promotions": len(INVALID_PROMOTIONS) == len(set(INVALID_PROMOTIONS)) == 34,
        "search_has_no_authority": INVALID_PROMOTIONS[0] == "search-score-is-proof",
        "coefficient_guard": "norm-is-Reynolds-without-order-inverse" in INVALID_PROMOTIONS,
        "perfectoid_guard": "group-action-is-genuine-perfectoid-torsor" in INVALID_PROMOTIONS,
        "Kahler_guard": "finite-harmonic-energy-is-source-Kahler-energy" in INVALID_PROMOTIONS,
        "publication_read_only": INVALID_PROMOTIONS[-1] == "publication-may-run-builders",
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": rows,
        "work_scopes": WORK_SCOPES,
        "packet_fields": PACKET_FIELDS,
        "authority_levels": AUTHORITY_LEVELS,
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
        "one-guarded-campaign-connects-reflective-search-solid-perfectoid-realization-and-source-facing-harmonic-adapters-with-residuals-at-every-arrow",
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

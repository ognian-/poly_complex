"""Work 1552: publish Theory 84 and seal the campaign handoff."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1552-admissibility-curvature-capstone/v1"
ARCHIVE_PATH = "evidence/admissibility-curvature-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "09f0297a258dbe5298d292d24fc5d06ec91b23d1418b2aa0689a485ec0270523"
EXPECTED_REPORT_DIGEST = "d30b496436796dcd94ea723bebf9524e8ac7dc98c53c1b0965ef288b22de12b7"
PINS = (
    (
        "evidence/admissibility-curvature-promoted-grammar-v1.json",
        "e6adf582fbd16f81b8613a3a5d279a2000c6dab65db1ddc117d4d2415a573e46",
    ),
    (
        "evidence/admissibility-curvature-promoted-atlas-v1.json",
        "02dbe6ec3426737cf8edfb4360cf1d81d474e67c1e0af89a59cf24b20ee81aac",
    ),
    (
        "evidence/admissibility-curvature-cleanroom-v1.json",
        "e2c682135bde4537db8adaa08eaf0ea6c1a046435e57a895185d313ac9b22045",
    ),
    (
        "evidence/admissibility-curvature-reflection-review-v1.json",
        "50148fdefa26b0036c66e2dab9ba56598452f72c4a84f6b1f246feb7ad8e740f",
    ),
    (
        "evidence/marked-grove-regularity-frontier-v1.json",
        "857b406b7731f90e7accb2e23e7553844ab029bf0a8967399b61c2ee5e83047f",
    ),
    (
        "evidence/painted-actual-family-verdict-v1.json",
        "52e6d61ab19922636b8b0be15e0b5f2e688bdd4dafc877d8bcc41ad235811738",
    ),
)
DOCUMENTS = (
    (
        "theory-84.md",
        "# Theory 84 — Section-curved admissibility and the binary grove frontier",
    ),
    (
        "admissibility-section-curvature-capstone.md",
        "# Admissibility transport and section-curvature campaign capstone",
    ),
    (
        "admissibility-section-curvature-campaign-ledger.md",
        "Status: all 32 Works complete.",
    ),
    (
        "admissibility-section-curvature-campaign.md",
        "Status: complete.",
    ),
    (
        "typed-complex.md",
        "## Theory 84 — section-curved admissibility and the binary grove frontier",
    ),
    (
        "global-relation-complex-roadmap.md",
        "## 37. Feedback from admissibility transport and section curvature",
    ),
    (
        "work-1552.md",
        "# Work 1552 — Theory 84 publishes section-curved admissibility",
    ),
)


def load_sources():
    values = tuple(json.loads((root() / path).read_text()) for path, _ in PINS)
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    return (*values, pins)


def document_receipts():
    return tuple(
        {
            "path": path,
            "sha256": sha256_path(path),
            "required_text": required,
            "present": (root() / path).exists()
            and required in (root() / path).read_text(),
        }
        for path, required in DOCUMENTS
    )


def payload():
    grammar, atlas, cleanroom, reflection, grove, painted, pins = load_sources()
    works = tuple(f"work-{number}.md" for number in range(1521, 1553))
    documents = document_receipts()
    new_productions = tuple(
        row for row in grammar["productions"] if 416 <= int(row["id"][1:]) <= 433
    )
    candidates = tuple(row["proposed"] for row in reflection["new_review_candidates"])
    expected_candidates = (
        "CurvatureAdmissibilityComparisonSquare",
        "GroveStabilitySeparatorTransport",
        "NestedScaleNearKernelRouting",
        "CoefficientValuedHigherCurvature",
    )
    gates = (
        ("contract-source-freeze", 1521, 1523),
        ("section-curvature", 1524, 1526),
        ("admissibility-and-native-instances", 1527, 1534),
        ("marked-grove-frontier", 1535, 1540),
        ("actual-painted-family", 1541, 1546),
        ("dual-obstruction", 1547, 1547),
        ("prospective-reflection", 1548, 1550),
        ("integration-cleanroom-publication", 1551, 1552),
    )
    checks = {
        "six_source_pins_exact": all(pin["exact"] for pin in pins),
        "all_thirty_two_work_files_present": len(works) == 32
        and all((root() / path).exists() for path in works),
        "eight_gates_cover_campaign": len(gates) == 8
        and gates[0][1] == 1521
        and gates[-1][2] == 1552,
        "all_seven_publication_documents_present": len(documents) == 7
        and all(row["present"] for row in documents),
        "grammar_has_four_hundred_thirty_three_productions": len(grammar["productions"])
        == 433,
        "exactly_eighteen_new_proof_backed_productions": len(new_productions) == 18
        and all("proof" in row["status"] for row in new_productions),
        "new_productions_do_not_publish_painted_outputs": not any(
            row["output_sort"] in {"PaintedPrismFiller", "FloerSpectrum"}
            for row in new_productions
        ),
        "atlas_counts_398_879_218_177": (
            len(atlas["nodes"]),
            len(atlas["edges"]),
            len(atlas["higher_cells"]),
            len(atlas["residual_signatures"]),
        )
        == (398, 879, 218, 177),
        "cleanroom_passes_without_failures": cleanroom["passed"]
        == cleanroom["check_count"]
        and cleanroom["failures"] == 0,
        "cleanroom_rejects_twelve_attacks": len(cleanroom["rejected_attacks"]) == 12,
        "reflection_retains_74_paths_in_9_charts": reflection["counts"]["paths"] == 74
        and reflection["counts"]["schemas"] == 9,
        "reflection_promotes_nothing": reflection["counts"]["promotions"] == 0,
        "four_review_candidates_retained_exactly": candidates == expected_candidates
        and all(row["status"] == "review-request-only" for row in reflection["new_review_candidates"]),
        "Fano_frontier_remains_open": grove["live_question"]
        == "can F7 or F7* occur as a minor of a generalized marked-grove matroid?",
        "painted_outputs_all_unauthorized": len(painted["authorization"]) == 5
        and not any(painted["authorization"].values()),
        "all_ten_painted_family_leaves_retained": len(painted["leaf_verdict"]) == 10
        and all(row["full"].startswith("open-") for row in painted["leaf_verdict"]),
        "campaign_marked_complete": "Status: complete."
        in (root() / "admissibility-section-curvature-campaign.md").read_text(),
        "ledger_has_thirty_two_rows": sum(
            1
            for line in (root() / "admissibility-section-curvature-campaign-ledger.md")
            .read_text()
            .splitlines()
            if line.startswith("| 15")
        )
        == 32,
        "historical_work_not_replayed": all(
            source.get("historical_work_replays", 0) == 0
            for source in (grammar, atlas, cleanroom, reflection, grove, painted)
        ),
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "works": works,
            "gates": gates,
            "documents": documents,
            "theory": "Theory 84 -- Section-curved admissibility and the binary grove frontier",
            "global_counts": {
                "nodes": len(atlas["nodes"]),
                "edges": len(atlas["edges"]),
                "higher_cells": len(atlas["higher_cells"]),
                "residuals": len(atlas["residual_signatures"]),
                "productions": len(grammar["productions"]),
                "proof_paths": reflection["counts"]["paths"],
                "schema_charts": reflection["counts"]["schemas"],
            },
            "strongest_results": (
                "nonlinear section curvature with Bianchi gauge and curved coefficient transport",
                "covariant admissibility and contravariant polar transport with cartesian Beck-Chevalley",
                "receiver curvature exactly corrects retained information loss",
                "every matroidal generalized marked grove is binary",
                "regularity HPP and WHPP reduce to the F7 F7* minor frontier",
                "painted endpoint obstructions localize to one five-field family constructor",
                "dual obstructions transport through a guarded nonidentifying interface",
            ),
            "strict_frontiers": (
                "receiver curvature-admissibility comparison square",
                "F7 or F7* generalized marked-grove realization or exclusion",
                "universal painted collared operator and matching family",
                "uniform selected-family coercivity or normalized near-kernel",
                "selected-family nonlinear collar packet",
                "spin domain character and twenty determinant transitions",
                "coefficient-valued higher curvature",
            ),
            "review_only_candidates": candidates,
            "search_contract": "heuristic search exposes and ranks candidates; native proof and fresh reconstruction alone authorize ingestion",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    gates: int
    nodes: int
    edges: int
    higher_cells: int
    residuals: int
    productions: int
    proof_paths: int
    schema_charts: int
    review_only_candidates: int
    painted_outputs_authorized: int
    cleanroom_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    archive = root() / ARCHIVE_PATH
    committed = not check_committed or (archive.exists() and archive.read_bytes() == raw)
    counts = data["global_counts"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["works"]),
            len(data["gates"]),
            counts["nodes"],
            counts["edges"],
            counts["higher_cells"],
            counts["residuals"],
            counts["productions"],
            counts["proof_paths"],
            counts["schema_charts"],
            len(data["review_only_candidates"]),
            0,
            12,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "Theory-84-publishes-section-curved-admissibility-and-the-universal-binary-grove-reduction-while-retaining-the-Fano-painted-and-higher-curvature-frontiers",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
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

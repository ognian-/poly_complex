"""Work 1584: publish Theory 85 and seal the Kähler campaign handoff."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1584-kahler-comparison-nerve-capstone/v1"
ARCHIVE_PATH = "evidence/Kahler-comparison-nerve-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4faae110387c593732598dcec3bf6773599eeec863975b8b5dad94f7c963e040"
EXPECTED_REPORT_DIGEST = "df5b99f498f0bf61715b9bc0f8d41aa341130e451580b376d3c7b876edac1360"
PINS = (
    ("evidence/Kahler-comparison-nerve-promoted-grammar-v1.json", "f026cb6ef827a26253a2b5ff6c9389d785d70498fbe2a66cee48db1a6e001121"),
    ("evidence/Kahler-comparison-nerve-promoted-atlas-v1.json", "17736b544ac441304cf55a4fe785b043ed93236c7e0c6ebaf7d69c27b11880d7"),
    ("evidence/Kahler-Conjecture-5.8-verdict-v1.json", "bd02fb520699ed2e6bcc27c1e67b4f18fec4398c5f17eb1b30aeca03c0836286"),
    ("evidence/Kahler-split-finite-rank-verdict-v1.json", "3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"),
    ("evidence/Kahler-satellite-coupling-verdict-v1.json", "9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"),
    ("evidence/Kahler-zero-dimensional-narrow-slicing-v1.json", "154b475b391a2a2f6e392b8aa7d15e405693e4578b9184b53c82dd269ca2e8fa"),
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("evidence/Kahler-comparison-nerve-reflection-review-v1.json", "455bbf2d29d6eeb1bad239676683e0f1c5dbd17a1fb43002cdbc31278fa9dbc1"),
)
DOCUMENTS = (
    ("theory-85.md", "# Theory 85 — Kähler comparison nerves, harmonic charts, and narrow extensions"),
    ("kahler-comparison-nerve-capstone.md", "# Kähler comparison-nerve and harmonic-descent campaign capstone"),
    ("kahler-comparison-nerve-campaign-ledger.md", "Status: all 32 Works complete."),
    ("kahler-comparison-nerve-campaign.md", "Status: complete."),
    ("typed-complex.md", "## Theory 85 — Kähler comparison nerves and narrow extensions"),
    ("global-relation-complex-roadmap.md", "## 38. Feedback from the Kähler comparison-nerve campaign"),
    ("work-1584.md", "# Work 1584 — Theory 85 publishes the Kähler comparison nerve"),
)


def document_receipts():
    return tuple({
        "path": path,
        "sha256": sha256_path(path),
        "required_text": required,
        "present": (root() / path).exists() and required in (root() / path).read_text(),
    } for path, required in DOCUMENTS)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS)
    grammar, atlas, c58, c710, coupling, slicing, a2, reflection = sources
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    documents = document_receipts()
    works = tuple(f"work-{number}.md" for number in range(1553, 1585))
    new_productions = tuple(
        row for row in grammar["productions"] if 434 <= int(row["id"][1:]) <= 458
    )
    gates = (
        ("charter-source-freeze", 1553, 1555),
        ("presentation-comparison-nerve", 1556, 1559),
        ("moment-star-admissibility", 1560, 1563),
        ("seminorm-completion", 1564, 1567),
        ("Conjecture-5.8", 1568, 1571),
        ("Conjecture-7.10", 1572, 1575),
        ("flow-and-completeness", 1576, 1578),
        ("finite-slicing", 1579, 1581),
        ("reflection-and-integration", 1582, 1583),
        ("publication", 1584, 1584),
    )
    candidates = tuple(row["candidate"] for row in reflection["new_review_candidates"])
    expected_candidates = (
        "off-diagonal-response-jet",
        "A2-narrow-Lagrangian-surgery-cell",
        "harmonic-apartment-change-2-cell",
        "nonlinear-moment-representation-correspondence",
    )
    open_higher = tuple(row for row in atlas["higher_cells"] if row["id"].startswith("kcn-") and row["status"].startswith("open"))
    ledger_rows = sum(
        1 for line in (root() / "kahler-comparison-nerve-campaign-ledger.md").read_text().splitlines()
        if line.startswith("| 15")
    )
    checks = {
        "eight_source_pins_exact": all(row["exact"] for row in pins),
        "all_thirty_two_work_files_present": len(works) == 32 and all((root() / path).exists() for path in works),
        "ten_gates_cover_campaign": len(gates) == 10 and gates[0][1] == 1553 and gates[-1][2] == 1584,
        "all_seven_publication_documents_present": len(documents) == 7 and all(row["present"] for row in documents),
        "ledger_has_thirty_two_rows": ledger_rows == 32,
        "campaign_marked_complete": "Status: complete." in (root() / "kahler-comparison-nerve-campaign.md").read_text(),
        "grammar_has_458_productions": len(grammar["productions"]) == 458,
        "exactly_twenty_five_new_productions": len(new_productions) == 25,
        "every_new_production_proof_or_residual_backed": all(row["status"] in {"proof-backed-certified", "residual-refinement-certified"} for row in new_productions),
        "atlas_counts_429_917_234_191": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (429, 917, 234, 191),
        "C58_seven_bounded_zero_global": c58["bounded_obligations_closed"] == 7 and c58["global_obligations_closed"] == 0,
        "C710_seven_bounded_zero_global": c710["bounded_obligations_closed"] == 7 and c710["global_obligations_closed"] == 0,
        "Q518_five_bounded_zero_global": coupling["satellites"]["question-5.18"]["bounded_closed"] == 5 and coupling["satellites"]["question-5.18"]["global_closed"] == 0,
        "Q624_three_bounded_zero_global": coupling["satellites"]["question-6.24"]["bounded_closed"] == 3 and coupling["satellites"]["question-6.24"]["global_closed"] == 0,
        "C34_seven_source_geometric_zero_global": slicing["source_geometric_obligations_closed"] == 7 and slicing["global_obligations_closed"] == 0,
        "A2_formal_seven_geometric_zero": a2["bounded_formal_obligations_closed"] == 7 and a2["source_geometric_extension_obligations_closed"] == 0,
        "reflection_nine_of_nine_train": reflection["training_verdict"]["achieved"] == 9 and reflection["training_verdict"]["missed"] == 0,
        "reflection_eight_of_nine_holdouts": reflection["holdout_verdict"]["classified_or_localized"] == 8 and reflection["holdout_verdict"]["total"] == 9,
        "reflection_retains_eighteen_paths": reflection["counts"]["paths"] == 18,
        "reflection_promotes_nothing": reflection["counts"]["heuristic_promotions"] == 0,
        "four_review_candidates_exact": candidates == expected_candidates and all(row["status"] == "review-only" for row in reflection["new_review_candidates"]),
        "four_open_higher_frontiers": len(open_higher) == 4,
        "all_global_source_claims_remain_open": all(value == 0 for value in (c58["global_obligations_closed"], c710["global_obligations_closed"], coupling["satellites"]["question-5.18"]["global_closed"], coupling["satellites"]["question-6.24"]["global_closed"], slicing["global_obligations_closed"], a2["global_obligations_closed"])),
        "historical_work_replays_zero": all(source.get("historical_work_replays", 0) == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "works": works,
        "gates": gates,
        "documents": documents,
        "theory": "Theory 85 -- Kahler comparison nerves, harmonic charts, and narrow extensions",
        "global_counts": {
            "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
            "higher_cells": len(atlas["higher_cells"]),
            "residuals": len(atlas["residual_signatures"]),
            "productions": len(grammar["productions"]),
            "proof_paths": reflection["counts"]["paths"],
        },
        "bounded_source_results": (
            "Conjecture 5.8 completion theorem on the five-generator presentation groupoid",
            "Conjecture 7.10 action-groupoid equivalence on every finite fixed split apartment",
            "Question 5.18 strict source-mass decay on the noncommutative Jordan loop",
            "Question 6.24 finite split-polystable harmonic norms over the original field",
            "Conjecture 3.4 on the one-point affine source model",
        ),
        "unified_discoveries": (
            "presentation choice forms a curved comparison nerve through completion",
            "off-diagonal extension data is the shared flow and non-Archimedean frontier",
            "A2 extensions are formally stable but demand geometric narrow-support surgery",
            "relative folds retain metric, null, isotropy, and extension residuals",
        ),
        "strict_frontiers": expected_candidates,
        "search_contract": "heuristic search exposes and ranks routes; direct source-native proof alone authorizes ingestion",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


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
    bounded_source_results: int
    strict_frontiers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    counts = data["global_counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]),
        len(data["gates"]), counts["nodes"], counts["edges"],
        counts["higher_cells"], counts["residuals"], counts["productions"],
        counts["proof_paths"], len(data["bounded_source_results"]),
        len(data["strict_frontiers"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory-85-publishes-five-bounded-Kahler-source-theorems-and-one-connected-comparison-nerve-with-four-global-frontiers-retained",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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

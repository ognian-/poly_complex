"""Work 1612: publish Theory 86 and seal the transverse-extension campaign."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1612-transverse-extension-capstone/v1"
ARCHIVE_PATH = "evidence/transverse-extension-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bfc5a3e516786ea9e28044d967b61ef5298489f5ea8104a6a638bdf472c9dea8"
EXPECTED_REPORT_DIGEST = "7d1ce5b4865948b08172ba1d16b2ceba7ad7cad8baed03c0fd68bceddb9628cc"
PINS = (
    ("evidence/Kahler-off-diagonal-response-verdict-v1.json", "0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/Kahler-harmonic-apartment-verdict-v1.json", "85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"),
    ("evidence/Kahler-A2-narrow-surgery-verdict-v1.json", "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"),
    ("evidence/Kahler-transverse-comparison-packet-v1.json", "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"),
    ("evidence/transverse-extension-reflection-review-v1.json", "6cb314998ce304ddb4d7c4ddea9e252d24732ec005b820dcf416a3e71e84c9e1"),
    ("evidence/transverse-extension-promoted-grammar-v1.json", "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"),
    ("evidence/transverse-extension-promoted-atlas-v1.json", "ba2296510ed02bfacca032ecdaa6afa85fb5fd3813796333fd6fccfe9cda1eea"),
    ("evidence/transverse-extension-independent-reconstruction-v1.json", "3fcc584b10a8acddbc1296d407d55b874294574e4e39f9e8fe5b05d31f14b598"),
    ("work-1611.md", "4ff028a372adb48b486394c5eeef8c771f516532a51c1e65837b591e8db5eba6"),
)
DOCUMENTS = (
    ("theory-86.md", "# Theory 86 — transverse sections, typed responses, and vertical extension folds"),
    ("transverse-extension-capstone.md", "Status: complete."),
    ("transverse-extension-campaign-ledger.md", "Status: all 28 Works complete."),
    ("transverse-extension-campaign.md", "Status: complete."),
    ("typed-complex.md", "## Theory 86 — guarded transverse sections and vertical folds"),
    ("global-relation-complex-roadmap.md", "## 39. Feedback from transverse sections and vertical extension folds"),
    ("work-1612.md", "# Work 1612 — Theory 86 publishes the transverse section theorem"),
)


def document_receipts():
    return tuple({"path": path, "sha256": sha256_path(path), "required_text": required, "present": (root() / path).exists() and required in (root() / path).read_text()} for path, required in DOCUMENTS)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:9])
    offdiag, nonlinear, harmonic, surgery, packet, reflection, grammar, atlas, independent = sources
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    documents = document_receipts()
    works = tuple(f"work-{number}.md" for number in range(1585, 1613))
    gates = (
        ("charter-and-freeze", 1585, 1586),
        ("off-diagonal-response", 1587, 1592),
        ("nonlinear-moment", 1593, 1598),
        ("harmonic-apartment", 1599, 1604),
        ("A2-narrow-extension", 1605, 1608),
        ("comparison-and-reflection", 1609, 1610),
        ("reconstruction-and-publication", 1611, 1612),
    )
    new_productions = tuple(row for row in grammar["productions"] if 459 <= int(row["id"][1:]) <= 488)
    ledger_numbers = tuple(int(match.group(1)) for line in (root() / "transverse-extension-campaign-ledger.md").read_text().splitlines() if (match := re.match(r"\| (\d{4}) \|", line)))
    native_targets = len(offdiag["closed_targets"]) + len(nonlinear["closed_targets"]) + len(harmonic["closed_targets"]) + len(surgery["closed_targets"]) + int(packet["target_X1_closed"])
    global_flags = (
        offdiag["global_source_claims_closed"],
        nonlinear["global_Conjecture_5_8_closed"],
        harmonic["global_Conjecture_7_10_closed"],
        surgery["uncoefficiented_Conjecture_3_4_closed"],
    )
    allowed_statuses = {"proof-backed-certified", "residual-refinement-certified", "obstruction-certified"}
    checks = {
        "ten_source_pins_exact": all(row["exact"] for row in pins),
        "all_twenty_eight_work_files_present": len(works) == 28 and all((root() / path).exists() for path in works),
        "seven_gates_cover_campaign": len(gates) == 7 and gates[0][1] == 1585 and gates[-1][2] == 1612,
        "all_seven_publication_documents_present": len(documents) == 7 and all(row["present"] for row in documents),
        "ledger_has_exact_work_range": ledger_numbers == tuple(range(1585, 1613)),
        "campaign_marked_complete": "Status: complete." in (root() / "transverse-extension-campaign.md").read_text(),
        "twenty_frozen_targets_closed": native_targets == 20 and independent["scope_comparison"]["frozen_targets"] == 20,
        "grammar_has_488_productions": len(grammar["productions"]) == 488,
        "exactly_thirty_new_productions": len(new_productions) == 30,
        "new_productions_proof_residual_or_obstruction_backed": all(row["status"] in allowed_statuses for row in new_productions),
        "atlas_counts_459_965_254_209": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (459, 965, 254, 209),
        "reflection_retains_fifteen_paths": reflection["counts"]["paths"] == 15,
        "reflection_promotes_nothing": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "independent_five_seams": len(independent["reconstructions"]) == 5,
        "independent_no_campaign_helper": not independent["independence"]["campaign_math_helper_imported"],
        "ordinary_transition_jet_rejected": not packet["ordinary_TransitionJet_universal"],
        "all_global_source_claims_open": not any(global_flags),
        "five_global_frontiers_retained": len(atlas["global_frontiers"]) == 5,
        "historical_work_replays_zero": all(source.get("historical_work_replays", 0) == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": works, "gates": gates, "documents": documents,
        "theory": "Theory 86 -- transverse sections, typed responses, and vertical extension folds",
        "global_counts": {"nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]), "higher_cells": len(atlas["higher_cells"]), "residuals": len(atlas["residual_signatures"]), "productions": len(grammar["productions"]), "reflection_paths": reflection["counts"]["paths"]},
        "native_targets_closed": native_targets,
        "bounded_discoveries": (
            "finite same-phase harmonic extension towers over the original valued field",
            "decorated polynomial graph moment and completion correspondence",
            "choice-free finite-rank no-arrow harmonic mean section",
            "fixed-exterior A2 obstruction and Ext-faithful vertical coefficient surgery",
            "connected GuardedSectionResidual comparison with ordinary-jet obstruction",
        ),
        "strict_frontiers": atlas["global_frontiers"],
        "next_intersection": "cross-ratio branching plus coefficient Ext plus stratified response, tested by canonical moment and flow observers",
        "search_contract": "heuristic search retains and ranks; named native proof plus independent reconstruction authorizes promotion",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; gates: int; native_targets: int; nodes: int; edges: int
    higher_cells: int; residuals: int; productions: int; reflection_paths: int
    bounded_discoveries: int; strict_frontiers: int; historical_work_replays: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; counts = data["global_counts"]
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]), len(data["gates"]), data["native_targets_closed"],
        counts["nodes"], counts["edges"], counts["higher_cells"], counts["residuals"], counts["productions"], counts["reflection_paths"],
        len(data["bounded_discoveries"]), len(data["strict_frontiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed),
        "Theory-86-publishes-a-connected-GuardedSectionResidual-theorem-and-Ext-faithful-vertical-fold-with-five-global-frontiers-retained",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

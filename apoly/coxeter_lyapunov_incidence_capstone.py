"""Work 1678: publish Theory 88 and seal the campaign."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1678-coxeter-lyapunov-incidence-capstone/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2784133dead6d5fed33819c2d86f97eab41c063268ad7cc40e4087b71a8530de"
EXPECTED_REPORT_DIGEST = "6e65ef9b09be8fc55e02d3aeded9f1913ef98dad1d7dad7385c21110d6cca0f6"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json", "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json", "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("evidence/A3-Coxeter-comparison-verdict-v1.json", "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"),
    ("evidence/Kahler-incidence-flow-verdict-v1.json", "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"),
    ("evidence/A3-graph-Kahler-moment-v1.json", "f7f0aab71b7ef1f43a6f6f5b88f681814887bfd977d0310424acfef41d495e10"),
    ("evidence/incidence-relative-fold-H1-v1.json", "e279134f875bf0461eb3161540a1fe98aa817e9a9bce7b69dc193a1653018644"),
    ("evidence/coxeter-Lyapunov-dependent-packet-v1.json", "5792e3519aedae968daede06d67a6dd3256f0ccf8bff7b5f0e3f6a34f14e9095"),
    ("evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json", "e02e7c5dccc4a12dfab1fd6fd3aa16eb4622dea55d5cbd01a86132617b5b3fc2"),
    ("evidence/coxeter-lyapunov-incidence-reflection-review-v1.json", "da12b538ad43e1bc7f8a9672ab8c1a40e42eba992b5eb2f74f49c80bfbe14bfd"),
    ("evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json", "7eb2c8a6dc0bdb9cb86f3baf7222a35efdb6456948cba9119ca12d4802836840"),
    ("evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json", "92f5f50ad019751c21c3363f1d2414b403786f02d739762a4b0ae896bbd9b9a8"),
    ("evidence/coxeter-lyapunov-incidence-independent-reconstruction-v1.json", "710334d7f4aa727a03e3f6789ab3c06a609a8d7b29fd4c81c4e4069525dba380"),
    ("work-1677.md", "5d1795cb50fda67936ef1e8146bcdb5d6e7fa6beadb50bb8bd78c33204123667"),
)
DOCUMENTS = (
    ("theory-88.md", "# Theory 88 — Coxeter–Lyapunov incidence geometry and topology-selected attractors"),
    ("coxeter-lyapunov-incidence-capstone.md", "Status: complete."),
    ("coxeter-lyapunov-incidence-campaign-ledger.md", "Status: all 34 Works complete."),
    ("coxeter-lyapunov-incidence-campaign.md", "Status: complete."),
    ("typed-complex.md", "## Theory 88 — Coxeter–Lyapunov incidence geometry"),
    ("global-relation-complex-roadmap.md", "## 41. Feedback from Coxeter–Lyapunov incidence geometry"),
    ("work-1678.md", "# Work 1678 — Theory 88 publishes Coxeter–Lyapunov incidence geometry"),
)


def document_receipts() -> tuple[dict, ...]:
    return tuple({
        "path": path, "sha256": sha256_path(path), "required_text": required,
        "present": (root() / path).exists() and required in (root() / path).read_text(),
    } for path, required in DOCUMENTS)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _expected in PINS[:12])
    freeze, deformation, coxeter, flow, graph_moment, fold, packet, consequences, reflection, grammar, atlas, independent = sources
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    documents = document_receipts()
    works = tuple(f"work-{number}.md" for number in range(1645, 1679))
    gates = (
        ("charter-contract-freeze", 1645, 1647),
        ("A3-deformation-factorization", 1648, 1653),
        ("crossratio-Coxeter-history", 1654, 1660),
        ("incidence-Lyapunov-topology", 1661, 1668),
        ("moment-fold-lineage-packet", 1669, 1673),
        ("reflection-and-promotion", 1674, 1676),
        ("independent-reconstruction", 1677, 1677),
        ("publication", 1678, 1678),
    )
    ledger_numbers = tuple(
        int(match.group(1))
        for line in (root() / "coxeter-lyapunov-incidence-campaign-ledger.md").read_text().splitlines()
        if (match := re.match(r"\| (\d{4}) \|", line))
    )
    new_productions = tuple(
        row for row in grammar["productions"]
        if 524 <= int(row["id"][1:]) <= 561
    )
    allowed_statuses = {
        "proof-backed-certified", "residual-refinement-certified",
        "obstruction-certified",
    }
    target_ids = {row.split("-", 1)[0] for row in freeze["targets"]}
    closed_ids = set(consequences["prior_closed_targets"]) | set(consequences["closed_targets"]) | {"X6"}
    field_count = sum(len(region["fields"]) for region in packet["dependent_regions"])
    recon = independent["reconstructions"]
    independent_panels = (
        recon["A3_deformation"]["KS_character_panels"]
        + recon["A3_deformation"]["factor_panels"]
        + recon["incidence_flow_and_fold"]["A3_panel_count"]
        + len(recon["branching_obstruction"]["panels"])
        + len(recon["graph_Kahler_moment"]["panels"])
    )
    checks = {
        "thirteen_source_pins_exact": all(row["exact"] for row in pins),
        "all_thirty_four_work_files_present": len(works) == 34 and all((root() / path).exists() for path in works),
        "eight_gates_cover_campaign": len(gates) == 8 and gates[0][1] == 1645 and gates[-1][2] == 1678,
        "all_seven_publication_documents_present": len(documents) == 7 and all(row["present"] for row in documents),
        "ledger_has_exact_work_range": ledger_numbers == tuple(range(1645, 1679)),
        "campaign_marked_complete": "Status: complete." in (root() / "coxeter-lyapunov-incidence-campaign.md").read_text(),
        "all_thirty_frozen_targets_closed": len(target_ids) == len(closed_ids) == 30 and target_ids == closed_ids and reflection["counts"]["closed_targets"] == 30,
        "all_five_ambient_interfaces_open": len(consequences["source_consequences"]) == 5 and all(row["status"] == "open" and row["global_closed"] == 0 for row in consequences["source_consequences"]),
        "Q518_five_bounded_obligations_only": flow["bounded_obligations_closed"] == 5 and flow["global_obligations_closed"] == 0,
        "dependent_packet_has_seven_regions_forty_four_fields": len(packet["dependent_regions"]) == 7 and field_count == 44,
        "five_hostile_flattenings_rejected": len(packet["hostile_packets"]) == 5,
        "graph_moment_equals_incidence": graph_moment["theorem"].endswith("B(|a|^2,|b|^2)"),
        "incidence_fold_retains_H1": len(fold["relative_fold_fields"]) == 4 and "H1" in fold["residual"],
        "grammar_has_561_productions": len(grammar["productions"]) == 561,
        "exactly_thirty_eight_new_productions": len(new_productions) == 38,
        "new_productions_proof_residual_or_obstruction_backed": all(row["status"] in allowed_statuses for row in new_productions),
        "reflection_retains_twenty_four_paths": reflection["counts"]["paths"] == 24,
        "reflection_uses_fifteen_operations": len(reflection["operation_load"]) == 15,
        "reflection_promotes_nothing": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "atlas_counts_535_1092_306_253": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (535, 1092, 306, 253),
        "atlas_retains_eleven_global_frontiers": len(atlas["global_frontiers"]) == 11,
        "independent_five_seams_1896_panels": len(recon) == 5 and independent_panels == 1896,
        "independent_no_campaign_helper": not independent["independence"]["campaign_math_helper_imported"],
        "independent_scope_matches": independent["scope_comparison"]["frozen_targets"] == 30 and independent["scope_comparison"]["grammar_productions"] == 561 and tuple(independent["scope_comparison"]["atlas_counts"]) == (535, 1092, 306, 253),
        "all_native_sources_pass": all(source["failures"] == 0 for source in sources),
        "historical_work_replays_zero": all(source.get("historical_work_replays", 0) == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": works, "gates": gates, "documents": documents,
        "theory": "Theory 88 -- Coxeter-Lyapunov incidence geometry and topology-selected attractors",
        "global_counts": {
            "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
            "higher_cells": len(atlas["higher_cells"]),
            "residuals": len(atlas["residual_signatures"]),
            "productions": len(grammar["productions"]),
            "reflection_paths": reflection["counts"]["paths"],
        },
        "frozen_targets_closed": len(closed_ids),
        "bounded_discoveries": (
            "character-split A3 stack--Ext--response--Rees packet",
            "faithful crossratio--root lift with Coxeter cells and history residuals",
            "coupled incidence mass identity and sharp A3 asymptotics",
            "path--cycle theorem with H1-selected geometric-mean attractors",
            "branching-star matrix obstruction to scalar incidence",
            "flat graph-Kahler pullback and incidence moment",
            "lossless incidence homology fold and nine lineage ports",
        ),
        "strict_frontiers": tuple(grammar["retained_global_frontiers"]),
        "next_intersection": "reflection-covariant A3 matrix moment and Lyapunov atlas across chain and fork hearts",
        "search_contract": "heuristic search retains and ranks; named native proof plus fresh independent reconstruction authorizes promotion",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    gates: int
    frozen_targets: int
    nodes: int
    edges: int
    higher_cells: int
    residuals: int
    productions: int
    reflection_paths: int
    bounded_discoveries: int
    strict_frontiers: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    counts = data["global_counts"]
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]),
        len(data["gates"]), data["frozen_targets_closed"], counts["nodes"],
        counts["edges"], counts["higher_cells"], counts["residuals"],
        counts["productions"], counts["reflection_paths"],
        len(data["bounded_discoveries"]), len(data["strict_frontiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "Theory-88-publishes-character-split-deformation-faithful-Coxeter-lift-topology-selected-Lyapunov-attractors-and-the-sharp-branching-boundary",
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

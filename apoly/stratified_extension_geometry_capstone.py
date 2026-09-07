"""Work 1644: publish Theory 87 and seal stratified extension geometry."""
from __future__ import annotations

import argparse
import json
import re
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

IDENTIFIER = "Coh_poly/work1644-stratified-extension-geometry-capstone/v1"
ARCHIVE_PATH = "evidence/stratified-extension-geometry-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3b1f7cf37a84b852d33801b9452ef161f9df432b12db1381c7098554bbd2ca6b"
EXPECTED_REPORT_DIGEST = "151284b22d0c6c6fe27b25a1bf40824f4d564d2dac2b3f37853fe77d4c8abe4c"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"),
    ("evidence/stratified-deformation-comparison-packet-v1.json", "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"),
    ("evidence/stratified-extension-lineage-source-consequences-v1.json", "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"),
    ("evidence/stratified-extension-reflection-review-v1.json", "ac85463ac20d68a6d4f17ee828e389bef152b4481b2ac846b4ad9479c4c4720c"),
    ("evidence/stratified-extension-promoted-grammar-v1.json", "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"),
    ("evidence/stratified-extension-promoted-atlas-v1.json", "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"),
    ("evidence/stratified-extension-independent-reconstruction-v1.json", "1fbc3d12e8c0389c24c807d4a9ab32c5c1d3f35601f61ebd8f9207e85f54570d"),
    ("work-1643.md", "527c3c04ebbd6f5764309c208fe335ececd14a94048d4df8868c9218d8b8e925"),
)
DOCUMENTS = (
    ("theory-87.md", "# Theory 87 — stratified extension geometry and dependent deformation packets"),
    ("stratified-extension-geometry-capstone.md", "Status: complete."),
    ("stratified-extension-geometry-campaign-ledger.md", "Status: all 32 Works complete."),
    ("stratified-extension-geometry-campaign.md", "Status: complete."),
    ("typed-complex.md", "## Theory 87 — stratified extension geometry and dependent deformation packets"),
    ("global-relation-complex-roadmap.md", "## 40. Feedback from stratified extension geometry"),
    ("work-1644.md", "# Work 1644 — Theory 87 publishes stratified extension geometry"),
)


def document_receipts() -> tuple[dict, ...]:
    return tuple({
        "path": path,
        "sha256": sha256_path(path),
        "required_text": required,
        "present": (root() / path).exists() and required in (root() / path).read_text(),
    } for path, required in DOCUMENTS)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:11])
    freeze, a2, branching, metric, flow, packet, consequences, reflection, grammar, atlas, independent = sources
    pins = tuple(
        {"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e}
        for p, e in PINS
    )
    documents = document_receipts()
    works = tuple(f"work-{number}.md" for number in range(1613, 1645))
    gates = (
        ("charter-contract-freeze", 1613, 1615),
        ("universal-A2-deformation", 1616, 1620),
        ("crossratio-nodal-branching", 1621, 1626),
        ("metric-moment-observers", 1627, 1632),
        ("global-tractable-flow", 1633, 1637),
        ("packet-and-consequences", 1638, 1639),
        ("reflection-and-promotion", 1640, 1642),
        ("reconstruction-and-publication", 1643, 1644),
    )
    ledger_numbers = tuple(
        int(match.group(1))
        for line in (root() / "stratified-extension-geometry-campaign-ledger.md").read_text().splitlines()
        if (match := re.match(r"\| (\d{4}) \|", line))
    )
    new_productions = tuple(
        row for row in grammar["productions"]
        if 489 <= int(row["id"][1:]) <= 523
    )
    allowed_statuses = {
        "proof-backed-certified",
        "residual-refinement-certified",
        "obstruction-certified",
    }
    target_ids = tuple(consequences["closed_target_ids"])
    checks = {
        "twelve_source_pins_exact": all(row["exact"] for row in pins),
        "all_thirty_two_work_files_present": len(works) == 32 and all((root() / path).exists() for path in works),
        "eight_gates_cover_campaign": len(gates) == 8 and gates[0][1] == 1613 and gates[-1][2] == 1644,
        "all_seven_publication_documents_present": len(documents) == 7 and all(row["present"] for row in documents),
        "ledger_has_exact_work_range": ledger_numbers == tuple(range(1613, 1645)),
        "campaign_marked_complete": "Status: complete." in (root() / "stratified-extension-geometry-campaign.md").read_text(),
        "twenty_six_frozen_targets_closed": len(freeze["targets"]) == len(target_ids) == 26 and {row.split("-", 1)[0] for row in freeze["targets"]} == set(target_ids),
        "all_five_ambient_interfaces_open": consequences["global_source_claims_closed"] == 0 and all(row["global_status"] == "open" for row in consequences["source_gains"]),
        "dependent_packet_has_twenty_fields": len(packet["fields"]) == 20,
        "rank_one_universality_rejected": packet["universality"] == {"dependent_schema_extensible": True, "rank_one_bridge_universal": False},
        "four_native_verdicts_cover_twenty_three_targets": sum(len(source["closed_targets"]) for source in (a2, branching, metric, flow)) == 23,
        "grammar_has_523_productions": len(grammar["productions"]) == 523,
        "exactly_thirty_five_new_productions": len(new_productions) == 35,
        "new_productions_proof_residual_or_obstruction_backed": all(row["status"] in allowed_statuses for row in new_productions),
        "reflection_retains_twenty_one_paths": reflection["counts"]["paths"] == 21,
        "reflection_promotes_nothing": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "atlas_counts_495_1023_278_229": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (495, 1023, 278, 229),
        "atlas_retains_seven_global_frontiers": len(atlas["global_frontiers"]) == 7,
        "independent_five_seams": len(independent["reconstructions"]) == 5,
        "independent_no_campaign_helper": not independent["independence"]["campaign_math_helper_imported"],
        "independent_scope_matches": independent["scope_comparison"]["frozen_targets"] == 26 and independent["scope_comparison"]["grammar_productions"] == 523 and tuple(independent["scope_comparison"]["atlas_counts"]) == (495, 1023, 278, 229),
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
        "theory": "Theory 87 -- stratified extension geometry and dependent deformation packets",
        "global_counts": {
            "nodes": len(atlas["nodes"]),
            "edges": len(atlas["edges"]),
            "higher_cells": len(atlas["higher_cells"]),
            "residuals": len(atlas["residual_signatures"]),
            "productions": len(grammar["productions"]),
            "reflection_paths": reflection["counts"]["paths"],
        },
        "frozen_targets_closed": len(target_ids),
        "bounded_discoveries": (
            "equivariant universal-A2 normal--Ext--Rees bridge",
            "ordered M04 nodal-extension atlas with torsor and logarithmic residual",
            "conical nodal metric and typed moment visibility ladder",
            "nested factorization--ETP--EML--fold comparison with multi-rank",
            "global finite orthogonal Jordan Lyapunov cone with sharp asymptotics",
            "dependent packet plus rank-one universality obstruction",
        ),
        "strict_frontiers": tuple(grammar["retained_global_frontiers"]),
        "next_intersection": "A3 shared-vertex deformation, derived orientation Cech coherence, and coupled source-mass Lyapunov geometry",
        "search_contract": "heuristic search retains and ranks; named native proof plus independent reconstruction authorizes promotion",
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
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        len(data["works"]),
        len(data["gates"]),
        data["frozen_targets_closed"],
        counts["nodes"],
        counts["edges"],
        counts["higher_cells"],
        counts["residuals"],
        counts["productions"],
        counts["reflection_paths"],
        len(data["bounded_discoveries"]),
        len(data["strict_frontiers"]),
        0,
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "Theory-87-publishes-a-realization-specific-stratified-deformation-comparison-global-product-flow-and-sharp-nonuniversality-boundary",
        "",
    ))


def main(argv: list[str] | None = None) -> None:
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

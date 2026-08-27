#!/usr/bin/env python3
"""Experiment 184: Work-169 route-cell charter release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp184 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {relative}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


work = load_module("work169_gate_production", "apoly/route_cell_charter.py")
review = load_module(
    "work169_gate_review", "apoly/route_cell_charter_review.py",
)

EXPECTED_HASHES = {
    "apoly/route_cell_charter.py":
        "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f",
    "apoly/route_cell_charter_review.py":
        "d2b0b7c5f3dbfbd8279c252c22f161dd2b7d6faa5b64b53592c34b57dfbafed9",
    "route-cell-geometry.md":
        "2f22552110f90abbed9d2d9f3e474b0f0cc6718d2021dc3c583b4c446b169675",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(completed.stderr.strip())
    return completed.stdout.strip()


section("A. Frozen Work-169 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production report verifies",
      work.verify_work169_route_cell_charter_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work169-route-cell-charter/v1")
check("A digest is frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "662a399b9ebd3da52c53a8a32778c42d8641f0a08d531cada230dbd08a6daa34")
check("A two primary probes are retained", report.primary_sector_count == 2)
check("A four controls are retained", report.control_count == 4)
check("A governing rule is exact", report.governing_rule
      == "freeze evidence, not ontology")
check("A report document exists", (ROOT / "work-169.md").is_file())


section("B. Proportional predecessor evidence")

check("B nine source cuts are pinned", len(report.source_pins) == 9)
check("B source works are exact", tuple(row.work for row in report.source_pins)
      == (136, 138, 141, 144, 159, 160, 165, 166, 168))
check("B source paths are unique", len({row.path for row in report.source_pins}) == 9)
check("B all source hashes match", all(
      file_sha(row.path) == row.sha256 for row in report.source_pins))
check("B report identifiers are unique", len({
      row.report_identifier for row in report.source_pins}) == 9)
check("B all report digests are SHA-256", all(
      len(row.report_digest) == 64 for row in report.source_pins))
check("B every source role is explicit", all(row.role for row in report.source_pins))
check("B Work 168 is the immediate synthesis pin",
      report.source_pins[-1].report_identifier
      == "Coh_poly/work168-faithful-core-fiber-synthesis/v1")
check(
    "B HEAD descends from the Work-168 campaign root",
    git(
        "merge-base", "--is-ancestor",
        "47ef13b31c3458051db199277f734f57cbd699b7", "HEAD",
    ) == "",
)


section("C. Two typed primary sectors")

probes = {row.sector: row for row in report.primary_probes}
check("C every primary sector occurs once", Counter(
      row.sector for row in report.primary_probes)
      == Counter({sector: 1 for sector in work.Sector}))
factor = probes[work.Sector.FACTOR]
occurrence = probes[work.Sector.OCCURRENCE]
check("C factor axis bound is four", factor.axis_count_bound == 4)
check("C occurrence axis bound is three", occurrence.axis_count_bound == 3)
check("C factor release names the indexed corrected map",
      factor.semantic_release.startswith("q_fresh^D_N"))
check("C occurrence axes are pending identifications",
      "pending independent" in occurrence.axis_type)
check("C factor state cell is calibration only",
      factor.state_cell_state is work.EvidenceState.CALIBRATION_ONLY)
check("C occurrence state cells are literal",
      occurrence.state_cell_state is work.EvidenceState.PRESENT)
check("C factor symbolic family already exists",
      factor.symbolic_index_state is work.EvidenceState.PRESENT)
check("C occurrence symbolic lift is unbuilt",
      occurrence.symbolic_index_state is work.EvidenceState.UNBUILT)
check("C source joint prerequisites are typed",
      factor.source_joint_witness_state is work.EvidenceState.CALIBRATION_ONLY
      and occurrence.source_joint_witness_state is work.EvidenceState.PRESENT)
check("C one target sector has literal state cells",
      report.literal_target_state_fixture_count == 1)
check("C one adjacent Q4 calibration is retained",
      report.adjacent_calibration_count == 1)


section("D. Exact chain and torsion boundary")

check("D factor calibration ranks are exact",
      factor.chain_snapshots[0].chain_ranks == (16, 32, 24, 8, 1))
check("D factor calibration is contractible",
      factor.chain_snapshots[0].homology == ("Z", "0", "0", "0", "0"))
check("D factor calibration is not literal target",
      not factor.chain_snapshots[0].literal_for_target_sector)
check("D four partition snapshots are retained",
      len(occurrence.chain_snapshots) == 4)
check("D partition ranks are exact", tuple(
      row.chain_ranks for row in occurrence.chain_snapshots)
      == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16)))
check("D P3 free H2 is retained",
      occurrence.chain_snapshots[2].homology == ("Z", "0", "Z"))
p4 = occurrence.chain_snapshots[3]
check("D P4 torsion is exact", p4.homology == ("Z", "0", "Z/2", "0"))
check("D exactly one torsion target is named",
      report.known_p4_torsion_target_count == 1)
check("D P4 maximum dimension is three", p4.max_dimension == 3)


section("E. Load-bearing controls")

controls = {row.kind: row for row in report.control_probes}
check("E every control kind occurs once", Counter(
      row.kind for row in report.control_probes)
      == Counter({kind: 1 for kind in work.ControlKind}))
checker = dict(controls[work.ControlKind.PAIRWISE_NOT_JOINT].exact_counts)
check("E checkerboard pair support is twelve", checker["pair_support"] == 12)
check("E checkerboard triple support is four", checker["triple_support_per_ensemble"] == 4)
noncube = dict(controls[work.ControlKind.NONCUBICAL_FLAG].exact_counts)
check("E Work44 retains 83 native two-cells", noncube["native_2_cells"] == 83)
check("E Work44 has only 35 literal squares", noncube["literal_squares"] == 35)
check("E Work44 retains 48 noncubical cells", noncube["noncubical_2_cells"] == 48)
check("E Work44 retains one flag without cube",
      noncube["forward_three_flags_without_cube"] == 1)
coupled = dict(controls[work.ControlKind.COUPLED_AXES].exact_counts)
check("E coupled subsets collide", (coupled["candidate_subsets"],
      coupled["distinct_outcomes"]) == (8, 5))
check("E coupled triple supplies no three-cell", coupled["admitted_3_cells"] == 0)
check("E coupled control has H1 rank two", coupled["H1_rank"] == 2)
chain = dict(controls[work.ControlKind.CHAIN_OBSTRUCTION].exact_counts)
check("E every colored arrow splits degreewise",
      chain["degreewise_split_arrows"] == 3)
check("E only one colored arrow splits as chains", chain["chain_split_arrows"] == 1)
check("E two arrows retain order-two obstruction",
      chain["chain_obstructed_arrows"] == 2
      and chain["obstruction_order"] == 2)


section("F. Unbuilt construction boundary")

future = tuple(
    state
    for probe in report.primary_probes
    for state in (
        probe.route_occurrence_state, probe.endpoint_release_state,
        probe.permutation_route_state, probe.formal_cech_state,
        probe.witnessed_comparison_state, probe.permutohedron_state,
        probe.staircase_state, probe.chain_bridge_state,
        probe.metric_bridge_state,
    )
)
check("F every route-era field is unbuilt", all(
      state is work.EvidenceState.UNBUILT for state in future))
check("F no route enumeration is complete",
      report.completed_route_enumeration_count == 0)
check("F no endpoint release is complete",
      report.completed_endpoint_release_count == 0)
check("F no route comparison cell is supplied",
      report.supplied_route_comparison_cell_count == 0)
check("F no permutohedron is complete", report.completed_permutohedron_count == 0)
check("F no staircase subdivision is complete", report.completed_staircase_count == 0)
check("F no chain bridge is complete", report.completed_chain_bridge_count == 0)
check("F no metric bridge is complete", report.completed_metric_bridge_count == 0)
check("F no indexed route family is complete", report.completed_indexed_route_count == 0)
check("F no cross-lineage adapter is complete",
      report.completed_cross_lineage_adapter_count == 0)
check("F predecessor full replay count is zero",
      report.predecessor_full_replay_count == 0)
check("F every primary names missing obligations", all(
      row.missing_obligations for row in report.primary_probes))
check("F priority reaches Work 180", report.priority_order == tuple(range(170, 181)))


section("G. Token and nonpromotion boundary")

check("G occurrence tokens must remain distinct",
      "remain distinct" in report.token_policy)
check("G candidate corpus is not complete", not report.candidate_corpus_complete)
check("G no path fibration is claimed", not report.global_path_fibration_claimed)
check("G no Cech/state identity is claimed", not report.cech_state_identification_claimed)
check("G no route-cell ontology is claimed",
      not report.global_route_cell_ontology_claimed)
check("G twelve nonclaims are executable", len(report.nonclaims) == 12)
check("G q factorial remains unproved", any(
      "q!" in row and "not yet" in row for row in report.nonclaims))
check("G P4 transport remains unproved", any(
      "P4 torsion" in row and "not yet" in row for row in report.nonclaims))
check("G formal Cech remains separate", any(
      "Cech" in row and "state complex" in row for row in report.nonclaims))


section("H. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean reconstruction verifies", review.verify_clean_room_review(clean))
check("H clean phase did not import production", not clean.production_imported)
check("H clean digest is frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("H combined review verifies", review.verify_work169_independent_review(combined))
check("H all twenty public comparisons agree", len(
      combined.public.comparison_rows) == 20
      and all(value for _label, value in combined.public.comparison_rows))
check("H all ten production attacks replay", len(
      combined.public.production_attack_rows) == 10
      and all(value for _label, value in combined.public.production_attack_rows))
check("H public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_DIGEST)
check("H combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST)
check("H clean source pins are exact", all(row.exact for row in clean.pins))
check("H clean review reports zero global claims", clean.global_claim_count == 0)


section("I. Charter and no-replay anchors")

charter = (ROOT / "route-cell-geometry.md").read_text()
production_source = (ROOT / "apoly/route_cell_charter.py").read_text()
check("I charter states the research question", "## 1. Research question" in charter)
check("I charter states the governing rule", "Freeze evidence, not ontology" in charter)
check("I charter names factor sector", "## 4. Primary sector A" in charter)
check("I charter names occurrence sector", "## 5. Primary sector B" in charter)
check("I charter names route simplices", "## 6. Route simplices" in charter)
check("I charter separates formal Cech", "## 7. Formal Čech versus witnessed" in charter)
check("I charter retains four controls", all(text in charter for text in (
      "Pairwise does not imply joint", "Native cells need not be cubes",
      "Named axes may be coupled", "Degreewise choices need not form")))
check("I charter routes through Work 180", "**Work 180:**" in charter)
check("I charter has promotion gates", "## 10. Promotion gates" in charter)
check("I charter has positive and negative paths", "## 11. Success and failure paths" in charter)
check("I charter records zero boundary", "completed route enumerations" in charter)
check("I charter retains nonclaims", "## 13. Retained nonclaims" in charter)
check("I production imports no predecessor module", "import apoly." not in production_source)
check("I production executes no subprocess", "subprocess" not in production_source)
check("I Work-169 report exists", (ROOT / "work-169.md").is_file())


section("J. Focused mutation rejection")

for label, rejected in work.focused_attacks(report):
    attack(f"J production rejects {label}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"J review rejects {label}", rejected)
attack("J rejects corrupted report seal",
       not work.verify_work169_route_cell_charter_report(
           replace(report, digest="0" * 64), verify_source_pins=False))


section("K. Release summary")

check("K all focused attacks were rejected", ATTACK_PASS == 18, ATTACK_PASS)
check("K no check failed before summary", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)

#!/usr/bin/env python3
"""Experiment 207: Work-192 read-only synthesis release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp207 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import semantic_state_geometry_synthesis as cap


EXPECTED_HASHES = {
    "apoly/semantic_state_geometry_synthesis.py":
        "8e549002365a0e68903faf8dbe1536c011867ec23f42d9f2e8ce1c4180bbef7a",
    "theory-9.md":
        "a47ad4ab37652a0e6ec2fa013f9c9ef2a4ede4e7945ae94b4f46e59c6c38624b",
    "theorem-ledger-9.json":
        "4245d320e29f3d25f1e606b1f15d0c0aba54326c0cbca0a57530a2df9ba606fe",
    "theory-10.md":
        "581ddcf784a87011edd1aeaf1932fe76d0e0f709950281615778f2fae5d35653",
    "theorem-ledger-10.json":
        "d8c6335474474199482bd019ede18170733177ae4639696954298912e25785b8",
    "route-cell-geometry.md":
        "52ce3553f917f793f4736651862d95daa8f6103b5dcbe58ff18a90723e697059",
    "typed-complex.md":
        "1c03dea683e3f161949f2dcde0b1a5afed00c150e8e1885e6190c3a80e0d4135",
    "operation-fold-geometry.md":
        "083f8876d655c159704c0b956104a1c4ceee39f475eb75dc3c0d7326aa34ce80",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print("\n" + title + "\n" + "-" * len(title))


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git_output(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments),
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode:
        return ""
    return completed.stdout.strip()


section("A. Frozen synthesis cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check("A hash " + relative, bool(expected) and actual == expected, actual)
report = cap.self_check()
check(
    "A report verifies",
    cap.verify_work192_semantic_state_geometry_synthesis_report(report),
)
check("A identifier exact", report.identifier == cap.WORK192_IDENTIFIER)
check("A digest frozen", report.digest == cap.EXPECTED_REPORT_DIGEST)
check("A Work-192 surface exists", (ROOT / "work-192.md").is_file())
check(
    "A HEAD descends from Work 191",
    git_output("merge-base", "57aac18", "HEAD")
    == "57aac187418271dcc73b8d654246fb9fd5d5c096",
)


section("B. Eleven frozen predecessor works")
check(
    "B exact Work vector",
    tuple(pin.work for pin in report.work_pins) == tuple(range(181, 192)),
)
check("B eleven release gates", report.release_gate_count == 11)
check("B one independent reconstruction", report.independent_review_count == 1)
check("B one formal module", report.formal_module_count == 1)
check("B eleven frozen work reports", report.frozen_work_report_count == 11)
check("B linear lineage", report.linear_commit_lineage)
check("B exact subjects", report.commit_subjects_exact)
for pin in report.work_pins:
    check(
        "B Work " + str(pin.work) + " source",
        file_sha(pin.source_path) == pin.source_sha256,
    )
    check(
        "B Work " + str(pin.work) + " gate",
        file_sha(pin.release_gate_path) == pin.release_gate_sha256,
    )
    check(
        "B Work " + str(pin.work) + " report",
        file_sha(pin.work_report_path) == pin.work_report_sha256,
    )
    if pin.review_path is not None:
        check(
            "B Work " + str(pin.work) + " review",
            file_sha(pin.review_path) == pin.review_sha256,
        )
    if pin.formal_path is not None:
        check(
            "B Work " + str(pin.work) + " formal",
            file_sha(pin.formal_path) == pin.formal_sha256,
        )


section("C. Immutable predecessor and additive integration")
check("C Theory/Ledger 9 immutable", report.predecessor_surfaces_immutable)
check("C successor surfaces frozen", report.successor_surfaces_frozen)
check("C three additive prefixes", report.additive_integration_verified)
for pin in report.integration_prefix_pins:
    check(
        "C additive prefix " + pin.path,
        cap._integration_prefix_valid(pin),
    )
check(
    "C no immutable predecessor diff",
    not {
        "theory-9.md",
        "theorem-ledger-9.json",
    } & set(git_output("diff", "--name-only", "57aac18").splitlines()),
)


section("D. Theorem Ledger 10")
ledger = report.ledger_summary
payload = json.loads((ROOT / "theorem-ledger-10.json").read_text())
check("D ledger seal", cap._seal_valid(ledger, cap.LedgerSummary))
check(
    "D schema and campaign",
    (
        ledger.schema_version,
        ledger.updated_after_work,
        ledger.campaign,
    ) == (
        10,
        192,
        "semantic-state-directed-comparison-geometry/v1",
    ),
)
check("D eighteen records", ledger.record_count == len(payload["records"]) == 18)
check(
    "D status histogram",
    ledger.status_counts
    == (("computed", 2), ("definition", 2), ("proved", 9), ("refuted", 5)),
)
check("D unique identifiers", ledger.unique_identifiers)
check("D statuses valid", ledger.statuses_valid)
check("D dependencies resolved", ledger.dependencies_resolved)
check("D artifacts present", ledger.artifact_paths_present)
check("D report constants match", ledger.evidence_constants_match)
check("D predecessor pins match", ledger.predecessor_hashes_match)
check("D predecessor mutation forbidden", not ledger.predecessor_mutation_permitted)
check("D successor names Theory 10", ledger.successor_theory == "theory-10.md")
check("D synthesis record present", ledger.synthesis_record_present)
check(
    "D work histogram",
    Counter(row["work"] for row in payload["records"])
    == Counter({
        181: 1,
        182: 2,
        183: 1,
        184: 2,
        185: 1,
        186: 2,
        187: 1,
        188: 1,
        189: 3,
        190: 1,
        191: 2,
        192: 1,
    }),
)


section("E. Theory 10")
theory = report.theory_summary
source = (ROOT / "theory-10.md").read_text()
check("E theory seal", cap._seal_valid(theory, cap.TheorySummary))
check("E fifteen required fragments", len(theory.required_fragments) == 15)
check("E no missing fragment", theory.required_fragment_failures == 0)
check("E 39 ordered equations", theory.equation_tags_complete)
check("E 24 retained nonclaims", theory.retained_nonclaim_count == 24)
check("E no complete global theory claim", not theory.complete_global_theory_claimed)
check("E interaction gap named", theory.interaction_gap_named)
check("E successor campaign named", theory.successor_campaign_named)
check("E governing rule", "Freeze evidence, not ontology" in source)


section("F. Semantic and categorical campaign result")
check("F two literal semantic sectors", report.semantic_sector_count == 2)
check("F eleven shared hypotheses", report.shared_hypothesis_count == 11)
check("F four promotions", report.promoted_claim_count == 4)
check("F eight retained specializations", report.retained_specialization_count == 8)
check("F twelve adversarial boundaries", report.adversarial_boundary_count == 12)
check(
    "F semantic/proof cell separation",
    (
        report.semantic_comparison_cell_count,
        report.proof_comparison_cell_count,
    ) == (25, 1),
)
check("F four claim names", len(report.promoted_claims) == 4)


section("G. Directed non-Boolean geometry")
check("G 83 native faces", report.native_face_count == 83)
check("G selected cell 23", report.selected_native_cell == 23)
check("G signed boundary", report.selected_boundary == (27, 45, -29))
check("G native local ranks", report.local_native_chain_ranks == (3, 3, 1))
check(
    "G subdivided local ranks",
    report.local_subdivided_chain_ranks == (4, 6, 3),
)
check("G full native ranks", report.full_native_chain_ranks == (50, 111, 83))
check(
    "G full subdivided ranks",
    report.full_subdivided_chain_ranks == (51, 114, 85),
)
check("G full homology", report.full_homology_free_ranks == (1, 0, 21))
check("G H2 map unimodular", report.h2_unimodular)
check("G center link circle", (
    report.center_link_f_vector,
    report.center_link_homology_free_ranks,
) == ((3, 3), (1, 1)))


section("H. Metric, Hodge, and symbolic boundaries")
check("H metric fork", report.metric_curvatures == ("0", "pi"))
check("H native Hodge traces", report.native_hodge_traces == (222, 479, 257))
check(
    "H subdivided Hodge traces",
    report.subdivided_hodge_traces == (228, 491, 263),
)
check("H stable Hodge nullities", report.hodge_nullities == (1, 0, 21))
check("H symbolic trillion", report.symbolic_family_size == 10**12)
check("H three observations", report.observed_index_count == 3)
check("H no ambient enumeration", report.ambient_enumeration_count == 0)


section("I. Read-only capstone boundary")
check("I no builder calls", report.predecessor_report_builder_call_count == 0)
check("I no predecessor replay", report.predecessor_experiment_replay_count == 0)
check("I prospective record", report.prospective_global_record_defined)
check("I no global ontology", not report.global_ontology_claimed)
check("I clean handoff required", report.final_clean_worktree_required)
check(
    "I next campaign exact",
    report.next_campaign
    == "interacting semantic carrier with one branch-aware representation comparison",
)
check("I twelve retained nonclaims", len(report.retained_nonclaims) == 12)


section("J. Adversarial closure")
for index, rejected in enumerate(cap.focused_attacks(report), 1):
    attack("J capstone mutation " + str(index), rejected)
attack(
    "J forged theory hash rejected",
    not cap.verify_work192_semantic_state_geometry_synthesis_report(
        cap._seal(replace(
            report,
            theory_summary=cap._seal(replace(
                report.theory_summary,
                sha256="0" * 64,
            )),
        ))
    ),
)
attack(
    "J forged predecessor pin rejected",
    not cap.verify_work192_semantic_state_geometry_synthesis_report(
        cap._seal(replace(
            report,
            document_pins=(
                replace(report.document_pins[0], sha256="0" * 64),
            ) + report.document_pins[1:],
        ))
    ),
)


section("K. Exact Work-192 scope")
work_surface = (ROOT / "work-192.md").read_text()
for heading in (
    "## 1. Outcome",
    "## 3. Guarded semantic-state theorem",
    "## 5. Native directed geometry",
    "## 8. Global-theory consequence",
    "## 10. Next discovery campaign",
    "## 11. Retained nonclaims",
):
    check("K surface " + heading, heading in work_surface)
changed = set(git_output("diff", "--name-only", "57aac18").splitlines())
changed.update(
    git_output("ls-files", "--others", "--exclude-standard").splitlines()
)
expected_changed = {
    "apoly/semantic_state_geometry_synthesis.py",
    "experiments/exp207_semantic_state_geometry_synthesis.py",
    "operation-fold-geometry.md",
    "route-cell-geometry.md",
    "theorem-ledger-10.json",
    "theory-10.md",
    "typed-complex.md",
    "work-192.md",
}
check(
    "K exact change scope",
    changed == expected_changed,
    sorted(changed ^ expected_changed),
)
check(
    "K immutable files absent",
    not {"theory-9.md", "theorem-ledger-9.json"} & changed,
)
check("K eighteen attacks rejected", ATTACK_PASS == 18, ATTACK_PASS)
check("K no earlier failure", FAIL == 0, FAIL)


print(
    "\nResult: "
    + str(PASS)
    + " passed, "
    + str(FAIL)
    + " failed; "
    + str(ATTACK_PASS)
    + " attacks rejected"
)
if FAIL:
    raise SystemExit(1)

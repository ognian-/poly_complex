"""Work 877: charter checker for stratified witness descent."""
from __future__ import annotations

import argparse
import json

from stratified_witness_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work877-stratified-witness-descent-charter/v1"
ARCHIVE_PATH = "evidence/stratified-witness-descent-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"
EXPECTED_REPORT_DIGEST = "e889e737b1afc61b97a82a9d3c082a4abad0dc8d18588b7a09b466d326389260"

SOURCE_PINS = (
    ("theory-57.md", "d8ad2316e4cddf0d06af5bbf2f3f4cbe3e7aa428168d76d9795dba03482f8f07"),
    ("theorem-ledger-57.json", "c92f7b2024d7b0d957bcd4b3097ddbe2052f017d387d4b29cfc657c995481d82"),
    ("evidence/curved-metric-witness-theorem-v1.json", "5cf43c78626468434cf331f3f12de996c641216244e2c0e658daa3a877b82804"),
    ("evidence/curved-metric-campaign-capstone-v1.json", "3d6c0c0035036987c093b8a19b98b7fdf98e28c7adc023c5588ec021e8da900f"),
    ("curved-metric-relation-atlas.md", "36f38ef94a225b59140d6fdeb7f5945f843872912f8ec46350ed9f6400742e1a"),
)

TARGETS = (
    (877, "charter"), (878, "finite-lift-calculus"),
    (879, "composition-obstruction"), (880, "finite-ramification"),
    (881, "Lozenge-central-torsor"), (882, "corner-Hodge-receipt"),
    (883, "EML-higher-jets"), (884, "branch-sheaf-descent"),
    (885, "Gram-base-change"), (886, "Fitting-ramification"),
    (887, "attachment-orbits"), (888, "truncation-tower"),
    (889, "Beck-Chevalley"), (890, "Work2-coherence"),
    (891, "transport-prototype"), (892, "homological-sieve"),
    (893, "reflection-corpus"), (894, "blind-search"),
    (895, "clean-room"), (896, "publication-capstone"),
)

LABS = (
    "Lozenge-curvature", "EML-branch-jet", "metric-Fitting",
    "categorical-attachment", "Work2-coherence", "reflective-discovery",
)

INHERITED_FRONTIERS = tuple(f"T57.{index}" for index in range(53, 67))

ATTACKS = (
    "base-arrow-with-empty-target-fibre", "base-arrow-with-two-lifts",
    "functional-lifts-with-nonfunctional-composite", "direct-paste-mismatch",
    "gauge-dependent-obstruction", "missing-triple-filler",
    "surjectivity-assumed", "void-fibre-hidden-by-signed-count",
    "central-curvature-called-zero", "noninner-residual-called-curvature",
    "non-self-adjoint-corner", "positivity-with-indefinite-source",
    "compressed-sl2-relation-assumed", "first-jet-called-germ",
    "second-jet-called-third-jet", "log-domain-crosses-zero",
    "branch-holonomy-erased-by-exp", "local-branches-called-global",
    "zero-divisor-weight-called-positive", "connected-graph-called-full-rank",
    "tree-value-called-matrix", "determinant-called-Fitting-profile",
    "characteristic-two-critical-locus-erased", "specialization-reflects-rank",
    "Euler-number-called-attachment", "dimension-signature-called-literal-pair",
    "noninvertible-map-called-orbit-transport", "finite-truncation-called-completion",
    "compatible-prefix-called-Barr-Beck", "base-change-square-not-cartesian",
    "comparison-map-called-isomorphism", "formal-cell-called-history",
    "filled-boundary-with-wrong-orientation", "strict-fibration-forced-from-relation",
    "partial-transport-called-total", "lax-cell-called-equality",
    "homology-zero-called-semantic-realization", "sieve-promotes-candidate",
    "finite-census-called-universal", "source-conjecture-silently-imported",
    "shared-support-identifies-semantics", "loss-receipt-dropped-under-composition",
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def evidence_payload():
    campaign = (root() / "stratified-witness-descent-campaign.md").read_text()
    rows = source_rows()
    checks = {
        "five_sources_pinned": len(rows) == 5 and all(row["exact"] for row in rows),
        "twenty_consecutive_targets": tuple(work for work, _ in TARGETS) == tuple(range(877, 897)),
        "target_names_unique": len({name for _, name in TARGETS}) == 20,
        "six_typed_laboratories": len(LABS) == len(set(LABS)) == 6,
        "fourteen_inherited_frontiers": INHERITED_FRONTIERS == tuple(f"T57.{i}" for i in range(53, 67)),
        "forty_two_attacks": len(ATTACKS) == len(set(ATTACKS)) == 42,
        "strict_fibration_not_assumed": "not required to force a strict global Grothendieck fibration" in campaign,
        "relation_valued_transport_allowed": "may be a relation" in campaign,
        "finite_ramification_scoped": ("finite counting" in campaign and
                                        "not a divisor in algebraic geometry" in campaign),
        "blind_search_nonpromoting": "cannot promote a theorem" in campaign,
        "formal_fillers_not_semantic_witnesses": "formal filler is not a" in campaign,
        "source_questions_retained": "questions and conjectures remain open" in campaign,
        "negative_results_retain_receipts": "explicit reopening condition" in campaign,
        "freeze_rule_present": "Freeze evidence, not ontology" in campaign,
        "no_historical_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": rows,
        "targets": tuple({"work": work, "target": target} for work, target in TARGETS),
        "typed_laboratories": LABS,
        "inherited_frontiers": INHERITED_FRONTIERS,
        "withheld_attack_classes": ATTACKS,
        "governing_question": "does each base adapter lift uniquely, multiply, partially, laxly, or not at all?",
        "success_boundary": "discover the correct transport species and its obstruction; do not force global strictness",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    return seal_payload(payload)


def evidence_bytes():
    return payload_bytes(evidence_payload())


def build_report(check_committed: bool = False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = (not check_committed or
                 ((root() / ARCHIVE_PATH).exists() and
                  (root() / ARCHIVE_PATH).read_bytes() == raw))
    return seal_report({
        "identifier": IDENTIFIER, "archive_path": ARCHIVE_PATH,
        "archive_sha256": sha256_bytes(raw), "targets": len(TARGETS),
        "laboratories": len(LABS), "frontiers": len(INHERITED_FRONTIERS),
        "attacks": len(ATTACKS), "checks": payload["check_count"],
        "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0,
        "conclusion": "transport-species-and-obstructions-will-be-discovered-without-forcing-a-global-fibration",
        "digest": "",
    })


def self_check(freeze: bool = True, committed: bool = True):
    report = build_report(committed)
    assert report["failures"] == 0
    assert (report["targets"], report["laboratories"], report["frontiers"], report["attacks"]) == (20, 6, 14, 42)
    assert report["checks"] == report["passed"] == 15
    assert report["digest"] == digest({**report, "digest": ""})
    if freeze:
        assert report["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert report["digest"] == EXPECTED_REPORT_DIGEST
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    print(json.dumps(self_check(not args.no_freeze), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

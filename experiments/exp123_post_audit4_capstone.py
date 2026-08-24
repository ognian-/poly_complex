#!/usr/bin/env python3
"""Work-108 capstone gate for the post-Audit-4 successor campaign."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import post_audit4_capstone as cap  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp123 accepts no arguments")


# Filled after the production source is structurally stable.  Unlike a hash
# inside the production module itself, this is not a circular commitment.
CAPSTONE_SOURCE_SHA256 = (
    "6cd848d8fe968ed2903e7bfa6aa53a077fbb1f660032cb6bbffa239a5894cbd1"
)

PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def progress(message: str) -> None:
    print(message, flush=True)


print("Experiment 123 -- Work-108 post-Audit-4 capstone", flush=True)

structure = cap.build_post_audit4_capstone_structure(progress)
contract = pc.build_post_audit4_contract()


section("A. Governing versioned campaign")

check("A1 the complete structural capstone verifies", structure.verifies())
check("A2 the governing Work-99 contract remains exact",
      contract.verifies()
      and contract.contract_digest == cap.CAMPAIGN_CONTRACT_DIGEST)
check("A3 the campaign stage vector remains Work 99 through Work 108",
      tuple(stage.work for stage in contract.stages) == tuple(range(99, 109))
      and tuple(stage.experiment for stage in contract.stages)
      == tuple(range(114, 124)))
check("A4 all nine predecessor replay specifications self-verify",
      len(cap.STAGE_SPECS) == 9
      and all(spec.verifies() for spec in cap.STAGE_SPECS))
check("A5 the accepted successor identifier is exact",
      structure.presentation_identifier
      == cap.SUCCESSOR_PRESENTATION_IDENTIFIER)
check("A6 the accepted successor digest is exact",
      structure.presentation_digest == cap.SUCCESSOR_PRESENTATION_DIGEST)
check("A7 all seven campaign-level nonclaims remain explicit",
      len(structure.nonclaims) == 7
      and all(type(row) is str and row for row in structure.nonclaims))
check("A8 the production capstone source is byte-exact",
      hashlib.sha256((ROOT / "apoly/post_audit4_capstone.py")
                     .read_bytes()).hexdigest() == CAPSTONE_SOURCE_SHA256)


section("B. Frozen ancestry and predecessor artifacts")

ancestry = structure.ancestry
artifacts = structure.artifacts
check("B1 the frozen Audit-4 ancestry attestation verifies", ancestry.verifies())
check("B2 the exact predecessor commit, presentation, and digest remain fixed",
      ancestry.commit == "e573d89"
      and ancestry.presentation == "M_total/Work85/v1"
      and ancestry.presentation_digest
      == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8")
check("B3 all 15 frozen files retain their exact mode accounting",
      (ancestry.frozen_artifact_count,
       ancestry.exact_artifact_count,
       ancestry.prefix_artifact_count) == (15, 13, 2))
check("B4 the 27-file Work-99--107 manifest verifies", artifacts.verifies())
check("B5 the manifest has nine production, nine gate, and nine log files",
      artifacts.artifact_count == 27
      and len(artifacts.production_hashes) == 9
      and len(artifacts.experiment_hashes) == 9
      and len(artifacts.work_log_hashes) == 9)
check("B6 every production hash equals the fixed stage vector",
      artifacts.production_hashes
      == tuple(spec.production_sha256 for spec in cap.STAGE_SPECS))
check("B7 every experiment hash equals the fixed stage vector",
      artifacts.experiment_hashes
      == tuple(spec.experiment_sha256 for spec in cap.STAGE_SPECS))
check("B8 every Work-log hash equals the fixed stage vector",
      artifacts.work_log_hashes
      == tuple(spec.work_log_sha256 for spec in cap.STAGE_SPECS))


section("C. Successor theory and theorem ledger")

surfaces = structure.surfaces
ledger = json.loads((ROOT / "theorem-ledger-2.json").read_text())
theory = (ROOT / "theory-2.md").read_text()
statuses = Counter(row["status"] for row in ledger["records"])
check("C1 the successor surface attestation verifies", surfaces.verifies())
check("C2 theory-2 and theorem-ledger-2 retain their raw hashes",
      surfaces.theory_sha256 == cap.THEORY2_SHA256
      and surfaces.ledger_sha256 == cap.LEDGER2_SHA256)
check("C3 the ledger has exactly twelve versioned theorem records",
      len(ledger["records"]) == len(surfaces.ledger_rows) == 12)
check("C4 the exact status histogram is retained",
      statuses == Counter({"proved": 4, "refuted": 3, "open": 3,
                           "computed": 1, "definition": 1}))
check("C5 the three higher-rewriting records remain OPEN",
      tuple(row["id"] for row in ledger["records"] if row["status"] == "open")
      == ("rewrite.double-coherence-v2",
          "rewrite.globular-coherence-v2", "rewrite.fdt-v2"))
check("C6 the exact three refuted claims remain version-scoped",
      tuple(row["id"] for row in ledger["records"]
            if row["status"] == "refuted")
      == ("geometry.universal-normalization-v2",
          "geometry.semantic-kernel-v2", "category.geometric-uapoly-v2"))
check("C7 all ten load-bearing theory fragments are present",
      len(surfaces.theory_required_fragments) == 10
      and all(fragment in theory
              for fragment in surfaces.theory_required_fragments))
check("C8 the ledger expressly prohibits Audit-4 mutation",
      ledger["ancestry"]["mutation_permitted"] is False
      and ledger["ancestry"]["baseline_digest"]
      == cap.AUDIT4_BASELINE_DIGEST)
check("C9 the ledger binds the exact accepted v2 presentation",
      ledger["successor"]["presentation"]
      == cap.SUCCESSOR_PRESENTATION_IDENTIFIER
      and ledger["successor"]["presentation_digest"]
      == cap.SUCCESSOR_PRESENTATION_DIGEST)
check("C10 all five residual theory debts remain visible",
      len(surfaces.open_debts) == 5
      and all(type(row) is str and row for row in surfaces.open_debts))
check("C11 theory-2 expressly declines global theory-1 completion",
      "It does not make `theory-1.md` globally" in theory)
check("C12 the successor theory is a distinct file from frozen theory-1",
      hashlib.sha256((ROOT / "theory-1.md").read_bytes()).hexdigest()
      != surfaces.theory_sha256)


section("D. Fresh two-lane review records")

reviews = structure.reviews
review_payload = json.loads((ROOT / "audit-5-reviews.json").read_text())
check("D1 the complete review-bundle attestation verifies", reviews.verifies())
check("D2 the raw review bundle retains its fixed hash",
      reviews.raw_sha256 == cap.REVIEWS_SHA256)
check("D3 the review method is exactly two-lane local reconstruction",
      reviews.review_kind == "two-lane-independent-local-reconstruction")
check("D4 no external human signature is falsely asserted",
      reviews.external_human_signature_asserted is False
      and review_payload["review_model"]
      ["external_human_signature_asserted"] is False)
check("D5 every Work 99 through 107 has one ordered review record",
      reviews.works == tuple(range(99, 108)))
check("D6 both lanes record nine nonempty pass verdicts",
      len(reviews.lane_a_verdicts) == len(reviews.lane_b_verdicts) == 9
      and all(row.startswith("pass:") for row in reviews.lane_a_verdicts)
      and all(row.startswith("pass:") for row in reviews.lane_b_verdicts))
check("D7 every review binds the fixed report and summary commitments",
      all(row["report_digest"] == spec.report_digest
              and row["summary"] == spec.expected_summary
              and row["summary_sha256"] == spec.summary_sha256
              for row, spec in zip(review_payload["records"],
                                   cap.STAGE_SPECS)))
check("D8 the two evidence projections are not duplicate verdict vectors",
      reviews.lane_a_verdicts != reviews.lane_b_verdicts)


section("E. Fresh canonical report reconstruction")

for index, (attestation, spec) in enumerate(
        zip(structure.stage_reports, cap.STAGE_SPECS), start=1):
    check(f"E{index} Work {spec.work} canonical report reconstructs exactly",
          attestation.verifies()
          and attestation.report_digest == spec.report_digest)
check("E10 all nine report attestations form the ordered Work vector",
      tuple(row.work for row in structure.stage_reports)
      == tuple(range(99, 108)))
check("E11 the reconstructed report-digest vector is exact",
      tuple(row.report_digest for row in structure.stage_reports)
      == tuple(spec.report_digest for spec in cap.STAGE_SPECS))
check("E12 the reconstructed source-hash vector is exact",
      tuple(row.source_sha256 for row in structure.stage_reports)
      == tuple(spec.production_sha256 for spec in cap.STAGE_SPECS))


section("F. Sequential distinct-cache replay")

replay = cap.replay_predecessor_gates(progress)
check("F1 the complete predecessor replay certificate verifies",
      replay.verifies())
check("F2 the deterministic environment contract is exact",
      replay.environment_contract == cap._REPLAY_ENVIRONMENT)
check("F3 execution was sequential with nine distinct external roots",
      replay.sequential is True
      and replay.distinct_external_cache_roots is True
      and len({row.external_cache_token for row in replay.observations}) == 9)
check("F4 the predecessor suite contributes exactly 679 passing checks",
      replay.expected_total_checks == 679)
for index, (observation, spec) in enumerate(
        zip(replay.observations, cap.STAGE_SPECS), start=5):
    check(f"F{index} exp{spec.experiment} matches its summary certificate",
          observation.verifies()
          and observation.parsed_summary == spec.expected_summary)
check("F14 all nine replay certificate digests match their frozen values",
      tuple(row.certificate_digest for row in replay.observations)
      == tuple(spec.replay_certificate_digest for spec in cap.STAGE_SPECS))
check("F15 all nine canonical summary hashes match their frozen values",
      tuple(row.summary_sha256 for row in replay.observations)
      == tuple(spec.summary_sha256 for spec in cap.STAGE_SPECS))
check("F16 every full stdout and stderr transcript has a SHA-256 record",
      all(cap._valid_digest(row.stdout_sha256)
              and cap._valid_digest(row.stderr_sha256)
              for row in replay.observations))


section("G. Completion and adversarial closure")

full = cap.assemble_post_audit4_capstone(structure, replay)
check("G1 the final shared Audit-5 and Work-108 markers verify",
      cap.verify_shared_completion_surfaces())
check("G2 the assembled Work-108 capstone verifies", full.verifies())
check("G3 the campaign-complete bit is earned from structure plus replay",
      full.campaign_complete is True
      and full.shared_completion_surfaces_verified is True)
check("G4 a resealed predecessor report-digest forgery fails",
      not cap.forge_stage_digest(structure).verifies())
check("G5 a resealed theory-hash forgery fails",
      not cap.forge_theory_hash(structure).verifies())
check("G6 a false external-review assertion fails",
      not cap.forge_review_independence(structure).verifies())
check("G7 a stale predecessor summary fails",
      not cap.forge_replay_summary(replay).verifies())
check("G8 a completion claim with one missing predecessor gate fails",
      not cap.forge_campaign_completion(full).verifies())


if PASS != 72:
    raise AssertionError(f"FAIL: expected exactly 72 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)

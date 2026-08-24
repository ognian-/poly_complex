"""Experiment 113 -- exact Audit-4 capstone and replay audit.

Draft mode is phase-light: it checks manifests, repository parity, strict
review parsing, summary parsing, and adversarial canonicality without building
a Work-96 detector unit or launching a child replay.  Final mode additionally
requires the frozen child states and fresh reviews, then performs the complete
clean-cache replay and compares its factory-built certificate exactly with the
repository literal.
"""

from __future__ import annotations

from dataclasses import asdict, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import audit4_capstone as cap  # noqa: E402
from apoly import audit4_contracts as contracts  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp113 accepts no arguments")


# WORK98_MUTABLE_BEGIN
# Freeze only after Works 96--97, all review blocks, artifact hashes, and the
# exact replay-suite certificate are final.  Final mode actually replays the
# entire historical plus exp94--exp112 suite before accepting that literal.
EXPECTED_CHECKS = 66
FINAL_MODE = True
# WORK98_MUTABLE_END


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    print(f"  [PASS] {label}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def encode(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return encode(asdict(value))
    if isinstance(value, dict):
        return {str(key): encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        encode(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def independent_structural_digest() -> str:
    reviews = tuple((
        item.identifier, item.work, item.principal_independent_check,
        item.mandatory_adversarial_controls,
        item.mandatory_attack_classes,
        item.mathematical_attack_required,
        item.implementation_attack_required,
        item.attestation_artifact, item.target_artifacts,
        item.target_digest, item.target_debt, item.target_digest_omission,
        item.replay_gate_identifier, item.replay_expected_checks,
        item.replay_suite_digest_required,
    ) for item in cap.review_manifest())
    structural_logs = tuple((
        item.work,
        item.path,
        item.evidence_fragments,
        item.verdict_fragments,
        item.nonclaim_fragments,
        item.review_fragments,
        item.fragment_digest,
        item.phase_debt,
        item.pre_review_prefix_sha256,
        ("WORK98_MUTABLE_REVIEW_BLOCK_DIGEST"
         if item.work == 98 else item.standardized_review_block_sha256),
        ("WORK98_MUTABLE_REVIEW_BLOCK_STATE"
         if item.work == 98 else item.review_block_debt),
    ) for item in cap.work_log_manifest())
    structural_hashes = tuple((
        item.work,
        item.path,
        ("WORK98_MUTABLE_POST_REVIEW_LOG_HASH"
         if item.path == "work-98.md" else item.sha256),
        item.normalized,
        ("WORK98_MUTABLE_POST_REVIEW_LOG_STATE"
         if item.path == "work-98.md" else item.phase_debt),
        item.omission_reason,
    ) for item in cap.artifact_hash_manifest())
    payload = {
        "work79_contract_digest": cap.WORK79_CONTRACT_DIGEST,
        "work79_owners": contracts.owner_manifest(),
        "work79_research_units": contracts.research_unit_manifest(),
        "artifacts": cap.artifact_manifest(),
        "objects": cap.object_manifest(),
        "source_adapters": cap.source_adapter_manifest(),
        "stable_records": cap.stable_record_manifest(),
        "evidence": cap.evidence_manifest(),
        "verdicts": cap.verdict_manifest(),
        "nonclaims": cap.nonclaim_manifest(),
        "review_contracts": reviews,
        "detector_register": cap.detector_register_manifest(),
        "detector_outcomes": cap.detector_outcome_manifest(),
        "detector_accounting": cap.detector_accounting_contract(),
        "ledger_payloads": cap.ledger_payload_manifest(),
        "work_logs": structural_logs,
        "artifact_hashes": structural_hashes,
        "backend_trust": cap.backend_trust_manifest(),
        "global_prohibitions": cap.global_prohibition_manifest(),
        "completion_states": cap.completion_state_manifest(),
        "theory_claims": cap.theory_claim_manifest(),
        "prefixes": cap.prefix_manifest(),
        "stages": cap.stage_manifest(),
        "historical_gates": cap.historical_replay_manifest(),
        "child_gates": cap.audit4_child_replay_manifest(),
    }
    return digest(payload)


def review_fixture(
    work: int,
    *,
    attacks: list[dict[str, object]] | None = None,
    mutate: dict[str, object] | None = None,
) -> str:
    live_text = (ROOT / f"work-{work}.md").read_text(encoding="utf-8")
    if FINAL_MODE:
        matches = tuple(cap._REVIEW_BLOCK.finditer(live_text))
        if len(matches) != 1:
            raise AssertionError(f"final mode lacks the exact Work-{work} review")
        if attacks is None and mutate is None:
            return live_text
        match = matches[0]
        payload = json.loads(match.group("payload"))
        if attacks is not None:
            payload["attacks"] = attacks
        if mutate:
            payload.update(mutate)
        return live_text[:match.start()] + "<!-- audit4-review-v1\n" + json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
        ) + "\n-->\n"

    prefix = live_text + "\n"
    prefix_bytes = prefix.encode()
    if work == 98:
        prefix_bytes = cap._normalized_mutable_bytes(
            prefix_bytes, "Work-98 fixture prefix",
        )
    prefix_digest = hashlib.sha256(prefix_bytes).hexdigest()
    requirement = next(item for item in cap.review_manifest()
                       if item.work == work)
    artifact_rows = []
    hash_contracts = {item.path: item for item in cap.artifact_hash_manifest()}
    for path in requirement.target_artifacts:
        if path == f"work-{work}.md":
            sha = prefix_digest
        else:
            target = ROOT / path
            hash_contract = hash_contracts[path]
            sha = cap._live_review_artifact_digest(
                target, path, hash_contract,
            )
        artifact_rows.append({"path": path, "sha256": sha})
    artifact_pairs = tuple((row["path"], row["sha256"])
                           for row in artifact_rows)
    verdict = next(item for item in cap.verdict_manifest()
                   if item.work == work)
    gate = next(item for item in cap.audit4_child_replay_manifest()
                if item.work == work)
    replay_stdout = gate.completion_fragment + "\n"
    registered_attacks = [
        {
            "kind": kind,
            "control": control,
            "description": f"independently exercised: {control}",
            "passed": True,
        }
        for kind, control in zip(
            requirement.mandatory_attack_classes,
            requirement.mandatory_adversarial_controls,
        )
    ]
    payload: dict[str, object] = {
        "schema": "audit4-review-v1",
        "work": work,
        "reviewed_at": "2026-08-16T12:00:00Z",
        "reviewer": "independent-fixture-reviewer",
        "independent": True,
        "prefix_sha256": prefix_digest,
        "artifacts": artifact_rows,
        "bundle_sha256": digest(artifact_pairs),
        "attacks": attacks if attacks is not None else registered_attacks,
        "findings": ["the exact scoped branch was independently reconstructed"],
        "repairs": ["no repair was required after the fixture attack"],
        "replay": [{
            "gate": gate.identifier, "checks": gate.expected_checks,
            "passed": True, "stdout": replay_stdout,
            "stdout_sha256": hashlib.sha256(replay_stdout.encode()).hexdigest(),
        }],
        "replay_suite_digest": None,
        "accepted_disposition": verdict.branch,
        "accepted_statuses": [
            {"id": identifier, "status": status}
            for identifier, status in verdict.stable_statuses
        ],
        "accepted_scope": verdict.exact_scope,
    }
    if mutate:
        payload.update(mutate)
    return prefix + "<!-- audit4-review-v1\n" + json.dumps(
        payload, sort_keys=True, separators=(",", ":"),
    ) + "\n-->\n"


print(
    "Experiment 113 -- Audit-4 capstone final replay"
    if FINAL_MODE else
    "Experiment 113 -- Audit-4 capstone structural draft"
)

section("A. Canonical draft and exact phase debts")
report = cap.build_audit4_capstone()
check("A1 canonical capstone verifies", report.verifies())
check("A2 current repository is structurally exact", report.structural_valid)
if FINAL_MODE:
    signed_mode = report.campaign_complete
    check("A3 final implementation is ready before and after Work-98 signoff",
          report.implementation_ready
          and (not signed_mode
               or report.independent_review.status
               is cap.IndependentReviewStatus.SIGNED_OFF))
    check("A4 final mode has no child-freeze debt",
          report.pending_works == (), report.pending_works)
    reviewed = tuple(item.work for item in report.work_review_audit.attestations)
    check("A5 final review surface is exactly pre-Work98 or fully signed",
          not report.work_review_audit.errors
          and (
              (reviewed == cap.AUDIT4_CHILD_WORKS
               and report.work_review_audit.debts
               == ("PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_98",))
              or (reviewed == cap.AUDIT4_WORKS
                  and not report.work_review_audit.debts)
          ))
    check("A6 replay certificate is complete and factory-typed",
          type(report.replay_certificate) is cap.ReplaySuiteCertificate
          and report.replay_certificate.complete
          and report.replay_certificate.suite_digest is not None)
else:
    signed_mode = False
    check("A3 implementation and campaign completion remain false",
          not report.implementation_ready and not report.campaign_complete)
    check("A4 only Works 96--98 remain child-freeze debts",
          report.pending_works == (96, 97, 98), report.pending_works)
    check("A5 all twenty fresh standardized review blocks remain explicit debts",
          len(report.work_review_audit.debts) == 20
          and not report.work_review_audit.attestations
          and not report.work_review_audit.errors)
    check("A6 replay certificate is a typed blocking debt",
          type(report.replay_certificate) is cap.PendingReplaySuiteCertificate
          and not report.replay_certificate.complete
          and report.replay_certificate.suite_digest is None)
check("A7 structural digest independently reconstructs",
      report.structural_digest == independent_structural_digest())
check("A8 review records are outside that structural digest",
      report.structural_digest == cap.canonical_structural_digest())

section("B. Payload, object, log, theory, and hash contracts")
check("B1 exact 85-path artifact inventory remains unique",
      len(report.artifacts) == len({item.path for item in report.artifacts}) == 85)
ledger = report.ledger_payloads
check("B2 all 22 Audit-4 additions carry exact payload and coverage commitments",
      len(ledger) == 22
      and all(len(item.coverage_fields) == 4 for item in ledger))
check("B3 ledger payload phases match the selected draft/final mode",
      (all(item.final for item in ledger) if FINAL_MODE else
       tuple((item.work, item.final) for item in ledger[-5:])
       == ((94, True), (95, True), (96, False), (97, False), (98, False))))
check("B4 nonclaims are exact tuples with canonical digests",
      all(len(item.statements) >= 2
              and item.statements_sha256 == digest(item.statements)
              for item in report.nonclaims))
if not FINAL_MODE:
    log_review_phase = all(item.review_block_debt for item in report.work_logs)
elif signed_mode:
    log_review_phase = all(
        item.review_block_debt is None for item in report.work_logs
    )
else:
    log_review_phase = bool(
        all(item.review_block_debt is None for item in report.work_logs
            if item.work <= 97)
        and next(item for item in report.work_logs if item.work == 98)
            .review_block_debt is not None
    )
check("B5 Work-log review commitments match the selected review phase",
      len(report.work_logs) == 20 and log_review_phase)
review79 = next(item for item in report.reviews if item.work == 79)
check("B6 Work 79 shared review surfaces are selected in exact trailing order",
      review79.target_artifacts[-3:]
      == ("audit-4.md", "audit-4-coverage.md", "theorem-ledger.json"))
objects = {item.identifier: item for item in report.objects}
check("B7 both Work-94 objects retain three separate OPEN properties",
      all(sum("OPEN" in fact for fact in objects[key].headline_facts) == 3
              for key in ("w94.pac-dispositions", "w94.geometric-dispositions")))
w95_facts = objects["w95.higher-comparison"].headline_facts
check("B8 Work-95 exact counts/maps/cokernels and diagonal shells remain typed",
      len(w95_facts) == 7
      and any("equal nonempty left/right words" in fact
              and "distinct typed shell IDs/digests" in fact
              for fact in w95_facts)
      and len(objects["w95.labelled-functor"].headline_facts) == 3)
check("B9 flat versus succinct boundary retains all six premises",
      len(objects["w91.flat-encoder-boundary"].headline_facts) == 6)
check("B10 Work-97 exact pi0 branch and coherence separation remain explicit",
      any("noninjective" in fact for fact in objects["w97.component-map"].headline_facts)
      and any("coherence" in claim for claim in objects["w97.component-map"].exact_nonclaims))
check("B11 theory rows bind fourteen exact headings and section-local branches",
      len(report.theory_claims) == 14
      and len({item.exact_heading for item in report.theory_claims}) == 14)
check("B12 historical prefixes protect four human fields as well as machine JSON",
      all(item.human_four_field_sha256 for item in report.prefixes))
check("B13 final artifact hashes are exact, pending, or explicitly omitted",
      len(report.artifact_hashes) == 85
      and all(sum(value is not None for value in (
          item.sha256, item.phase_debt, item.omission_reason,
      )) == 1 for item in report.artifact_hashes))
work98_hashes = {item.path: item for item in report.artifact_hashes if item.path in (
    "apoly/audit4_capstone.py",
    "experiments/exp113_audit4_capstone.py",
    "work-98.md",
)}
review98 = next(item for item in report.reviews if item.work == 98)
source_bytes = (ROOT / "apoly/audit4_capstone.py").read_bytes()
mutable_begin = b"WORK98_MUTABLE_BEGIN"
mutable_end = b"WORK98_MUTABLE_END"
mutable_start = source_bytes.index(mutable_begin) + len(mutable_begin)
mutable_stop = source_bytes.index(mutable_end, mutable_start)
mutated_mutable_source = (
    source_bytes[:mutable_start]
    + b"\nFORGED_BUT_NORMALIZED_REPLAY_STATE\n# "
    + source_bytes[mutable_stop:]
)
normalized_paths = tuple(
    item.path for item in report.artifact_hashes if item.normalized
)
check("B14 Work-98 hashing has one omission and two shared transition projections",
      all(item.normalized for item in work98_hashes.values())
      and normalized_paths == (
          "apoly/audit4_capstone.py",
          "experiments/exp113_audit4_capstone.py",
          "work-98.md",
          "audit-4-coverage.md",
          "theorem-ledger.json",
      )
      and work98_hashes["apoly/audit4_capstone.py"].omission_reason
      == "SELF_HASH_OMITTED_TO_AVOID_A_CIRCULAR_SOURCE_CONTRACT"
      and review98.target_digest_omission
      == "SELF_REFERENTIAL_WORK98_SOURCE_HASH_REPLACED_BY_TYPED_OMISSION_COMMITMENT"
      and all(item.omission_reason is None for path, item in work98_hashes.items()
              if path != "apoly/audit4_capstone.py")
      and cap._normalized_mutable_bytes(source_bytes, "source")
      == cap._normalized_mutable_bytes(mutated_mutable_source, "mutated source"))

planned_transition = next(
    item for item in cap.completion_state_manifest()
    if item.identifier == "pending-review"
)
fixture_final_payload = {
    "id": "audit4.capstone",
    "object": "synthetic debt-free final payload for normalization attacks",
    "status": "computed",
}
fixture_final_payload_json = json.dumps(
    fixture_final_payload, sort_keys=True, separators=(",", ":"),
    ensure_ascii=True,
)
fixture_final_artifacts = (
    "apoly/audit4_capstone.py",
    "experiments/exp113_audit4_capstone.py",
    "work-98.md",
)
fixture_final_coverage = (
    "audit4.capstone", "computed", "computed",
    "synthetic debt-free final capstone row",
)
final_transition = cap.CompletionStateContract(
    "signed-final", 98,
    fixture_final_payload_json, digest(fixture_final_payload),
    fixture_final_artifacts, digest(fixture_final_coverage),
    cap.IndependentReviewStatus.SIGNED_OFF, None,
)
transition_states = (planned_transition, final_transition)
transition_coverage_rows = {
    "pending-review": cap._PLANNED_WORK98_COVERAGE,
    "signed-final": fixture_final_coverage,
}


def transition_ledger_fixture(
    state: cap.CompletionStateContract,
    *,
    unrelated: str = "byte-bound",
) -> bytes:
    return (json.dumps({
        "schema_version": 1,
        "updated_after_work": state.marker,
        "unrelated": unrelated,
        "artifact_index": {
            "before": ["before.md"],
            "audit4.capstone": list(state.work98_artifacts),
            "after": ["after.md"],
        },
        "records": [
            {"id": "before", "scope": "retained"},
            json.loads(state.work98_payload_json or "{}"),
            {"id": "after", "scope": "retained"},
        ],
    }, indent=2, ensure_ascii=True) + "\n").encode("utf-8")


def transition_coverage_fixture(
    row: tuple[str, str, str, str],
    *,
    unrelated: str = "byte-bound",
) -> bytes:
    return (
        "# synthetic coverage\n\n"
        f"unrelated: {unrelated}\n\n"
        "| stable identifier | machine status | Markdown disposition | human coverage row |\n"
        "|---|---|---|---|\n"
        "| `before` | `computed` | `computed` | retained |\n"
        f"| `{row[0]}` | `{row[1]}` | `{row[2]}` | {row[3]} |\n"
        "| `after` | `computed` | `computed` | retained |\n"
    ).encode("utf-8")


planned_ledger_fixture = transition_ledger_fixture(planned_transition)
final_ledger_fixture = transition_ledger_fixture(final_transition)
planned_coverage_fixture = transition_coverage_fixture(
    transition_coverage_rows["pending-review"],
)
final_coverage_fixture = transition_coverage_fixture(
    transition_coverage_rows["signed-final"],
)
normalized_planned_ledger = cap._normalized_completion_surface_bytes(
    planned_ledger_fixture, "theorem-ledger.json",
    states=transition_states,
)
normalized_final_ledger = cap._normalized_completion_surface_bytes(
    final_ledger_fixture, "theorem-ledger.json",
    states=transition_states,
)
normalized_planned_coverage = cap._normalized_completion_surface_bytes(
    planned_coverage_fixture, "audit-4-coverage.md",
    states=transition_states, coverage_rows=transition_coverage_rows,
)
normalized_final_coverage = cap._normalized_completion_surface_bytes(
    final_coverage_fixture, "audit-4-coverage.md",
    states=transition_states, coverage_rows=transition_coverage_rows,
)
check("B15 exact marker97/planned and marker98/final shared surfaces normalize equally",
      normalized_planned_ledger == normalized_final_ledger
      and normalized_planned_coverage == normalized_final_coverage)
check("B16 unrelated mutations and crossed completion selections remain visible",
      cap._normalized_completion_surface_bytes(
          transition_ledger_fixture(planned_transition, unrelated="forged"),
          "theorem-ledger.json", states=transition_states,
      ) != normalized_planned_ledger
      and cap._normalized_completion_surface_bytes(
          transition_coverage_fixture(
              transition_coverage_rows["pending-review"], unrelated="forged",
          ),
          "audit-4-coverage.md", states=transition_states,
          coverage_rows=transition_coverage_rows,
      ) != normalized_planned_coverage
      and rejects(lambda: cap._normalized_completion_surface_bytes(
          planned_ledger_fixture.replace(
              b'"updated_after_work": 97',
              b'"updated_after_work": 98',
          ),
          "theorem-ledger.json", states=transition_states,
      ), ValueError, "neither one exact planned nor final state"))

section("C. Complete detector accounting without a heavy detector build")
outcomes = report.detector_outcomes
histogram = tuple(sum(row.disposition == disposition for row in outcomes)
                  for disposition in (
                      "proved-map", "computed-map", "finite-evidence",
                      "conditional-bridge", "exact-obstruction",
                      "rejected-type-mismatch"))
check("C1 fifteen outcomes have exact 2/5/1/1/3/3 histogram",
      len(outcomes) == 15 and histogram == (2, 5, 1, 1, 3, 3))
check("C2 exactly seven typed diagnostic maps are distinguished",
      sum(item.typed_map for item in outcomes) == 7)
check("C3 matroid-2 is the sole successful central detector",
      tuple(item.unit_id for item in outcomes
            if item.successful_central_detector) == ("matroid-2",))
check("C4 each unit freezes first-map, success, kill, and attack commitments",
      all(item.first_required_map_result and item.success_signal_result
              and item.early_kill_signal_result
              and item.required_attack_sha256 for item in outcomes))
check("C5 detector digests match draft/final accounting phase",
      (all(item.phase_debt is None and item.unit_digest is not None
           and item.witness_digest is not None for item in outcomes)
       if FINAL_MODE else
       all(item.phase_debt and item.unit_digest is None
           and item.witness_digest is None for item in outcomes)))
accounting = report.detector_accounting
check("C6 aggregate freezes sole success, empty updates, and false reopen/GK bits",
      accounting.successful_central_detector_unit_ids == ("matroid-2",)
      and accounting.theorem_ledger_promotion_unit_ids == ()
      and accounting.prior_verdict_update_unit_ids == ()
      and not accounting.earlier_verdict_reopened
      and not accounting.gk_discharged
      and ((accounting.phase_debt is None and accounting.aggregate_digest is not None)
           if FINAL_MODE else accounting.phase_debt is not None))
if FINAL_MODE:
    final_composition = cap.audit_matroid2_profile_composition(
        ROOT, final_mode=True,
    )
    check("C7 final composition consumes the exact verified sieve aggregate",
          final_composition.verifies)
else:
    check("C7 final composition refuses before importing any phase-heavy unit",
          rejects(lambda: cap.audit_matroid2_profile_composition(
              ROOT, final_mode=True,
          ), RuntimeError, "draft unit/witness digests"))

section("D. Repository, backend, and exact completion states")
repository = cap.audit_repository_surfaces(ROOT)
check("D1 live machine/human/artifact/backend parity passes",
      repository.valid, repository.errors)
expected_marker = 98 if signed_mode else (97 if FINAL_MODE else 95)
check("D2 live ledger marker matches the selected completion phase",
      repository.updated_after_work == expected_marker)
check("D3 cumulative ledger and human coverage retain exact parity",
      (repository.ledger_record_count, repository.coverage_row_count)
      == (103, 103))
check("D4 payload, theory-section, hash, and backend audits all pass",
      repository.exact_payloads_valid and repository.theory_sections_valid
      and repository.artifact_hashes_valid and repository.backend_trust_valid)
check("D5 six exact backend/version contracts are present",
      len(report.backend_trust) == 6)
states = {item.identifier: item for item in report.completion_states}
check("D6 pending review means marker97 plus literal planned Work98 row",
      states["pending-review"].marker == 97
      and states["pending-review"].work98_payload_json is not None
      and states["pending-review"].review_status
      is cap.IndependentReviewStatus.PENDING)
check("D7 signed completion contract matches draft/final structural phase",
      states["signed-final"].marker == 98
      and ((states["signed-final"].phase_debt is None)
           if FINAL_MODE else (states["signed-final"].phase_debt is not None))
      and states["signed-final"].review_status
      is cap.IndependentReviewStatus.SIGNED_OFF)
planned_payload = json.loads(states["pending-review"].work98_payload_json or "{}")
planned_coverage = cap._PLANNED_WORK98_COVERAGE
check("D8 exact pending state accepts only marker97/planned-row/PENDING",
      cap.completion_state_matches(
          states["pending-review"], marker=97,
          work98_payload=planned_payload,
          work98_artifacts=states["pending-review"].work98_artifacts,
          work98_coverage=planned_coverage,
          review_status=cap.IndependentReviewStatus.PENDING,
      ))
check("D9 crossed marker98 or signed review cannot reuse the planned row",
      not cap.completion_state_matches(
          states["pending-review"], marker=98,
          work98_payload=planned_payload,
          work98_artifacts=states["pending-review"].work98_artifacts,
          work98_coverage=planned_coverage,
          review_status=cap.IndependentReviewStatus.PENDING,
      )
      and not cap.completion_state_matches(
          states["pending-review"], marker=97,
          work98_payload=planned_payload,
          work98_artifacts=states["pending-review"].work98_artifacts,
          work98_coverage=planned_coverage,
          review_status=cap.IndependentReviewStatus.SIGNED_OFF,
      ))

section("E. Gate-specific summary and deterministic environment contracts")
gate = report.historical_gates[0]
observed, count = cap.parse_gate_summary(gate, gate.completion_fragment + "\n")
check("E1 exactly one gate-specific summary yields the external count",
      (observed, count) == (gate.expected_checks, 1))
stale = gate.completion_fragment.replace(str(gate.expected_checks), "55", 1)
check("E2 a stale summary count is observed but cannot equal expectation",
      cap.parse_gate_summary(gate, stale + "\n") == (55, 1))
check("E3 duplicate summaries are rejected as two matches",
      cap.parse_gate_summary(gate, gate.completion_fragment + "\n"
                             + gate.completion_fragment + "\n") == (None, 2))
check("E4 a missing summary is rejected",
      cap.parse_gate_summary(gate, "old unrelated output\n") == (None, 0))
if FINAL_MODE:
    fresh_replay = cap.replay_required_gates(ROOT)
    fresh_certificate = cap.ReplaySuiteCertificate.from_result(fresh_replay)
    replay_mismatches = tuple(
        fresh.gate_identifier
        for fresh, recorded in zip(
            fresh_certificate.entries, report.replay_certificate.entries,
        )
        if fresh != recorded
    )
    replay_detail = {
        "fresh_suite_digest": fresh_certificate.suite_digest,
        "recorded_suite_digest": report.replay_certificate.suite_digest,
        "mismatched_gate_ids": replay_mismatches,
    }
    check("E5 final mode replays and matches the exact recorded certificate",
          fresh_replay.passed
          and fresh_certificate == report.replay_certificate
          and fresh_certificate.complete,
          replay_detail)
else:
    check("E5 draft mode keeps pending gates and the suite fail closed",
          rejects(lambda: cap.run_replay_gate(report.child_gates[-1], ROOT),
                  RuntimeError, "pending")
          and rejects(lambda: cap.replay_required_gates(ROOT), RuntimeError,
                      "pending gates"))
source = (ROOT / "apoly/audit4_capstone.py").read_text(encoding="utf-8")
gate77 = next(
    item for item in report.historical_gates
    if item.identifier == "historical.exp77"
)
telemetry_one = (
    "  [PASS] E2 both enumeration orders remain below the 256 MiB ceiling"
    " -- (1, 2)\n"
)
telemetry_two = telemetry_one.replace("(1, 2)", "(999, 1000)")
canonical_one, valid_one = cap._canonical_replay_stdout(gate77, telemetry_one)
canonical_two, valid_two = cap._canonical_replay_stdout(gate77, telemetry_two)
_, malformed_valid = cap._canonical_replay_stdout(
    gate77, telemetry_one.replace("[PASS] E2", "[PASS] E3"),
)
gate101 = next(
    item for item in report.child_gates
    if item.identifier == "audit4.exp101"
)
phase97, phase98 = cap._WORK98_PHASE_MANIFEST_SHA256[gate101.identifier]
phase97_stdout = f"Manifest SHA-256: {phase97}\n"
phase98_stdout = f"Manifest SHA-256: {phase98}\n"
canonical97, phase97_valid = cap._canonical_replay_stdout(
    gate101, phase97_stdout,
)
canonical98, phase98_valid = cap._canonical_replay_stdout(
    gate101, phase98_stdout,
)
_, foreign_phase_valid = cap._canonical_replay_stdout(
    gate101, "Manifest SHA-256: " + "0" * 64 + "\n",
)
check("E6 deterministic replay projects only registered telemetry and phase hashes",
      '"PYTHONHASHSEED": "0"' in source
      and '"PYTHONDONTWRITEBYTECODE": "1"' in source
      and valid_one and valid_two and canonical_one == canonical_two
      and not malformed_valid
      and phase97_valid and phase98_valid and canonical97 == canonical98
      and not foreign_phase_valid)

section("F. Strict audit4-review-v1 parsing and direct attacks")
valid79 = review_fixture(79)
parsed79 = cap.parse_work_review_block(valid79, 79, ROOT)
gate79 = next(item for item in report.child_gates if item.work == 79)
stdout79 = gate79.completion_fragment + "\n"
replay79 = {
    "gate": gate79.identifier,
    "checks": gate79.expected_checks,
    "passed": True,
    "stdout": stdout79,
    "stdout_sha256": hashlib.sha256(stdout79.encode()).hexdigest(),
}
check("F1 a complete exact Work-79 fixture parses",
      parsed79.work == 79)
check("F2 missing, duplicate, trailing, and non-EOF blocks fail",
      rejects(lambda: cap.parse_work_review_block("no block", 79, ROOT),
              ValueError, "exactly one")
      and rejects(lambda: cap.parse_work_review_block(valid79 + valid79, 79, ROOT),
                  ValueError, "exactly one")
      and rejects(lambda: cap.parse_work_review_block(
          valid79 + "trailing text\n", 79, ROOT,
      ), ValueError, "exactly one"))
check("F3 anonymous reviewer and impossible UTC timestamp fail",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"reviewer": "anonymous"}), 79, ROOT,
      ), ValueError, "anonymous")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"reviewed_at": "2026-02-30T12:00:00Z"}),
          79, ROOT,
      ), ValueError, "real UTC"))
check("F4 wrong, floating, and Boolean Work values fail",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"work": 80}), 79, ROOT,
      ), ValueError, "does not match")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"work": 79.0}), 79, ROOT,
      ), ValueError, "does not match")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"work": True}), 79, ROOT,
      ), ValueError, "does not match"))
check("F5 bad prefix and bad bundle fail",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"prefix_sha256": "0" * 64}), 79, ROOT,
      ), ValueError, "prefix")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"bundle_sha256": "0" * 64}), 79, ROOT,
      ), ValueError, "bundle"))
check("F6 empty findings and attacks fail",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"findings": []}), 79, ROOT,
      ), ValueError)
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, attacks=[]), 79, ROOT,
      ), TypeError))
check("F7 mandatory mathematical plus implementation classes cannot be omitted",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(81, attacks=[{
              "kind": "mathematical",
              "control": "forge a local link",
              "description": "only one registered control was exercised",
              "passed": True,
          }]), 81, ROOT,
      ), ValueError, "registered classes or controls"))
check("F8 failed replay cannot attest acceptance",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{**replay79, "passed": False}]}),
          79, ROOT,
      ), TypeError))
check("F9 accepted status mismatch fails",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"accepted_statuses": [{
              "id": "audit4.contracts", "status": "theorem",
          }]}), 79, ROOT,
      ), ValueError, "mismatch"))
check("F10 malformed attack, replay, and status rows are rejected, never filtered",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, attacks=[{"kind": "mathematical"}]), 79, ROOT,
      ), TypeError, "attack rows")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{
              "gate": gate79.identifier, "checks": gate79.expected_checks,
              "passed": True, "stdout_sha256": replay79["stdout_sha256"],
          }]}), 79, ROOT,
      ), TypeError, "replay rows")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"accepted_statuses": [{
              "id": "audit4.contracts",
          }]}), 79, ROOT,
      ), TypeError, "status rows"))
check("F11 arbitrary class/control labels cannot stand in for the registry",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, attacks=[{
              "kind": "mathematical", "control": "arbitrary substitute",
              "description": "not the registered attack", "passed": True,
          }]), 79, ROOT,
      ), ValueError, "registered classes or controls"))
check("F12 replay gate, exact count, transcript summary, and digest are bound",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{
              **replay79, "gate": "audit4.exp95",
          }]}), 79, ROOT,
      ), ValueError, "gate or count")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{
              **replay79, "checks": 98,
          }]}), 79, ROOT,
      ), ValueError, "gate or count")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{
              **replay79, "stdout_sha256": "0" * 64,
          }]}), 79, ROOT,
      ), ValueError, "not canonical")
      and rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay": [{
              **replay79,
              "stdout": "SUMMARY: 97 PASS, 0 FAIL\n",
              "stdout_sha256": hashlib.sha256(
                  b"SUMMARY: 97 PASS, 0 FAIL\n"
              ).hexdigest(),
          }]}), 79, ROOT,
      ), ValueError, "canonical projection"))
check("F13 only Work 98 may carry the exact replay-suite digest",
      rejects(lambda: cap.parse_work_review_block(
          review_fixture(79, mutate={"replay_suite_digest": "0" * 64}),
          79, ROOT,
      ), ValueError, "only Work 98"))
pre_review_audit = cap.WorkReviewAudit(
    tuple(replace(parsed79, work=work) for work in cap.AUDIT4_CHILD_WORKS),
    (), ("PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_98",),
)
work98_attestation = replace(
    parsed79,
    work=98,
    reviewed_at="2026-08-16T23:59:59Z",
    reviewer="independent-post-review-fixture",
)
post_review_audit = cap.WorkReviewAudit(
    pre_review_audit.attestations + (work98_attestation,), (), (),
)
child_complete_logs = tuple(
    replace(
        item,
        pre_review_prefix_sha256="0" * 64,
        standardized_review_block_sha256="1" * 64,
        review_block_debt=None,
    ) if item.work <= 97 else item
    for item in report.work_logs
)
work98_log = next(item for item in child_complete_logs if item.work == 98)
work98_families = (
    ("prepared Work-98 evidence",),
    ("prepared Work-98 verdict",),
    ("prepared Work-98 nonclaim",),
    ("prepared Work-98 review surface",),
)
prepared_work98_log = replace(
    work98_log,
    evidence_fragments=work98_families[0],
    verdict_fragments=work98_families[1],
    nonclaim_fragments=work98_families[2],
    review_fragments=work98_families[3],
    fragment_digest=digest(work98_families),
    phase_debt=None,
    pre_review_prefix_sha256="2" * 64,
    standardized_review_block_sha256=None,
    review_block_debt="PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_98",
)
pre_review_logs = tuple(
    prepared_work98_log if item.work == 98 else item
    for item in child_complete_logs
)
post_review_logs = tuple(
    replace(
        item,
        standardized_review_block_sha256="3" * 64,
        review_block_debt=None,
    ) if item.work == 98 else item
    for item in pre_review_logs
)
prepared_artifacts = tuple(
    item if item.complete or item.path == "work-98.md" else replace(
        item,
        sha256=hashlib.sha256(item.path.encode()).hexdigest(),
        phase_debt=None,
    )
    for item in report.artifact_hashes
)
hashes_by_path = {item.path: item for item in prepared_artifacts}
work98_requirement = next(item for item in report.reviews if item.work == 98)
target_rows = []
for path in work98_requirement.target_artifacts:
    item = hashes_by_path[path]
    if path == "work-98.md":
        value = prepared_work98_log.pre_review_prefix_sha256
    elif item.omission_reason is not None:
        value = digest((
            "audit4-review-target-omission-v1", path, item.omission_reason,
        ))
    else:
        value = item.sha256
    target_rows.append((path, value))
prepared_work98_requirement = replace(
    work98_requirement,
    target_digest=digest(tuple(target_rows)),
    target_debt=None,
    replay_expected_checks=work98_requirement.replay_expected_checks,
    phase=cap.PhaseState.READY_FOR_INDEPENDENT_REVIEW,
)
prepared_reviews = tuple(
    prepared_work98_requirement if item.work == 98 else item
    for item in report.reviews
)
unprepared_work98_requirement = replace(
    work98_requirement,
    target_digest=None,
    target_debt="PENDING_FINAL_ARTIFACT_TARGET_HASHES_WORK_98",
    phase=cap.PhaseState.PENDING_FREEZE,
)
unprepared_reviews = tuple(
    unprepared_work98_requirement if item.work == 98 else item
    for item in report.reviews
)
post_review_artifacts = tuple(
    replace(item, sha256="4" * 64, phase_debt=None)
    if item.path == "work-98.md" else item
    for item in prepared_artifacts
)
pre_components = list(cap._canonical_components())
pre_components[7] = prepared_reviews
pre_components[12] = pre_review_logs
pre_components[13] = prepared_artifacts
post_components = list(pre_components)
post_components[12] = post_review_logs
post_components[13] = post_review_artifacts
pre_structural_digest = cap._canonical_structural_digest_from_components(
    tuple(pre_components)
)
post_structural_digest = cap._canonical_structural_digest_from_components(
    tuple(post_components)
)
altered_target_components = list(pre_components)
altered_target_components[7] = tuple(
    replace(item, target_digest="5" * 64)
    if item.work == 98 else item
    for item in prepared_reviews
)
altered_target_digest = cap._canonical_structural_digest_from_components(
    tuple(altered_target_components)
)
f14_conditions = (
    ("prepared pre-review surface is ready",
     cap._implementation_review_surface_ready(
         pre_review_audit, pre_review_logs, prepared_reviews,
     )),
    ("completed post-review surface remains ready",
     cap._implementation_review_surface_ready(
         post_review_audit, post_review_logs, prepared_reviews,
     )),
    ("missing frozen prefix is rejected",
     rejects(lambda: replace(
         prepared_work98_log,
         pre_review_prefix_sha256=None,
     ), ValueError, "frozen prefix")),
    ("an explicitly unprepared target is not ready",
     not cap._implementation_review_surface_ready(
         pre_review_audit, pre_review_logs, unprepared_reviews,
     )),
    ("review-ready target debt is rejected",
     rejects(lambda: replace(
         prepared_work98_requirement,
         target_digest=None,
         target_debt="PENDING_FINAL_ARTIFACT_TARGET_HASHES_WORK_98",
     ), ValueError, "target digest")),
    ("block digest cannot cross missing-block debt",
     rejects(lambda: replace(
         prepared_work98_log,
         standardized_review_block_sha256="3" * 64,
     ), ValueError, "missing review block")),
    ("pre-review audit cannot use post-review logs",
     not cap._implementation_review_surface_ready(
         pre_review_audit, post_review_logs, prepared_reviews,
     )),
    ("post-review audit cannot use pre-review logs",
     not cap._implementation_review_surface_ready(
         post_review_audit, pre_review_logs, prepared_reviews,
     )),
    ("pre/post structural digests are invariant",
     pre_structural_digest == post_structural_digest),
    ("review-target digest remains structural",
     pre_structural_digest != altered_target_digest),
)
check("F14 exact Work-98 pre/post review states are reachable and invariant",
      all(condition for _, condition in f14_conditions),
      tuple(label for label, condition in f14_conditions if not condition))


class CompleteReplayFixture:
    """Minimal already-canonical upstream replay surface for F15 only."""

    complete = True
    suite_digest = "6" * 64


complete_replay_fixture = CompleteReplayFixture()
matching_recorded_review = cap.IndependentReviewAttestation(
    cap.IndependentReviewStatus.SIGNED_OFF,
    cap.AUDIT4_WORKS,
    work98_attestation.reviewer,
    post_structural_digest,
    complete_replay_fixture.suite_digest,
    "independent mathematical attack completed",
    "independent implementation attack completed",
    "accepted after exact replay and review",
)
check("F15 recorded and EOF Work-98 reviewer identities must agree",
      cap._review_completes(
          matching_recorded_review,
          post_structural_digest,
          complete_replay_fixture,  # type: ignore[arg-type]
          post_review_audit,
          post_review_logs,
          post_review_artifacts,
      )
      and not cap._review_completes(
          replace(matching_recorded_review,
                  reviewer="DIFFERENT-recorded-reviewer"),
          post_structural_digest,
          complete_replay_fixture,  # type: ignore[arg-type]
          post_review_audit,
          post_review_logs,
          post_review_artifacts,
      ))

section("G. Canonical and certificate forgeries")
forgeries = cap.adversarial_forgery_panel(report)
check("G1 all direct seam forgeries fail canonical verification",
      len(forgeries) >= 20
      and all(not cap.verify_audit4_capstone_structure_only(item)
              for item in forgeries))
check("G2 caller self-attestation cannot complete",
      not cap.verify_audit4_capstone_structure_only(
          cap.forge_self_attestation(report)
      ))
check("G3 fake nonempty review audit cannot replace repository evidence",
      not cap.verify_audit4_capstone_structure_only(replace(
          report, work_review_audit=cap.WorkReviewAudit((), (), ()),
      )))
check("G4 review status and replay-certificate phase cannot substitute",
      (report.replay_certificate.complete
       and (report.independent_review.status
            is cap.IndependentReviewStatus.SIGNED_OFF) is signed_mode
       if FINAL_MODE else
       report.independent_review.status is cap.IndependentReviewStatus.PENDING
       and not report.replay_certificate.complete))
check("G5 complete replay certificates cannot be assembled from literals",
      rejects(lambda: cap.ReplaySuiteCertificate(
          report.replay_certificate.required_gate_ids, (), None,
          "FORGED_LITERAL_CERTIFICATE",
      ), TypeError)
      and rejects(lambda: cap.ReplaySuiteCertificate.from_result(
          cap.ReplaySuiteResult(
              (), report.replay_certificate.required_gate_ids,
          )
      ), ValueError, "fully passed exact replay result"))


if EXPECTED_CHECKS >= 0 and PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")

print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
print(
    "Work 98 final replay and certificate comparison passed."
    if FINAL_MODE else
    "Work 98 hardened draft remains fail closed at explicit phase debts.",
    flush=True,
)

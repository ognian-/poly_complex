"""Fail-closed Audit-4 integration and replay contracts (Work 98).

This module is an integration layer, not a new geometric theorem.  It binds
the twenty Work-79--98 stages to the Work-79 object/locality/source/research
contract, keeps every earned branch and nonclaim visible, and describes the
clean-cache replay which :mod:`experiments.exp113_audit4_capstone` performs.

Completion is deliberately two phase.  ``implementation_ready`` means that
all child stages and Work-79--97 reviews are frozen, repository surfaces agree,
and the exact replay certificate exists; it permits precisely the absent
Work-98 EOF review block and post-review log hash.  That flag remains true
after those two records are supplied.  ``campaign_complete`` additionally
requires all twenty committed review blocks and the literal repository-
recorded independent review to attest the structural and replay digests.  The
builder has no review argument, and review state is excluded from that digest.

The exact pre-review state freezes Works 79--97, all nineteen child review
blocks, every final child payload/hash/status, the completed theory synthesis,
and the canonical 36-gate replay certificate.  Work 98 is ready for independent
review while its EOF block, signed attestation, marker-98 repository transition,
and post-signoff confirmation remain deliberately mutable.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from datetime import datetime
from enum import Enum
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from typing import Iterable, Mapping, Sequence

from . import audit4_contracts as contracts


__all__ = [
    "AUDIT4_WORKS",
    "AUDIT4_CHILD_WORKS",
    "PENDING_CHECK_COUNT",
    "PhaseState",
    "ArtifactKind",
    "EvidenceKind",
    "LedgerActionKind",
    "IndependentReviewStatus",
    "ArtifactRecord",
    "ObjectRecord",
    "SourceAdapterRecord",
    "StableRecord",
    "EvidenceRecord",
    "VerdictRecord",
    "NonclaimRecord",
    "ReviewRequirement",
    "WorkReviewAttestation",
    "WorkReviewAudit",
    "DetectorRegisterRow",
    "DetectorOutcomeRecord",
    "DetectorAccountingContract",
    "LedgerPayloadRecord",
    "WorkLogContract",
    "ArtifactContentHash",
    "BackendTrustRecord",
    "GlobalProhibitionRecord",
    "CompletionStateContract",
    "TheoryClaimRecord",
    "PrefixSnapshot",
    "StageRecord",
    "ReplayGate",
    "GateReplayResult",
    "ReplaySuiteResult",
    "ReplayCertificateEntry",
    "PendingReplaySuiteCertificate",
    "ReplaySuiteCertificate",
    "RepositoryAudit",
    "DetectorCompositionAudit",
    "IndependentReviewAttestation",
    "Audit4Capstone",
    "RECORDED_INDEPENDENT_REVIEW",
    "RECORDED_REPLAY_SUITE_CERTIFICATE",
    "artifact_manifest",
    "object_manifest",
    "source_adapter_manifest",
    "stable_record_manifest",
    "evidence_manifest",
    "verdict_manifest",
    "nonclaim_manifest",
    "review_manifest",
    "audit_work_review_blocks",
    "parse_work_review_block",
    "detector_register_manifest",
    "detector_outcome_manifest",
    "detector_accounting_contract",
    "ledger_payload_manifest",
    "work_log_manifest",
    "artifact_hash_manifest",
    "backend_trust_manifest",
    "global_prohibition_manifest",
    "completion_state_manifest",
    "completion_state_matches",
    "theory_claim_manifest",
    "prefix_manifest",
    "stage_manifest",
    "historical_replay_manifest",
    "audit4_child_replay_manifest",
    "canonical_structural_digest",
    "recorded_independent_review",
    "build_audit4_capstone",
    "verify_audit4_capstone_structure_only",
    "verify_audit4_capstone",
    "audit_repository_surfaces",
    "audit_matroid2_profile_composition",
    "run_replay_gate",
    "parse_gate_summary",
    "replay_required_gates",
    "forge_artifact_omission",
    "forge_duplicate_stable_id",
    "forge_branch_status_mismatch",
    "forge_stale_expected_count",
    "forge_missing_source_hypothesis",
    "forge_broad_kernel_promotion",
    "forge_self_attestation",
    "adversarial_forgery_panel",
]


AUDIT4_WORKS = tuple(range(79, 99))
AUDIT4_CHILD_WORKS = tuple(range(79, 98))
PENDING_CHECK_COUNT = -1
PENDING_TEXT = "PENDING_AFTER_WORK97_PROMOTION"

# These two shared surfaces change in exactly one typed way at the Work-98
# review boundary.  Their normalized hashes retain every other byte while
# projecting the marker-97/planned and marker-98/final completion selections
# to the same sentinels.  The three Work-98-owned artifacts keep their older
# single-mutable-block normalization.
_COMPLETION_TRANSITION_ARTIFACTS = (
    "audit-4-coverage.md",
    "theorem-ledger.json",
)
_MUTABLE_BLOCK_ARTIFACTS = (
    "apoly/audit4_capstone.py",
    "experiments/exp113_audit4_capstone.py",
    "work-98.md",
)
_NORMALIZED_ARTIFACTS = (
    *_MUTABLE_BLOCK_ARTIFACTS,
    *_COMPLETION_TRANSITION_ARTIFACTS,
)

WORK79_CONTRACT_DIGEST = (
    "cd9035c9ecf69e76ae0217d12692201d9b8b4008991ea548e1dbf1c6f36dbc4f"
)


class PhaseState(str, Enum):
    PENDING_FREEZE = "pending-freeze"
    FINALIZED = "finalized"
    READY_FOR_INDEPENDENT_REVIEW = "ready-for-independent-review"


class ArtifactKind(str, Enum):
    SPECIFICATION = "specification"
    MODULE = "module"
    EXPERIMENT = "experiment"
    FORMALIZATION = "formalization"
    WORK_LOG = "work-log"
    COVERAGE = "coverage"
    LEDGER = "ledger"
    THEORY = "theory"


class EvidenceKind(str, Enum):
    DEFINITION = "definition"
    CONDITIONAL = "conditional"
    COMPUTED = "computed"
    REFUTATION = "refutation"
    PRESENTATION_ONLY = "presentation-only"
    MIXED_EXACT = "mixed-exact"
    INTEGRATION = "integration"


class LedgerActionKind(str, Enum):
    NEW_RECORD = "new-record"
    GUARDED_UPDATE = "guarded-update"


class IndependentReviewStatus(str, Enum):
    PENDING = "pending"
    SIGNED_OFF = "signed-off"


def _text(value: object, role: str) -> str:
    if type(value) is not str or not value.strip():
        raise TypeError(f"{role} must be nonempty text")
    return value


def _strings(
    value: object,
    role: str,
    *,
    allow_empty: bool = False,
    unique: bool = True,
) -> tuple[str, ...]:
    if type(value) is not tuple or any(
        type(item) is not str or not item for item in value
    ):
        raise TypeError(f"{role} must be an exact tuple of nonempty strings")
    if not allow_empty and not value:
        raise ValueError(f"{role} must be nonempty")
    if unique and len(value) != len(set(value)):
        raise ValueError(f"{role} must not contain duplicates")
    return value


def _works(
    value: object,
    role: str,
    *,
    allow_empty: bool = False,
) -> tuple[int, ...]:
    if type(value) is not tuple or any(type(item) is not int for item in value):
        raise TypeError(f"{role} must be an exact tuple of integer Works")
    if not allow_empty and not value:
        raise ValueError(f"{role} must be nonempty")
    if len(value) != len(set(value)) or tuple(sorted(value)) != value:
        raise ValueError(f"{role} must be unique and sorted")
    return value


def _work(value: object, role: str = "Work") -> int:
    if type(value) is not int or value not in AUDIT4_WORKS:
        raise TypeError(f"{role} must be a literal integer in 79..98")
    return value


def _digest_text(value: object, role: str) -> str:
    _text(value, role)
    if len(value) != 64 or any(character not in "0123456789abcdef" for character in value):
        raise ValueError(f"{role} must be a lowercase SHA-256 digest")
    return value


def _optional_digest(value: object, role: str) -> str | None:
    if value is None:
        return None
    return _digest_text(value, role)


def _workspace_path(value: object, role: str) -> str:
    path = Path(_text(value, role))
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"{role} must be workspace-relative and nonescaping")
    return str(path)


def _jsonable(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return _jsonable(asdict(value))
    if isinstance(value, Mapping):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_jsonable(item) for item in value]
    return value


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _jsonable(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


@dataclass(frozen=True)
class ArtifactRecord:
    identifier: str
    path: str
    kind: ArtifactKind
    required_by_works: tuple[int, ...]

    def __post_init__(self) -> None:
        _text(self.identifier, "artifact identifier")
        _workspace_path(self.path, "artifact path")
        if type(self.kind) is not ArtifactKind:
            raise TypeError("artifact kind must be exact")
        _works(self.required_by_works, "artifact Works")


@dataclass(frozen=True)
class ObjectRecord:
    identifier: str
    work: int
    exact_type: str
    builder_paths: tuple[str, ...]
    exact_scope: str
    headline_facts: tuple[str, ...]
    exact_nonclaims: tuple[str, ...]
    contract_digest: str

    def __post_init__(self) -> None:
        _text(self.identifier, "object identifier")
        _work(self.work, "object Work")
        _text(self.exact_type, "object exact type")
        _strings(self.builder_paths, "object builder paths")
        _text(self.exact_scope, "object exact scope")
        _strings(self.headline_facts, "object headline facts")
        _strings(self.exact_nonclaims, "object exact nonclaims")
        _digest_text(self.contract_digest, "object contract digest")
        if self.contract_digest != _sha256((
            self.identifier, self.work, self.exact_type, self.builder_paths,
            self.exact_scope, self.headline_facts, self.exact_nonclaims,
        )):
            raise ValueError("object contract digest is not canonical")


@dataclass(frozen=True)
class SourceAdapterRecord:
    identifier: str
    source_identifier: str
    source_hypotheses: tuple[str, ...]
    obligation_ids: tuple[str, ...]
    obligation_kinds: tuple[str, ...]
    result_type: str
    terminal_work: int
    disposition: str
    phase: PhaseState

    def __post_init__(self) -> None:
        _text(self.identifier, "source-adapter identifier")
        _text(self.source_identifier, "source identifier")
        _strings(self.source_hypotheses, "source hypotheses")
        _strings(self.obligation_ids, "source obligations")
        _strings(self.obligation_kinds, "source obligation kinds", unique=False)
        if len(self.obligation_ids) != len(self.obligation_kinds):
            raise ValueError("every source obligation needs one kind")
        _text(self.result_type, "source-adapter result type")
        _work(self.terminal_work, "source-adapter terminal Work")
        _text(self.disposition, "source-adapter disposition")
        if type(self.phase) is not PhaseState:
            raise TypeError("source-adapter phase must be exact")
        if self.phase is PhaseState.PENDING_FREEZE:
            if self.disposition != PENDING_TEXT:
                raise ValueError("a pending source adapter needs the exact pending sentinel")
        elif self.disposition == PENDING_TEXT:
            raise ValueError("a finalized source adapter cannot retain a pending sentinel")


@dataclass(frozen=True)
class StableRecord:
    identifier: str
    work: int
    action: LedgerActionKind
    object_id: str
    expected_status: str
    expected_evidence_paths: tuple[str, ...]
    inherited_scope: bool
    scope_guard: str
    phase: PhaseState

    def __post_init__(self) -> None:
        _text(self.identifier, "stable identifier")
        _work(self.work, "stable-record Work")
        if type(self.action) is not LedgerActionKind:
            raise TypeError("stable-record action must be exact")
        _text(self.object_id, "stable-record object ID")
        _text(self.expected_status, "stable-record status")
        _strings(
            self.expected_evidence_paths,
            "stable-record evidence paths",
            allow_empty=False,
        )
        for path in self.expected_evidence_paths:
            _workspace_path(path, "stable-record evidence path")
        if type(self.inherited_scope) is not bool:
            raise TypeError("stable-record inherited-scope bit must be Boolean")
        _text(self.scope_guard, "stable-record scope guard")
        if type(self.phase) is not PhaseState:
            raise TypeError("stable-record phase must be exact")
        if self.inherited_scope != (self.action is LedgerActionKind.GUARDED_UPDATE):
            raise ValueError("only guarded updates may retain inherited scope")


@dataclass(frozen=True)
class EvidenceRecord:
    identifier: str
    work: int
    kind: EvidenceKind
    builder_paths: tuple[str, ...]
    artifact_paths: tuple[str, ...]
    expected_checks: int
    phase: PhaseState
    exact_claim: str

    def __post_init__(self) -> None:
        _text(self.identifier, "evidence identifier")
        _work(self.work, "evidence Work")
        if type(self.kind) is not EvidenceKind:
            raise TypeError("evidence kind must be exact")
        _strings(self.builder_paths, "evidence builder paths")
        _strings(self.artifact_paths, "evidence artifact paths")
        for path in self.artifact_paths:
            _workspace_path(path, "evidence artifact path")
        if type(self.expected_checks) is not int:
            raise TypeError("expected checks must be a literal integer")
        if type(self.phase) is not PhaseState:
            raise TypeError("evidence phase must be exact")
        if self.phase is PhaseState.PENDING_FREEZE:
            if self.expected_checks != PENDING_CHECK_COUNT:
                raise ValueError("pending evidence must not freeze a check count")
        elif self.expected_checks <= 0:
            raise ValueError("finalized evidence needs a positive external count")
        _text(self.exact_claim, "evidence exact claim")


@dataclass(frozen=True)
class VerdictRecord:
    identifier: str
    work: int
    branch: str
    stable_statuses: tuple[tuple[str, str], ...]
    exact_scope: str
    required_ledger_fragments: tuple[str, ...]
    forbidden_promotion: str
    phase: PhaseState

    def __post_init__(self) -> None:
        _text(self.identifier, "verdict identifier")
        _work(self.work, "verdict Work")
        _text(self.branch, "verdict branch")
        if type(self.stable_statuses) is not tuple or any(
            type(row) is not tuple or len(row) != 2
            or any(type(item) is not str or not item for item in row)
            for row in self.stable_statuses
        ):
            raise TypeError("verdict statuses must be exact string pairs")
        if len(tuple(row[0] for row in self.stable_statuses)) \
                != len(set(row[0] for row in self.stable_statuses)):
            raise ValueError("verdict statuses contain a duplicate stable ID")
        _text(self.exact_scope, "verdict exact scope")
        _strings(
            self.required_ledger_fragments,
            "verdict ledger fragments",
            allow_empty=self.phase is PhaseState.PENDING_FREEZE,
        )
        _text(self.forbidden_promotion, "verdict forbidden promotion")
        if type(self.phase) is not PhaseState:
            raise TypeError("verdict phase must be exact")
        if self.phase is PhaseState.PENDING_FREEZE:
            if self.branch != PENDING_TEXT:
                raise ValueError("a pending verdict needs the exact pending sentinel")
        elif self.branch == PENDING_TEXT:
            raise ValueError("a finalized verdict cannot retain a pending sentinel")


@dataclass(frozen=True)
class NonclaimRecord:
    identifier: str
    work: int
    statements: tuple[str, ...]
    retained_terms: tuple[str, ...]
    statements_sha256: str

    def __post_init__(self) -> None:
        _text(self.identifier, "nonclaim identifier")
        _work(self.work, "nonclaim Work")
        _strings(self.statements, "nonclaim statements")
        _strings(self.retained_terms, "nonclaim retained terms")
        _digest_text(self.statements_sha256, "nonclaim statement digest")
        if self.statements_sha256 != _sha256(self.statements):
            raise ValueError("nonclaim tuple digest is not canonical")


@dataclass(frozen=True)
class ReviewRequirement:
    identifier: str
    work: int
    principal_independent_check: str
    mandatory_adversarial_controls: tuple[str, ...]
    mandatory_attack_classes: tuple[str, ...]
    mathematical_attack_required: bool
    implementation_attack_required: bool
    attestation_artifact: str
    target_artifacts: tuple[str, ...]
    target_digest: str | None
    target_debt: str | None
    target_digest_omission: str | None
    replay_gate_identifier: str
    replay_expected_checks: int
    replay_suite_digest_required: bool
    phase: PhaseState

    def __post_init__(self) -> None:
        _text(self.identifier, "review identifier")
        _work(self.work, "review Work")
        if type(self.phase) is not PhaseState:
            raise TypeError("review phase must be exact")
        _text(self.principal_independent_check, "principal independent check")
        _strings(self.mandatory_adversarial_controls, "review controls")
        _strings(
            self.mandatory_attack_classes,
            "review attack classes",
            unique=False,
        )
        if len(self.mandatory_attack_classes) \
                != len(self.mandatory_adversarial_controls):
            raise ValueError("every review control needs one registered attack class")
        if any(item not in {"mathematical", "implementation"}
               for item in self.mandatory_attack_classes):
            raise ValueError("review attack classes are closed")
        if any(type(value) is not bool for value in (
            self.mathematical_attack_required,
            self.implementation_attack_required,
            self.replay_suite_digest_required,
        )):
            raise TypeError("review attack flags must be Boolean")
        if self.mathematical_attack_required \
                != ("mathematical" in self.mandatory_attack_classes) \
                or self.implementation_attack_required \
                != ("implementation" in self.mandatory_attack_classes):
            raise ValueError("review attack flags must match registered classes")
        if self.attestation_artifact != f"work-{self.work}.md":
            raise ValueError("each review attestation belongs to its exact Work log")
        _strings(self.target_artifacts, "review target artifacts")
        for path in self.target_artifacts:
            _workspace_path(path, "review target artifact")
        _optional_digest(self.target_digest, "review target digest")
        if self.target_debt is not None:
            _text(self.target_debt, "review target debt")
        if self.target_digest_omission is not None:
            _text(self.target_digest_omission, "review target-digest omission")
        if (self.target_digest is None) == (self.target_debt is None):
            raise ValueError("review target needs exactly one digest or debt")
        if self.target_digest_omission is not None and self.work != 98:
            raise ValueError("only Work 98 has a self-target digest omission")
        if self.work == 98 and self.phase is not PhaseState.PENDING_FREEZE \
                and self.target_digest is None:
            raise ValueError("review-ready Work 98 needs its exact target digest")
        _text(self.replay_gate_identifier, "review replay gate")
        if type(self.replay_expected_checks) is not int:
            raise TypeError("review replay checks must be an exact integer")
        if self.replay_expected_checks <= 0 \
                and self.phase is not PhaseState.PENDING_FREEZE:
            raise ValueError("a nonpending review needs a positive replay count")
        if self.replay_suite_digest_required is not (self.work == 98):
            raise ValueError("only Work 98 binds the whole replay-suite digest")


@dataclass(frozen=True)
class WorkReviewAttestation:
    work: int
    reviewed_at: str
    reviewer: str
    independent: bool
    prefix_sha256: str
    artifact_hashes: tuple[tuple[str, str], ...]
    bundle_sha256: str
    attacks: tuple[tuple[str, str, str, bool], ...]
    findings: tuple[str, ...]
    repairs: tuple[str, ...]
    replay: tuple[tuple[str, int, bool, str, str], ...]
    replay_suite_digest: str | None
    accepted_disposition: str
    accepted_statuses: tuple[tuple[str, str], ...]
    accepted_scope: str

    def __post_init__(self) -> None:
        _work(self.work, "review-attestation Work")
        timestamp = _text(self.reviewed_at, "review timestamp")
        if not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z",
            timestamp,
        ):
            raise ValueError("review timestamp must be an exact UTC instant")
        try:
            if datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ").strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            ) != timestamp:
                raise ValueError
        except ValueError as error:
            raise ValueError("review timestamp is not a real UTC instant") from error
        reviewer = _text(self.reviewer, "reviewer identity")
        if reviewer.strip().lower() in {"anonymous", "unknown", "n/a", "self"}:
            raise ValueError("reviewer identity may not be anonymous")
        if self.independent is not True:
            raise ValueError("review attestation must state independence")
        _digest_text(self.prefix_sha256, "review prefix digest")
        if type(self.artifact_hashes) is not tuple or not self.artifact_hashes:
            raise TypeError("review artifacts must be a nonempty exact tuple")
        for row in self.artifact_hashes:
            if type(row) is not tuple or len(row) != 2:
                raise TypeError("review artifact rows must be exact pairs")
            _workspace_path(row[0], "review artifact path")
            _digest_text(row[1], "review artifact digest")
        if len({path for path, _ in self.artifact_hashes}) \
                != len(self.artifact_hashes):
            raise ValueError("review artifact paths must be unique")
        _digest_text(self.bundle_sha256, "review artifact bundle digest")
        if self.bundle_sha256 != _sha256(self.artifact_hashes):
            raise ValueError("review artifact bundle digest is not canonical")
        if type(self.attacks) is not tuple or not self.attacks:
            raise TypeError("review needs explicit attacks")
        for row in self.attacks:
            if type(row) is not tuple or len(row) != 4 \
                    or type(row[0]) is not str or not row[0] \
                    or type(row[1]) is not str or not row[1] \
                    or type(row[2]) is not str or not row[2] \
                    or type(row[3]) is not bool:
                raise TypeError(
                    "review attacks must be kind/control/description/pass tuples"
                )
        if not all(row[3] for row in self.attacks):
            raise ValueError("a review with a failed attack cannot attest acceptance")
        _strings(self.findings, "review findings")
        _strings(self.repairs, "review repairs")
        if type(self.replay) is not tuple or not self.replay:
            raise TypeError("review needs an explicit replay tuple")
        for row in self.replay:
            if type(row) is not tuple or len(row) != 5 \
                    or type(row[0]) is not str or not row[0] \
                    or type(row[1]) is not int or row[1] <= 0 \
                    or row[2] is not True \
                    or type(row[3]) is not str or not row[3]:
                raise TypeError("review replay rows must be successful exact tuples")
            _digest_text(row[4], "review replay stdout digest")
            if row[4] != hashlib.sha256(row[3].encode("utf-8")).hexdigest():
                raise ValueError("review replay stdout digest is not canonical")
        _optional_digest(self.replay_suite_digest, "review replay-suite digest")
        _text(self.accepted_disposition, "accepted review disposition")
        if type(self.accepted_statuses) is not tuple \
                or any(type(row) is not tuple or len(row) != 2
                       or any(type(value) is not str or not value for value in row)
                       for row in self.accepted_statuses):
            raise TypeError("accepted statuses must be exact string pairs")
        _text(self.accepted_scope, "accepted review scope")


@dataclass(frozen=True)
class WorkReviewAudit:
    attestations: tuple[WorkReviewAttestation, ...]
    errors: tuple[str, ...]
    debts: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.attestations) is not tuple or any(
            type(item) is not WorkReviewAttestation for item in self.attestations
        ):
            raise TypeError("review audit attestations must have exact types")
        _strings(self.errors, "review audit errors", allow_empty=True,
                 unique=False)
        _strings(self.debts, "review audit debts", allow_empty=True)

    @property
    def valid(self) -> bool:
        return not self.errors and not self.debts


@dataclass(frozen=True)
class DetectorRegisterRow:
    relation: str
    owner_unit_ids: tuple[str, ...]
    repaired_question: str
    first_required_map: str
    success_signal: str
    early_kill_signal: str

    def __post_init__(self) -> None:
        _text(self.relation, "detector relation")
        _strings(self.owner_unit_ids, "detector owner unit IDs")
        for field in (
            "repaired_question", "first_required_map", "success_signal",
            "early_kill_signal",
        ):
            _text(getattr(self, field), f"detector {field}")


@dataclass(frozen=True)
class DetectorOutcomeRecord:
    unit_id: str
    disposition: str
    first_required_map_result: str
    success_signal_result: str
    early_kill_signal_result: str
    typed_map: bool
    successful_central_detector: bool
    required_attack_sha256: str
    exact_nonclaim_sha256: str | None
    witness_digest: str | None
    unit_digest: str | None
    phase_debt: str | None

    def __post_init__(self) -> None:
        _text(self.unit_id, "detector-outcome unit ID")
        if self.disposition not in (
            "proved-map", "computed-map", "finite-evidence",
            "conditional-bridge", "exact-obstruction",
            "rejected-type-mismatch",
        ):
            raise ValueError("unknown detector disposition")
        for field in (
            "first_required_map_result", "success_signal_result",
            "early_kill_signal_result",
        ):
            _text(getattr(self, field), f"detector outcome {field}")
        if any(type(value) is not bool for value in (
            self.typed_map, self.successful_central_detector,
        )):
            raise TypeError("detector outcome flags must be Boolean")
        _digest_text(self.required_attack_sha256, "detector attack digest")
        for field in (
            "exact_nonclaim_sha256", "witness_digest", "unit_digest",
        ):
            _optional_digest(getattr(self, field), f"detector {field}")
        if self.phase_debt is not None:
            _text(self.phase_debt, "detector outcome phase debt")
        pending = (
            self.exact_nonclaim_sha256 is None
            or self.witness_digest is None
            or self.unit_digest is None
        )
        if pending != (self.phase_debt is not None):
            raise ValueError("detector draft digests and debt must agree")


@dataclass(frozen=True)
class DetectorAccountingContract:
    typed_map_unit_ids: tuple[str, ...]
    successful_central_detector_unit_ids: tuple[str, ...]
    theorem_ledger_promotion_unit_ids: tuple[str, ...]
    prior_verdict_update_unit_ids: tuple[str, ...]
    earlier_verdict_reopened: bool
    gk_discharged: bool
    aggregate_digest: str | None
    phase_debt: str | None

    def __post_init__(self) -> None:
        _strings(self.typed_map_unit_ids, "typed detector-map IDs")
        _strings(self.successful_central_detector_unit_ids,
                 "successful central detector IDs")
        _strings(self.theorem_ledger_promotion_unit_ids,
                 "detector theorem/ledger promotions", allow_empty=True)
        _strings(self.prior_verdict_update_unit_ids,
                 "detector prior-verdict updates", allow_empty=True)
        if any(type(value) is not bool for value in (
            self.earlier_verdict_reopened, self.gk_discharged,
        )):
            raise TypeError("detector accounting flags must be Boolean")
        _optional_digest(self.aggregate_digest, "detector aggregate digest")
        if self.phase_debt is not None:
            _text(self.phase_debt, "detector accounting phase debt")
        if (self.aggregate_digest is None) != (self.phase_debt is not None):
            raise ValueError("detector aggregate digest and debt must agree")
        if (
            self.typed_map_unit_ids != (
                "assoc-1", "assoc-2", "share-1", "fi-1", "mono-1",
                "kz-1", "matroid-2",
            )
            or self.successful_central_detector_unit_ids != ("matroid-2",)
            or self.theorem_ledger_promotion_unit_ids != ()
            or self.prior_verdict_update_unit_ids != ()
            or self.earlier_verdict_reopened
            or self.gk_discharged
        ):
            raise ValueError("detector aggregate crossed its exact accounting boundary")


@dataclass(frozen=True)
class LedgerPayloadRecord:
    identifier: str
    work: int
    action: LedgerActionKind
    canonical_payload_json: str
    expected_payload_sha256: str
    artifact_paths: tuple[str, ...]
    coverage_fields: tuple[str, str, str, str]
    expected_coverage_sha256: str
    final: bool
    phase_debt: str | None

    def __post_init__(self) -> None:
        _text(self.identifier, "ledger-payload identifier")
        _work(self.work, "ledger-payload Work")
        if type(self.action) is not LedgerActionKind:
            raise TypeError("ledger-payload action must be exact")
        _text(self.canonical_payload_json, "canonical ledger payload")
        _digest_text(self.expected_payload_sha256, "ledger payload digest")
        _strings(self.artifact_paths, "ledger artifact paths")
        if type(self.coverage_fields) is not tuple \
                or len(self.coverage_fields) != 4 \
                or any(type(item) is not str or not item
                       for item in self.coverage_fields):
            raise TypeError("coverage must retain all four exact fields")
        _digest_text(self.expected_coverage_sha256, "coverage row digest")
        if type(self.final) is not bool:
            raise TypeError("ledger final bit must be Boolean")
        if self.phase_debt is not None:
            _text(self.phase_debt, "ledger-payload phase debt")
        if self.final == (self.phase_debt is not None):
            raise ValueError("only nonfinal ledger payloads carry phase debt")
        payload = json.loads(self.canonical_payload_json)
        if type(payload) is not dict or payload.get("id") != self.identifier:
            raise ValueError("ledger payload does not bind its stable ID")
        if tuple(payload.get("evidence", ())) != self.artifact_paths:
            raise ValueError("ledger payload and artifact list disagree")
        if _sha256(payload) != self.expected_payload_sha256:
            raise ValueError("ledger payload digest is not canonical")
        if _sha256(self.coverage_fields) != self.expected_coverage_sha256:
            raise ValueError("coverage row digest is not canonical")


@dataclass(frozen=True)
class WorkLogContract:
    work: int
    path: str
    evidence_fragments: tuple[str, ...]
    verdict_fragments: tuple[str, ...]
    nonclaim_fragments: tuple[str, ...]
    review_fragments: tuple[str, ...]
    fragment_digest: str | None
    phase_debt: str | None
    pre_review_prefix_sha256: str | None
    standardized_review_block_sha256: str | None
    review_block_debt: str | None

    def __post_init__(self) -> None:
        _work(self.work, "work-log contract Work")
        _workspace_path(self.path, "work-log path")
        fragments = (
            self.evidence_fragments, self.verdict_fragments,
            self.nonclaim_fragments, self.review_fragments,
        )
        for index, values in enumerate(fragments):
            _strings(values, f"work-log fragment family {index}",
                     allow_empty=self.phase_debt is not None)
        _optional_digest(self.fragment_digest, "work-log fragment digest")
        if self.phase_debt is not None:
            _text(self.phase_debt, "work-log phase debt")
        if (self.fragment_digest is None) != (self.phase_debt is not None):
            raise ValueError("work-log digest and debt must agree")
        if self.fragment_digest is not None \
                and self.fragment_digest != _sha256(fragments):
            raise ValueError("work-log fragment digest is not canonical")
        _optional_digest(
            self.pre_review_prefix_sha256,
            "pre-review Work-log prefix digest",
        )
        _optional_digest(
            self.standardized_review_block_sha256,
            "standardized review-block digest",
        )
        if self.review_block_debt is not None:
            _text(self.review_block_debt, "review-block debt")
            if self.review_block_debt \
                    != f"PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_{self.work}":
                raise ValueError("review-block debt must be the exact missing-block debt")
            if self.standardized_review_block_sha256 is not None:
                raise ValueError("a missing review block cannot have a block digest")
            if self.work == 98 and self.phase_debt is None \
                    and self.pre_review_prefix_sha256 is None:
                raise ValueError(
                    "a final Work-98 missing-block state needs its frozen prefix"
                )
            # Both the initial unfrozen state and the exact prepared state are
            # representable while Work 98 itself is a draft.  Once its log
            # fragments are final, only the prepared state remains legal.
        elif self.pre_review_prefix_sha256 is None \
                or self.standardized_review_block_sha256 is None:
            raise ValueError("a completed review needs prefix and block digests")


@dataclass(frozen=True)
class ArtifactContentHash:
    work: int
    path: str
    sha256: str | None
    normalized: bool
    phase_debt: str | None
    omission_reason: str | None

    def __post_init__(self) -> None:
        _work(self.work, "artifact-hash Work")
        _workspace_path(self.path, "artifact-hash path")
        _optional_digest(self.sha256, "artifact content hash")
        if type(self.normalized) is not bool:
            raise TypeError("artifact normalization bit must be Boolean")
        if self.phase_debt is not None:
            _text(self.phase_debt, "artifact-hash phase debt")
        if self.omission_reason is not None:
            _text(self.omission_reason, "artifact-hash omission reason")
        if sum(item is not None for item in (
            self.sha256, self.phase_debt, self.omission_reason,
        )) != 1:
            raise ValueError("artifact hash needs one digest, debt, or omission")
        if self.omission_reason is not None and not self.normalized:
            raise ValueError("a deliberate self-hash omission must name normalization")

    @property
    def complete(self) -> bool:
        return self.sha256 is not None or self.omission_reason is not None


@dataclass(frozen=True)
class BackendTrustRecord:
    identifier: str
    command: tuple[str, ...]
    expected_version: str

    def __post_init__(self) -> None:
        _text(self.identifier, "backend identifier")
        _strings(self.command, "backend command")
        _text(self.expected_version, "backend expected version")


@dataclass(frozen=True)
class GlobalProhibitionRecord:
    identifier: str
    forbidden_fragment: str

    def __post_init__(self) -> None:
        _text(self.identifier, "global prohibition identifier")
        _text(self.forbidden_fragment, "global forbidden fragment")


@dataclass(frozen=True)
class CompletionStateContract:
    identifier: str
    marker: int
    work98_payload_json: str | None
    work98_payload_sha256: str | None
    work98_artifacts: tuple[str, ...]
    work98_coverage_sha256: str | None
    review_status: IndependentReviewStatus
    phase_debt: str | None

    def __post_init__(self) -> None:
        _text(self.identifier, "completion-state identifier")
        if type(self.marker) is not int or self.marker not in (97, 98):
            raise ValueError("completion marker must be exactly 97 or 98")
        if self.work98_payload_json is not None:
            _text(self.work98_payload_json, "Work-98 completion payload")
        _optional_digest(self.work98_payload_sha256, "Work-98 payload digest")
        _strings(self.work98_artifacts, "Work-98 artifact list",
                 allow_empty=self.phase_debt is not None)
        _optional_digest(self.work98_coverage_sha256, "Work-98 coverage digest")
        if type(self.review_status) is not IndependentReviewStatus:
            raise TypeError("completion review status must be exact")
        if self.phase_debt is not None:
            _text(self.phase_debt, "completion-state debt")
        if self.work98_payload_json is not None:
            payload = json.loads(self.work98_payload_json)
            if type(payload) is not dict or payload.get("id") != "audit4.capstone" \
                    or _sha256(payload) != self.work98_payload_sha256:
                raise ValueError("Work-98 completion payload is not canonical")
        if self.phase_debt is None:
            if self.work98_payload_json is None \
                    or self.work98_payload_sha256 is None \
                    or not self.work98_artifacts \
                    or self.work98_coverage_sha256 is None:
                raise ValueError("a debt-free completion state needs exact final data")
        elif self.identifier == "signed-final" and (
            self.work98_payload_json is not None
            or self.work98_payload_sha256 is not None
            or self.work98_artifacts
            or self.work98_coverage_sha256 is not None
        ):
            raise ValueError("a draft signed-final state may not mix partial data")
        if self.identifier == "pending-review":
            if self.marker != 97 \
                    or self.review_status is not IndependentReviewStatus.PENDING \
                    or self.phase_debt is not None:
                raise ValueError("pending-review state is not exact")
        elif self.identifier == "signed-final":
            if self.marker != 98 \
                    or self.review_status is not IndependentReviewStatus.SIGNED_OFF:
                raise ValueError("signed-final state is not exact")
        else:
            raise ValueError("unknown completion state")


@dataclass(frozen=True)
class TheoryClaimRecord:
    section: str
    exact_heading: str
    earned_branch: str
    required_fragments: tuple[str, ...]
    forbidden_fragments: tuple[str, ...]
    phase: PhaseState
    phase_debt: str | None

    def __post_init__(self) -> None:
        _text(self.section, "theory section")
        _text(self.exact_heading, "theory exact heading")
        _text(self.earned_branch, "theory earned branch")
        _strings(
            self.required_fragments,
            "theory required fragments",
            allow_empty=self.phase is PhaseState.PENDING_FREEZE,
        )
        _strings(self.forbidden_fragments, "theory forbidden fragments")
        if type(self.phase) is not PhaseState:
            raise TypeError("theory phase must be exact")
        if self.phase_debt is not None:
            _text(self.phase_debt, "theory phase debt")
        if (self.phase is PhaseState.PENDING_FREEZE) \
                != (self.phase_debt is not None):
            raise ValueError("theory pending phase and debt must agree")


@dataclass(frozen=True)
class PrefixSnapshot:
    identifier: str
    coverage_path: str
    record_count: int
    records_sha256: str
    artifact_mapping_sha256: str
    ordered_artifacts_sha256: str
    human_four_field_sha256: str

    def __post_init__(self) -> None:
        _text(self.identifier, "prefix identifier")
        _workspace_path(self.coverage_path, "prefix coverage path")
        if type(self.record_count) is not int or self.record_count <= 0:
            raise TypeError("prefix record count must be positive")
        for field in (
            "records_sha256", "artifact_mapping_sha256",
            "ordered_artifacts_sha256", "human_four_field_sha256",
        ):
            _digest_text(getattr(self, field), field)


@dataclass(frozen=True)
class StageRecord:
    work: int
    title: str
    experiment_path: str
    experiment_number: int
    artifact_paths: tuple[str, ...]
    object_ids: tuple[str, ...]
    stable_ids: tuple[str, ...]
    evidence_id: str
    verdict_id: str
    nonclaim_id: str
    review_id: str
    phase: PhaseState

    def __post_init__(self) -> None:
        _work(self.work, "stage Work")
        _text(self.title, "stage title")
        _workspace_path(self.experiment_path, "stage experiment path")
        if type(self.experiment_number) is not int \
                or self.experiment_number != self.work + 15:
            raise ValueError("every stage must satisfy exp = Work + 15")
        _strings(self.artifact_paths, "stage artifact paths")
        _strings(self.object_ids, "stage object IDs")
        _strings(self.stable_ids, "stage stable IDs")
        for field in ("evidence_id", "verdict_id", "nonclaim_id", "review_id"):
            _text(getattr(self, field), f"stage {field}")
        if type(self.phase) is not PhaseState:
            raise TypeError("stage phase must be exact")


@dataclass(frozen=True)
class ReplayGate:
    identifier: str
    work: int | None
    experiment_number: int
    path: str
    expected_checks: int
    completion_fragment: str
    summary_pattern: str
    phase: PhaseState
    historical: bool

    def __post_init__(self) -> None:
        _text(self.identifier, "replay-gate identifier")
        if self.work is not None:
            _work(self.work, "replay-gate Work")
            if self.experiment_number != self.work + 15:
                raise ValueError("Audit-4 replay gate must satisfy exp=Work+15")
        elif type(self.experiment_number) is not int or self.experiment_number <= 0:
            raise TypeError("historical experiment number must be positive")
        _workspace_path(self.path, "replay-gate path")
        if type(self.expected_checks) is not int:
            raise TypeError("replay expected checks must be literal integer")
        _text(self.completion_fragment, "replay completion fragment")
        _text(self.summary_pattern, "replay summary pattern")
        if type(self.phase) is not PhaseState:
            raise TypeError("replay phase must be exact")
        if type(self.historical) is not bool:
            raise TypeError("historical replay bit must be Boolean")
        if self.phase is PhaseState.PENDING_FREEZE:
            if self.expected_checks != PENDING_CHECK_COUNT \
                    or self.completion_fragment != PENDING_TEXT \
                    or self.summary_pattern != PENDING_TEXT:
                raise ValueError("pending replay gates may freeze neither count nor marker")
        elif self.expected_checks <= 0 \
                or PENDING_TEXT in (self.completion_fragment, self.summary_pattern):
            raise ValueError("final replay gates need positive external expectations")
        else:
            try:
                compiled = re.compile(self.summary_pattern, re.MULTILINE)
            except re.error as error:
                raise ValueError("invalid gate-specific summary pattern") from error
            if "count" not in compiled.groupindex:
                raise ValueError("summary pattern needs one named count capture")


@dataclass(frozen=True)
class GateReplayResult:
    gate_identifier: str
    path: str
    expected_checks: int
    observed_checks: int | None
    summary_line_count: int
    exit_code: int
    completion_seen: bool
    stdout_sha256: str
    stderr_sha256: str
    cache_root: str
    interpreter_parent_first_on_path: bool

    def __post_init__(self) -> None:
        _text(self.gate_identifier, "gate-result identifier")
        _workspace_path(self.path, "gate-result path")
        if any(type(value) is not int for value in (
            self.expected_checks, self.summary_line_count, self.exit_code,
        )):
            raise TypeError("gate-result integer fields must be exact")
        if self.observed_checks is not None and type(self.observed_checks) is not int:
            raise TypeError("observed checks must be an exact integer or None")
        if any(type(value) is not bool for value in (
            self.completion_seen, self.interpreter_parent_first_on_path,
        )):
            raise TypeError("gate-result flags must be Boolean")
        _digest_text(self.stdout_sha256, "gate stdout digest")
        _digest_text(self.stderr_sha256, "gate stderr digest")
        _text(self.cache_root, "gate cache root")

    @property
    def passed(self) -> bool:
        return bool(
            self.exit_code == 0
            and self.expected_checks > 0
            and self.observed_checks == self.expected_checks
            and self.summary_line_count == 1
            and self.completion_seen
            and self.interpreter_parent_first_on_path
        )


@dataclass(frozen=True)
class ReplaySuiteResult:
    results: tuple[GateReplayResult, ...]
    required_gate_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.results) is not tuple or any(
            type(item) is not GateReplayResult for item in self.results
        ):
            raise TypeError("replay results must be exact GateReplayResult rows")
        _strings(self.required_gate_ids, "required replay gate IDs")

    @property
    def passed(self) -> bool:
        ids = tuple(item.gate_identifier for item in self.results)
        cache_roots = tuple(item.cache_root for item in self.results)
        return bool(
            ids == self.required_gate_ids
            and len(cache_roots) == len(set(cache_roots))
            and all(item.passed for item in self.results)
        )

    @property
    def result_digests(self) -> tuple[str, ...]:
        # The random external-cache pathname is deliberately excluded.  Its
        # externality and pairwise uniqueness are checked by ``passed``;
        # retaining the nonce would make an otherwise identical replay
        # certificate irreproducible.
        return tuple(_sha256((
            "audit4-gate-result-v1", item.gate_identifier, item.path,
            item.expected_checks, item.observed_checks,
            item.summary_line_count, item.exit_code, item.completion_seen,
            item.stdout_sha256, item.stderr_sha256,
            item.interpreter_parent_first_on_path,
        )) for item in self.results)

    @property
    def certificate_digest(self) -> str:
        certificate = ReplaySuiteCertificate.from_result(self)
        assert certificate.suite_digest is not None
        return certificate.suite_digest


@dataclass(frozen=True)
class ReplayCertificateEntry:
    gate_identifier: str
    path: str
    expected_checks: int
    observed_checks: int
    stdout_sha256: str
    stderr_sha256: str
    result_digest: str

    def __post_init__(self) -> None:
        _text(self.gate_identifier, "certificate-entry gate")
        _workspace_path(self.path, "certificate-entry path")
        if type(self.expected_checks) is not int \
                or type(self.observed_checks) is not int \
                or self.expected_checks <= 0 \
                or self.observed_checks != self.expected_checks:
            raise ValueError("certificate-entry counts must be exact and passed")
        _digest_text(self.stdout_sha256, "certificate-entry stdout digest")
        _digest_text(self.stderr_sha256, "certificate-entry stderr digest")
        _digest_text(self.result_digest, "certificate-entry result digest")
        canonical = _sha256((
            "audit4-gate-result-v1", self.gate_identifier, self.path,
            self.expected_checks, self.observed_checks,
            1, 0, True, self.stdout_sha256, self.stderr_sha256, True,
        ))
        if self.result_digest != canonical:
            raise ValueError("certificate-entry result digest is not canonical")


@dataclass(frozen=True)
class PendingReplaySuiteCertificate:
    required_gate_ids: tuple[str, ...]
    phase_debt: str

    def __post_init__(self) -> None:
        _strings(self.required_gate_ids, "pending-certificate gate IDs")
        _text(self.phase_debt, "pending replay-suite phase debt")

    @property
    def entries(self) -> tuple[ReplayCertificateEntry, ...]:
        return ()

    @property
    def result_digests(self) -> tuple[str, ...]:
        return ()

    @property
    def suite_digest(self) -> None:
        return None

    @property
    def complete(self) -> bool:
        return False


@dataclass(frozen=True, init=False)
class ReplaySuiteCertificate:
    required_gate_ids: tuple[str, ...]
    entries: tuple[ReplayCertificateEntry, ...]
    suite_digest: str

    def __init__(self, *args: object, **kwargs: object) -> None:
        raise TypeError(
            "ReplaySuiteCertificate is constructible only via from_result"
        )

    def __post_init__(self) -> None:
        _strings(self.required_gate_ids, "certificate gate IDs")
        if type(self.entries) is not tuple or any(
            type(item) is not ReplayCertificateEntry for item in self.entries
        ):
            raise TypeError("certificate entries must have exact types")
        _digest_text(self.suite_digest, "replay-suite digest")
        if len(self.entries) != len(self.required_gate_ids):
            raise ValueError("certificate needs one result per gate")
        if tuple(item.gate_identifier for item in self.entries) \
                != self.required_gate_ids:
            raise ValueError("certificate entry order differs from gate order")
        if self.suite_digest != _sha256((
            "audit4-replay-suite-certificate-v2", self.entries,
        )):
            raise ValueError("replay-suite certificate is not canonical")

    @classmethod
    def from_result(
        cls,
        result: ReplaySuiteResult,
    ) -> ReplaySuiteCertificate:
        """Certify only the exact, fully passing canonical replay surface."""

        if type(result) is not ReplaySuiteResult or not result.passed:
            raise ValueError("a certificate requires a fully passed exact replay result")
        gates = historical_replay_manifest() + audit4_child_replay_manifest()
        required = tuple(item.identifier for item in gates)
        if any(item.phase is not PhaseState.FINALIZED for item in gates):
            raise RuntimeError("the canonical replay manifest still has pending gates")
        if result.required_gate_ids != required or len(result.results) != len(gates):
            raise ValueError("replay result does not cover the exact canonical gate order")
        digests = result.result_digests
        entries = []
        for gate, observed, result_digest in zip(gates, result.results, digests):
            if (
                observed.gate_identifier != gate.identifier
                or observed.path != gate.path
                or observed.expected_checks != gate.expected_checks
                or observed.observed_checks != gate.expected_checks
                or not observed.passed
            ):
                raise ValueError(
                    f"replay result differs from canonical gate {gate.identifier}"
                )
            entries.append(ReplayCertificateEntry(
                observed.gate_identifier, observed.path,
                observed.expected_checks, observed.observed_checks,
                observed.stdout_sha256, observed.stderr_sha256, result_digest,
            ))
        exact_entries = tuple(entries)
        certificate = object.__new__(cls)
        object.__setattr__(certificate, "required_gate_ids", required)
        object.__setattr__(certificate, "entries", exact_entries)
        object.__setattr__(
            certificate,
            "suite_digest",
            _sha256(("audit4-replay-suite-certificate-v2", exact_entries)),
        )
        certificate.__post_init__()
        return certificate

    @property
    def result_digests(self) -> tuple[str, ...]:
        return tuple(item.result_digest for item in self.entries)

    @property
    def phase_debt(self) -> None:
        return None

    @property
    def complete(self) -> bool:
        return True


@dataclass(frozen=True)
class RepositoryAudit:
    errors: tuple[str, ...]
    updated_after_work: int
    ledger_record_count: int
    coverage_row_count: int
    checked_artifact_count: int
    missing_artifacts: tuple[str, ...]
    audit3_prefix_valid: bool
    detour_prefix_valid: bool
    exact_payloads_valid: bool
    theory_sections_valid: bool
    artifact_hashes_valid: bool
    backend_trust_valid: bool

    def __post_init__(self) -> None:
        _strings(self.errors, "repository errors", allow_empty=True, unique=False)
        if any(type(value) is not int for value in (
            self.updated_after_work, self.ledger_record_count,
            self.coverage_row_count, self.checked_artifact_count,
        )):
            raise TypeError("repository counts must be exact integers")
        _strings(self.missing_artifacts, "missing artifacts", allow_empty=True)
        if any(type(value) is not bool for value in (
            self.audit3_prefix_valid, self.detour_prefix_valid,
            self.exact_payloads_valid, self.theory_sections_valid,
            self.artifact_hashes_valid, self.backend_trust_valid,
        )):
            raise TypeError("prefix audit flags must be Boolean")

    @property
    def valid(self) -> bool:
        return not self.errors and not self.missing_artifacts \
            and self.audit3_prefix_valid and self.detour_prefix_valid \
            and self.exact_payloads_valid and self.theory_sections_valid \
            and self.artifact_hashes_valid and self.backend_trust_valid


@dataclass(frozen=True)
class DetectorCompositionAudit:
    unit_id: str
    unit_verifies: bool
    factors_through_work87_profile: bool
    source_rank: int
    target_rank: int
    work87_obstruction_replays: bool
    successful_central_detector_ids: tuple[str, ...]
    theorem_ledger_promotion_ids: tuple[str, ...]
    prior_verdict_update_ids: tuple[str, ...]
    gk_record_status: str
    gk_discharged: bool
    final_accounting_consumed: bool
    sieve_aggregate_digest: str | None
    accounting_debt: str | None

    def __post_init__(self) -> None:
        _text(self.unit_id, "detector-composition unit ID")
        if any(type(value) is not bool for value in (
            self.unit_verifies, self.factors_through_work87_profile,
            self.work87_obstruction_replays, self.gk_discharged,
            self.final_accounting_consumed,
        )):
            raise TypeError("detector-composition flags must be Boolean")
        if any(type(value) is not int for value in (
            self.source_rank, self.target_rank,
        )):
            raise TypeError("detector ranks must be exact integers")
        _strings(
            self.successful_central_detector_ids,
            "successful central detector IDs",
        )
        _strings(
            self.theorem_ledger_promotion_ids,
            "detector ledger-promotion IDs",
            allow_empty=True,
        )
        _strings(
            self.prior_verdict_update_ids,
            "detector prior-verdict update IDs",
            allow_empty=True,
        )
        _text(self.gk_record_status, "GK record status")
        _optional_digest(self.sieve_aggregate_digest,
                         "detector-sieve aggregate digest")
        if self.accounting_debt is not None:
            _text(self.accounting_debt, "detector accounting debt")
        if (self.sieve_aggregate_digest is None) \
                != (self.accounting_debt is not None):
            raise ValueError("detector accounting digest and debt must agree")

    @property
    def mathematical_core_verifies(self) -> bool:
        return bool(
            self.unit_id == "matroid-2"
            and self.unit_verifies
            and self.factors_through_work87_profile
            and (self.source_rank, self.target_rank) == (1, 2)
            and self.work87_obstruction_replays
        )

    @property
    def verifies(self) -> bool:
        return bool(
            self.mathematical_core_verifies
            and self.final_accounting_consumed
            and self.sieve_aggregate_digest is not None
            and self.accounting_debt is None
            and self.successful_central_detector_ids == ("matroid-2",)
            and self.theorem_ledger_promotion_ids == ()
            and self.prior_verdict_update_ids == ()
            and self.gk_record_status == "open"
            and not self.gk_discharged
        )


@dataclass(frozen=True)
class IndependentReviewAttestation:
    status: IndependentReviewStatus
    reviewed_works: tuple[int, ...]
    reviewer: str | None
    attested_structural_digest: str | None
    attested_replay_suite_digest: str | None
    mathematical_attack: str | None
    implementation_attack: str | None
    attestation: str | None

    def __post_init__(self) -> None:
        if type(self.status) is not IndependentReviewStatus:
            raise TypeError("independent-review status must be exact")
        _works(
            self.reviewed_works,
            "independently reviewed Works",
            allow_empty=True,
        )
        optional = (
            self.reviewer, self.attested_structural_digest,
            self.attested_replay_suite_digest,
            self.mathematical_attack, self.implementation_attack,
            self.attestation,
        )
        for item in optional:
            if item is not None:
                _text(item, "independent-review field")
        if self.status is IndependentReviewStatus.PENDING:
            if self.reviewed_works or any(item is not None for item in optional):
                raise ValueError("pending independent review must remain empty")
        else:
            if self.reviewed_works != AUDIT4_WORKS:
                raise ValueError("signed review must cover every Work 79..98")
            if any(item is None for item in optional):
                raise ValueError("signed review requires all attestation fields")
            _digest_text(
                self.attested_structural_digest,
                "attested structural digest",
            )
            _digest_text(
                self.attested_replay_suite_digest,
                "attested replay-suite digest",
            )


@dataclass(frozen=True)
class Audit4Capstone:
    work79_contract_digest: str
    work79_owner_digest: str
    work79_research_digest: str
    artifacts: tuple[ArtifactRecord, ...]
    objects: tuple[ObjectRecord, ...]
    source_adapters: tuple[SourceAdapterRecord, ...]
    stable_records: tuple[StableRecord, ...]
    evidence: tuple[EvidenceRecord, ...]
    verdicts: tuple[VerdictRecord, ...]
    nonclaims: tuple[NonclaimRecord, ...]
    reviews: tuple[ReviewRequirement, ...]
    detector_register: tuple[DetectorRegisterRow, ...]
    detector_outcomes: tuple[DetectorOutcomeRecord, ...]
    detector_accounting: DetectorAccountingContract
    ledger_payloads: tuple[LedgerPayloadRecord, ...]
    work_logs: tuple[WorkLogContract, ...]
    artifact_hashes: tuple[ArtifactContentHash, ...]
    backend_trust: tuple[BackendTrustRecord, ...]
    global_prohibitions: tuple[GlobalProhibitionRecord, ...]
    completion_states: tuple[CompletionStateContract, ...]
    theory_claims: tuple[TheoryClaimRecord, ...]
    prefixes: tuple[PrefixSnapshot, ...]
    stages: tuple[StageRecord, ...]
    historical_gates: tuple[ReplayGate, ...]
    child_gates: tuple[ReplayGate, ...]
    replay_certificate: ReplaySuiteCertificate | PendingReplaySuiteCertificate
    work_review_audit: WorkReviewAudit
    independent_review: IndependentReviewAttestation
    structural_valid: bool
    implementation_ready: bool
    campaign_complete: bool
    structural_digest: str

    def __post_init__(self) -> None:
        _digest_text(self.work79_contract_digest, "Work-79 contract digest")
        _digest_text(self.work79_owner_digest, "Work-79 owner digest")
        _digest_text(self.work79_research_digest, "Work-79 research digest")
        exact_sequences = (
            (self.artifacts, ArtifactRecord, "artifacts"),
            (self.objects, ObjectRecord, "objects"),
            (self.source_adapters, SourceAdapterRecord, "source adapters"),
            (self.stable_records, StableRecord, "stable records"),
            (self.evidence, EvidenceRecord, "evidence"),
            (self.verdicts, VerdictRecord, "verdicts"),
            (self.nonclaims, NonclaimRecord, "nonclaims"),
            (self.reviews, ReviewRequirement, "reviews"),
            (self.detector_register, DetectorRegisterRow, "detector register"),
            (self.detector_outcomes, DetectorOutcomeRecord, "detector outcomes"),
            (self.ledger_payloads, LedgerPayloadRecord, "ledger payloads"),
            (self.work_logs, WorkLogContract, "work logs"),
            (self.artifact_hashes, ArtifactContentHash, "artifact hashes"),
            (self.backend_trust, BackendTrustRecord, "backend trust"),
            (self.global_prohibitions, GlobalProhibitionRecord,
             "global prohibitions"),
            (self.completion_states, CompletionStateContract,
             "completion states"),
            (self.theory_claims, TheoryClaimRecord, "theory claims"),
            (self.prefixes, PrefixSnapshot, "prefixes"),
            (self.stages, StageRecord, "stages"),
            (self.historical_gates, ReplayGate, "historical gates"),
            (self.child_gates, ReplayGate, "child gates"),
        )
        for sequence, item_type, role in exact_sequences:
            if type(sequence) is not tuple or any(
                type(item) is not item_type for item in sequence
            ):
                raise TypeError(f"capstone {role} must have exact nested types")
        if type(self.independent_review) is not IndependentReviewAttestation:
            raise TypeError("capstone independent review must be exact")
        if type(self.replay_certificate) not in {
            ReplaySuiteCertificate, PendingReplaySuiteCertificate,
        }:
            raise TypeError("capstone replay certificate state must be exact")
        if type(self.detector_accounting) is not DetectorAccountingContract:
            raise TypeError("capstone detector accounting must be exact")
        if type(self.work_review_audit) is not WorkReviewAudit:
            raise TypeError("capstone work-review audit must be exact")
        if any(type(value) is not bool for value in (
            self.structural_valid, self.implementation_ready,
            self.campaign_complete,
        )):
            raise TypeError("capstone state flags must be Boolean")
        _digest_text(self.structural_digest, "capstone structural digest")

    @property
    def pending_works(self) -> tuple[int, ...]:
        pending = {
            item.work for item in self.stages
            if item.phase is PhaseState.PENDING_FREEZE
        }
        pending.update(
            item.work for item in self.evidence
            if item.phase is PhaseState.PENDING_FREEZE
        )
        return tuple(sorted(pending))

    def verifies(self) -> bool:
        return verify_audit4_capstone(self)


_STAGE_PHASES = {
    **{work: PhaseState.FINALIZED for work in range(79, 98)},
    98: PhaseState.READY_FOR_INDEPENDENT_REVIEW,
}


def _artifact_kind(path: str) -> ArtifactKind:
    if path == "audit-4.md":
        return ArtifactKind.SPECIFICATION
    if path == "audit-4-coverage.md":
        return ArtifactKind.COVERAGE
    if path == "theorem-ledger.json":
        return ArtifactKind.LEDGER
    if path == "theory-1.md":
        return ArtifactKind.THEORY
    if path.startswith("experiments/"):
        return ArtifactKind.EXPERIMENT
    if path.startswith("env-lean/"):
        return ArtifactKind.FORMALIZATION
    if re.fullmatch(r"work-[0-9]+\.md", path):
        return ArtifactKind.WORK_LOG
    if path.startswith("apoly/"):
        return ArtifactKind.MODULE
    raise ValueError(f"unclassified Audit-4 artifact path: {path}")


def artifact_manifest() -> tuple[ArtifactRecord, ...]:
    """Return all 81 Work-79 stage artifacts plus four shared surfaces."""

    required: dict[str, set[int]] = {}
    for stage in contracts.stage_manifest():
        for path in stage.required_artifacts:
            required.setdefault(path, set()).add(stage.work)
    for path, works in (
        ("audit-4.md", (79, 98)),
        ("audit-4-coverage.md", (79, 98)),
        ("theorem-ledger.json", (79, 98)),
        ("theory-1.md", (98,)),
    ):
        required.setdefault(path, set()).update(works)
    paths = tuple(
        path for stage in contracts.stage_manifest()
        for path in stage.required_artifacts
    ) + (
        "audit-4.md", "audit-4-coverage.md", "theorem-ledger.json",
        "theory-1.md",
    )
    if len(paths) != len(set(paths)):
        raise AssertionError("Audit-4 artifact construction introduced a duplicate")
    return tuple(
        ArtifactRecord(
            f"artifact:{path}", path, _artifact_kind(path),
            tuple(sorted(required[path])),
        )
        for path in paths
    )


_OBJECT_ROWS = (
    (79, "w79.contract-manifest", "ContractManifest",
     ("apoly.audit4_contracts.build_contract_manifest",),
     "the exact object, locality, evidence, source, owner, 100-unit, stage, and ledger-intent boundary"),
    (80, "w80.macroball", "Macroball and signed occurrence section U/G",
     ("apoly.arithmetic_macroball.G", "apoly.arithmetic_macroball.phi_semantic"),
     "constructor-scoped two-level semantic macroballs, not arbitrary carrier recognition"),
    (81, "w81.certified-ball", "CertifiedBall / RecognizedBall disjoint union",
     ("apoly.proof_recognition.certify_macroball", "apoly.proof_recognition.bounded_search"),
     "locally replayable certificates with named PL seams and a separate opaque recognizer"),
    (82, "w82.boundary-fibre", "Carrier(S), M_v, and relative theorem adapter",
     ("apoly.boundary_fibration.build_relative_pachner_adapter", "apoly.boundary_fibration.bounded_vertical_bfs"),
     "vertical fixed-boundary connectivity only, with imported hypotheses retained"),
    (83, "w83.kernel-gap", "interface-graded integral Gap_(b,I)",
     ("apoly.kernel_gap.build_kernel_gap_fixture_panel",),
     "the exact three-bound finite atlas and selected transition maps"),
    (84, "w84.semantic-presentation", "finite schematic M_h^sem",
     ("apoly.geometric_polygraph.build_candidate_presentation",),
     "eighteen exact semantic candidates before geometric lift disposition"),
    (85, "w85.total-presentation", "M_total=M_v and G_total",
     ("apoly.kernel_gadgets.build_total_move_presentation",),
     "four vertical generators, empty horizontal family, and two structural equations"),
    (85, "w85.lift-disposition", "KernelGadgetProbe",
     ("apoly.kernel_gadgets.build_kernel_gadget_probe",),
     "the exposed-edge obstruction for all eighteen frozen horizontal candidates"),
    (86, "w86.normalization", "GeometricNormalizationProbe",
     ("apoly.geometric_normalization.build_geometric_normalization_probe",),
     "complete occurrence normalization together with the K0 geometric obstruction"),
    (87, "w87.presentation-invariant", "FixedPresentationInvariantCertificate",
     ("apoly.kernel_falsifier.fixed_presentation_invariant", "apoly.kernel_falsifier.k0_g0_separation"),
     "all-schema preservation for the exact frozen presentation and K0/G(empty)"),
    (88, "w88.kernel-classification", "GeometricKernelClassification",
     ("apoly.geometric_kernel_classification.build_geometric_kernel_classification",),
     "negative_for_M_total, explicitly not negative_for_all_finite_locality"),
    (89, "w89.path-answer", "Path | Obstruction | ScopedUnknown",
     ("apoly.kernel_paths.answer_request",),
     "typed exact answers on the declared frozen-presentation domains"),
    (90, "w90.path-boundary", "Work90Probe",
     ("apoly.kernel_bounds.build_work90_probe",),
     "no total all-equal-Phi bound plus conditional tetrahedron variation"),
    (91, "w91.flat-encoder-boundary", "FlatEncoderBoundary",
     ("apoly.circuit_geometry.flat_encoder_boundary",),
     "all-n flat-output obstruction with succinct CircuitMacroball separate"),
    (92, "w92.pac", "P_AC=(R,E,S)",
     ("apoly.ac_equation_proofs.build_pac_presentation",),
     "proof-producing AC-modulo presentation and the complete 814/190 transport"),
    (93, "w93.ac-square-atlas", "ACSquareAtlas",
     ("apoly.ac_modulo_squares.build_ac_square_atlas",),
     "raw strict/mixed/equation/Peiffer boundaries and one bounded filler"),
    (93, "w93.geometric-atlas", "GeometricInterchangeAtlas",
     ("apoly.geometric_interchange.build_geometric_interchange_atlas",),
     "Mh-empty vacuities, one bounded VV square, and explicit residual families"),
    (94, "w94.pac-dispositions", "PACWork94",
     ("apoly.squier_modulo.build_pac_work94",),
     "six scoped coherence/FDT rows without failed-criterion promotion"),
    (94, "w94.geometric-dispositions", "GeometricWork94",
     ("apoly.geometric_fdt.build_geometric_work94",),
     "the exact finite G_total computad with its unresolved homotopy obligations"),
    (95, "w95.higher-comparison", "HigherRewriteComparison",
     ("apoly.polygraphic_resolution.build_higher_rewrite_comparison",),
     "degreewise occurrence linearizations and split cokernels"),
    (95, "w95.labelled-functor", "LabelledRewriteCampaign",
     ("apoly.labelled_rewrite_functor.build_labelled_fi_star_campaign",),
     "honest finite-pointed injections and generic FI_*^str functor laws"),
    (96, "w96.detector-sieve", "FiberDetectorSieve",
     ("apoly.fiber_detector_sieve.build_fiber_detector_sieve",),
     "all fifteen preregistered units with no theorem-ledger promotion"),
    (97, "w97.component-map", "GeometricUAPolyDisposition",
     ("apoly.geometric_uapoly.build_geometric_uapoly_disposition",),
     "the set-level pi0(M_total) to im(Phi) map on the exact Work-88 branch"),
    (98, "w98.capstone", "Audit4Capstone",
     ("apoly.audit4_capstone.build_audit4_capstone",),
     "integration and attestation only; no child theorem is strengthened"),
)


_OBJECT_DETAILS = {
    "w91.flat-encoder-boundary": (
        (
            "the succinct boundary requires a typed polynomial-size circuit encoder",
            "the succinct boundary requires exact evaluator commutation",
            "the succinct boundary requires sound local circuit moves",
            "the succinct boundary requires sound geometric lifts",
            "the succinct boundary requires target-kernel completeness",
            "the succinct boundary requires polynomially verifiable path certificates",
        ),
        (
            "the six-premise implication is conditional and no missing premise is inferred",
            "the flat-output lower bound is not an unconditional PIT-to-connectivity theorem",
        ),
    ),
    "w94.pac-dispositions": (
        (
            "P_AC double coherence is OPEN",
            "P_AC globular coherence is OPEN",
            "P_AC finite derivation type is OPEN",
        ),
        (
            "failure of one sufficient criterion is not noncoherence",
            "failure of one sufficient criterion is not non-FDT",
        ),
    ),
    "w94.geometric-dispositions": (
        (
            "G_total double coherence is OPEN",
            "G_total globular coherence is OPEN",
            "G_total finite derivation type is OPEN",
        ),
        (
            "finite computadicity is not a finite homotopy basis",
            "bounded fillers do not establish global FDT",
        ),
    ),
    "w95.higher-comparison": (
        (
            "P_AC raw cut counts are C0=248, C1=248, shells=72, attached C2=1",
            "G_total raw cut counts are C0=6, C1=6, shells=3, attached C2=0",
            "F0 and F1 are identities and F2 selects attached shells",
            "candidate QQ rank/nullity pairs are P_AC 60/12 and G_total 2/1",
            "attached rank/nullity pairs are P_AC 1/0 and G_total 0/0",
            "degree-two split cokernels are ZZ^71 and ZZ^3",
            "eight P_AC zero columns are degenerate diagonal shells with equal nonempty left/right words and distinct typed shell IDs/digests",
        ),
        (
            "candidate nullspaces are not promoted to four-cells",
            "no Koszul or local-gap comparison exists without an actual map",
        ),
    ),
    "w95.labelled-functor": (
        (
            "FI_*^str identity and composition laws are generic",
            "both chain-naturality laws are generic",
            "the basepoint is inert and active-label maps are injections",
        ),
        (
            "the unlabelled Work-73 tower is not upgraded to FI_*",
            "no finite generation or representation stability is proved",
        ),
    ),
    "w97.component-map": (
        (
            "barPhi from pi0(M_total) to im(Phi) is well defined",
            "barPhi is surjective onto its implemented image by definition",
            "barPhi is noninjective on K0 and G(empty)",
            "the Work-94 double, globular, and FDT rows remain OPEN",
        ),
        (
            "the result is only for the frozen M_total branch",
            "set-level noninjectivity says nothing about proof-path coherence",
        ),
    ),
}


def object_manifest() -> tuple[ObjectRecord, ...]:
    result = []
    for work, identifier, exact_type, builders, scope in _OBJECT_ROWS:
        facts, nonclaims = _OBJECT_DETAILS.get(identifier, (
            (scope,),
            ("the object retains the exact Work-scoped nonpromotion boundary",),
        ))
        payload = (identifier, work, exact_type, builders, scope, facts, nonclaims)
        result.append(ObjectRecord(
            identifier, work, exact_type, builders, scope,
            facts, nonclaims, _sha256(payload),
        ))
    return tuple(result)


_SOURCE_TERMINAL = {
    "adapter.casali-fixed-boundary": (
        82,
        "conditional: Work 82 maps literal-boundary and move data but retains the named Casali PL import",
        PhaseState.FINALIZED,
    ),
    "adapter.pachner-shellings": (
        82,
        "conditional: Work 82 retains the ambient PL-homeomorphism and move-preservation import",
        PhaseState.FINALIZED,
    ),
    "adapter.squier-fdt": (
        94,
        "open: the selected finite-string-presentation criterion has a scope mismatch and raw convergence/path hypotheses are unestablished",
        PhaseState.FINALIZED,
    ),
    "adapter.guiraud-malbos-fdt": (
        94,
        "open: finite-computad indexing is retained but convergence and finite-Tietze comparison hypotheses remain incomplete",
        PhaseState.FINALIZED,
    ),
    "adapter.dupont-malbos-modulo": (
        94,
        "open: the selected forward-E convergence premise is refuted and equation-action cells are not constructed",
        PhaseState.FINALIZED,
    ),
    "adapter.mijatovic-s3-bound": (
        90,
        "not applied: the S3 simplification theorem does not supply a decorated fixed-boundary ball bound",
        PhaseState.FINALIZED,
    ),
}


def source_adapter_manifest() -> tuple[SourceAdapterRecord, ...]:
    sources = {item.identifier: item for item in contracts.source_manifest()}
    result = []
    for adapter in contracts.source_adapter_manifest():
        source = sources[adapter.source_identifier]
        terminal_work, disposition, phase = _SOURCE_TERMINAL[adapter.identifier]
        result.append(SourceAdapterRecord(
            adapter.identifier,
            source.identifier,
            source.hypotheses,
            tuple(item.identifier for item in adapter.obligations),
            tuple(item.kind.value for item in adapter.obligations),
            adapter.imported_conclusion_type,
            terminal_work,
            disposition,
            phase,
        ))
    return tuple(result)


_FINAL_STATUS_THROUGH_93 = {
    "audit4.contracts": "definition",
    "geometry.macroball-contract": "conditional",
    "carrier.local-proof-recognition": "conditional",
    "geometry.boundary-fibration": "conditional",
    "geometry.kernel-gap": "computed",
    "geometry.semantic-move-presentation": "definition",
    "geometry.finite-move-presentation": "definition",
    "geometry.kernel-gadgets": "refuted",
    "geometry.kernel-reduction": "refuted",
    "geometry.kernel-falsifier": "computed",
    "geometry.kernel-finite-generation": "refuted",
    "rewrite.unrestricted-evaluation-connectivity": "open",
    "geometry.kernel-paths": "computed",
    "geometry.kernel-path-complexity": "refuted",
    "geometry.circuit-encoder": "refuted",
    "rewrite.ac-proof-presentation": "presentation_only",
    "rewrite.ac-mixed-completion": "presentation_only",
    "rewrite.geometric-mixed-completion": "presentation_only",
}


_FINAL_STATUS_THROUGH_95 = {
    **_FINAL_STATUS_THROUGH_93,
    "rewrite.four-rule-ac-convergence": "open",
    "rewrite.four-rule-fdt": "open",
    "rewrite.geometric-fdt": "open",
    "rewrite.fdt": "open",
    "rewrite.higher-linearization": "computed",
}


_FINAL_STATUS_THROUGH_98 = {
    **_FINAL_STATUS_THROUGH_95,
    "geometry.detector-sieve": "computed",
    "category.uapoly-universality": "conditional",
    "category.geometric-uapoly": "refuted",
    "audit4.capstone": "computed",
}


_PENDING_STATUS = {
    "rewrite.four-rule-ac-convergence": "open",
    "rewrite.four-rule-fdt": "open",
    "rewrite.geometric-fdt": "open",
    "rewrite.fdt": "open",
    "rewrite.higher-linearization": "open",
    "geometry.detector-sieve": "open",
    "category.uapoly-universality": "conditional",
    "category.geometric-uapoly": "open",
    "audit4.capstone": "open",
}


_OBJECT_BY_STABLE_ID = {
    "audit4.contracts": "w79.contract-manifest",
    "geometry.macroball-contract": "w80.macroball",
    "carrier.local-proof-recognition": "w81.certified-ball",
    "geometry.boundary-fibration": "w82.boundary-fibre",
    "geometry.kernel-gap": "w83.kernel-gap",
    "geometry.semantic-move-presentation": "w84.semantic-presentation",
    "geometry.finite-move-presentation": "w85.total-presentation",
    "geometry.kernel-gadgets": "w85.lift-disposition",
    "geometry.kernel-reduction": "w86.normalization",
    "geometry.kernel-falsifier": "w87.presentation-invariant",
    "geometry.kernel-finite-generation": "w88.kernel-classification",
    "rewrite.unrestricted-evaluation-connectivity": "w88.kernel-classification",
    "geometry.kernel-paths": "w89.path-answer",
    "geometry.kernel-path-complexity": "w90.path-boundary",
    "geometry.circuit-encoder": "w91.flat-encoder-boundary",
    "rewrite.ac-proof-presentation": "w92.pac",
    "rewrite.ac-mixed-completion": "w93.ac-square-atlas",
    "rewrite.geometric-mixed-completion": "w93.geometric-atlas",
    "rewrite.four-rule-ac-convergence": "w94.pac-dispositions",
    "rewrite.four-rule-fdt": "w94.pac-dispositions",
    "rewrite.geometric-fdt": "w94.geometric-dispositions",
    "rewrite.fdt": "w94.geometric-dispositions",
    "rewrite.higher-linearization": "w95.higher-comparison",
    "geometry.detector-sieve": "w96.detector-sieve",
    "category.uapoly-universality": "w97.component-map",
    "category.geometric-uapoly": "w97.component-map",
    "audit4.capstone": "w98.capstone",
}


_INHERITED_EVIDENCE = {
    "rewrite.unrestricted-evaluation-connectivity": (
        "audit-3.md", "audit-3-coverage.md", "work-47.md",
    ),
    "rewrite.fdt": (
        "experiments/exp54_definition_ledger.py",
    ),
    "rewrite.four-rule-ac-convergence": (
        "apoly/ac_rewrite.py", "env-lean/EnvLean/ACRewrite.lean",
        "experiments/exp66_ac_termination.py", "work-51.md",
        "apoly/ac_completion.py", "env-lean/EnvLean/ACCompletion.lean",
        "experiments/exp67_ac_completion.py", "work-52.md",
    ),
    "rewrite.four-rule-fdt": (
        "apoly/ac_rewrite.py", "env-lean/EnvLean/ACRewrite.lean",
        "experiments/exp66_ac_termination.py", "work-51.md",
        "apoly/ac_completion.py", "env-lean/EnvLean/ACCompletion.lean",
        "experiments/exp67_ac_completion.py", "work-52.md",
    ),
    "category.uapoly-universality": (
        "apoly/uapoly.py", "env-lean/EnvLean/UAPoly.lean",
        "experiments/exp82_uapoly_capstone.py", "work-67.md", "theory-1.md",
    ),
}


def _stage_by_work() -> dict[int, contracts.Audit4Stage]:
    return {item.work: item for item in contracts.stage_manifest()}


def _expected_evidence_paths(
    work: int,
    stable_id: str,
    action: LedgerActionKind,
    phase: PhaseState,
) -> tuple[str, ...]:
    if action is LedgerActionKind.GUARDED_UPDATE:
        return _INHERITED_EVIDENCE[stable_id]
    if phase is PhaseState.PENDING_FREEZE:
        return ("audit-4.md", "audit-4-coverage.md")
    paths = _stage_by_work()[work].required_artifacts
    if work == 98:
        paths += (
            "audit-4.md", "audit-4-coverage.md",
            "theorem-ledger.json", "theory-1.md",
        )
    if work == 79:
        return paths[:-1] + (
            "audit-4.md", "audit-4-coverage.md", paths[-1],
        )
    return paths


def stable_record_manifest() -> tuple[StableRecord, ...]:
    result = []
    for stage in contracts.stage_manifest():
        phase = _STAGE_PHASES[stage.work]
        for action in stage.ledger_actions:
            action_kind = (
                LedgerActionKind.NEW_RECORD
                if action.kind is contracts.LedgerActionKind.NEW_RECORD
                else LedgerActionKind.GUARDED_UPDATE
            )
            statuses = _FINAL_STATUS_THROUGH_98
            result.append(StableRecord(
                action.stable_identifier,
                stage.work,
                action_kind,
                _OBJECT_BY_STABLE_ID[action.stable_identifier],
                statuses[action.stable_identifier],
                _expected_evidence_paths(
                    stage.work, action.stable_identifier, action_kind, phase,
                ),
                action_kind is LedgerActionKind.GUARDED_UPDATE,
                action.scope_guard,
                phase,
            ))
    return tuple(result)


_FINAL_CHECKS = {
    79: 97,
    80: 145,
    81: 162,
    82: 146,
    83: 124,
    84: 209,
    85: 78,
    86: 108,
    87: 135,
    88: 86,
    89: 72,
    90: 82,
    91: 129,
    92: 109,
    93: 110,
    94: 142,
    95: 87,
    96: 101,
    97: 89,
    98: 66,
}


_EVIDENCE_KIND = {
    79: EvidenceKind.DEFINITION,
    80: EvidenceKind.CONDITIONAL,
    81: EvidenceKind.CONDITIONAL,
    82: EvidenceKind.CONDITIONAL,
    83: EvidenceKind.COMPUTED,
    84: EvidenceKind.DEFINITION,
    85: EvidenceKind.MIXED_EXACT,
    86: EvidenceKind.REFUTATION,
    87: EvidenceKind.COMPUTED,
    88: EvidenceKind.REFUTATION,
    89: EvidenceKind.COMPUTED,
    90: EvidenceKind.REFUTATION,
    91: EvidenceKind.REFUTATION,
    92: EvidenceKind.PRESENTATION_ONLY,
    93: EvidenceKind.PRESENTATION_ONLY,
    94: EvidenceKind.MIXED_EXACT,
    95: EvidenceKind.COMPUTED,
    96: EvidenceKind.COMPUTED,
    97: EvidenceKind.REFUTATION,
    98: EvidenceKind.INTEGRATION,
}


_EVIDENCE_CLAIMS = {
    79: "the Work-79 definition/trust gate and exact 65/20/15 allocation",
    80: "semantic Phi, U/G, and constructor-scoped macroball identities",
    81: "replayable positive/negative certificates with explicit topology seams",
    82: "fixed-boundary vertical data with conditional relative PL connectivity",
    83: "the exact three-bound integral gap atlas and selected maps",
    84: "the frozen eighteen-schema semantic presentation definition",
    85: "empty globally lifted M_h and the eighteen exposed-edge refutations",
    86: "occurrence normalization succeeds while universal geometric normalization fails",
    87: "bounded searches plus an all-schema invariant for frozen M_total",
    88: "negative_for_M_total and not negative_for_all_finite_locality",
    89: "typed Path, Obstruction, and ScopedUnknown answers",
    90: "no total all-pairs bound specification for disconnected frozen M_total",
    91: "the all-n flat active-face output obstruction",
    92: "the raw P_AC presentation and complete legacy transport",
    93: "raw AC/geometric boundary atlases with residual fillers explicit",
    94: "six exact OPEN dispositions, finite-computad indexing, and one bounded Work-72 word certificate",
    95: (
        "the exact P_AC and G_total finite occurrence linearizations, split "
        "degree-two cokernels, and generic finite-pointed-label functor laws"
    ),
    96: "the complete fifteen-unit detector sieve with one central detector shadow and no theorem promotion",
    97: "the exact frozen-component quotient map and direct K0/G(empty) noninjectivity witness",
    98: "exact campaign parity, theory integration, canonical clean-cache replay, and independent attestation",
}


def evidence_manifest() -> tuple[EvidenceRecord, ...]:
    objects = object_manifest()
    stages = _stage_by_work()
    result = []
    for work in AUDIT4_WORKS:
        phase = _STAGE_PHASES[work]
        builders = tuple(
            builder for item in objects if item.work == work
            for builder in item.builder_paths
        )
        artifact_paths = stages[work].required_artifacts
        if work == 98:
            artifact_paths += (
                "audit-4.md", "audit-4-coverage.md",
                "theorem-ledger.json", "theory-1.md",
            )
        result.append(EvidenceRecord(
            f"evidence.w{work}",
            work,
            _EVIDENCE_KIND[work],
            builders,
            artifact_paths,
            (_FINAL_CHECKS[work]
             if phase is not PhaseState.PENDING_FREEZE
             else PENDING_CHECK_COUNT),
            phase,
            (_EVIDENCE_CLAIMS[work]
             if phase is not PhaseState.PENDING_FREEZE else PENDING_TEXT),
        ))
    return tuple(result)


_VERDICT_ROWS = {
    79: (
        "definition",
        "the exact campaign boundary is executable and proves no geometric theorem",
        ("complete Work-79 contract vocabulary", "100 unique preregistered research units"),
        "definition does not imply recognition or kernel generation",
    ),
    80: (
        "conditional",
        "the total Python occurrence section is construction-scoped and Lean retains named inputs",
        ("constructor-scoped", "fine-mesh Phi remains diagnostic"),
        "U(G(a))=a does not imply B is connected to G(U(B))",
    ),
    81: (
        "conditional",
        "local certificates replay but no extensionally complete proof recognizer is established",
        ("bounded YES/NO/UNKNOWN", "RecognizedBall remains"),
        "an opaque Boolean is not a local proof object",
    ),
    82: (
        "conditional",
        "vertical fixed-boundary connectivity retains named PL imports and enumeration debt",
        ("one fixed semantic fibre", "horizontal semantic changes"),
        "relative Pachner connectivity does not generate horizontal equality",
    ),
    83: (
        "computed",
        "the exact finite atlas is computed without an all-size stabilization claim",
        ("three declared one-label bounds", "finite AllExact"),
        "bounded gap vanishing is not finite generation",
    ),
    84: (
        "definition",
        "M_h^sem is a finite semantic schema registry awaiting geometric lifts",
        ("all 18 exact directed schemas", "only Work 85"),
        "a semantic inverse is not a certified ball lift",
    ),
    85: (
        "refuted-horizontal-lifts",
        "all eighteen candidates fail the exposed-edge lift test and final M_h is empty",
        ("empty globally lifted horizontal family", "all 18"),
        "failure of this candidate list is not failure of every finite local presentation",
    ),
    86: (
        "refuted-universal-normalization",
        "K0 refutes B~G(U(B)) for the exact frozen M_total",
        ("K0 refutes", "four-rule signed-occurrence"),
        "one disconnected pair does not refute all revised move presentations",
    ),
    87: (
        "computed-frozen-invariant",
        "the all-schema profile invariant separates K0/G(empty) only for frozen M_total",
        ("every arbitrary finite typed path", "no all-finite-locality"),
        "bounded induced components are not a universal search theorem",
    ),
    88: (
        "negative_for_M_total",
        "frozen M_total is incomplete on certified macroballs; the broad inherited record stays open",
        ("negative_for_M_total", "no quantifier over every finite local presentation"),
        "negative_for_all_finite_locality is false and may not be inferred",
    ),
    89: (
        "computed-scoped-answers",
        "obstructions replay for detector-separated pairs while other requests return ScopedUnknown",
        ("ScopedUnknown", "all-finite-path"),
        "the endpoint API is not a universal connectivity decider",
    ),
    90: (
        "refuted-total-bound-specification",
        "no total path-bound specification can cover the disconnected equal-Phi pair",
        ("no valid total specification", "no distance is assigned"),
        "disconnected endpoints do not prove connected distances unbounded",
    ),
    91: (
        "refuted-flat-polynomial-output",
        "the positive cube family defeats polynomial output in unchanged flat face syntax",
        ("for every fixed natural C,d", "CircuitMacroball"),
        "this is not an unconditional PIT-to-connectivity theorem",
    ),
    92: (
        "presentation_only",
        "raw R/E/S paths exist but no finite Tietze equivalence or filler basis is supplied",
        ("filler_cell=None", "finite-Tietze interfaces remain incomplete"),
        "endpoint joins are not coherence cells",
    ),
    93: (
        "presentation_only",
        "finite cut atlases and one bounded repair leave schematic residual families open",
        ("not a coherent completion", "residual"),
        "a checked boundary or endpoint join is not a filler",
    ),
    94: (
        "six-scoped-open-dispositions",
        "P_AC and G_total each retain separate OPEN double, globular, and FDT rows",
        ("finite computad", "remain OPEN"),
        "a failed sufficient criterion is neither noncoherence nor non-FDT",
    ),
    95: (
        "computed-higher-linearization",
        "the exact finite occurrence cuts carry integral degreewise maps and honest finite-pointed-label relabelling laws",
        ("degree-2 cokernels ZZ^71 and ZZ^3", "generic pointed-label functor laws"),
        "candidate nullspaces are not four-cells, no Koszul or local-gap comparison map exists, and no finite-generation or representation-stability theorem follows",
    ),
    96: (
        "computed-detector-sieve",
        "all fifteen preregistered detector/rescue units have exact dispositions; matroid-2 is the sole new central detector shadow and promotes no theorem",
        ("matroid-2 is the sole successful new central detector", "theorem/ledger promotions"),
        "a detector shadow cannot alter M_total, discharge GK, or reopen an earlier verdict",
    ),
    97: (
        "refuted-geometric-uapoly-injectivity",
        "the induced map from exact frozen M_total components to im(Phi) is onto its image but noninjective on K0/G(empty)",
        ("surjective by construction but is not injective", "without quantifying over every finite local presentation"),
        "set-level noninjectivity for frozen M_total cannot be broadened to every locality or to proof-path coherence",
    ),
    98: (
        "computed-audit4-capstone",
        "the complete Audit-4 integration attests exact parity, retained child scopes, fresh reviews, and deterministic clean-cache replay",
        ("integration and independent attestation only", "scope is retained unchanged"),
        "capstone integration cannot strengthen an open, conditional, bounded, presentation-only, or scoped-refutation child result",
    ),
}


def verdict_manifest() -> tuple[VerdictRecord, ...]:
    stable = stable_record_manifest()
    result = []
    for work in AUDIT4_WORKS:
        statuses = tuple(
            (item.identifier, item.expected_status)
            for item in stable if item.work == work
        )
        phase = _STAGE_PHASES[work]
        if phase is PhaseState.PENDING_FREEZE:
            branch, scope, fragments, forbidden = (
                PENDING_TEXT,
                "the exact child verdict remains phase-dependent and cannot be promoted by Work 98",
                (),
                "integration cannot supply a missing child theorem",
            )
        else:
            branch, scope, fragments, forbidden = _VERDICT_ROWS[work]
        result.append(VerdictRecord(
            f"verdict.w{work}", work, branch, statuses, scope,
            fragments, forbidden, phase,
        ))
    return tuple(result)


_NONCLAIM_ROWS = {
    79: ("Work 79 is a definition gate, not recognition or kernel generation.", ("definition", "kernel generation")),
    80: ("The section G realizes occurrences but gives no path from arbitrary B to G(U(B)).", ("occurrences", "path")),
    81: ("Homology, local links, and opaque recognition do not alone certify B3.", ("homology", "opaque")),
    82: ("Relative carrier connectivity supplies neither horizontal generation nor an efficient bound.", ("horizontal", "bound")),
    83: ("Three finite gaps and selected maps establish no stabilization, FI-module, or all-size theorem.", ("finite", "stabilization")),
    84: ("Finite semantic schemata establish no lift, connectivity, convergence, coherence, or FDT.", ("lift", "FDT")),
    85: ("The exposed-edge obstruction rejects the frozen candidates, not every possible local generator.", ("frozen", "every possible")),
    86: ("Occurrence normalization is not geometric normalization for frozen M_total.", ("occurrence", "geometric")),
    87: ("The universal invariant is universal only over occurrences of the frozen presentation.", ("universal", "frozen presentation")),
    88: ("The result is negative_for_M_total, not negative_for_all_finite_locality.", ("negative_for_M_total", "negative_for_all_finite_locality")),
    89: ("Scoped exact answers do not decide equal-detector requests outside named coverage.", ("Scoped", "outside")),
    90: ("No distance or growth theorem is assigned to disconnected endpoints.", ("distance", "disconnected")),
    91: ("Flat output growth is neither move distance nor a general circuit lower bound.", ("flat", "move distance")),
    92: ("A finite schema list and endpoint joins do not furnish a homotopy basis or FDT.", ("endpoint joins", "FDT")),
    93: ("One bounded filler and one VV square do not establish schematic coherence.", ("bounded", "coherence")),
    94: ("A failed sufficient criterion is neither noncoherence nor non-FDT.", ("sufficient criterion", "non-FDT")),
    95: ("Ranks and zero maps alone establish neither a Koszul comparison nor representation stability.", ("ranks", "representation stability")),
    96: ("A detector may record a shadow but cannot alter M_total, discharge GK, or reopen a verdict.", ("detector", "discharge")),
    97: ("Set-level noninjectivity says nothing about proof-path coherence or unrelated syntaxes.", ("noninjectivity", "coherence")),
    98: ("The capstone attests child results and cannot strengthen an open, bounded, or conditional child.", ("attests", "cannot strengthen")),
}


def nonclaim_manifest() -> tuple[NonclaimRecord, ...]:
    result = []
    for work in AUDIT4_WORKS:
        statement, retained = _NONCLAIM_ROWS[work]
        statements = (
            statement,
            "No stronger scope may be inferred by the Audit-4 integration layer.",
        )
        result.append(NonclaimRecord(
            f"nonclaim.w{work}", work, statements, retained,
            _sha256(statements),
        ))
    return tuple(result)


_REVIEW_ROWS = (
    (79, "reconstruct quantifiers and locality", ("forge a broad-ledger promotion",)),
    (80, "recompute Phi, U, and G under a second convention", ("reverse orientation", "leak a mesh vertex")),
    (81, "replay positive and negative certificates without the recognizer", ("forge a local link", "relabel an opaque Boolean")),
    (82, "audit every fixed-boundary theorem hypothesis", ("change literal boundary", "report truncated BFS as disconnected")),
    (83, "recompute one integral quotient independently", ("break the chain square", "change saturation")),
    (84, "enumerate small schema instances and attack locality", ("inject an evaluator guard", "hide an unbounded patch")),
    (85, "replay every gadget family and an overlap", ("remove exposed-edge data", "promote a conditional wallet")),
    (86, "check the induction on padded and symbolic fixtures", ("cancel semantically before occurrence normalization",)),
    (87, "reproduce K0/G(empty) with an independent enumerator", ("delete one schema proof", "promote bounded search")),
    (88, "audit all three classification branches", ("replace negative_for_M_total by all-locality", "erase the fixed M_total scope")),
    (89, "replay a proof DAG after topological reordering", ("mutate one occurrence",)),
    (90, "rederive dimensions and one bound from definitions", ("assign infinite distance",)),
    (91, "prove the flat lower bound independently", ("change the source/target size measure",)),
    (92, "reconstruct raw critical inventories and legacy transport", ("replace equation paths by endpoint equality",)),
    (93, "audit occurrence completeness and one member of each family", ("promote a boundary to a filler",)),
    (94, "replay every theorem adapter and branch-appropriate blocker", ("infer non-FDT from a failed criterion", "erase double/globular scope")),
    (95, "check degreewise maps and generic FI_* laws", ("use a rank match as a map", "identify two labels")),
    (96, "compose every promoted detector and break naturality", ("compose matroid-2 to the Work-87 profile", "forge a ledger promotion")),
    (97, "audit all Work-88 branches and the scalar/geometric square", ("infer injectivity from surjectivity",)),
    (98, "replay the complete manifest from clean caches and compare theory to machine scopes", ("independently rederive the branch/nonclaim table", "attack caches, counts, IDs, and attestation")),
)


_REVIEW_ATTACK_CLASSES = {
    79: ("mathematical",),
    80: ("mathematical", "implementation"),
    81: ("mathematical", "implementation"),
    82: ("mathematical", "implementation"),
    83: ("mathematical", "implementation"),
    84: ("implementation", "implementation"),
    85: ("mathematical", "implementation"),
    86: ("implementation",),
    87: ("mathematical", "implementation"),
    88: ("mathematical", "implementation"),
    89: ("implementation",),
    90: ("mathematical",),
    91: ("mathematical",),
    92: ("mathematical",),
    93: ("mathematical",),
    94: ("mathematical", "implementation"),
    95: ("mathematical", "implementation"),
    96: ("mathematical", "implementation"),
    97: ("mathematical",),
    98: ("mathematical", "implementation"),
}


def review_manifest() -> tuple[ReviewRequirement, ...]:
    hashes = artifact_hash_manifest()
    logs = {item.work: item for item in work_log_manifest()}
    result = []
    for work, check, attacks in _REVIEW_ROWS:
        classes = _REVIEW_ATTACK_CLASSES[work]
        paths = _review_target_paths(work)
        by_path = {item.path: item for item in hashes}
        targets = tuple(by_path.get(path) for path in paths)
        prefix_digest = logs[work].pre_review_prefix_sha256
        target_rows = tuple(
            (path, prefix_digest if path == f"work-{work}.md"
             else _artifact_contract_review_digest(path, item))
            for path, item in zip(paths, targets)
        )
        unresolved = tuple(
            path for (path, digest), item in zip(target_rows, targets)
            if digest is None
        )
        omissions = tuple(
            (path, item.omission_reason)
            for path, item in zip(paths, targets)
            if item is not None and item.omission_reason is not None
        )
        complete = bool(target_rows and not unresolved)
        target_digest = _sha256(target_rows) if complete else None
        target_debt = (
            f"PENDING_FINAL_ARTIFACT_TARGET_HASHES_WORK_{work}"
            if unresolved else None
        )
        target_omission = (
            "SELF_REFERENTIAL_WORK98_SOURCE_HASH_REPLACED_BY_TYPED_OMISSION_COMMITMENT"
            if omissions and work == 98 else None
        )
        replay_checks = (
            _FINAL_CHECKS[work]
            if _STAGE_PHASES[work] is not PhaseState.PENDING_FREEZE
            else PENDING_CHECK_COUNT
        )
        result.append(ReviewRequirement(
            f"review.w{work}", work, check, attacks, classes,
            "mathematical" in classes, "implementation" in classes,
            f"work-{work}.md", paths, target_digest,
            target_debt, target_omission,
            f"audit4.exp{work + 15}", replay_checks, work == 98,
            _STAGE_PHASES[work],
        ))
    return tuple(result)


def _review_target_paths(work: int) -> tuple[str, ...]:
    """Select exact per-Work targets in stage order, then shared order."""

    _work(work, "review-target Work")
    stage = next(item for item in contracts.stage_manifest() if item.work == work)
    ordered = list(stage.required_artifacts)
    for artifact in artifact_manifest():
        if work in artifact.required_by_works and artifact.path not in ordered:
            ordered.append(artifact.path)
    return tuple(ordered)


_DETECTOR_REGISTER_ROWS = (
    ("associahedron / defect syzygies", ("assoc-1", "assoc-2"), "do higher polygon cell boundaries predict primitive local-kernel gaps?", "cellular occurrence module to Gap_(b,I)", "a natural nonzero primitive class at consecutive bounds", "chain square fails or image is identically zero for structural reasons"),
    ("sharing / extension formulations", ("share-1",), "can proof-DAG or circuit sharing bound path certificates?", "explicit size-preserving expansion/projection", "checked upper or lower inequality under one size convention", "vertex/facet/operation counts have no compatible encoder"),
    ("PIT shadow", ("pit-1", "pit-2"), "does circuit equality reduce to succinct geometric connectivity?", "polynomial-size circuit-to-geometry encoder", "evaluator commutation and move completeness", "flat active-face lower bound blocks polynomial output"),
    ("Squier pi1 obstruction", ("squier-1", "squier-2"), "does one mixed loop persist schematically?", "raw occurrence inclusion over labels/contexts", "natural family of primitive classes independent relative to all admitted fillers", "a finite mixed schema fills the transported class"),
    ("FI_* stability", ("fi-1",), "do occurrence-labelled chain complexes admit basepoint-injection maps?", "finite-pointed-set relabelling functor", "generic identity/composition/chain squares all pass", "the first nontrivial transposition or injection fails"),
    ("fibre monodromy", ("mono-1", "mono-2"), "can a local system obstruct geometric move paths?", "realization functor natural on every generator", "endpoint holonomy differs while generator squares commute", "no common realization object or one generator breaks naturality"),
    ("spatial refinement", ("spatial-1",), "can proof-path data refine scalar Phi?", "framed flow/Burnside attaching object", "a functorial operation invisible to homology and scalar value", "only chain ranks/homology profiles exist"),
    ("rank-two KZ/hypergeometric", ("kz-1",), "can a connection realize a rewrite representation?", "connection plus horizontal-section monodromy functor", "checked generator matrices and tensor compatibility", "only numerical matrix resemblance survives"),
    ("Hochschild/Poisson", ("hh-1",), "do deformation classes obstruct deforming M_total?", "cochain map from presentation deformations", "nonzero cohomology obstruction natural under generators", "cochain is exact, square is a coboundary, or endpoints mismatch"),
    ("matroid-Hodge rigidity", ("matroid-1", "matroid-2"), "can incidence rigidity supply a move invariant?", "macroball-to-represented-matroid encoder", "all-schema conservation and a separated equal-Phi family", "representation dependence or no natural encoder"),
)


def detector_register_manifest() -> tuple[DetectorRegisterRow, ...]:
    return tuple(DetectorRegisterRow(*row) for row in _DETECTOR_REGISTER_ROWS)


_DETECTOR_OUTCOME_ROWS = (
    ("assoc-1", "computed-map",
     "modified-rescue: Work69 cellular cycles map to defect-syzygy coordinates, not Gap_(b,I)",
     "partial: raw and compressed images are nonzero, but the minimal coordinate and local-Gap target are missed",
     "triggered: the minimal Koszul image is zero and no interface-local encoder exists"),
    ("assoc-2", "computed-map",
     "modified-rescue: a chosen-root/site polygon complex maps cellularly to its adjacent polygon, not Gap_(b,I)",
     "partial: cellularity and defect naturality hold for the chosen site, but no consecutive-bound primitive Gap class is produced",
     "triggered: the original Gap encoder is absent and erasing root/site conflates distinct maps"),
    ("share-1", "proved-map",
     "modified-rescue: the exact charged CircuitMacroball-to-flat-Macroball expansion is total but not size-preserving",
     "partial: exact size values are compared under named conventions, but no proof-path inequality follows",
     "triggered: proof-DAG, EF, operation, face, and move-distance sizes have no common encoder and naive fanout loses vertices"),
    ("pit-1", "exact-obstruction",
     "refuted: a polynomial-output encoder into the unchanged flat target cannot exist under the declared measures",
     "not-met: evaluator commutation cannot coexist with polynomial flat output on the p_n family",
     "triggered: the all-n active-face lower bound is exponential in the linear source encoding"),
    ("pit-2", "conditional-bridge",
     "modified-rescue: CircuitMacroball is a succinct typed encoder with exact evaluation and charged forgetful expansion",
     "conditional: evaluator commutation is exact, but move completeness and polynomial path certificates remain premises",
     "triggered: no local circuit moves, sound geometric lifts, kernel-completeness theorem, or certificate bound exists"),
    ("squier-1", "finite-evidence",
     "not-constructed: only the exact ground occurrence loop is available, not a label/context-natural inclusion",
     "partial: the ground loop is a primitive integral H1 class before its admitted repair",
     "not-triggered: the base fixture omits the filler, so this unit remains finite evidence only"),
    ("squier-2", "exact-obstruction",
     "not-constructed: no raw occurrence inclusion is natural in labels and contexts relative to every filler",
     "not-met: the proposed persistent family already fails on the repaired ground fixture",
     "triggered: the exact Gamma_AZ_comm filler kills the primitive ground class"),
    ("fi-1", "proved-map",
     "constructed: finite-pointed-set relabelling gives exact degreewise maps",
     "met: generic identity, composition, and both chain-naturality squares pass",
     "not-triggered: constructor-invalid noninjective label maps are rejected at the type boundary"),
    ("mono-1", "computed-map",
     "modified-rescue: the ordered realization fibre carries a nontrivial local system, without an M_total generator functor",
     "partial: fixed-Phi endpoint holonomy changes and the Legendre intertwiner is exact, but generator squares are absent",
     "triggered: naturality on every frozen geometric generator is not supplied"),
    ("mono-2", "rejected-type-mismatch",
     "not-constructed: there is no common realization object or G_total-to-realization functor",
     "not-met: no endpoint separator has commuting squares for all geometric generators",
     "triggered: all 210 chart/potential factorization trials fail to supply a genuine intertwiner"),
    ("spatial-1", "exact-obstruction",
     "not-constructed: no framed flow-category or Burnside attaching object is present",
     "not-met: no functorial spectrum-level operation is defined",
     "triggered: current data stop at chain ranks, filtered complexes, and homology profiles"),
    ("kz-1", "computed-map",
     "modified-rescue: the Legendre connection realizes the Work65 local system, not KZ conformal blocks",
     "partial: exact generator matrices intertwine, but tensor compatibility is not defined",
     "triggered: the KZ connection, conformal-block spaces, and monodromy tensor functor are absent"),
    ("hh-1", "rejected-type-mismatch",
     "not-constructed: no degree-preserving cochain map starts at M_total presentation deformations",
     "not-met: the candidate HH3 obstruction class is zero and is not natural on move generators",
     "triggered: the square cochain is a coboundary in cohomology and the presentation endpoints mismatch"),
    ("matroid-1", "rejected-type-mismatch",
     "not-constructed: Work77 rigidity coordinates have no natural map from macroballs or to Work69 flip cycles",
     "not-met: no all-schema invariant or equal-Phi separation is obtained from embedded rigidity kernels",
     "triggered: representation dependence and the absent incidence encoder kill the proposed rigidity bridge"),
    ("matroid-2", "computed-map",
     "constructed: each semantic face maps to the rational column (1,#ONE vertices) through the Work87 profile",
     "met: all frozen schemas conserve the represented matroid up to relabelling and K0/G(empty) have equal Phi but ranks 1/2",
     "not-triggered: a face-label mutation changes the columns and is detected rather than silently transported"),
)


_FINAL_DETECTOR_DIGESTS = {
    "assoc-1": (
        "6093a70a004341ffdcac50d4add9ad41661f4f698723e5d7a16a720a0eae0777",
        "b80ccae5dcf07cff8e6831bae4d817c01d95223f8e758741119533b94c94bbe4",
        "398fee43a587e059dd0487831dd222c45f78a24065212c8693747590a1a86f28",
    ),
    "assoc-2": (
        "fbacac5c7f6028058faaa9619cb4198fdeb6e271e060166293124fddc43bdf4a",
        "0b41f85879a3bcd659bbdae55261703f830b23f27307030e866659860be32c97",
        "61376da543d7e05e14589e2de9d4994f1ca72f244ab39ec26b8d61a383ea19a8",
    ),
    "share-1": (
        "c0a7322b764442b851e7d8314f5fe565c2b3cbdf8bbb03e4851de827493b3f82",
        "1a9222867286536f095d5cdb707a6233d08227338498b4b6f288eef7d166339d",
        "cac05d0ae2d74fb77ddf27ea42f0a92405da4cf11e76318fb6aa7ce33c1da255",
    ),
    "pit-1": (
        "cae34e9c61148a86f8355e9df0b9e17537c94e48dc7d4318cc09a4a32d7d2548",
        "f4445cb70631de0365f661a7d3576fa1197000b81940f2f2e57cdc0a26dc633e",
        "a395deea44f3d4a716ddd63da20db423f76b22b16f729c969ef0f38479523c7e",
    ),
    "pit-2": (
        "62ca98f32214b872659c2679810a24456bc57b416f5ebdded89ffc4f0eeb1b27",
        "229d1db27e8ec95f35507b09b3dce29636db163696d3931dd18a3a045e068f9c",
        "63695003044524c05518e9b177aa8cd97924392fc0e8262f232eb40fe2981b1c",
    ),
    "squier-1": (
        "670c36016d7a0518ffb8698e11a9f43df3e6a889fffae6eb1f4b06679e1a6b7c",
        "24e2ccee69cc17f9a222d524c0dc1aa420fe77d9f7b21aa2986d90e3385e069d",
        "c5b31375e8e63628eadc02402a1c22074b3059a4da81b08aa5be8b13505fdc52",
    ),
    "squier-2": (
        "ed5afe778abfa0607948c2153edbd60a20c5de2396d366fbf97db48f5ebaf7c4",
        "f6a396bbd3f585c70ec7a15fd80785c5f27be72ae9a0e0011c19a43bb6d43d9a",
        "3f668c905bdd46621ef3fa823f47b58941b2c5bfa4b2f2d236c1db063b1f5c17",
    ),
    "fi-1": (
        "b7476799ee13513eb5ae029d0a387066088b4c424056202f1ac77bbdbc6ebe31",
        "f97a40ed24b351294989775f4b2b2e26752c143e057c83410ad34e7d09775054",
        "9d79d95ed7622d1c99ed332ff496c95e252a7efd0c4203cdf6efccdb7ee50d36",
    ),
    "mono-1": (
        "b788e7c08b33b2c601104efc88108984b2a883fd226f113b0cbd22d36043b4a7",
        "6dd40fa3af10e1aec0c9bd90b3233ec8caad22030f660c38c4da1130182ae1bc",
        "1a4514308bc9632640d551bca068fc4fd57aeb11fd81d8a66fb14308b2297fe0",
    ),
    "mono-2": (
        "27503f1dd0685a8f883dafed06eefd9a36eebcd68941002b9d5e28d210ef6500",
        "b54ef02668524c8764dc934c0908bce8e6592b3b2620f8c1b30c318c1a19509c",
        "003e85f55aa53721aebaea3eeb1ef09b83f6b15d421b8fad830add03268995fc",
    ),
    "spatial-1": (
        "a38774d15f8e7c910e1aaa363afcc540cbd7d420516ea248be25c4ffbd70bee0",
        "1d13f59ca8b6a8ae9af33f07afa78cf0b5e39514bb6b70728c816f1442ac2e88",
        "d785b21c49d08b1c2853df11ba146654945dcded378afa8bc77b0ab571bc2991",
    ),
    "kz-1": (
        "33197916041158b6a5080f01d991727a223fccf35eb45efd87db53018eb27911",
        "e22f84902494fe2cc3ff9493d16bb80b5de06e08233d55c61b44f8a0ac9863ba",
        "a89875cfdbc09badf940254e65a2d338a8348f4e7d4f987c4fa67b88371f7f56",
    ),
    "hh-1": (
        "c216f87c4983bcb30a1b7c228122042ddb0d30fa835f7eb0f797039a7036bda2",
        "3f46041c01a90baa2da6c6343d43db4710a2bad4b31aab15419b66fbddca7027",
        "4911471e157ce61c85b7738bedb5ecfe99707a2bd8cbb22f0ede325e3e80041f",
    ),
    "matroid-1": (
        "419324b65f89603a888ccfdc01f100adc52e8d7549a58bf1ad53ad9987d67d34",
        "502962b3e0285eba814a7e2765fded762789681a8b9a1bdb471afaa335decb52",
        "16137fc70161f1a1c86d9733bc506c4f15046f0ddf9100727e65bc76a4db23ac",
    ),
    "matroid-2": (
        "fff7ed088807c66e4a4daa02afe1bb62b9b0ea79cb14d07c668575fa2a9419ee",
        "8bcfa424f43ed420f7fcc7247eb9caaedacf12b85e6febe16c896c45608a873f",
        "27a50ebb3e0cbd6d2e13a7bd61b0e644777320a4ae023f94056fbcf3ad3c8d8f",
    ),
}


def detector_outcome_manifest() -> tuple[DetectorOutcomeRecord, ...]:
    attack = (
        "one preregistered naturality, encoder, cohomology, or type-mismatch attack"
    )
    result = []
    for unit_id, disposition, first, success, kill in _DETECTOR_OUTCOME_ROWS:
        nonclaim_digest, witness_digest, unit_digest = (
            _FINAL_DETECTOR_DIGESTS[unit_id]
        )
        result.append(DetectorOutcomeRecord(
            unit_id, disposition, first, success, kill,
            disposition in ("proved-map", "computed-map"),
            unit_id == "matroid-2", _sha256(attack),
            nonclaim_digest, witness_digest, unit_digest, None,
        ))
    return tuple(result)


def detector_accounting_contract() -> DetectorAccountingContract:
    return DetectorAccountingContract(
        ("assoc-1", "assoc-2", "share-1", "fi-1", "mono-1",
         "kz-1", "matroid-2"),
        ("matroid-2",), (), (), False, False,
        "3a58db19418e9eb08587be492eebe5704ad432eed0d61d13c272f9c23ae2b454",
        None,
    )


def theory_claim_manifest() -> tuple[TheoryClaimRecord, ...]:
    rows = (
        (
            "5.3",
            "### 5.3 Exact carrier certificates and a finite-gauge separator",
            "conditional carrier certification",
            (
                "B=(S,\\tau(S),T,c,\\ell,\\mathrm{cert}).",
                "The geometric results below quantify over the certified subtype.",
                "The bounded\ncertificate search returns exactly `YES`, `NO`, or `UNKNOWN`;",
            ),
        ),
        (
            "9",
            "### 9.5 Integral local gaps and the frozen geometric presentation",
            "frozen-presentation classification",
            (
                "Gap_(b,I)(M) = ker_Z(dPhi_(b,I)) / im_Z(dM_(b,I)).",
                "M_total = M_v,",
                "The exact verdict is `negative_for_M_total`.",
                "Path | Obstruction | ScopedUnknown.",
            ),
        ),
        (
            "11", "## 11. Three robust ways to make subdivision compatible",
            "constructor-scoped macroball boundary",
            (
                "Phi = collect . U.",
                "`U(G(a)) = a` up to occurrence\norder",
                "no exact semantic candidate\nhad a globally parametric local lift",
            ),
        ),
        (
            "12", "## 12. Pachner moves and topological state sums",
            "conditional fixed-boundary connectivity",
            (
                "conditional on the named Casali/Pachner source adapters",
                "no valid total path-length, intermediate-size, or\nproof-DAG bound specification",
            ),
        ),
        (
            "13", "## 13. Normal forms and simplification",
            "occurrence normal form but geometric failure",
            (
                "OccurrenceConnected(a,b) iff collect(a) = collect(b).",
                "Geometric normalization fails for the exact frozen presentation.",
            ),
        ),
        (
            "14", "## 14. Higher-dimensional rewrite theory",
            "presentation-only coherence and higher-map branches",
            (
                "P_AC:    248/248/72/1",
                "G_total: 6/6/3/0",
                "| (P_{AC}) | `OPEN` | `OPEN` | `OPEN` |",
                "degree-two split cokernels are\n(\\mathbb Z^{71}) and (\\mathbb Z^3).",
                "This honest `FI_*^str` construction does not upgrade the\nWork-73 three-bound tower",
            ),
        ),
        (
            "15.4.1", "### 15.4.1 The bounded associahedral comparison gap",
            "computed bounded integral gap",
            (
                "(f_0,f_1,f_2)=(14,21,9),",
                "graph cycles to the minimal Koszul coordinate",
                "chosen-root/site\nmap, not an unchosen family and not a map to the integral local gap.",
            ),
        ),
        (
            "19", "## 19. Tensor-network interpretation",
            "flat versus succinct six-premise boundary",
            (
                "(3n) reachable records and (2n-1) operations",
                "at least (2^n) active semantic faces",
                "conditional\non six separate premises",
            ),
        ),
        (
            "20", "## 20. The signed lattice-measure and Newton-polytope viewpoints",
            "typed detector sieve",
            (
                "`2/5/1/1/3/3`",
                "Exactly seven units constructed typed diagnostic maps",
                "The sole new detector affecting the central vocabulary is\n`matroid-2`.",
                "zero theorem/ledger promotions",
            ),
        ),
        (
            "22", "## 22. A unified hierarchy",
            "exact pi0 branch and retained higher axes",
            (
                "The map (\\bar\\Phi([B])=\\Phi(B)) is well defined and surjective",
                "but it is not injective",
                "component noninjectivity supplies no statement\nabout identities among parallel proof paths.",
            ),
        ),
        (
            "23", "## 23. A practical development sequence",
            "Audit-4 earned branch sequence",
            (
                "The frozen lift audit selected no horizontal\ngenerator",
                "The next stage must version the move presentation",
            ),
        ),
        (
            "24", "## 24. Selected foundational connections",
            "source-scoped theorem adapters",
            (
                "Audit 4 uses the relevant external theorems only through source-scoped\nadapters:",
                "failed sufficient criterion supplies neither the\nmissing adapter nor a negative theorem.",
            ),
        ),
        (
            "25", "# 25. Open questions and research directions",
            "remaining open and conditional scopes",
            (
                "### Audit 4 child disposition",
                "| 96 | fifteen-unit typed detector sieve | `computed`, with no child promotion |",
                "| 97 | geometric component map for frozen (M_{\\mathrm{total}}) | `refuted` by noninjectivity |",
                "The inherited unrestricted-connectivity record remains `open`",
                "The next campaign should therefore version the presentation",
            ),
        ),
        (
            "26", "# 26. Theorem status and reproducibility discipline",
            "Audit-4 reproducibility boundary",
            (
                "a cumulative (103)-record machine/human surface",
                "one fresh\nEOF `audit4-review-v1` record per Work log",
                "Work 98 is an integration and attestation gate and\ncannot strengthen them.",
                "The recommended successor is a versioned minimal-generator campaign.",
            ),
        ),
    )
    forbidden = (
        "Audit 4 proves all finite local presentations incomplete",
        "bounded coherence implies finite derivation type",
    )
    return tuple(TheoryClaimRecord(
        section, heading, branch, fragments, forbidden,
        PhaseState.FINALIZED, None,
    ) for section, heading, branch, fragments in rows)


def global_prohibition_manifest() -> tuple[GlobalProhibitionRecord, ...]:
    return (
        GlobalProhibitionRecord(
            "no-broad-locality-promotion",
            "negative_for_all_finite_locality is established",
        ),
        GlobalProhibitionRecord(
            "no-fdt-from-bounded-cells",
            "bounded fillers establish finite derivation type",
        ),
        GlobalProhibitionRecord(
            "no-pi0-to-coherence",
            "component noninjectivity establishes proof-path noncoherence",
        ),
        GlobalProhibitionRecord(
            "no-integration-strengthening",
            "the capstone strengthens an open child result",
        ),
    )


def prefix_manifest() -> tuple[PrefixSnapshot, ...]:
    return (
        PrefixSnapshot(
            "audit-3-70", "audit-3-coverage.md", 70,
            "2e9ad0270948b28075b1844fb85ab4186d84c68f3a67cba117f0ee7760a1ac2e",
            "e7fe09007392c4e4db5e7b085dbf7d77ee51239bb2e0577804327e2e52b49a99",
            "4b17eb61d36fefd445393db0687025e1c9cb16f9b81541039c2c489db368e252",
            "3a79717c8d2ee26c2e655b5727384cfb2708afd49d17843cc298d64f6e6f8686",
        ),
        PrefixSnapshot(
            "detour-1-81", "detour-1-coverage.md", 81,
            "d3bdbcc6a46749279ef307be8080dca37455a232c4dc62989ff073f278d339bc",
            "68731e4c91b3912d63fdb7df4e2ca32d1ebc5e71d9fe391bd892f48afffabda9",
            "664ae141a745a34f433052f90ed343ebb6e0d84e3e76bd20a5c5d8861cd2c661",
            "1fa7b1302f438f4ed2adaca0a7e5f580309bc8e2eae5bd0ffdacd7ac30206b47",
        ),
    )


_FINAL_ARTIFACT_SHA256 = {
    "apoly/audit4_contracts.py": "5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74",
    "env-lean/EnvLean/GeometricKernelContracts.lean": "a6d3c1f740990be72fd734397e879ba5cc436ec9eb507bc8d37e18f81ba9b70b",
    "experiments/exp94_audit4_contracts.py": "8b3ff870eebfb3a3834529d932ba9dc32aaa1a83ebd57c38803186498998bc04",
    "apoly/arithmetic_macroball.py": "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12",
    "env-lean/EnvLean/ArithmeticMacroball.lean": "0411a9fef1a7c9376b44faf245a6a110a301fd31fe0082fff49ef7fc58d207b3",
    "experiments/exp95_arithmetic_macroball.py": "be1198731805c8f7b9e99120d12e44aca1e39ab0a3dbbd8755db45fc804e0a5c",
    "apoly/proof_recognition.py": "ed2cea91978e187b258da242b67594e722b4f947d611eb92488b8a868b5c42d2",
    "env-lean/EnvLean/CarrierProofCertificates.lean": "d41c36de4de416b9129f4768fb045fcd742cf3ead2d2564609167809e1eb59fc",
    "experiments/exp96_proof_recognition.py": "1b31bc9ffde9d0b7667dc6cb5647aa39a26a9b30eb8a083093068982e05a8d6d",
    "apoly/boundary_fibration.py": "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942",
    "env-lean/EnvLean/BoundaryFibration.lean": "acd718a965a012bf83071750489b51644eb768f1432d80412a0b0640da7e8dd4",
    "experiments/exp97_boundary_fibration.py": "540673111e84539107c18f17de1d0ec9f7a44f9502bca87e89cf76fa008e9846",
    "apoly/kernel_gap.py": "073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc",
    "apoly/kernel_gap_functor.py": "920e6573f0c331c06490c22d6a55bf76e41ab26480ec44cea832d18448b1a7e3",
    "experiments/exp98_kernel_gap.py": "fad2bb3bcc248373f8609ec0eb2d27b4d148406a2eacabb356c9b3974a53279c",
    "apoly/geometric_polygraph.py": "b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2",
    "env-lean/EnvLean/GeometricPresentation.lean": "13f9f3adb67d8cb6f159cdc6ec1ad04955fef9d6c97db0bca3f7d469f05325da",
    "experiments/exp99_geometric_polygraph.py": "b63cdda7b0bdda8fcd2af31355a638cea681eb35196180e444fe941ee0318008",
    "apoly/kernel_gadgets.py": "43e19591dd7bb1b8c01453fbeacac5044ee76245be1e0b3db592acb361f94614",
    "env-lean/EnvLean/GeometricKernelGadgets.lean": "9b64941ba9255ae6fbc0f3884f92b9b337568442e4b94b7d274c2664b61b6bf6",
    "experiments/exp100_kernel_gadgets.py": "a161871b74d7cd3776d51efc521b4b0418f98bdaabcedf1d1aba5500c5b08321",
    "apoly/geometric_normalization.py": "8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9",
    "env-lean/EnvLean/GeometricKernelReduction.lean": "ffa48b8c36e32cc8c4e0f766d4cdef36162eb454ec9833991782cb2cd0756ffd",
    "experiments/exp101_geometric_normalization.py": "7983e118c22770f3ee5367b37f78ec63e42471307cda511a15b6952f12bc14ac",
    "apoly/kernel_falsifier.py": "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9",
    "experiments/exp102_kernel_falsifier.py": "59b35ecf90e9d9a8ab7e8b519a2fbe5f53c2c90a5b8cf5ded5ca47a9a98837b9",
    "apoly/geometric_kernel_classification.py": "194ae2a258ca1c1eee2367fd4a28b00dd07f2eb53b1606982a44f75974d2b110",
    "env-lean/EnvLean/GeometricKernel.lean": "e3dd4b4632aa575734bceddac8a6346cbd4f3fb2f49a3f1662c53dc12be72961",
    "experiments/exp103_geometric_kernel_classification.py": "b1e0fde2749c5b4bc79453ec54fc711f1ac382964028735381e0f77f93db6521",
    "apoly/kernel_paths.py": "e9c02e4b8656f9c902b47be40a1b8771b8a5f82006cadba4124a0e07c0e5951b",
    "experiments/exp104_kernel_paths.py": "53cd57e9b34d2f961409e5b047f8d1d26c88c9d191978995cccd208b9bb70ee6",
    "apoly/kernel_bounds.py": "faafc924c397cc1099491523f7d8e4eeb2ad49d503e370a716c86614d1621b04",
    "env-lean/EnvLean/GeometricPathComplexity.lean": "a209da6cf78b1e37b66874acddb542c0a63e9e3afec310e5f6f018443b9b1d81",
    "experiments/exp105_kernel_bounds.py": "87bcc022cf346d0c518a5381516b34de8c16344a2a3aef6a88afb13bf4a0146f",
    "apoly/circuit_geometry.py": "aeb8a55e6c220710b5387fff05b3522b680fbdc99cebb321de78d588787cef5f",
    "env-lean/EnvLean/CircuitGeometryBoundary.lean": "1094e9e50c7168ca5cf2cd9984d13d8a981bd45a278d89624156580de79f0354",
    "experiments/exp106_circuit_geometry.py": "5247e29ca4c51b23eec6462f860bb529e8e664925d201cdd2e2e8fb1dce6e388",
    "apoly/ac_equation_proofs.py": "adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1",
    "env-lean/EnvLean/ACProofPresentation.lean": "33b03b82648d92b8ac4db47c59a437694002c6b043ea6a103e32e8e97e2ec71f",
    "experiments/exp107_ac_equation_proofs.py": "e3090af46567a434cd21e3af48492df51c2c7ea15248053b8243ca5419d98c6f",
    "apoly/ac_modulo_squares.py": "f3c36100336e2c496767f5df13ec2067a80732027bb95418561e7f6d73b1f5ac",
    "apoly/geometric_interchange.py": "e75abbcde4e53a2086a05b19410960e46602aad9ab18711f217acfc2e67cd35c",
    "env-lean/EnvLean/ACModuloSquares.lean": "261c036b13a1da93874272c42576eb31c8dd19af254c3fac9c9370daac1c01e5",
    "env-lean/EnvLean/GeometricInterchange.lean": "5daa842f7375009c7cae918b58eaa655624ee050396af4f62f271f9a762f564e",
    "experiments/exp108_ac_modulo_squares.py": "84e2e660342c7ba565dd5e207244cf95ecb9b834368da644b8d0b2bd9918e152",
    "apoly/squier_modulo.py": "b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599",
    "apoly/geometric_fdt.py": "b4ef4317aa2ebac99cf7778920f0cebd766415aac2678aacf90a74bd865d8b76",
    "env-lean/EnvLean/SquierModulo.lean": "02deffb98b7ce44c507ae5dccf3b746bab6faad3bd7f99771b04862dc1069cd1",
    "env-lean/EnvLean/GeometricFDT.lean": "9c8be45c834587774186a57b176dce01fa718b575142cbcd6b4a467c9b80ee39",
    "experiments/exp109_squier_modulo.py": "e5bfb97d391bfb0e1c0cd12beadfee2195b1803a410bd9862f476d00baa48e6a",
    "apoly/polygraphic_resolution.py": "e4124778c061b0193ecece13bab3e86b49151bd3eaf767e04861228fa0446343",
    "apoly/labelled_rewrite_functor.py": "96979d812be06c8304919d126c7f119f09073346bb7e6dff08400921a711c3e6",
    "env-lean/EnvLean/HigherRewriteComparison.lean": "ae2e21b8cac0d08d5526517da0d0e163e85e0162f1d1dec9d43cfaaace2645ae",
    "experiments/exp110_higher_rewrite_maps.py": "48101e477da53691cee14f998f3c16e82227fa9cafcf397b83258c5cdf3c665a",
    "apoly/fiber_detector_sieve.py": "de74054c6825fe587bce70192f6b89e7d567fe785f2d68d0f771447e560ae717",
    "experiments/exp111_fiber_detector_sieve.py": "7e55cc4987f16a11f9edfda490ce352cc9357c1510a68f03b36b1e284207075f",
    "apoly/geometric_uapoly.py": "ddabbe51358d14267fd4a31556db43f208279606f6cf962d4969d4d195ff55dc",
    "env-lean/EnvLean/GeometricUAPoly.lean": "f0069504b583a24ea002861ce6d1c4f3abe0760b40d90277969667921525f211",
    "experiments/exp112_geometric_uapoly.py": "d6506e2350120c691157c73d1f4a789b15f70fc731988e3cba84f756b1b7219d",
    "experiments/exp113_audit4_capstone.py": "bcff17e92118971e3a11fb85b4e19df1776cd62a358a23522d7e637d9598dab7",
    "audit-4.md": "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae",
    "audit-4-coverage.md": "978cc87ee0e79d29228b0b35348c436164191cbc4f3a2796da6a43f702b64c3e",
    "theorem-ledger.json": "68eb26570f1613ee975cf9e0e4bca83a054f683d3fa7d28fe795b0731195512f",
    "theory-1.md": "87573fa697987250ffe7065641a933a3baaee4960264a1dd927f3c77539fc612",
    "work-79.md": "6f4a7c180cf1c114beec5562feb55ea617fc7ef6b05af64609dc0b825e617636",
    "work-80.md": "9b641f03fc5ae48260aed5a796719950ea2e1880ea2ca43b0c2632ff4126e573",
    "work-81.md": "8a544b439e88aa9477ba7dbcb2f09ed418a1a71986aa597280fc94a85ad7b95f",
    "work-82.md": "57470028fb6398f76c3ed237321f61cc4b17f79be8e85a48295422b94819304c",
    "work-83.md": "2f46440fec64e9977dd3cc5a2e3178ecad8439fe962716bd13e3d4186fdaa642",
    "work-84.md": "351963aafa02fce7ed74ec61e0ba52be5e63dfa5199640eab4071ac47c25d031",
    "work-85.md": "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d",
    "work-86.md": "22e6e5954538dff10fa4b52cb0f22b4400b93b49552a71a14f38e9cb62e0e57b",
    "work-87.md": "087e440573d2e076f397f1eb53f4b97eb575b48103b08a4472739e8ed489ef96",
    "work-88.md": "39507d4c028d669eee6f4661ea4b066e4754f8d346e5c0549819596208c9d784",
    "work-89.md": "990cd863ffa4cf1f1ab552aae2cadfae5bfdc415552be6911110b2200c8a5c54",
    "work-90.md": "0d4697333856550884133ab5dffa5e63e3f0fadc1a73462f318c49ee5ba78c5a",
    "work-91.md": "1bb0c0c484099ff1641c158e3f990655a919c25bf0d2538a7282edd4705a422a",
    "work-92.md": "0e36d8af5a019e2535e569ebbcd558a003608fc30713ec0ad64e5cd522606656",
    "work-93.md": "337ccf4fe2a0a60121c78726d5051b1d74d939407c9ea64c3e3c77f1c6242199",
    "work-94.md": "e9a9107f70549c39c7021536f38064d9b94d68c815659527ff15ca7c9eb2cd1b",
    "work-95.md": "25c79afb9dd6baa0f7b40b01bd9cb6ff966a22a33ce42f99d78e400698ef607e",
    "work-96.md": "a8893f3a135d7886e780be72eb012625349f3a32d74f6c1118e71c59e6c09863",
    "work-97.md": "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8",
    "work-98.md": "c85bbe3643fe4621650ffc191c8dac8e539eeb461bdedc13420767a57160f675",
}


def artifact_hash_manifest() -> tuple[ArtifactContentHash, ...]:
    result = []
    for artifact in artifact_manifest():
        work = min(artifact.required_by_works)
        path = artifact.path
        normalized = path in _NORMALIZED_ARTIFACTS
        if path == "apoly/audit4_capstone.py":
            # A digest literal stored in this same module is a fixed-point
            # equation, even if the recorded review state is normalized out.
            # Keep the source in the artifact inventory and live review, but
            # make the self-hash omission explicit and permanent.
            result.append(ArtifactContentHash(
                work, path, None, True, None,
                "SELF_HASH_OMITTED_TO_AVOID_A_CIRCULAR_SOURCE_CONTRACT",
            ))
            continue
        digest = _FINAL_ARTIFACT_SHA256.get(path)
        # Work-log entries are absent from the frozen map until their fresh
        # audit4-review-v1 block has been appended.  Finalization adds their
        # post-block hash to that map; no special-case keeps them pending.
        debt = None if digest is not None else (
            f"PENDING_FINAL_NORMALIZED_HASH_WORK_{work}"
            if normalized else
            f"PENDING_FINAL_ARTIFACT_HASH_WORK_{work}:{path}"
        )
        result.append(ArtifactContentHash(
            work, path, digest, normalized, debt, None,
        ))
    return tuple(result)


_WORK_LOG_HEADINGS = {
    79: ("## 2. Finite locality and move evidence", "## 5. Exact ledger migration", "## 9. Exact nonclaims", "## 8. Live integration and independent review"),
    80: ("## 3. Semantic and diagnostic evaluators", "## 4. The connected occurrence section", "## 7. Exact nonclaims", "## 8. Reproduction and live review"),
    81: ("## 4. Positive and negative witness panels", "## 5. Bounded dovetail and exact totality boundary", "## 9. Exact nonclaims", "## 7. Adversarial and independent replay surface"),
    82: ("## 3. Certified paths and terminal isomorphism", "## 4. Exact Casali/Pachner adapter", "## 9. Exact nonclaims", "## 8. Reproduction and live review"),
    83: ("## 2. Exact chain and quotient contracts", "## 7. Exact finite result", "## 9. Exact nonclaims", "## 6. Independent attack surface"),
    84: ("## 2. Evidence and rejection types", "## 6. Frozen result", "## 8. Exact nonclaims", "## 7. Reproduction and final review"),
    85: ("## 2. Closed-surface interface obstruction", "## 6. Frozen result", "## 8. Exact conclusion and nonclaims", "## 5. Independent attack surface"),
    86: ("## 3. Frozen geometric invariant", "## 8. Ledger disposition and formal boundary", "## 10. Exact conclusion and nonclaims", "## 7. Independent attack surface"),
    87: ("## 3. Universal frozen-step invariant", "## 7. Typed factorization and strictness", "## 9. Exact nonclaims and Work-88 handoff", "## 8. Reproduction and adversarial controls"),
    88: ("## 3. Decisive certified obstruction", "## 1. Exact branch union", "## 10. Exact conclusion and nonclaims", "## 8. Adversarial gate"),
    89: ("## 2. Exact answer union", "## 3. Search-free obstruction certificates", "## 10. Exact conclusion and nonclaims", "## 9. Reproduction and live status"),
    90: ("## 2. Eight separate measures", "## 3. The selected branch has no valid total bound specification", "## 10. Exact conclusion and nonclaims", "## 9. Adversarial gate and reproduction"),
    91: ("## 2. Exact flat active-face lower bound", "## 6. The exact PIT conditional", "## 10. Exact nonclaims", "## 8. Adversarial controls"),
    92: ("## 6. Independent raw critical branchings", "## 8. Endpoint joins are not coherence cells", "## 12. Exact conclusion and nonclaims", "## 11. Adversarial gate"),
    93: ("## 1. The AC boundary census", "## 4. Work 72 is omitted historically, not intrinsically unfillable", "## 10. Exact conclusions and nonclaims", "## 9. Adversarial gate"),
    94: ("## 1. Exact theorem adapters for `P_AC`", "## 7. Six exact global dispositions", "## 7. Six exact global dispositions", "## 9. Verification result"),
    95: ("## 1. Frozen grading and exact finite cuts", "## 8. Verification result", "## 9. Exact nonclaims", "## 7. Formal and adversarial gates"),
    96: ("## 2. Complete disposition table", "## 9. Verification state", "## Recommended next scope", "## 8. Fail-closed controls"),
    97: ("## 2. Direct noninjectivity witness", "## 6. Verification and review", "## 7. Exact nonclaims", "## 6. Verification and review"),
    98: ("## 8. Deterministic replay and canonical certificate", "## 10. Verification result", "## 11. Exact nonclaims", "## 12. Independent review boundary"),
}


_PRE_REVIEW_PREFIX_SHA256 = {
    79: "d3f2128e451fe700e194428f565c3c0904d4b49e70dfa6e554f40ee807951b2b",
    80: "6f752f61ac9cc157b338dbc210c34007bcf391173bd5087edfc9770eb6c1831b",
    81: "9c8fec520435b2cd5f844351db1ccdc2b4a9521da0c22f67870859431561ccbb",
    82: "b922023585d2d3715ebbaa91e1cc442f1c8af0aa0495ebf651ac21c7d62b5bc6",
    83: "a20dfc6020259203dd22b8bf2e93863904c769bf291fa614235359f00ac1ae66",
    84: "a05d81973b52e04076f6a732be422bd7fc4a7e0a915664416fd49a755be6c84e",
    85: "46f12b4b9e16ac7a40957d9b44d1fcf781663d9475e768bb2e0a285e00b78d60",
    86: "15627adb869f33c20bb7b853a0970e880f3306366974b6df3b4e89b503673d0f",
    87: "bb051e03a8162a2713ede4b8822b15a77cc988335fb1f94daf187d5c35b2c801",
    88: "a0e9870354ae61656bc5c6c382812b5237516a4876544d9e64ed086f84acf8cb",
    89: "5cddc15b654f9320e067a68bb43ad10ccaeca2ba49838002cff7d42495a1caba",
    90: "38a48fe209b17130e4cb98ebc4fe17cf551322dfba633bdbfb26b3a2cc4f9e10",
    91: "2464cd5a8cf7e282943c34f3493f29b8d706dd947336542a3a69465bbc047c99",
    92: "bdbe2fead3139b859e08275f30c64052be890143774be52f98aa746e44a3d940",
    93: "3c1ed0bcfd43c97e497bad93d4f16124f647b34b4dc8346b8ad6fd0b08136697",
    94: "dc51baf7bcc48d9e41edbc4a34b9e246321000b32694bbe6ccb189690e21ee10",
    95: "988cd4f75dd28d192313955672f1aa695ff027f31fe1466696a729ea7a44692d",
    96: "8df7717abbd2e4ed4c0cefbc1b7ffd4f4e57785d3120d807d861d38bd36ca200",
    97: "2c9302cdecfd99104f9fc18a26230ad94f79607a7994ccef3210ca169a6c92f1",
    98: "b6929ece91acc08445ab29f6c874e4d2dae18d6ca4e0653faa69f2bf2a6cda07",
}


_STANDARDIZED_REVIEW_BLOCK_SHA256 = {
    79: "fc329d727bad72f52665ae949bf363aaf891a63a203ffcf8eb50e158e8193cb9",
    80: "6b825cb10a7b9657d28a1f65de4fe026797cde439694b41a61871ad47c3c2ea7",
    81: "ecd3ec2b388663d826072e14ea43303c3c0728be7da65293463e5528d527d35f",
    82: "ee4e80970bb4682a91ee60c6a1b40c0e7812b17f381555d1d32e0e0e872a3167",
    83: "7aa26b1d7798b09499fc77738f1c379d169780838f5072397978bf9e90ff6619",
    84: "7d4414f47b3a3bb5fbf5a0dfd43c409025299370df88a4bf1f1c1080ed6cc9d0",
    85: "f4cac142a4c7da5507813b3eb20ff9a11415dd7c230d7fad37ea33c5f580b6cc",
    86: "1dce5e48ad38b35f9a4dc2bd7279a97a695218d48e58ce40bbd599c8ef1ce458",
    87: "f163b673872c47f458ab9b5611af8dc0b02f157f6789073fa98529c575dc70db",
    88: "7d66f0dfa3fb86d8985b1ab2a24f2089ff40a73476493e1aafaee9b4ec4379b3",
    89: "a7cd0dee28bd0f793d6665e66c4222fd797841a28f2437dc65791632734f25f9",
    90: "df02bda9f56894919ca7a54e355cfcbba0299ddea5d13d413a356c8fa85e6796",
    91: "e122c139981ac7e7457d478a66918dc15ac8af6d9531ada202ca87687c0306d9",
    92: "58bb7289456c5a18e4af5d86eaedb7bd45a9fc2ac6f5723a545e2fa18ece18d4",
    93: "07c456af90e89a0ef8d50ee68573e9a10b4d4c90329893788b69474a0c250c33",
    94: "70a29419ec2201921f13e207a6f30ecade6b689eb8d952de39b0880fc2e9f4ba",
    95: "55b8eee55e8675357bda8144e65e64dd138491bd08ca05f4012d5b99b03cc667",
    96: "15605f83d828d41a7de2e6d06b9acd22ff9ba472c880b1001b97181a5cd253b1",
    97: "74174f1e02e175de8d9be4b090c25516acaf218da258a64cfa5a09fb0e4e9625",
    98: "11637388cd7e5efbdf4f7444c555106d734ebccf74056798657206a936e2596b",
}


def work_log_manifest() -> tuple[WorkLogContract, ...]:
    result = []
    for work in AUDIT4_WORKS:
        headings = _WORK_LOG_HEADINGS.get(work)
        if headings is None:
            families = ((), (), (), ())
            digest = None
            debt = f"PENDING_FINAL_LOG_FRAGMENTS_WORK_{work}"
        else:
            families = tuple((heading,) for heading in headings)
            digest = _sha256(families)
            debt = None
        block_digest = _STANDARDIZED_REVIEW_BLOCK_SHA256.get(work)
        result.append(WorkLogContract(
            work, f"work-{work}.md", *families, digest, debt,
            _PRE_REVIEW_PREFIX_SHA256.get(work),
            block_digest,
            (None if block_digest is not None else
             f"PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_{work}"),
        ))
    return tuple(result)


def backend_trust_manifest() -> tuple[BackendTrustRecord, ...]:
    return (
        BackendTrustRecord("python", ("python", "--version"), "Python 3.11.15"),
        BackendTrustRecord("sympy", ("python", "-c", "import sympy; print(sympy.__version__)"), "1.14.0"),
        BackendTrustRecord("sage", ("sage", "--version"), "SageMath version 10.7, Release Date: 2025-08-09"),
        BackendTrustRecord("singular", ("Singular", "--version"), "Singular for x86_64-Linux version 4.4.1 (44100, 64 bit) Jan 2025"),
        BackendTrustRecord("lean", ("lake", "env", "lean", "--version"), "Lean (version 4.33.0, x86_64-unknown-linux-gnu, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Release)"),
        BackendTrustRecord("regina", ("python", "-c", "import regina; print(regina.versionString())"), "7.4"),
    )


def completion_state_manifest() -> tuple[CompletionStateContract, ...]:
    return (
        CompletionStateContract(
            "pending-review", 97,
            _PLANNED_WORK98_PAYLOAD_JSON,
            "4379c183683215ab3656ce9dd7daf1f0d15e52a7e2ae3c5e849a93394d9bece5",
            ("audit-4.md", "audit-4-coverage.md"),
            "6c543d8b0a484d92af360cdc21af3e37a79c615615c92b2fe03d137220fff2e9",
            IndependentReviewStatus.PENDING, None,
        ),
        CompletionStateContract(
            "signed-final", 98,
            _FINAL_WORK98_PAYLOAD_JSON,
            "08fc460a7bd7ec3adad8c6f636a4404201b5fb394f1fbba430c7e667e5f12a49",
            (
                "apoly/audit4_capstone.py",
                "experiments/exp113_audit4_capstone.py",
                "work-98.md",
                "audit-4.md",
                "audit-4-coverage.md",
                "theorem-ledger.json",
                "theory-1.md",
            ),
            "bafca473b31f6a5431b064d383e739f7ef76a5c8d0ab1e4afb4934f16086843a",
            IndependentReviewStatus.SIGNED_OFF, None,
        ),
    )


def completion_state_matches(
    state: CompletionStateContract,
    *,
    marker: int,
    work98_payload: Mapping[str, object],
    work98_artifacts: tuple[str, ...],
    work98_coverage: tuple[str, str, str, str],
    review_status: IndependentReviewStatus,
) -> bool:
    """Match one exact pre/post state; crossed marker/row/review states fail."""

    try:
        if type(state) is not CompletionStateContract \
                or type(marker) is not int \
                or type(work98_payload) is not dict \
                or type(work98_artifacts) is not tuple \
                or type(work98_coverage) is not tuple \
                or type(review_status) is not IndependentReviewStatus \
                or state.phase_debt is not None:
            return False
        payload_json = json.dumps(
            work98_payload, sort_keys=True, separators=(",", ":"),
            ensure_ascii=True,
        )
        return bool(
            marker == state.marker
            and payload_json == state.work98_payload_json
            and _sha256(work98_payload) == state.work98_payload_sha256
            and work98_artifacts == state.work98_artifacts
            and _sha256(work98_coverage) == state.work98_coverage_sha256
            and review_status is state.review_status
        )
    except Exception:
        return False


def stage_manifest() -> tuple[StageRecord, ...]:
    objects = object_manifest()
    stable = stable_record_manifest()
    result = []
    for source in contracts.stage_manifest():
        work = source.work
        artifact_paths = source.required_artifacts
        if work == 98:
            artifact_paths += (
                "audit-4.md", "audit-4-coverage.md",
                "theorem-ledger.json", "theory-1.md",
            )
        result.append(StageRecord(
            work,
            source.title,
            source.experiment,
            work + 15,
            artifact_paths,
            tuple(item.identifier for item in objects if item.work == work),
            tuple(item.identifier for item in stable if item.work == work),
            f"evidence.w{work}",
            f"verdict.w{work}",
            f"nonclaim.w{work}",
            f"review.w{work}",
            _STAGE_PHASES[work],
        ))
    return tuple(result)


_HISTORICAL_GATE_ROWS = (
    (54, "experiments/exp54_definition_ledger.py", 56,
     "exp54 summary: 56 PASS, 0 FAIL (56 checks)"),
    (62, "experiments/exp62_contracts.py", 56,
     "exp62 summary: 56 PASS, 0 FAIL (56 checks, fail-fast)"),
    (76, "experiments/exp76_global_recognition.py", 71,
     "exp76 summary: 71/71 checks passed"),
    (77, "experiments/exp77_ball_census.py", 50,
     "exp77 summary: 50/50 checks passed"),
    (78, "experiments/exp78_ball_kernel.py", 45,
     "exp78 summary: 45/45 checks passed"),
    (82, "experiments/exp82_uapoly_capstone.py", 80,
     "Experiment 82 complete: 80 PASS, 0 FAIL"),
    (83, "experiments/exp83_detour_contracts.py", 80,
     "All 80 Detour-1 contract checks passed."),
    (84, "experiments/exp84_associahedral_gap.py", 83,
     "All 83 Work-69 associahedral-gap checks passed."),
    (85, "experiments/exp85_polygon_gap.py", 83,
     "ALL 83 WORK-70 ASSERTIONS PASSED"),
    (86, "experiments/exp86_cluster_moduli.py", 73,
     "All 73 Work-71 checks passed."),
    (87, "experiments/exp87_coherence_modulo.py", 51,
     "All 51 Work-72 coherence-modulo checks passed."),
    (88, "experiments/exp88_cellular_fi.py", 78,
     "All 78 Work-73 checks passed."),
    (89, "experiments/exp89_sharing_ef_pit.py", 112,
     "ALL 112 WORK-74 ASSERTIONS PASSED"),
    (90, "experiments/exp90_phi_fibers.py", 87,
     "Experiment 90 complete: 87 PASS, 0 FAIL (fail-fast)."),
    (91, "experiments/exp91_rank2_bridge.py", 85,
     "exp91 summary: 85 PASS, 0 FAIL"),
    (92, "experiments/exp92_matroid_hodge.py", 80,
     "Experiment 92 complete: 80 PASS, 0 FAIL (fail-fast)."),
    (93, "experiments/exp93_detour_capstone.py", 109,
     "Experiment 93 complete: 109 PASS, 0 FAIL (fail-fast)."),
)


def historical_replay_manifest() -> tuple[ReplayGate, ...]:
    return tuple(
        ReplayGate(
            f"historical.exp{number}", None, number, path, checks,
            fragment, _summary_pattern(fragment, checks),
            PhaseState.FINALIZED, True,
        )
        for number, path, checks, fragment in _HISTORICAL_GATE_ROWS
    )


def _audit_completion_fragment(number: int, checks: int) -> str:
    if number <= 107:
        return f"Experiment {number} complete: {checks} PASS, 0 FAIL"
    return f"SUMMARY: {checks} PASS, 0 FAIL"


def _summary_pattern(fragment: str, checks: int) -> str:
    """Build one anchored, gate-specific pattern with one count capture."""

    token = str(checks)
    if token not in fragment:
        raise ValueError("completion fragment does not contain its check count")
    prefix, suffix = fragment.split(token, 1)
    return rf"^{re.escape(prefix)}(?P<count>[0-9]+){re.escape(suffix)}$"


def audit4_child_replay_manifest() -> tuple[ReplayGate, ...]:
    result = []
    stages = _stage_by_work()
    for work in AUDIT4_CHILD_WORKS:
        number = work + 15
        phase = _STAGE_PHASES[work]
        checks = _FINAL_CHECKS.get(work, PENDING_CHECK_COUNT)
        fragment = (
            _audit_completion_fragment(number, checks)
            if phase is PhaseState.FINALIZED else PENDING_TEXT
        )
        pattern = (
            _summary_pattern(fragment, checks)
            if phase is PhaseState.FINALIZED else PENDING_TEXT
        )
        result.append(ReplayGate(
            f"audit4.exp{number}", work, number, stages[work].experiment,
            checks, fragment, pattern, phase, False,
        ))
    return tuple(result)


# WORK98_MUTABLE_BEGIN
# Repository-recorded state.  In the final form the certificate literal must
# be a ``ReplaySuiteCertificate.from_result(ReplaySuiteResult(...))`` call;
# this block lives after both canonical gate manifests so that construction
# revalidates every gate, count, path, and output digest at import time.
RECORDED_REPLAY_SUITE_CERTIFICATE = ReplaySuiteCertificate.from_result(
    ReplaySuiteResult(
        (
            GateReplayResult('historical.exp54', 'experiments/exp54_definition_ledger.py', 56, 56, 1, 0, True, '53c573aed84dd3fb9e9287e3306cf7c35c7ed008b33647b040eb9f6fbc3c1d0d', '0cfa127f6f6d2e973875291d9664edeb2cd271dba0104a0d0cb476dc73a3236e', '/tmp/apoly-historical-exp54-3yd0drwc', True),
            GateReplayResult('historical.exp62', 'experiments/exp62_contracts.py', 56, 56, 1, 0, True, '7569127b0ce2b6d5a17c2c1649c9af2f8a0b186f14c1da90cdb6bf441e77f31f', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp62-mbb4hmb9', True),
            GateReplayResult('historical.exp76', 'experiments/exp76_global_recognition.py', 71, 71, 1, 0, True, '0b69a56936663f19cad5e1851d580707f26efffe84117d9caee1b4ea7f2ffa48', '3c8cf9c03bf13ed7f5c392a05f45e140db9e19790fe4cc10cc0802064158eb45', '/tmp/apoly-historical-exp76-41kxgl5f', True),
            GateReplayResult('historical.exp77', 'experiments/exp77_ball_census.py', 50, 50, 1, 0, True, '29e1d3d0dbd43f633de3fd8c489663e6f6ecb50f5b5577982e0e76af8d71758a', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp77-ucpxo2fk', True),
            GateReplayResult('historical.exp78', 'experiments/exp78_ball_kernel.py', 45, 45, 1, 0, True, 'a64cd98c59fff229bb77d9d2106568b0ccccd757efd7e7f866ab4dab5560dc57', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp78-f5hll6ih', True),
            GateReplayResult('historical.exp82', 'experiments/exp82_uapoly_capstone.py', 80, 80, 1, 0, True, 'be9cef846f9f74d8c837e127dd7f44b56bb5113dbaf799a9c1ac561708c87ae7', 'c1fdfe1e447ac79332697552cd86ec6bbb413d7c71a4bad0e975debe1243ac92', '/tmp/apoly-historical-exp82-bi_6rblq', True),
            GateReplayResult('historical.exp83', 'experiments/exp83_detour_contracts.py', 80, 80, 1, 0, True, '07d82c925c6dea9f8bcf2745a0095fed8143e8bb73a528bf230847cc7d5e61ad', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp83-93xfunau', True),
            GateReplayResult('historical.exp84', 'experiments/exp84_associahedral_gap.py', 83, 83, 1, 0, True, 'ec4caac6ddd73fba3978040d01b336435aaf2901153c9557c1c2626bc00a9771', '3195c0b2155833c6dc640d6e01ce20dea30cd948df3305ede301eeb8f62c6001', '/tmp/apoly-historical-exp84-p55luldf', True),
            GateReplayResult('historical.exp85', 'experiments/exp85_polygon_gap.py', 83, 83, 1, 0, True, 'be3eba9f00dacf65a342304dfe3479a6ff44bed7401b25183f3d4455fef9fc17', 'a69a03eb9824979c4cc225f4145e5083661bffc7a6b566d2f241a434aa639654', '/tmp/apoly-historical-exp85-boj2z8qk', True),
            GateReplayResult('historical.exp86', 'experiments/exp86_cluster_moduli.py', 73, 73, 1, 0, True, '54d3cd4233bacf8ddc55e625dbd0c7b92fb8faa5a1afa1efd7923bd5e09f6205', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp86-h_q7p48k', True),
            GateReplayResult('historical.exp87', 'experiments/exp87_coherence_modulo.py', 51, 51, 1, 0, True, 'b84bbb7d6196ee6217914559277fb2324a8f658566f525c7219ea3893c90cfbb', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp87-mq3728r7', True),
            GateReplayResult('historical.exp88', 'experiments/exp88_cellular_fi.py', 78, 78, 1, 0, True, '6a8b3534b36bf751f7b74f1279d7f85884eee06405d339d5dc34a5ea9269e44c', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp88-ct4f56ed', True),
            GateReplayResult('historical.exp89', 'experiments/exp89_sharing_ef_pit.py', 112, 112, 1, 0, True, '981dcfcca5453aa18054ea347f9f547199bfde9296d7cff91edb73b162c03b99', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-historical-exp89-1z866mch', True),
            GateReplayResult('historical.exp90', 'experiments/exp90_phi_fibers.py', 87, 87, 1, 0, True, 'bea26c6e46ffa84a2399552b1550e090d234ca36296f5868a2bf0525f89b42fc', 'f65c3d4ea4455918d941cb508e4d6aeaf70482b7b0d7da5663163b652c4f82b7', '/tmp/apoly-historical-exp90-ekhhtbc1', True),
            GateReplayResult('historical.exp91', 'experiments/exp91_rank2_bridge.py', 85, 85, 1, 0, True, 'cb0651759c4c2ef712a8e2e6c46b2d82a306ae81c689239f5d6106acaf287614', '3c8cf9c03bf13ed7f5c392a05f45e140db9e19790fe4cc10cc0802064158eb45', '/tmp/apoly-historical-exp91-c7w9snfy', True),
            GateReplayResult('historical.exp92', 'experiments/exp92_matroid_hodge.py', 80, 80, 1, 0, True, '94f7dfc6664d0aa296b024ffa668779f1f7a42a2137320caf747b4eb0da0c17c', '3195c0b2155833c6dc640d6e01ce20dea30cd948df3305ede301eeb8f62c6001', '/tmp/apoly-historical-exp92-jeopxw7w', True),
            GateReplayResult('historical.exp93', 'experiments/exp93_detour_capstone.py', 109, 109, 1, 0, True, 'e379026ca0ba7e018148d79e526990a43019c76b974c36f299f872c12777cf7a', 'f65c3d4ea4455918d941cb508e4d6aeaf70482b7b0d7da5663163b652c4f82b7', '/tmp/apoly-historical-exp93-3_dhuqtv', True),
            GateReplayResult('audit4.exp94', 'experiments/exp94_audit4_contracts.py', 97, 97, 1, 0, True, '74f9e24de5eb93763d86eaa861f19be6d471d17080a4b7f864c3d79ca4cbbc08', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp94-e9srwr4c', True),
            GateReplayResult('audit4.exp95', 'experiments/exp95_arithmetic_macroball.py', 145, 145, 1, 0, True, '4029ea964c9a13d98a91180b26bac5db22f3a4ee0063c0751ccc6ba72c5a48a8', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp95-lssiqhed', True),
            GateReplayResult('audit4.exp96', 'experiments/exp96_proof_recognition.py', 162, 162, 1, 0, True, '360936fdcc1afaf8619da60ea7a23fb041ba5757ea7c7cedfe2b149d6bb6d72a', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp96-e2u0g9w5', True),
            GateReplayResult('audit4.exp97', 'experiments/exp97_boundary_fibration.py', 146, 146, 1, 0, True, '860063fd057c9e70d8f479c3c04e70edbf948ed10491395e81375f2cab28b0d9', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp97-7i0zggp4', True),
            GateReplayResult('audit4.exp98', 'experiments/exp98_kernel_gap.py', 124, 124, 1, 0, True, 'f991446034da7877e309ffcd36cba1ff3b6ac5381b02fe92051bcf93ed16248f', '3c8cf9c03bf13ed7f5c392a05f45e140db9e19790fe4cc10cc0802064158eb45', '/tmp/apoly-audit4-exp98-j8y4c9zf', True),
            GateReplayResult('audit4.exp99', 'experiments/exp99_geometric_polygraph.py', 209, 209, 1, 0, True, '94de9e25a54a0c85ae10a397b2d7436970deaba3f88aacfe2bc325266fc5b250', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp99-f4131s4z', True),
            GateReplayResult('audit4.exp100', 'experiments/exp100_kernel_gadgets.py', 78, 78, 1, 0, True, '60f4a42f4702a84d9dcada8da0a24a3d9c2e8db86ebd9bf544873d634312271f', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp100-3mbwkp0q', True),
            GateReplayResult('audit4.exp101', 'experiments/exp101_geometric_normalization.py', 108, 108, 1, 0, True, '26e8f0518ae17e7c2299921021c7600209523f42c2675f1d3e2f858b31a7512d', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp101-7ze2rkbl', True),
            GateReplayResult('audit4.exp102', 'experiments/exp102_kernel_falsifier.py', 135, 135, 1, 0, True, 'aa0ccce54d360e0e335cf0d2896c05bb3e76dcd551cf853c0daa450e809fab28', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp102-qixhnuv6', True),
            GateReplayResult('audit4.exp103', 'experiments/exp103_geometric_kernel_classification.py', 86, 86, 1, 0, True, '0aaad076aec80510c2efdd0efcefc0fb0b907562b4debbd469b2fbd8d38a461d', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp103-0n7icsvp', True),
            GateReplayResult('audit4.exp104', 'experiments/exp104_kernel_paths.py', 72, 72, 1, 0, True, '4f1eca52468be1a4cac2e67dd9dba30c2ce95fbc8a8994a4d4cb3329eb6bf2c0', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp104-xxz5nm9k', True),
            GateReplayResult('audit4.exp105', 'experiments/exp105_kernel_bounds.py', 82, 82, 1, 0, True, '02f601e425da1ba438c12b1e32a1317fe533df58a8fdd235b108455a30d68e13', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp105-5mz8vzy0', True),
            GateReplayResult('audit4.exp106', 'experiments/exp106_circuit_geometry.py', 129, 129, 1, 0, True, 'c2ee04ab7d6b63f5ac414925504bb49d8cb4dcd341aefc99a86aa09e66cfe35f', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp106-bdcm3lz2', True),
            GateReplayResult('audit4.exp107', 'experiments/exp107_ac_equation_proofs.py', 109, 109, 1, 0, True, 'f5ed69b0a48cb5e56dbbb53ecd03d95085de59187c1300ede6789a34e433e58f', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp107-oxz5xx9y', True),
            GateReplayResult('audit4.exp108', 'experiments/exp108_ac_modulo_squares.py', 110, 110, 1, 0, True, 'c917bbcfd4e6e0a57992e6fbc2bfb251a5542b5d40608f05f59387a8f6895fa3', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp108-lclqg6d9', True),
            GateReplayResult('audit4.exp109', 'experiments/exp109_squier_modulo.py', 142, 142, 1, 0, True, '3ca3b13d15b9271d7f8613e196fb683d5ebd74e402aebfda2b97b9bad4e85738', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp109-a_nzl534', True),
            GateReplayResult('audit4.exp110', 'experiments/exp110_higher_rewrite_maps.py', 87, 87, 1, 0, True, '41e9e9f6364ac5f932f7137cdb495bb82a1df3cd0684bf0b0e973d91fdd4bf5b', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp110-wod5lzqa', True),
            GateReplayResult('audit4.exp111', 'experiments/exp111_fiber_detector_sieve.py', 101, 101, 1, 0, True, '5caa4fad3be188545f7484a1eb241a319e0c15988c7900e195cbdef7e236e2c4', '772a90f0f726811f24e9ccb53fbd0b764aac481adec47affa9053fff24cb1cc8', '/tmp/apoly-audit4-exp111-6y2pp14h', True),
            GateReplayResult('audit4.exp112', 'experiments/exp112_geometric_uapoly.py', 89, 89, 1, 0, True, '810acf7fe6f08f8693aa505cc6edf0f959798c8570a830ffb78f97ba911ef11b', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', '/tmp/apoly-audit4-exp112-weu0mw_k', True),
        ),
        (
            'historical.exp54',
            'historical.exp62',
            'historical.exp76',
            'historical.exp77',
            'historical.exp78',
            'historical.exp82',
            'historical.exp83',
            'historical.exp84',
            'historical.exp85',
            'historical.exp86',
            'historical.exp87',
            'historical.exp88',
            'historical.exp89',
            'historical.exp90',
            'historical.exp91',
            'historical.exp92',
            'historical.exp93',
            'audit4.exp94',
            'audit4.exp95',
            'audit4.exp96',
            'audit4.exp97',
            'audit4.exp98',
            'audit4.exp99',
            'audit4.exp100',
            'audit4.exp101',
            'audit4.exp102',
            'audit4.exp103',
            'audit4.exp104',
            'audit4.exp105',
            'audit4.exp106',
            'audit4.exp107',
            'audit4.exp108',
            'audit4.exp109',
            'audit4.exp110',
            'audit4.exp111',
            'audit4.exp112',
        ),
    )
)


RECORDED_INDEPENDENT_REVIEW = IndependentReviewAttestation(
    IndependentReviewStatus.SIGNED_OFF,
    AUDIT4_WORKS,
    "/root",
    "f709757d6127bfb2716158ad3d00d7f855416024a88b7f35f5d35603d7a0ab31",
    "b9fd3fb51ad21d4134e18e246099b95fe5ef81dd6e8703a62c6e8f76b065b208",
    "rederived all Work 79--98 branches, statuses, scopes, and nonclaims",
    "attacked caches, counts, IDs, certificate equality, phase-hash projection, and reviewer binding",
    "independent Work-98 review accepted exact campaign parity and replay, including the marker-97/98 projection, without strengthening any child result",
)
# WORK98_MUTABLE_END


def recorded_independent_review() -> IndependentReviewAttestation:
    return RECORDED_INDEPENDENT_REVIEW


def _strict_json(path: Path) -> dict:
    def unique(pairs: Sequence[tuple[str, object]]) -> dict:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    payload = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if type(payload) is not dict:
        raise TypeError("the theorem ledger must be one JSON object")
    return payload


_COVERAGE_ROW = re.compile(
    r"^\| `([^`]+)` \| `([^`]+)` \| `([^`]+)` \| (.+) \|$",
    re.MULTILINE,
)


def _coverage_rows(path: Path) -> tuple[tuple[str, str, str, str], ...]:
    text = path.read_text(encoding="utf-8")
    block = text.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    return tuple(_COVERAGE_ROW.findall(block))


_AUDIT4_NEW_ROW_WORKS = (
    79, 80, 81, 82, 83, 84, 85, 85, 86, 87, 88,
    89, 90, 91, 92, 93, 93, 94, 95, 96, 97, 98,
)

_PLANNED_WORK98_PAYLOAD_JSON = json.dumps({
    "id": "audit4.capstone",
    "object": "Audit-4 exact-branch capstone, cumulative parity, theory integration, and clean-cache independent replay",
    "hypotheses": [
        "Works 79-97 each have exact artifacts, fail-closed experiments, and independent review",
        "all branch-dependent ledger and theory wording agrees",
        "the 70-record Audit-3 and 81-record Detour snapshots remain immutable prefixes",
    ],
    "quantifiers": "not established; planned Work 98 covers all twenty Work stages, exp94 through exp113, every source and artifact manifest, and all required predecessor gates",
    "scope": "planned integration and attestation only; it may serialize theorem, counterexample, or exact-open branches but cannot strengthen them",
    "evidence": ["audit-4.md", "audit-4-coverage.md"],
    "status": "open",
    "permitted_wording": "the Audit-4 capstone remains planned until all child gates and independent attestations replay",
    "forbidden_wording": "manifest integration can turn an open or bounded child result into a theorem",
}, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

_PLANNED_WORK98_COVERAGE = (
    "audit4.capstone", "open", "planned",
    "exact-branch Audit-4 capstone and clean-cache attestation",
)

_FINAL_WORK98_PAYLOAD_JSON = json.dumps({
    "id": "audit4.capstone",
    "object": "Audit-4 exact-branch capstone, cumulative parity, theory integration, and clean-cache independent replay",
    "hypotheses": [
        "Works 79-97 each have exact artifacts, fail-closed experiments, and one fresh audit4-review-v1 attestation",
        "all branch-dependent ledger and theory wording agrees without child strengthening",
        "the 70-record Audit-3 and 81-record Detour snapshots remain immutable prefixes",
        "the canonical replay certificate binds the declared historical and exp94-exp112 gates in fresh external caches",
    ],
    "quantifiers": "all twenty Work stages, all 85 artifact paths, all 27 stable-ID action rows, all fourteen theory sections, the 17 historical replay gates, the 19 Audit-4 child gates exp94 through exp112, and the exp113 capstone gate",
    "scope": "integration and independent attestation only; every theorem, counterexample, conditional, presentation-only, computed, and open child scope is retained unchanged",
    "evidence": [
        "apoly/audit4_capstone.py",
        "experiments/exp113_audit4_capstone.py",
        "work-98.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
        "theory-1.md",
    ],
    "status": "computed",
    "permitted_wording": "the independently reviewed Audit-4 capstone attests exact machine/human/theory parity and deterministic clean-cache replay for the frozen Work-79--97 branches",
    "forbidden_wording": "capstone integration strengthens an open, conditional, bounded, presentation-only, or scoped-refutation child result",
}, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

_FINAL_WORK98_COVERAGE = (
    "audit4.capstone", "computed", "computed",
    "complete exact-branch Audit-4 parity, theory integration, clean-cache replay, and independent attestation",
)

_AUDIT4_LEDGER_PAYLOAD_SHA256 = (
    ("audit4.contracts", "3bef3c25b2367279555c3ce827c0ad834d33d8be874f59fdd1610b367cd78d9e"),
    ("geometry.macroball-contract", "b268ef4d740320c7d1600ba09678df4c02f858adf297ba23fd815edcb6659b43"),
    ("carrier.local-proof-recognition", "b4184b3c0a3f6a82447aba0a319b9bd0f8be1ca9d0626dad83a4a5b9ae079fad"),
    ("geometry.boundary-fibration", "a4ba06b631373821a756fe3edfdbec9c61dde03d8d0181666e2e13907bdf6eca"),
    ("geometry.kernel-gap", "d8ecd0a3979e457c5e512526e099ceefea08ad2982154720569f413af48360dc"),
    ("geometry.semantic-move-presentation", "476b5b4328f5ee73bfad9cc5e48fa45def68154cbf2403743189b07dd45f28e4"),
    ("geometry.finite-move-presentation", "b60f0e092b89c99ab33629be8c61c6106d8b3802fbbf0f9fb72bcabc17dc8a5a"),
    ("geometry.kernel-gadgets", "9b6fb5068265aaa10a19608f898b8f861530cfba2d1a3a0a00e1876f4299eaaf"),
    ("geometry.kernel-reduction", "0e8adfd9c2957452baf1a04170de28d61bdef7ff8cdb8a49e873b210d6cce2ca"),
    ("geometry.kernel-falsifier", "7ab3c6ff46be4ddcdaa040d7b0a763e515d146c5d8dc2eab961cbf9996aee38e"),
    ("geometry.kernel-finite-generation", "f279d09cf6a1fe7207555aa033100a94f028778f5a86feb8459c04a11d4ffae8"),
    ("geometry.kernel-paths", "71870b1db9423bb37dafeded6f9d50e5573d3ae4ca7bb614fcc0546933ee70ed"),
    ("geometry.kernel-path-complexity", "6c2c1f9f881e6b58b03b2ac45f13cd668951a76fcc772e5fff29fae8263982b6"),
    ("geometry.circuit-encoder", "5f81ade349c678ca0355967d9d94518ce4b898011457e46186b5751e5866733f"),
    ("rewrite.ac-proof-presentation", "9d90b4c558ad00581447d2abfff75367a5f381b1601cb5ce4cdda9d6b0f9a843"),
    ("rewrite.ac-mixed-completion", "b3d01213a264af2b302ebca93ce26cc02b67a5e912553293b938bcd5904496de"),
    ("rewrite.geometric-mixed-completion", "a3e483748d66e5d7966ae7a7480eed7c354366fe44be53869f760d6f48f4b4ab"),
    ("rewrite.geometric-fdt", "9a1c014e1e0abe4f61098f4ddfa0d79c2e5951102a6088557a71310970782b7b"),
    ("rewrite.higher-linearization", "52cb34170247c2bb649a977bc57c7d5ac63d9ffec17b03a61ba88a447520bd0e"),
    ("geometry.detector-sieve", "14f3e870a89fe5e46e16363dd72a940bea6abc3e12ba219e38c1d2d058f862b7"),
    ("category.geometric-uapoly", "44902a973f0a69689562f44fdb00b5a40553be40a257cc5ec85721a3944a734a"),
    ("audit4.capstone", "08fc460a7bd7ec3adad8c6f636a4404201b5fb394f1fbba430c7e667e5f12a49"),
)

_AUDIT4_COVERAGE_SHA256 = (
    "62c37568c21feaf1fe88728eec9099c713fc64a135cb291bfb0ed9b36a65b5a1",
    "d8bc267e26695840b1817d7392ed8422416e1f5d5443aaff36eb4ce65c32ba0c",
    "da41d70313577a77336e66043fd887de794726d6c6f50df180d8c00006118cee",
    "08038034af85b54e4b75648acaddc51762b8dc15bb5e97629a4c717c002f0978",
    "4679d0f157eeb9ec62d24c5ecf25fdf44fba11c98220f786922450788c59e1d2",
    "9c5f5f0c2d679a49d5452517ae88008a8b069567fd52a372a772443ffc4bc3b5",
    "5768aa72d4318c7c5c26bffd51c3c03fa9dcc6b73a1a62222442ee6a2aed7265",
    "39ccce0dcc76763526fc87db4ac2a3a9812ac3b6b27f8276dc3ccd9301361bd9",
    "ccd3c644394ed3a04f7977661bb914581bba98bd4f0ec5ded2e05f314bd63b21",
    "313dbb559821ec5588d2ed3a4e04d8678f746c69c3555b92e4f23707366bdcd4",
    "53034a9da68e61ac620858b2dbcccb6ae43855053dc90ca080102ba8d322449a",
    "104a314bfe7ffdad1d2ade5f08f6bc578efe64f280d6bf4e343d620dd901fb8f",
    "f30f9846bb4b8e77ef91d62da98d791543a24e9ef18a843d9409df3e2ccbe1f5",
    "04f1ba5ed656dff521e50d3d44fdb5407b23dd099d089449949595b1bcc7746e",
    "0ef68e4ac6c049925aac6df619582c4fcf70bc4cf4ae7b6a129cfc1bc3cd13dd",
    "3416a2cc52abdc6df655d63ee30df7e0ff37c5be882fdd76349c53056370414c",
    "e52187ca3046a811fe966af55a554778a9760c50773c79e6bfcffb50d7dbb322",
    "31b4a9f41efb59b324dacdb82392e49957f508daf326d0b83d2d93e72a9dedf9",
    "a479a7501c5781880b16fdc2b660c6ebc40aee5c422ee70374b6a9c9ab617266",
    "5a6ab3416d76e40530551f90695a3465577cbc6228dcfb96ffc454902143c946",
    "68a1f87598366485a1a60de4c73a7c9f1f7abed3471c59488ff539a93e038b94",
    "bafca473b31f6a5431b064d383e739f7ef76a5c8d0ab1e4afb4934f16086843a",
)


def ledger_payload_manifest(
    workspace_root: str | Path | None = None,
) -> tuple[LedgerPayloadRecord, ...]:
    """Materialize the 22 exact payloads behind immutable hash commitments.

    Works 79--97 are read from their final live payloads.  Work 98 is the
    separately frozen final payload even while the live repository retains
    the exact marker-97 planned row before independent signoff.
    """

    root = (Path(__file__).resolve().parents[1] if workspace_root is None
            else Path(workspace_root).resolve())
    ledger = _strict_json(root / "theorem-ledger.json")
    rows = ledger.get("records")
    artifacts = ledger.get("artifact_index")
    if type(rows) is not list or type(artifacts) is not dict:
        raise TypeError("cannot materialize Audit-4 ledger payloads")
    by_id = {row.get("id"): row for row in rows if type(row) is dict}
    coverage = {row[0]: row for row in _coverage_rows(
        root / "audit-4-coverage.md"
    )}
    result = []
    for (identifier, payload_digest), coverage_digest, work in zip(
        _AUDIT4_LEDGER_PAYLOAD_SHA256,
        _AUDIT4_COVERAGE_SHA256,
        _AUDIT4_NEW_ROW_WORKS,
    ):
        payload = by_id.get(identifier)
        coverage_row = coverage.get(identifier)
        artifact_row = tuple(artifacts.get(identifier, ()))
        if identifier == "audit4.capstone":
            payload = json.loads(_FINAL_WORK98_PAYLOAD_JSON)
            coverage_row = _FINAL_WORK98_COVERAGE
            artifact_row = (
                "apoly/audit4_capstone.py",
                "experiments/exp113_audit4_capstone.py",
                "work-98.md",
                "audit-4.md",
                "audit-4-coverage.md",
                "theorem-ledger.json",
                "theory-1.md",
            )
        if type(payload) is not dict or coverage_row is None:
            raise ValueError(f"missing exact Audit-4 row {identifier}")
        payload_json = json.dumps(
            payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        )
        final = True
        result.append(LedgerPayloadRecord(
            identifier, work, LedgerActionKind.NEW_RECORD,
            payload_json, payload_digest,
            artifact_row, coverage_row,
            coverage_digest, final, None,
        ))
    return tuple(result)


_REVIEW_BLOCK = re.compile(
    r"^<!-- audit4-review-v1\n(?P<payload>\{.*?\})\n-->\n?\Z",
    re.MULTILINE | re.DOTALL,
)

_REVIEW_KEYS = {
    "schema", "work", "reviewed_at", "reviewer", "independent",
    "prefix_sha256", "artifacts", "bundle_sha256", "attacks",
    "findings", "repairs", "replay", "accepted_disposition",
    "accepted_statuses", "accepted_scope", "replay_suite_digest",
}


def _strict_json_text(text: str) -> dict:
    def unique(pairs: Sequence[tuple[str, object]]) -> dict:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    payload = json.loads(text, object_pairs_hook=unique)
    if type(payload) is not dict:
        raise TypeError("review payload must be one JSON object")
    return payload


def parse_work_review_block(
    text: str,
    work: int,
    workspace_root: str | Path,
) -> WorkReviewAttestation:
    """Parse and validate exactly one delimited audit4-review-v1 block."""

    if type(text) is not str:
        raise TypeError("review source must be exact text")
    _work(work, "review block Work")
    matches = tuple(_REVIEW_BLOCK.finditer(text))
    if len(matches) != 1 or text.count("<!-- audit4-review-v1") != 1:
        raise ValueError("a Work log needs exactly one audit4-review-v1 block")
    match = matches[0]
    payload = _strict_json_text(match.group("payload"))
    if set(payload) != _REVIEW_KEYS or payload.get("schema") != "audit4-review-v1":
        raise ValueError("review block has a noncanonical field set or schema")
    if type(payload.get("work")) is not int or payload["work"] != work:
        raise ValueError("review block Work does not match its log")
    prefix_bytes = text[:match.start()].encode("utf-8")
    if work == 98:
        prefix_bytes = _normalized_mutable_bytes(
            prefix_bytes, "Work-98 pre-review prefix",
        )
    prefix_digest = hashlib.sha256(prefix_bytes).hexdigest()
    if payload.get("prefix_sha256") != prefix_digest:
        raise ValueError("review prefix digest does not bind bytes before the block")

    def pairs(name: str) -> tuple[tuple[str, str], ...]:
        rows = payload.get(name)
        if type(rows) is not list:
            raise TypeError(f"review {name} must be a JSON list")
        result = []
        for row in rows:
            if type(row) is not dict or set(row) != {"path", "sha256"}:
                raise TypeError("review artifact rows need path and sha256 only")
            result.append((row["path"], row["sha256"]))
        return tuple(result)

    def attacks() -> tuple[tuple[str, str, str, bool], ...]:
        rows = payload.get("attacks")
        if type(rows) is not list:
            raise TypeError("review attacks must be a JSON list")
        result = []
        for row in rows:
            if type(row) is not dict or set(row) != {
                "kind", "control", "description", "passed",
            }:
                raise TypeError(
                    "review attack rows need kind/control/description/passed only"
                )
            result.append((
                row["kind"], row["control"], row["description"], row["passed"],
            ))
        return tuple(result)

    def replay() -> tuple[tuple[str, int, bool, str, str], ...]:
        rows = payload.get("replay")
        if type(rows) is not list:
            raise TypeError("review replay must be a JSON list")
        result = []
        for row in rows:
            if type(row) is not dict or set(row) != {
                "gate", "checks", "passed", "stdout", "stdout_sha256",
            }:
                raise TypeError(
                    "review replay rows need gate/checks/passed/stdout/digest only"
                )
            result.append((
                row["gate"], row["checks"], row["passed"], row["stdout"],
                row["stdout_sha256"],
            ))
        return tuple(result)

    statuses = payload.get("accepted_statuses")
    if type(statuses) is not list:
        raise TypeError("accepted statuses must be one ordered JSON list")
    status_result = []
    for row in statuses:
        if type(row) is not dict or set(row) != {"id", "status"}:
            raise TypeError("accepted status rows need id and status only")
        status_result.append((row["id"], row["status"]))
    status_pairs = tuple(status_result)
    finding_rows = payload.get("findings")
    repair_rows = payload.get("repairs")
    if type(finding_rows) is not list or type(repair_rows) is not list:
        raise TypeError("review findings and repairs must be JSON lists")
    attestation = WorkReviewAttestation(
        work, payload["reviewed_at"], payload["reviewer"],
        payload["independent"], payload["prefix_sha256"], pairs("artifacts"),
        payload["bundle_sha256"], attacks(), tuple(finding_rows),
        tuple(repair_rows), replay(), payload["replay_suite_digest"],
        payload["accepted_disposition"],
        status_pairs, payload["accepted_scope"],
    )
    log_contract = next(item for item in work_log_manifest()
                        if item.work == work)

    expected_paths = _review_target_paths(work)
    if tuple(path for path, _ in attestation.artifact_hashes) != expected_paths:
        raise ValueError("review artifacts are not in exact stage order")
    root = Path(workspace_root).resolve()
    hash_contracts = {item.path: item for item in artifact_hash_manifest()}
    for path, digest in attestation.artifact_hashes:
        target = (root / path).resolve()
        if not _is_inside(target, root) or not target.is_file():
            raise ValueError("review artifact is missing or escaping")
        if path == f"work-{work}.md":
            expected = prefix_digest
        else:
            hash_contract = hash_contracts.get(path)
            expected = _live_review_artifact_digest(
                target, path, hash_contract,
            )
        if digest != expected:
            raise ValueError(f"review artifact hash mismatch for {path}")
    requirement = next(item for item in review_manifest() if item.work == work)
    if requirement.target_digest is not None \
            and attestation.bundle_sha256 != requirement.target_digest:
        raise ValueError("review bundle differs from the structural target digest")
    expected_attacks = tuple(zip(
        requirement.mandatory_attack_classes,
        requirement.mandatory_adversarial_controls,
    ))
    observed_attacks = tuple(
        (kind, control) for kind, control, _, _ in attestation.attacks
    )
    if observed_attacks != expected_attacks:
        raise ValueError("review attacks differ from registered classes or controls")
    if len(attestation.replay) != 1:
        raise ValueError("review needs exactly one canonical gate replay")
    replay_gate, replay_checks, _, replay_stdout, _ = attestation.replay[0]
    if (
        replay_gate != requirement.replay_gate_identifier
        or type(replay_checks) is not int
        or replay_checks != requirement.replay_expected_checks
        or replay_checks <= 0
    ):
        raise ValueError("review replay gate or count differs from its contract")
    replay_fragment = _audit_completion_fragment(work + 15, replay_checks)
    replay_contract = ReplayGate(
        replay_gate, work, work + 15,
        next(item for item in stage_manifest()
             if item.work == work).experiment_path,
        replay_checks, replay_fragment,
        _summary_pattern(replay_fragment, replay_checks),
        PhaseState.FINALIZED, False,
    )
    canonical_stdout = replay_fragment + "\n"
    if replay_stdout != canonical_stdout:
        raise ValueError("review replay stdout is not the canonical projection")
    observed_count, summary_count = parse_gate_summary(
        replay_contract, replay_stdout,
    )
    if (observed_count, summary_count) != (replay_checks, 1):
        raise ValueError("review replay stdout lacks its one exact summary")
    if requirement.replay_suite_digest_required:
        recorded = RECORDED_REPLAY_SUITE_CERTIFICATE
        if not recorded.complete \
                or attestation.replay_suite_digest != recorded.suite_digest:
            raise ValueError("Work 98 review does not bind the recorded replay suite")
    elif attestation.replay_suite_digest is not None:
        raise ValueError("only Work 98 may bind a replay-suite digest")
    verdict = next(item for item in verdict_manifest() if item.work == work)
    if (
        attestation.accepted_disposition != verdict.branch
        or attestation.accepted_statuses != verdict.stable_statuses
        or attestation.accepted_scope != verdict.exact_scope
    ):
        raise ValueError("review accepted branch/status/scope mismatch")
    if log_contract.review_block_debt is None:
        if attestation.prefix_sha256 != log_contract.pre_review_prefix_sha256:
            raise ValueError("review prefix differs from its frozen log contract")
        block_digest = hashlib.sha256(match.group(0).encode("utf-8")).hexdigest()
        if block_digest != log_contract.standardized_review_block_sha256:
            raise ValueError("review block differs from its frozen log contract")
    return attestation


def audit_work_review_blocks(
    workspace_root: str | Path,
) -> WorkReviewAudit:
    root = Path(workspace_root).resolve()
    attestations = []
    errors = []
    debts = []
    for work in AUDIT4_WORKS:
        path = root / f"work-{work}.md"
        try:
            text = path.read_text(encoding="utf-8")
            matches = tuple(_REVIEW_BLOCK.finditer(text))
            marker_count = text.count("<!-- audit4-review-v1")
            if not matches and marker_count == 0:
                debts.append(f"PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_{work}")
                continue
            if marker_count != 1 or len(matches) != 1:
                errors.append(f"Work {work} has missing, duplicate, or malformed review delimiters")
                continue
            attestation = parse_work_review_block(text, work, root)
            requirement = next(item for item in review_manifest()
                               if item.work == work)
            if requirement.target_debt is not None:
                debts.append(f"PENDING_REVIEW_TARGET_DIGEST_WORK_{work}")
            else:
                attestations.append(attestation)
        except Exception as error:
            errors.append(f"Work {work} review raised {type(error).__name__}: {error}")
    return WorkReviewAudit(tuple(attestations), tuple(errors), tuple(debts))


def _markdown_section(text: str, exact_heading: str) -> str:
    """Extract one exact numbered Markdown section, never a global substring."""

    headings = tuple(re.finditer(r"^(#{1,6}) (.+)$", text, re.MULTILINE))
    matches = tuple(item for item in headings if item.group(0) == exact_heading)
    if len(matches) != 1:
        raise ValueError(f"expected exactly one heading {exact_heading!r}")
    start = matches[0]
    level = len(start.group(1))
    stop = len(text)
    for candidate in headings:
        if candidate.start() > start.start() and len(candidate.group(1)) <= level:
            stop = candidate.start()
            break
    return text[start.start():stop]


def _json_digest(value: object, *, sort_keys: bool = True) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=sort_keys, separators=(",", ":"),
    ).encode()).hexdigest()


def _is_inside(path: Path, parent: Path) -> bool:
    return path == parent or parent in path.parents


def _normalized_mutable_bytes(data: bytes, role: object) -> bytes:
    if type(data) is not bytes:
        raise TypeError("mutable normalization needs exact bytes")
    marker_stem = b"WORK98_" + b"MUTABLE_"
    begin_token = marker_stem + b"BEGIN"
    end_token = marker_stem + b"END"
    marker_pairs = (
        (b"# " + begin_token, b"# " + end_token),
        (b"<!-- " + begin_token + b" -->",
         b"<!-- " + end_token + b" -->"),
    )
    matching = tuple(
        (begin, end) for begin, end in marker_pairs
        if data.count(begin) == 1 and data.count(end) == 1
    )
    if len(matching) != 1:
        raise ValueError(
            f"normalized target {role} needs one exact mutable block"
        )
    begin, end = matching[0]
    start = data.index(begin)
    stop = data.index(end, start) + len(end)
    return data[:start] + b"WORK98_MUTABLE_BLOCK" + data[stop:]


def _exact_completion_surface_states(
    states: tuple[CompletionStateContract, ...] | None = None,
) -> tuple[CompletionStateContract, ...]:
    """Return only debt-free, fully specified completion-state variants."""

    selected = completion_state_manifest() if states is None else states
    if type(selected) is not tuple or any(
        type(item) is not CompletionStateContract for item in selected
    ):
        raise TypeError("completion-surface states must be an exact typed tuple")
    exact = tuple(item for item in selected if item.phase_debt is None)
    if not exact:
        raise ValueError("completion-surface normalization has no exact state")
    if len({item.identifier for item in exact}) != len(exact):
        raise ValueError("completion-surface state identifiers must be unique")
    return exact


def _json_key_value_span(text: str, key: str) -> tuple[int, int, object]:
    """Locate one exact JSON key's value without normalizing surrounding bytes."""

    if type(text) is not str or type(key) is not str or not key:
        raise TypeError("JSON span lookup needs exact text and key")
    token = json.dumps(key, ensure_ascii=True)
    matches = tuple(re.finditer(re.escape(token) + r"\s*:", text))
    if len(matches) != 1:
        raise ValueError(f"completion ledger needs one exact {key!r} key")
    start = matches[0].end()
    while start < len(text) and text[start].isspace():
        start += 1
    value, stop = json.JSONDecoder().raw_decode(text, start)
    return start, stop, value


def _json_object_span_containing(text: str, index: int) -> tuple[int, int]:
    """Find the innermost lexical JSON object containing ``index``."""

    if type(text) is not str or type(index) is not int \
            or not 0 <= index < len(text):
        raise TypeError("JSON object-span lookup needs exact text and index")
    stack: list[int] = []
    candidates: list[tuple[int, int]] = []
    in_string = False
    escaped = False
    for position, character in enumerate(text):
        if in_string:
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == '"':
                in_string = False
            continue
        if character == '"':
            in_string = True
        elif character == "{":
            stack.append(position)
        elif character == "}":
            if not stack:
                raise ValueError("completion ledger has unbalanced JSON objects")
            start = stack.pop()
            stop = position + 1
            if start <= index < stop:
                candidates.append((start, stop))
    if in_string or stack or not candidates:
        raise ValueError("completion payload object span is not exact")
    return min(candidates, key=lambda row: row[1] - row[0])


def _replace_disjoint_spans(
    text: str,
    replacements: tuple[tuple[int, int, str], ...],
) -> str:
    if type(text) is not str or type(replacements) is not tuple:
        raise TypeError("completion normalization needs exact replacement spans")
    ordered = tuple(sorted(replacements, reverse=True))
    last_start = len(text)
    result = text
    for start, stop, replacement in ordered:
        if type(start) is not int or type(stop) is not int \
                or type(replacement) is not str \
                or not 0 <= start < stop <= last_start:
            raise ValueError("completion normalization spans overlap or escape")
        result = result[:start] + replacement + result[stop:]
        last_start = start
    return result


def _normalize_ledger_completion_transition(
    data: bytes,
    states: tuple[CompletionStateContract, ...] | None = None,
) -> bytes:
    """Project only the three exact Work-98 live ledger selections."""

    if type(data) is not bytes:
        raise TypeError("completion ledger normalization needs exact bytes")
    text = data.decode("utf-8")
    document = _strict_json_text(text)
    records = document.get("records")
    artifacts = document.get("artifact_index")
    if type(records) is not list or type(artifacts) is not dict:
        raise TypeError("completion ledger needs records and artifact_index")
    capstone_rows = tuple(
        row for row in records
        if type(row) is dict and row.get("id") == "audit4.capstone"
    )
    if len(capstone_rows) != 1 or "audit4.capstone" not in artifacts:
        raise ValueError("completion ledger needs one exact capstone row")

    matches = []
    for state in _exact_completion_surface_states(states):
        expected_payload = _strict_json_text(state.work98_payload_json or "")
        if (
            type(document.get("updated_after_work")) is int
            and document.get("updated_after_work") == state.marker
            and capstone_rows[0] == expected_payload
            and type(artifacts["audit4.capstone"]) is list
            and tuple(artifacts["audit4.capstone"])
            == state.work98_artifacts
        ):
            matches.append((state, expected_payload))
    if len(matches) != 1:
        raise ValueError(
            "completion ledger is neither one exact planned nor final state"
        )
    state, expected_payload = matches[0]

    marker_start, marker_stop, marker_value = _json_key_value_span(
        text, "updated_after_work",
    )
    artifact_start, artifact_stop, artifact_value = _json_key_value_span(
        text, "audit4.capstone",
    )
    id_pattern = re.compile(
        re.escape(json.dumps("id")) + r"\s*:\s*"
        + re.escape(json.dumps("audit4.capstone"))
    )
    id_matches = tuple(id_pattern.finditer(text))
    if len(id_matches) != 1:
        raise ValueError("completion ledger capstone payload is not unique")
    payload_start, payload_stop = _json_object_span_containing(
        text, id_matches[0].start(),
    )
    payload_value = _strict_json_text(text[payload_start:payload_stop])
    if type(marker_value) is not int or marker_value != state.marker \
            or type(artifact_value) is not list \
            or tuple(artifact_value) != state.work98_artifacts \
            or payload_value != expected_payload:
        raise ValueError("completion ledger lexical selections crossed state")

    normalized = _replace_disjoint_spans(text, (
        (marker_start, marker_stop,
         json.dumps("WORK98_COMPLETION_MARKER")),
        (artifact_start, artifact_stop,
         json.dumps(["WORK98_COMPLETION_ARTIFACTS"], separators=(",", ":"))),
        (payload_start, payload_stop, json.dumps({
            "completion": "WORK98_COMPLETION_PAYLOAD",
            "id": "audit4.capstone",
        }, sort_keys=True, separators=(",", ":"))),
    ))
    return normalized.encode("utf-8")


def _normalize_coverage_completion_transition(
    data: bytes,
    states: tuple[CompletionStateContract, ...] | None = None,
    coverage_rows: Mapping[str, tuple[str, str, str, str]] | None = None,
) -> bytes:
    """Project only the exact Audit-4 coverage row selected by Work 98."""

    if type(data) is not bytes:
        raise TypeError("completion coverage normalization needs exact bytes")
    text = data.decode("utf-8")
    exact_states = _exact_completion_surface_states(states)
    supplied = (
        {
            "pending-review": _PLANNED_WORK98_COVERAGE,
            **({"signed-final": _FINAL_WORK98_COVERAGE}
               if _FINAL_WORK98_COVERAGE is not None else {}),
        }
        if coverage_rows is None else dict(coverage_rows)
    )
    expected_lines = {}
    for state in exact_states:
        row = supplied.get(state.identifier)
        if row is None:
            if state.identifier == "pending-review":
                row = _PLANNED_WORK98_COVERAGE
            else:
                continue
        if type(row) is not tuple or len(row) != 4 \
                or row[0] != "audit4.capstone" \
                or _sha256(row) != state.work98_coverage_sha256:
            raise ValueError("completion coverage row differs from its state")
        line = f"| `{row[0]}` | `{row[1]}` | `{row[2]}` | {row[3]} |"
        expected_lines[line] = state.identifier
    capstone_lines = tuple(re.finditer(
        r"^\| `audit4\.capstone` \|.*\|$", text, re.MULTILINE,
    ))
    if len(capstone_lines) != 1 \
            or capstone_lines[0].group(0) not in expected_lines:
        raise ValueError(
            "completion coverage is neither one exact planned nor final row"
        )
    match = capstone_lines[0]
    normalized = (
        text[:match.start()]
        + "| `audit4.capstone` | `WORK98_COMPLETION_STATUS` | "
          "`WORK98_COMPLETION_DISPOSITION` | WORK98_COMPLETION_COVERAGE_ROW |"
        + text[match.end():]
    )
    return normalized.encode("utf-8")


def _normalized_completion_surface_bytes(
    data: bytes,
    path: str | Path,
    *,
    states: tuple[CompletionStateContract, ...] | None = None,
    coverage_rows: Mapping[str, tuple[str, str, str, str]] | None = None,
) -> bytes:
    """Normalize one typed Work-98 completion-transition shared surface."""

    name = Path(path).name
    if name == "theorem-ledger.json":
        return _normalize_ledger_completion_transition(data, states)
    if name == "audit-4-coverage.md":
        return _normalize_coverage_completion_transition(
            data, states, coverage_rows,
        )
    raise ValueError(f"unsupported completion-transition surface {path!s}")


def _normalized_artifact_bytes(path: Path) -> bytes:
    data = path.read_bytes()
    if path.name in _COMPLETION_TRANSITION_ARTIFACTS:
        return _normalized_completion_surface_bytes(data, path)
    return _normalized_mutable_bytes(data, path)


def _artifact_contract_review_digest(
    path: str,
    item: ArtifactContentHash | None,
) -> str | None:
    """Select the exact normalized/raw/omitted structural target digest."""

    if item is None:
        return None
    if item.path != path:
        raise ValueError("review artifact contract path mismatch")
    if item.omission_reason is not None:
        return _sha256((
            "audit4-review-target-omission-v1",
            path,
            item.omission_reason,
        ))
    return item.sha256


def _live_review_artifact_digest(
    target: Path,
    path: str,
    item: ArtifactContentHash | None,
) -> str:
    """Hash one live target exactly as artifact audit and reviews require."""

    if not target.is_file():
        raise ValueError(f"review artifact is missing: {path}")
    if item is not None and item.path != path:
        raise ValueError("live review artifact contract path mismatch")
    if item is not None and item.omission_reason is not None:
        digest = _artifact_contract_review_digest(path, item)
        if digest is None:
            raise AssertionError("typed review omission lost its digest")
        return digest
    # A pending normalized artifact has no frozen transition contract yet;
    # draft parser fixtures therefore retain its raw bytes.  Once its hash is
    # frozen, every consumer takes this same normalization branch.
    data = (
        _normalized_artifact_bytes(target)
        if item is not None and item.normalized and item.phase_debt is None
        else target.read_bytes()
    )
    return hashlib.sha256(data).hexdigest()


def _audit_backend_versions(root: Path) -> tuple[str, ...]:
    errors = []
    for row in backend_trust_manifest():
        command = tuple(
            sys.executable if index == 0 and value == "python" else value
            for index, value in enumerate(row.command)
        )
        cwd = root / "env-lean" if row.identifier == "lean" else root
        try:
            completed = subprocess.run(
                command, cwd=cwd, capture_output=True, text=True,
                check=False, timeout=20,
            )
            output = (completed.stdout + completed.stderr).strip().splitlines()
            observed = output[0] if output else ""
            if completed.returncode != 0 or observed != row.expected_version:
                errors.append(
                    f"backend {row.identifier} expected {row.expected_version!r}, "
                    f"observed {observed!r} with exit {completed.returncode}"
                )
        except Exception as error:
            errors.append(
                f"backend {row.identifier} raised {type(error).__name__}: {error}"
            )
    return tuple(errors)


def audit_repository_surfaces(
    workspace_root: str | Path,
) -> RepositoryAudit:
    """Check exact live parity without running any child experiment."""

    if not isinstance(workspace_root, (str, Path)):
        raise TypeError("workspace root must be an explicit path")
    root = Path(workspace_root).resolve()
    if not root.is_dir():
        raise ValueError("workspace root must be an existing directory")
    errors: list[str] = []
    missing: list[str] = []
    marker = -1
    ledger_count = coverage_count = 0
    audit3_valid = detour_valid = False
    exact_payloads_valid = theory_sections_valid = True
    artifact_hashes_valid = backend_trust_valid = True
    try:
        contract_audit = contracts.audit_contract_manifest()
        if not contract_audit.valid or contract_audit.digest != WORK79_CONTRACT_DIGEST:
            errors.append("the exact Work-79 contract no longer replays")

        ledger = _strict_json(root / "theorem-ledger.json")
        records = ledger.get("records")
        artifacts = ledger.get("artifact_index")
        if type(records) is not list or any(type(row) is not dict for row in records):
            raise TypeError("ledger records must be a list of objects")
        if type(artifacts) is not dict:
            raise TypeError("ledger artifact index must be an object")
        artifact_items = list(artifacts.items())
        marker = ledger.get("updated_after_work", -1)
        ledger_count = len(records)
        if type(marker) is not int:
            errors.append("ledger updated_after_work is not an integer")
            marker = -1
        ids = tuple(row.get("id") for row in records)
        if len(records) != 103 or len(artifacts) != 103:
            errors.append("the cumulative ledger must retain exactly 103 records")
        if len(ids) != len(set(ids)) or tuple(artifacts) != ids:
            errors.append("ledger IDs and ordered artifact keys must be unique and equal")

        rows = _coverage_rows(root / "audit-4-coverage.md")
        coverage_count = len(rows)
        mapping = ledger.get("markdown_disposition_mapping", {})
        if len(rows) != len(records) or any(
            row[0] != record.get("id")
            or row[1] != record.get("status")
            or row[2] != mapping.get(record.get("status"))
            for row, record in zip(rows, records)
        ):
            errors.append("machine ledger and Audit-4 human rows disagree")

        for prefix in prefix_manifest():
            count = prefix.record_count
            historical_rows = tuple(_COVERAGE_ROW.findall(
                (root / prefix.coverage_path).read_text(encoding="utf-8")
            ))[:count]
            valid = bool(
                _json_digest(records[:count]) == prefix.records_sha256
                and _json_digest(dict(artifact_items[:count]))
                == prefix.artifact_mapping_sha256
                and _json_digest(artifact_items[:count], sort_keys=False)
                == prefix.ordered_artifacts_sha256
                and _sha256(historical_rows)
                == prefix.human_four_field_sha256
                and rows[:count] == historical_rows
            )
            if prefix.identifier == "audit-3-70":
                audit3_valid = valid
            else:
                detour_valid = valid
            if not valid:
                errors.append(f"historical prefix {prefix.identifier} changed")

        try:
            payload_rows = ledger_payload_manifest(root)
            if len(payload_rows) != 22 \
                    or tuple(item.identifier for item in payload_rows) \
                    != tuple(item for item, _ in _AUDIT4_LEDGER_PAYLOAD_SHA256):
                raise ValueError("the 22-row Audit-4 payload order changed")
        except Exception as error:
            exact_payloads_valid = False
            errors.append(
                f"exact Audit-4 payload audit raised {type(error).__name__}: {error}"
            )

        by_id = {row["id"]: row for row in records if type(row.get("id")) is str}
        for stable in stable_record_manifest():
            row = by_id.get(stable.identifier)
            if row is None:
                errors.append(f"missing stable ledger row {stable.identifier}")
                continue
            required = (
                "object", "hypotheses", "quantifiers", "scope", "evidence",
                "permitted_wording", "forbidden_wording",
            )
            if any(not row.get(field) for field in required):
                errors.append(f"incomplete theorem language for {stable.identifier}")
            # The live capstone row is deliberately the exact planned row
            # until signoff.  Its separately frozen final status/evidence are
            # checked through the two completion contracts below.
            if stable.work == 98:
                continue
            if row.get("status") != stable.expected_status:
                errors.append(f"status mismatch for {stable.identifier}")
            if artifacts.get(stable.identifier) != list(stable.expected_evidence_paths):
                errors.append(f"evidence mismatch for {stable.identifier}")

        for verdict in verdict_manifest():
            if verdict.phase is PhaseState.PENDING_FREEZE:
                continue
            payloads: list[str] = []
            for stable_id, status in verdict.stable_statuses:
                selected = (
                    json.loads(_FINAL_WORK98_PAYLOAD_JSON)
                    if stable_id == "audit4.capstone" else
                    by_id.get(stable_id, {})
                )
                if selected.get("status") != status:
                    errors.append(f"verdict/status mismatch for {stable_id}")
                payloads.append(json.dumps(selected, sort_keys=True))
            payload = " ".join(payloads)
            if any(fragment not in payload
                   for fragment in verdict.required_ledger_fragments):
                errors.append(f"verdict wording mismatch for Work {verdict.work}")

        finalized_children = tuple(
            item.work for item in stage_manifest()
            if item.work <= 97 and item.phase is PhaseState.FINALIZED
        )
        expected_marker = max(finalized_children, default=78)
        if expected_marker < 97 and marker != expected_marker:
            errors.append(
                f"ledger marker {marker} disagrees with finalized child Work {expected_marker}"
            )
        elif expected_marker == 97:
            states = {item.identifier: item for item in completion_state_manifest()}
            review = recorded_independent_review()
            live98 = by_id.get("audit4.capstone", {})
            live98_artifacts = tuple(artifacts.get("audit4.capstone", ()))
            live98_coverage = next(
                (row for row in rows if row[0] == "audit4.capstone"), None,
            )
            if review.status is IndependentReviewStatus.PENDING:
                state = states["pending-review"]
                if live98_coverage is None or not completion_state_matches(
                    state, marker=marker, work98_payload=live98,
                    work98_artifacts=live98_artifacts,
                    work98_coverage=live98_coverage,
                    review_status=review.status,
                ):
                    errors.append("pending-review state crossed marker97/planned-Work98 contract")
            else:
                state = states["signed-final"]
                if state.phase_debt is not None:
                    errors.append("signed-final Work98 payload contract is still a phase debt")
                elif live98_coverage is None or not completion_state_matches(
                    state, marker=marker, work98_payload=live98,
                    work98_artifacts=live98_artifacts,
                    work98_coverage=live98_coverage,
                    review_status=review.status,
                ):
                    errors.append("signed-review state crossed marker98/final-Work98 contract")

        theory = (root / "theory-1.md").read_text(encoding="utf-8")
        for claim in theory_claim_manifest():
            try:
                section = _markdown_section(theory, claim.exact_heading)
                if claim.phase is not PhaseState.PENDING_FREEZE:
                    if any(fragment not in section
                           for fragment in claim.required_fragments):
                        raise ValueError("lost an earned section-local fragment")
                    if any(fragment in section
                           for fragment in claim.forbidden_fragments):
                        raise ValueError("contains a forbidden section-local promotion")
            except Exception as error:
                theory_sections_valid = False
                errors.append(f"theory Section {claim.section}: {error}")
        for prohibition in global_prohibition_manifest():
            if prohibition.forbidden_fragment in theory:
                theory_sections_valid = False
                errors.append(
                    f"theory violates global prohibition {prohibition.identifier}"
                )

        for log in work_log_manifest():
            text = (root / log.path).read_text(encoding="utf-8")
            if log.fragment_digest is not None:
                families = (
                    log.evidence_fragments, log.verdict_fragments,
                    log.nonclaim_fragments, log.review_fragments,
                )
                if log.fragment_digest != _sha256(families) \
                        or any(fragment not in text
                               for family in families for fragment in family):
                    errors.append(f"Work {log.work} lost an exact log fragment")

        for item in artifact_hash_manifest():
            if item.sha256 is None:
                continue
            path = (root / item.path).resolve()
            if not _is_inside(path, root) or not path.is_file():
                artifact_hashes_valid = False
                errors.append(f"hashed artifact missing or escaping: {item.path}")
                continue
            observed = _live_review_artifact_digest(path, item.path, item)
            if observed != item.sha256:
                artifact_hashes_valid = False
                errors.append(f"artifact content hash changed: {item.path}")

        backend_errors = _audit_backend_versions(root)
        if backend_errors:
            backend_trust_valid = False
            errors.extend(backend_errors)

    except Exception as error:
        errors.append(f"repository audit raised {type(error).__name__}: {error}")
        exact_payloads_valid = theory_sections_valid = False

    manifest = artifact_manifest()
    for artifact in manifest:
        path = (root / artifact.path).resolve()
        if not _is_inside(path, root):
            errors.append(f"artifact escaped workspace: {artifact.path}")
        elif not path.is_file():
            missing.append(artifact.path)
    return RepositoryAudit(
        tuple(errors), marker, ledger_count, coverage_count, len(manifest),
        tuple(missing), audit3_valid, detour_valid,
        exact_payloads_valid, theory_sections_valid,
        artifact_hashes_valid, backend_trust_valid,
    )


def _validate_external_cache_root(cache_root: Path, workspace_root: Path) -> None:
    cache_root = cache_root.resolve()
    workspace_root = workspace_root.resolve()
    if _is_inside(cache_root, workspace_root):
        raise ValueError("replay cache root must be external to the workspace")
    if cache_root == Path("/"):
        raise ValueError("filesystem root cannot be a replay cache")


def parse_gate_summary(
    gate: ReplayGate,
    stdout: str,
) -> tuple[int | None, int]:
    """Return the observed count and exact number of gate-summary lines."""

    if type(gate) is not ReplayGate or type(stdout) is not str:
        raise TypeError("summary parsing needs an exact gate and stdout text")
    if gate.phase is not PhaseState.FINALIZED:
        raise RuntimeError("a pending gate has no parseable summary contract")
    matches = tuple(re.finditer(gate.summary_pattern, stdout, re.MULTILINE))
    if len(matches) != 1:
        return None, len(matches)
    return int(matches[0].group("count")), 1


_EXP77_PEAK_TELEMETRY = re.compile(
    r"^  \[PASS\] E2 both enumeration orders remain below the 256 MiB ceiling"
    r" -- \([0-9]+, [0-9]+\)$",
    re.MULTILINE,
)
_EXP77_CANONICAL_PEAK_TELEMETRY = (
    "  [PASS] E2 both enumeration orders remain below the 256 MiB ceiling"
    " -- (<measured-peak-bytes>, <measured-peak-bytes>)"
)
_WORK98_PHASE_MANIFEST_SHA256 = {
    "audit4.exp101": (
        "c6fb62bd486f34726759e25c3c8d7f0ebe522915ba2385bb4917e1a7d4a03054",
        "652596e8c5a2ee54b3d12879aa8443f441cea3cda3d747c3b53799bce1bf36ae",
    ),
    "audit4.exp102": (
        "c219fe2e26b1f3a8420a147510ead8434a3b8032d02c37339946b895a9f089e9",
        "7276e9056eb19a71cb15b1852eca0504b353ebf0da99092944d7e8bd93f3d103",
    ),
    "audit4.exp103": (
        "feb8bd9c2af962f610f2172dc1f4378649e640b2356faa2e028ec342c6a48570",
        "811473a9ff442c3677766aff7fe68d9d168ac1c67850b16b849861fc5d7b5270",
    ),
    "audit4.exp104": (
        "a5ed83a28e6f3824d9ddbe7dcf90578b4f4da69b4a326c5014cbd1987f9647bf",
        "3c7074b7ac8593293fce8e12220916e4b339ca0267bc7415ea14bf394793270c",
    ),
    "audit4.exp105": (
        "8053b7e2c21f4672252d6a84d5e7b0ec8c213a4a31b9ffc75fbff7f3afa66a75",
        "d7acfa85e97b7411f013dba1b745b159d3fd48aecc3f1b5ef002c5b18ec06ec2",
    ),
    "audit4.exp107": (
        "89def8da9632eb854b4d403322f2eafa1d68fac6c25d6bf40929dabb349da7e3",
        "bf48bba077cdba04ca98fd76ce9f87b62192066c5a4b5da64f1c693877647302",
    ),
}
_MANIFEST_SHA256_LINE = re.compile(
    r"^Manifest SHA-256: (?P<digest>[0-9a-f]{64})$",
    re.MULTILINE,
)


def _canonical_replay_stdout(
    gate: ReplayGate,
    stdout: str,
) -> tuple[str, bool]:
    """Normalize the exact registered success-diagnostic transitions.

    Experiment 77 asserts both measured peaks against an exact ceiling, but
    its success line used to print the allocator-dependent byte counts.  The
    raw transcript still drives the summary contract and process result; only
    those two decimal measurements are redacted before certificate hashing.

    Six child manifests intentionally bind the cumulative ledger marker.  At
    the sole Work-98 transition their marker-97 and marker-98 manifest hashes
    differ while every underlying check and artifact stays fixed.  Only those
    twelve derived hashes are accepted, and marker 98 projects back to the
    independently reviewed marker-97 transcript.  Every other gate remains
    byte-exact.  A registered gate fails closed unless its one expected line
    has one of the two frozen phase hashes.
    """

    if type(gate) is not ReplayGate or type(stdout) is not str:
        raise TypeError("stdout canonicalization needs an exact gate and text")
    if gate.identifier == "historical.exp77":
        canonical, count = _EXP77_PEAK_TELEMETRY.subn(
            _EXP77_CANONICAL_PEAK_TELEMETRY,
            stdout,
        )
        return canonical, count == 1
    phase_hashes = _WORK98_PHASE_MANIFEST_SHA256.get(gate.identifier)
    if phase_hashes is None:
        return stdout, True
    matches = tuple(_MANIFEST_SHA256_LINE.finditer(stdout))
    if len(matches) != 1 or matches[0].group("digest") not in phase_hashes:
        return stdout, False
    pre_review, _ = phase_hashes
    start, end = matches[0].span("digest")
    return stdout[:start] + pre_review + stdout[end:], True


def run_replay_gate(
    gate: ReplayGate,
    workspace_root: str | Path,
    *,
    temporary_parent: str | Path | None = None,
) -> GateReplayResult:
    """Run one finalized gate with unique external caches and no timeout."""

    if type(gate) is not ReplayGate:
        raise TypeError("replay requires one exact ReplayGate")
    if gate.phase is not PhaseState.FINALIZED:
        raise RuntimeError("a pending or review-ready gate cannot be executed")
    root = Path(workspace_root).resolve()
    if not root.is_dir():
        raise ValueError("workspace root must be an existing directory")
    script = (root / gate.path).resolve()
    if not _is_inside(script, root) or not script.is_file():
        raise ValueError("replay script must be an existing workspace file")
    parent = None if temporary_parent is None else Path(temporary_parent).resolve()
    if parent is not None:
        if not parent.is_dir():
            raise ValueError("temporary parent must be an existing directory")
        _validate_external_cache_root(parent, root)

    with tempfile.TemporaryDirectory(
        prefix=f"apoly-{gate.identifier.replace('.', '-')}-",
        dir=str(parent) if parent is not None else None,
    ) as temporary:
        cache_root = Path(temporary).resolve()
        _validate_external_cache_root(cache_root, root)
        pycache = cache_root / "pycache"
        tmp = cache_root / "tmp"
        xdg = cache_root / "xdg"
        for path in (pycache, tmp, xdg):
            path.mkdir(parents=True, exist_ok=False)
        interpreter_parent = str(Path(sys.executable).resolve().parent)
        environment = os.environ.copy()
        environment.update({
            "PYTHONPYCACHEPREFIX": str(pycache),
            "TMPDIR": str(tmp),
            "XDG_CACHE_HOME": str(xdg),
            "PYTHONHASHSEED": "0",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PATH": interpreter_parent + os.pathsep + environment.get("PATH", ""),
        })
        path_first = environment["PATH"].split(os.pathsep)[0] == interpreter_parent
        completed = subprocess.run(
            (sys.executable, "-u", str(script)),
            cwd=root,
            env=environment,
            capture_output=True,
            text=True,
            check=False,
        )
        stdout = completed.stdout
        stderr = completed.stderr
        observed_checks, summary_line_count = parse_gate_summary(gate, stdout)
        canonical_stdout, stdout_projection_valid = _canonical_replay_stdout(
            gate, stdout,
        )
        return GateReplayResult(
            gate.identifier,
            gate.path,
            gate.expected_checks,
            observed_checks,
            summary_line_count,
            completed.returncode,
            summary_line_count == 1
            and observed_checks == gate.expected_checks
            and stdout_projection_valid,
            hashlib.sha256(canonical_stdout.encode()).hexdigest(),
            hashlib.sha256(stderr.encode()).hexdigest(),
            str(cache_root),
            path_first,
        )


def replay_required_gates(
    workspace_root: str | Path,
    *,
    temporary_parent: str | Path | None = None,
) -> ReplaySuiteResult:
    """Replay the exact historical and exp94--exp112 surface.

    The all-finalized preflight occurs before the first subprocess, so a
    partially frozen campaign cannot spend hours and then accidentally call
    its incomplete prefix a successful suite.
    """

    gates = historical_replay_manifest() + audit4_child_replay_manifest()
    pending = tuple(item.identifier for item in gates
                    if item.phase is not PhaseState.FINALIZED)
    if pending:
        raise RuntimeError(f"replay suite has pending gates: {pending!r}")
    results = tuple(
        run_replay_gate(
            gate, workspace_root, temporary_parent=temporary_parent,
        )
        for gate in gates
    )
    return ReplaySuiteResult(results, tuple(item.identifier for item in gates))


def audit_matroid2_profile_composition(
    workspace_root: str | Path,
    *,
    final_mode: bool = False,
) -> DetectorCompositionAudit:
    """Compose the sole successful detector back to its Work-87 source.

    This deliberately proves *zero* theorem-ledger promotion.  ``matroid-2``
    is a represented-matroid shadow of the already proved Work-87 profile
    separator; it is not a second proof of GK, and the broad GK record must
    remain open.
    """

    root = Path(workspace_root).resolve()
    if not root.is_dir():
        raise ValueError("workspace root must be an existing directory")
    accounting_contract = detector_accounting_contract()
    if final_mode and (
        any(item.phase_debt is not None for item in detector_outcome_manifest())
        or accounting_contract.phase_debt is not None
    ):
        raise RuntimeError(
            "final detector accounting is blocked by draft unit/witness digests"
        )
    from . import fiber_detector_sieve as detector
    from . import kernel_falsifier as falsifier

    # The focused Work-98 attack builds only the successful unit.  The full
    # aggregate is replayed by exp111 in the final clean-cache child sweep;
    # rebuilding unrelated FI/tower units here would duplicate that large
    # calculation and obscure the composition being audited.
    unit = detector.build_detector_unit("matroid-2")
    matrices = {item.name: item.matrix for item in unit.witness.matrices}
    source = matrices["K0-face-columns"]
    target = matrices["Gempty-face-columns"]
    facts = dict(unit.witness.exact_facts)
    separation = falsifier.k0_g0_separation()
    factor = bool(
        unit.source_ids == ("work87-kernel-falsifier", "work80-macroball")
        and facts.get("factors-through-oriented-face-label-profile") == "True"
        and facts.get("vertical-literal-boundary-factor") == "True"
        and facts.get("structural-total-face-label-factor") == "True"
        and facts.get("full-Work87-profile-separates-endpoints") == "True"
        and source.entries == ((1, 1, 1, 1), (0, 0, 0, 0))
        and target.entries == ((1, 1, 1, 1), (2, 2, 1, 1))
        and separation.source_constant_incidence_counts == (0, 0, 12)
        and separation.target_constant_incidence_counts == (0, 6, 6)
    )
    ledger = _strict_json(root / "theorem-ledger.json")
    by_id = {item["id"]: item for item in ledger["records"]}
    gk_status = by_id["rewrite.unrestricted-evaluation-connectivity"]["status"]
    successful: tuple[str, ...] = ()
    promotions: tuple[str, ...] = ()
    updates: tuple[str, ...] = ()
    final_accounting = False
    aggregate_digest = None
    accounting_debt = "PENDING_EXACT_FINAL_FIBER_DETECTOR_SIEVE_DIGEST"
    if final_mode:
        outcomes = detector_outcome_manifest()
        sieve = detector.build_fiber_detector_sieve()
        if type(sieve) is not detector.FiberDetectorSieve or not sieve.verifies():
            raise ValueError("the exact final FiberDetectorSieve does not verify")
        if tuple((row.unit_id, row.disposition.value,
                  row.first_required_map_result, row.success_signal_result,
                  row.early_kill_signal_result,
                  _sha256(row.exact_nonclaim),
                  row.witness.witness_digest, row.unit_digest)
                 for row in sieve.units) != tuple(
                     (row.unit_id, row.disposition,
                      row.first_required_map_result, row.success_signal_result,
                      row.early_kill_signal_result,
                      row.exact_nonclaim_sha256,
                      row.witness_digest, row.unit_digest)
                     for row in outcomes
                 ):
            raise ValueError("final detector outcomes differ from the capstone")
        successful = sieve.successful_central_detector_unit_ids
        promotions = sieve.theorem_ledger_promotion_unit_ids
        updates = sieve.prior_verdict_update_unit_ids
        if sieve.earlier_verdict_reopened or not sieve.all_units_within_budget:
            raise ValueError("final detector aggregate crossed its accounting boundary")
        if (
            sieve.typed_map_unit_ids != accounting_contract.typed_map_unit_ids
            or sieve.successful_central_detector_unit_ids
            != accounting_contract.successful_central_detector_unit_ids
            or sieve.theorem_ledger_promotion_unit_ids
            != accounting_contract.theorem_ledger_promotion_unit_ids
            or sieve.prior_verdict_update_unit_ids
            != accounting_contract.prior_verdict_update_unit_ids
            or sieve.earlier_verdict_reopened
            != accounting_contract.earlier_verdict_reopened
            or accounting_contract.gk_discharged
            or sieve.aggregate_digest != accounting_contract.aggregate_digest
        ):
            raise ValueError("final FiberDetectorSieve accounting digest differs")
        final_accounting = True
        aggregate_digest = sieve.aggregate_digest
        accounting_debt = None
    gk_discharged = bool(
        final_accounting and (
            gk_status != "open" or promotions or updates
            or successful != ("matroid-2",)
        )
    )
    return DetectorCompositionAudit(
        unit.unit_id,
        unit.verifies(),
        factor,
        source.rank_over_qq,
        target.rank_over_qq,
        separation.verifies(),
        successful,
        promotions,
        updates,
        gk_status,
        gk_discharged,
        final_accounting,
        aggregate_digest,
        accounting_debt,
    )


def _review_contract_payload(
    reviews: tuple[ReviewRequirement, ...],
) -> tuple[tuple[object, ...], ...]:
    """Return review *requirements*, deliberately excluding review state."""

    return tuple(
        (
            item.identifier, item.work, item.principal_independent_check,
            item.mandatory_adversarial_controls,
            item.mandatory_attack_classes,
            item.mathematical_attack_required,
            item.implementation_attack_required,
            item.attestation_artifact,
            item.target_artifacts,
            item.target_digest,
            item.target_debt,
            item.target_digest_omission,
            item.replay_gate_identifier,
            item.replay_expected_checks,
            item.replay_suite_digest_required,
        )
        for item in reviews
    )


def _work_log_structural_payload(
    work_logs: tuple[WorkLogContract, ...],
) -> tuple[tuple[object, ...], ...]:
    """Keep the Work-98 prefix structural, but normalize post-review state."""

    return tuple((
        item.work,
        item.path,
        item.evidence_fragments,
        item.verdict_fragments,
        item.nonclaim_fragments,
        item.review_fragments,
        item.fragment_digest,
        item.phase_debt,
        item.pre_review_prefix_sha256,
        (
            "WORK98_MUTABLE_REVIEW_BLOCK_DIGEST"
            if item.work == 98 else item.standardized_review_block_sha256
        ),
        (
            "WORK98_MUTABLE_REVIEW_BLOCK_STATE"
            if item.work == 98 else item.review_block_debt
        ),
    ) for item in work_logs)


def _artifact_hash_structural_payload(
    artifact_hashes: tuple[ArtifactContentHash, ...],
) -> tuple[tuple[object, ...], ...]:
    """Normalize only the post-review Work-98 log hash/debt pair."""

    return tuple((
        item.work,
        item.path,
        (
            "WORK98_MUTABLE_POST_REVIEW_LOG_HASH"
            if item.path == "work-98.md" else item.sha256
        ),
        item.normalized,
        (
            "WORK98_MUTABLE_POST_REVIEW_LOG_STATE"
            if item.path == "work-98.md" else item.phase_debt
        ),
        item.omission_reason,
    ) for item in artifact_hashes)


def _canonical_structural_digest_from_components(
    components: tuple[object, ...],
) -> str:
    """Digest canonical components with the exact Work-98 review projection."""

    if type(components) is not tuple or len(components) != 22:
        raise TypeError("structural digest needs the exact 22 component manifests")
    (
        artifacts, objects, sources, stable, evidence, verdicts, nonclaims,
        reviews, detector_rows, detector_outcomes, detector_accounting,
        ledger_payloads, work_logs,
        artifact_hashes, backends, global_prohibitions, completion_states,
        theory, prefixes, stages, historical, children,
    ) = components
    payload = {
        "work79_contract_digest": WORK79_CONTRACT_DIGEST,
        "work79_owners": contracts.owner_manifest(),
        "work79_research_units": contracts.research_unit_manifest(),
        "artifacts": artifacts,
        "objects": objects,
        "source_adapters": sources,
        "stable_records": stable,
        "evidence": evidence,
        "verdicts": verdicts,
        "nonclaims": nonclaims,
        "review_contracts": _review_contract_payload(reviews),
        "detector_register": detector_rows,
        "detector_outcomes": detector_outcomes,
        "detector_accounting": detector_accounting,
        "ledger_payloads": ledger_payloads,
        "work_logs": _work_log_structural_payload(work_logs),
        "artifact_hashes": _artifact_hash_structural_payload(artifact_hashes),
        "backend_trust": backends,
        "global_prohibitions": global_prohibitions,
        "completion_states": completion_states,
        "theory_claims": theory,
        "prefixes": prefixes,
        "stages": stages,
        "historical_gates": historical,
        "child_gates": children,
    }
    return _sha256(payload)


def _canonical_components() -> tuple[object, ...]:
    return (
        artifact_manifest(),
        object_manifest(),
        source_adapter_manifest(),
        stable_record_manifest(),
        evidence_manifest(),
        verdict_manifest(),
        nonclaim_manifest(),
        review_manifest(),
        detector_register_manifest(),
        detector_outcome_manifest(),
        detector_accounting_contract(),
        ledger_payload_manifest(),
        work_log_manifest(),
        artifact_hash_manifest(),
        backend_trust_manifest(),
        global_prohibition_manifest(),
        completion_state_manifest(),
        theory_claim_manifest(),
        prefix_manifest(),
        stage_manifest(),
        historical_replay_manifest(),
        audit4_child_replay_manifest(),
    )


def canonical_structural_digest() -> str:
    """Digest all structural manifests, excluding every review status."""

    return _canonical_structural_digest_from_components(_canonical_components())


def _unique_identifiers(items: Iterable[object]) -> bool:
    values = tuple(
        getattr(item, "identifier")
        if hasattr(item, "identifier") else getattr(item, "work")
        for item in items
    )
    return len(values) == len(set(values))


def _components_verify(
    artifacts: tuple[ArtifactRecord, ...],
    objects: tuple[ObjectRecord, ...],
    sources: tuple[SourceAdapterRecord, ...],
    stable: tuple[StableRecord, ...],
    evidence: tuple[EvidenceRecord, ...],
    verdicts: tuple[VerdictRecord, ...],
    nonclaims: tuple[NonclaimRecord, ...],
    reviews: tuple[ReviewRequirement, ...],
    detector_rows: tuple[DetectorRegisterRow, ...],
    detector_outcomes: tuple[DetectorOutcomeRecord, ...],
    detector_accounting: DetectorAccountingContract,
    ledger_payloads: tuple[LedgerPayloadRecord, ...],
    work_logs: tuple[WorkLogContract, ...],
    artifact_hashes: tuple[ArtifactContentHash, ...],
    backends: tuple[BackendTrustRecord, ...],
    global_prohibitions: tuple[GlobalProhibitionRecord, ...],
    completion_states: tuple[CompletionStateContract, ...],
    theory: tuple[TheoryClaimRecord, ...],
    prefixes: tuple[PrefixSnapshot, ...],
    stages: tuple[StageRecord, ...],
    historical: tuple[ReplayGate, ...],
    children: tuple[ReplayGate, ...],
) -> bool:
    try:
        exact_sequences = (
            (artifacts, ArtifactRecord), (objects, ObjectRecord),
            (sources, SourceAdapterRecord), (stable, StableRecord),
            (evidence, EvidenceRecord), (verdicts, VerdictRecord),
            (nonclaims, NonclaimRecord), (reviews, ReviewRequirement),
            (detector_rows, DetectorRegisterRow),
            (detector_outcomes, DetectorOutcomeRecord),
            (ledger_payloads, LedgerPayloadRecord),
            (work_logs, WorkLogContract),
            (artifact_hashes, ArtifactContentHash),
            (backends, BackendTrustRecord),
            (global_prohibitions, GlobalProhibitionRecord),
            (completion_states, CompletionStateContract),
            (theory, TheoryClaimRecord), (prefixes, PrefixSnapshot),
            (stages, StageRecord), (historical, ReplayGate),
            (children, ReplayGate),
        )
        if any(
            type(sequence) is not tuple
            or any(type(item) is not item_type for item in sequence)
            for sequence, item_type in exact_sequences
        ):
            return False
        if type(detector_accounting) is not DetectorAccountingContract:
            return False
        for sequence in (
            artifacts, objects, sources, stable, evidence, verdicts,
            nonclaims, reviews, stages, historical, children,
        ):
            if not _unique_identifiers(sequence):
                return False
        if (
            len(artifacts) != 85
            or len(objects) != len(_OBJECT_ROWS)
            or len(sources) != 6
            or len(stable) != 27
            or len(evidence) != 20
            or len(verdicts) != 20
            or len(nonclaims) != 20
            or len(reviews) != 20
            or len(detector_rows) != 10
            or len(detector_outcomes) != 15
            or len(ledger_payloads) != 22
            or len(work_logs) != 20
            or len(artifact_hashes) != 85
            or len(backends) != 6
            or len(global_prohibitions) != 4
            or len(completion_states) != 2
            or len(theory) != 14
            or len(prefixes) != 2
            or len(stages) != 20
            or len(historical) != 17
            or len(children) != 19
        ):
            return False

        contract_audit = contracts.audit_contract_manifest()
        if not contract_audit.valid or contract_audit.digest != WORK79_CONTRACT_DIGEST:
            return False
        units = contracts.research_unit_manifest()
        lane_counts = tuple(
            sum(item.lane is lane for item in units)
            for lane in contracts.EffortLane
        )
        if len(units) != 100 or lane_counts != (65, 20, 15):
            return False
        detector_unit_ids = tuple(item.identifier for item in units if item.work == 96)
        register_unit_ids = tuple(
            unit_id for row in detector_rows for unit_id in row.owner_unit_ids
        )
        if detector_unit_ids != register_unit_ids or len(set(register_unit_ids)) != 15:
            return False
        if tuple(item.unit_id for item in detector_outcomes) != detector_unit_ids:
            return False
        disposition_histogram = tuple(
            sum(item.disposition == disposition for item in detector_outcomes)
            for disposition in (
                "proved-map", "computed-map", "finite-evidence",
                "conditional-bridge", "exact-obstruction",
                "rejected-type-mismatch",
            )
        )
        if disposition_histogram != (2, 5, 1, 1, 3, 3):
            return False
        if tuple(item.unit_id for item in detector_outcomes if item.typed_map) != (
            "assoc-1", "assoc-2", "share-1", "fi-1", "mono-1",
            "kz-1", "matroid-2",
        ):
            return False
        if tuple(item.unit_id for item in detector_outcomes
                 if item.successful_central_detector) != ("matroid-2",):
            return False
        if detector_accounting != detector_accounting_contract():
            return False
        work96_specs = {item.identifier: item for item in units if item.work == 96}
        if any(item.required_attack_sha256
               != _sha256(work96_specs[item.unit_id].required_attack)
               for item in detector_outcomes):
            return False

        artifact_paths = tuple(item.path for item in artifacts)
        object_ids = {item.identifier for item in objects}
        stable_ids = tuple(item.identifier for item in stable)
        evidence_ids = {item.identifier for item in evidence}
        verdict_ids = {item.identifier for item in verdicts}
        nonclaim_ids = {item.identifier for item in nonclaims}
        review_ids = {item.identifier for item in reviews}
        contract_actions = tuple(
            action.stable_identifier
            for stage in contracts.stage_manifest()
            for action in stage.ledger_actions
        )
        if stable_ids != contract_actions:
            return False
        if sum(item.action is LedgerActionKind.NEW_RECORD for item in stable) != 22 \
                or sum(item.action is LedgerActionKind.GUARDED_UPDATE for item in stable) != 5:
            return False
        if tuple(item.identifier for item in ledger_payloads) != tuple(
            identifier for identifier, _ in _AUDIT4_LEDGER_PAYLOAD_SHA256
        ) or tuple(item.work for item in ledger_payloads) != _AUDIT4_NEW_ROW_WORKS:
            return False
        if tuple(item.work for item in work_logs) != AUDIT4_WORKS:
            return False
        expected_hash_rows = tuple(
            (min(item.required_by_works), item.path) for item in artifacts
        )
        if tuple((item.work, item.path) for item in artifact_hashes) \
                != expected_hash_rows:
            return False
        omitted_hashes = tuple(
            item for item in artifact_hashes if item.omission_reason is not None
        )
        if (
            len(omitted_hashes) != 1
            or omitted_hashes[0].path != "apoly/audit4_capstone.py"
            or omitted_hashes[0].omission_reason
            != "SELF_HASH_OMITTED_TO_AVOID_A_CIRCULAR_SOURCE_CONTRACT"
            or tuple(item.path for item in artifact_hashes if item.normalized)
            != tuple(
                item.path for item in artifacts
                if item.path in _NORMALIZED_ARTIFACTS
            )
        ):
            return False
        if tuple(item.identifier for item in completion_states) \
                != ("pending-review", "signed-final"):
            return False
        pending_completion = next(
            item for item in completion_states
            if item.identifier == "pending-review"
        )
        if _sha256(_PLANNED_WORK98_COVERAGE) \
                != pending_completion.work98_coverage_sha256:
            return False
        signed_completion = next(
            item for item in completion_states
            if item.identifier == "signed-final"
        )
        if signed_completion.phase_debt is None:
            if _FINAL_WORK98_COVERAGE is None \
                    or _sha256(_FINAL_WORK98_COVERAGE) \
                    != signed_completion.work98_coverage_sha256:
                return False
        elif _FINAL_WORK98_COVERAGE is not None:
            return False
        if _review_target_paths(79)[-3:] != (
            "audit-4.md", "audit-4-coverage.md", "theorem-ledger.json",
        ):
            return False
        review79 = next(item for item in reviews if item.work == 79)
        if review79.target_artifacts != _review_target_paths(79):
            return False
        if any(
            tuple(zip(item.mandatory_attack_classes,
                      item.mandatory_adversarial_controls))
            != tuple(zip(_REVIEW_ATTACK_CLASSES[item.work],
                         next(row[2] for row in _REVIEW_ROWS
                              if row[0] == item.work)))
            for item in reviews
        ):
            return False
        if any(item.object_id not in object_ids for item in stable):
            return False
        if any(
            item.action is LedgerActionKind.NEW_RECORD
            and not set(item.expected_evidence_paths) <= set(artifact_paths)
            for item in stable
        ):
            return False

        if tuple(item.work for item in stages) != AUDIT4_WORKS \
                or tuple(item.experiment_number for item in stages) \
                != tuple(work + 15 for work in AUDIT4_WORKS):
            return False
        staged_artifacts = {
            path for stage in stages for path in stage.artifact_paths
        }
        if staged_artifacts != set(artifact_paths):
            return False
        for stage in stages:
            if (
                stage.experiment_path not in stage.artifact_paths
                or not set(stage.object_ids) <= object_ids
                or not set(stage.stable_ids) <= set(stable_ids)
                or stage.evidence_id not in evidence_ids
                or stage.verdict_id not in verdict_ids
                or stage.nonclaim_id not in nonclaim_ids
                or stage.review_id not in review_ids
                or any(item.work != stage.work for item in objects
                       if item.identifier in stage.object_ids)
                or any(item.work != stage.work for item in stable
                       if item.identifier in stage.stable_ids)
            ):
                return False
        if any(
            item.phase is not next(stage.phase for stage in stages
                                   if stage.work == item.work)
            for item in evidence + verdicts + stable
        ):
            return False
        if any(
            dict(item.stable_statuses)
            != {row.identifier: row.expected_status
                for row in stable if row.work == item.work}
            for item in verdicts
        ):
            return False

        if tuple(item.experiment_number for item in children) \
                != tuple(range(94, 113)):
            return False
        if tuple(item.work for item in children) != AUDIT4_CHILD_WORKS:
            return False
        evidence_by_work = {item.work: item for item in evidence}
        if any(
            gate.expected_checks != evidence_by_work[gate.work].expected_checks
            or gate.phase is not evidence_by_work[gate.work].phase
            for gate in children
        ):
            return False
        if any(
            gate.phase is PhaseState.FINALIZED
            and ("(?P<count>[0-9]+)" not in gate.summary_pattern
                 or not gate.summary_pattern.startswith("^")
                 or not gate.summary_pattern.endswith("$"))
            for gate in historical + children
        ):
            return False
        if tuple(item.experiment_number for item in historical) != (
            54, 62, 76, 77, 78, 82, 83, 84, 85, 86, 87, 88, 89,
            90, 91, 92, 93,
        ):
            return False
        return True
    except Exception:
        return False


def _implementation_review_surface_ready(
    work_review_audit: WorkReviewAudit,
    work_logs: tuple[WorkLogContract, ...],
    reviews: tuple[ReviewRequirement, ...],
) -> bool:
    """Accept the exact pre-review state and preserve readiness afterward."""

    if type(work_review_audit) is not WorkReviewAudit \
            or type(work_logs) is not tuple \
            or any(type(item) is not WorkLogContract for item in work_logs) \
            or tuple(item.work for item in work_logs) != AUDIT4_WORKS \
            or type(reviews) is not tuple \
            or any(type(item) is not ReviewRequirement for item in reviews) \
            or tuple(item.work for item in reviews) != AUDIT4_WORKS:
        return False
    reviewed_works = tuple(item.work for item in work_review_audit.attestations)
    work98_log = next(item for item in work_logs if item.work == 98)
    work98_review = next(item for item in reviews if item.work == 98)
    child_contracts_complete = all(
        item.review_block_debt is None for item in work_logs if item.work <= 97
    )
    prepared_target = bool(
        work98_log.pre_review_prefix_sha256 is not None
        and work98_review.target_digest is not None
        and work98_review.target_debt is None
    )
    return bool(
        not work_review_audit.errors
        and child_contracts_complete
        and prepared_target
        and (
            (
                reviewed_works == AUDIT4_CHILD_WORKS
                and work_review_audit.debts == (
                    "PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_98",
                )
                and work98_log.review_block_debt
                == "PENDING_AUDIT4_REVIEW_V1_BLOCK_WORK_98"
                and work98_log.standardized_review_block_sha256 is None
            )
            or (
                reviewed_works == AUDIT4_WORKS
                and not work_review_audit.debts
                and work98_log.review_block_debt is None
                and work98_log.standardized_review_block_sha256 is not None
            )
        )
    )


def _implementation_is_ready(
    sources: tuple[SourceAdapterRecord, ...],
    stable: tuple[StableRecord, ...],
    evidence: tuple[EvidenceRecord, ...],
    verdicts: tuple[VerdictRecord, ...],
    detector_outcomes: tuple[DetectorOutcomeRecord, ...],
    detector_accounting: DetectorAccountingContract,
    ledger_payloads: tuple[LedgerPayloadRecord, ...],
    work_logs: tuple[WorkLogContract, ...],
    reviews: tuple[ReviewRequirement, ...],
    artifact_hashes: tuple[ArtifactContentHash, ...],
    completion_states: tuple[CompletionStateContract, ...],
    theory: tuple[TheoryClaimRecord, ...],
    stages: tuple[StageRecord, ...],
    children: tuple[ReplayGate, ...],
    replay_certificate: ReplaySuiteCertificate | PendingReplaySuiteCertificate,
    work_review_audit: WorkReviewAudit,
) -> bool:
    stage_by_work = {item.work: item for item in stages}
    artifact_surface_ready = all(
        item.complete
        or (
            item.path == "work-98.md"
            and item.sha256 is None
            and item.phase_debt == "PENDING_FINAL_NORMALIZED_HASH_WORK_98"
            and item.omission_reason is None
        )
        for item in artifact_hashes
    )
    return bool(
        all(item.phase is PhaseState.FINALIZED for item in sources)
        and all(item.phase is PhaseState.FINALIZED for item in stable if item.work <= 97)
        and all(item.phase is PhaseState.FINALIZED for item in evidence if item.work <= 97)
        and all(item.phase is PhaseState.FINALIZED for item in verdicts if item.work <= 97)
        and all(item.phase_debt is None for item in detector_outcomes)
        and detector_accounting.phase_debt is None
        and all(item.final for item in ledger_payloads if item.work <= 97)
        and all(item.phase_debt is None for item in work_logs)
        and artifact_surface_ready
        and next(item for item in completion_states
                 if item.identifier == "signed-final").phase_debt is None
        and all(item.phase is PhaseState.FINALIZED for item in theory)
        and all(stage_by_work[work].phase is PhaseState.FINALIZED
                for work in AUDIT4_CHILD_WORKS)
        and stage_by_work[98].phase is PhaseState.READY_FOR_INDEPENDENT_REVIEW
        and all(item.phase is PhaseState.FINALIZED for item in children)
        and all(item.expected_checks > 0 for item in children)
        and next(item for item in evidence if item.work == 98).phase
        is PhaseState.READY_FOR_INDEPENDENT_REVIEW
        and next(item for item in verdicts if item.work == 98).phase
        is PhaseState.READY_FOR_INDEPENDENT_REVIEW
        and all(item.phase is PhaseState.READY_FOR_INDEPENDENT_REVIEW
                for item in stable if item.work == 98)
        and replay_certificate.complete
        and _implementation_review_surface_ready(
            work_review_audit, work_logs, reviews,
        )
    )


def _review_completes(
    review: IndependentReviewAttestation,
    structural_digest: str,
    replay_certificate: ReplaySuiteCertificate | PendingReplaySuiteCertificate,
    work_review_audit: WorkReviewAudit,
    work_logs: tuple[WorkLogContract, ...],
    artifact_hashes: tuple[ArtifactContentHash, ...],
) -> bool:
    return bool(
        type(review) is IndependentReviewAttestation
        and review.status is IndependentReviewStatus.SIGNED_OFF
        and review.reviewed_works == AUDIT4_WORKS
        and review.attested_structural_digest == structural_digest
        and replay_certificate.complete
        and review.attested_replay_suite_digest
        == replay_certificate.suite_digest
        and work_review_audit.valid
        and tuple(item.work for item in work_review_audit.attestations)
        == AUDIT4_WORKS
        and next(
            item for item in work_review_audit.attestations if item.work == 98
        ).reviewer == review.reviewer
        and all(item.review_block_debt is None for item in work_logs)
        and all(item.complete for item in artifact_hashes)
        and review.reviewer is not None
        and review.mathematical_attack is not None
        and review.implementation_attack is not None
        and review.attestation is not None
    )


def build_audit4_capstone() -> Audit4Capstone:
    """Build the canonical capstone; callers cannot supply review state."""

    (
        artifacts, objects, sources, stable, evidence, verdicts, nonclaims,
        reviews, detector_rows, detector_outcomes, detector_accounting,
        ledger_payloads, work_logs,
        artifact_hashes, backends, global_prohibitions, completion_states,
        theory, prefixes, stages, historical, children,
    ) = _canonical_components()
    components_valid = _components_verify(
        artifacts, objects, sources, stable, evidence, verdicts, nonclaims,
        reviews, detector_rows, detector_outcomes, detector_accounting,
        ledger_payloads, work_logs,
        artifact_hashes, backends, global_prohibitions, completion_states,
        theory, prefixes, stages, historical, children,
    )
    root = Path(__file__).resolve().parents[1]
    repository = audit_repository_surfaces(root)
    work_review_audit = audit_work_review_blocks(root)
    replay_certificate = RECORDED_REPLAY_SUITE_CERTIFICATE
    structural_valid = bool(components_valid and repository.valid)
    ready = bool(
        structural_valid
        and _implementation_is_ready(
            sources, stable, evidence, verdicts, detector_outcomes,
            detector_accounting, ledger_payloads, work_logs, reviews,
            artifact_hashes, completion_states,
            theory, stages, children, replay_certificate, work_review_audit,
        )
    )
    digest = canonical_structural_digest()
    review = recorded_independent_review()
    result = Audit4Capstone(
        work79_contract_digest=WORK79_CONTRACT_DIGEST,
        work79_owner_digest=_sha256(contracts.owner_manifest()),
        work79_research_digest=_sha256(contracts.research_unit_manifest()),
        artifacts=artifacts, objects=objects, source_adapters=sources,
        stable_records=stable, evidence=evidence, verdicts=verdicts,
        nonclaims=nonclaims, reviews=reviews,
        detector_register=detector_rows, detector_outcomes=detector_outcomes,
        detector_accounting=detector_accounting,
        ledger_payloads=ledger_payloads, work_logs=work_logs,
        artifact_hashes=artifact_hashes, backend_trust=backends,
        global_prohibitions=global_prohibitions,
        completion_states=completion_states, theory_claims=theory,
        prefixes=prefixes, stages=stages, historical_gates=historical,
        child_gates=children, replay_certificate=replay_certificate,
        work_review_audit=work_review_audit, independent_review=review,
        structural_valid=structural_valid, implementation_ready=ready,
        campaign_complete=bool(ready and _review_completes(
            review, digest, replay_certificate, work_review_audit,
            work_logs, artifact_hashes,
        )),
        structural_digest=digest,
    )
    if not verify_audit4_capstone(result):
        raise AssertionError("canonical Audit-4 capstone failed self-verification")
    return result


def verify_audit4_capstone_structure_only(capstone: object) -> bool:
    """Check canonical typed structure without subprocess/backend audits."""
    try:
        if type(capstone) is not Audit4Capstone:
            return False
        canonical = _canonical_components()
        observed = (
            capstone.artifacts, capstone.objects, capstone.source_adapters,
            capstone.stable_records, capstone.evidence, capstone.verdicts,
            capstone.nonclaims, capstone.reviews, capstone.detector_register,
            capstone.detector_outcomes, capstone.detector_accounting,
            capstone.ledger_payloads,
            capstone.work_logs, capstone.artifact_hashes,
            capstone.backend_trust, capstone.global_prohibitions,
            capstone.completion_states,
            capstone.theory_claims, capstone.prefixes, capstone.stages,
            capstone.historical_gates, capstone.child_gates,
        )
        if observed != canonical:
            return False
        if capstone.work79_contract_digest != WORK79_CONTRACT_DIGEST \
                or capstone.work79_owner_digest \
                != _sha256(contracts.owner_manifest()) \
                or capstone.work79_research_digest \
                != _sha256(contracts.research_unit_manifest()):
            return False
        root = Path(__file__).resolve().parents[1]
        return bool(
            _components_verify(*observed)
            and capstone.replay_certificate
            == RECORDED_REPLAY_SUITE_CERTIFICATE
            and capstone.work_review_audit == audit_work_review_blocks(root)
            and capstone.independent_review == recorded_independent_review()
            and capstone.structural_digest == canonical_structural_digest()
        )
    except Exception:
        return False


def verify_audit4_capstone(capstone: object) -> bool:
    """Fail closed unless every nested component, phase, and backend is exact."""

    try:
        if not verify_audit4_capstone_structure_only(capstone):
            return False
        assert type(capstone) is Audit4Capstone
        observed = (
            capstone.artifacts, capstone.objects, capstone.source_adapters,
            capstone.stable_records, capstone.evidence, capstone.verdicts,
            capstone.nonclaims, capstone.reviews, capstone.detector_register,
            capstone.detector_outcomes, capstone.detector_accounting,
            capstone.ledger_payloads,
            capstone.work_logs, capstone.artifact_hashes,
            capstone.backend_trust, capstone.global_prohibitions,
            capstone.completion_states, capstone.theory_claims,
            capstone.prefixes, capstone.stages, capstone.historical_gates,
            capstone.child_gates,
        )
        root = Path(__file__).resolve().parents[1]
        components_valid = _components_verify(*observed)
        repository = audit_repository_surfaces(root)
        work_review_audit = audit_work_review_blocks(root)
        replay_certificate = RECORDED_REPLAY_SUITE_CERTIFICATE
        expected_structural_valid = bool(components_valid and repository.valid)
        expected_ready = bool(
            expected_structural_valid
            and _implementation_is_ready(
                capstone.source_adapters, capstone.stable_records,
                capstone.evidence, capstone.verdicts,
                capstone.detector_outcomes, capstone.detector_accounting,
                capstone.ledger_payloads,
                capstone.work_logs, capstone.reviews,
                capstone.artifact_hashes,
                capstone.completion_states, capstone.theory_claims,
                capstone.stages, capstone.child_gates, replay_certificate,
                work_review_audit,
            )
        )
        digest = canonical_structural_digest()
        review = recorded_independent_review()
        return bool(
            capstone.independent_review == review
            and capstone.replay_certificate == replay_certificate
            and capstone.work_review_audit == work_review_audit
            and capstone.structural_valid is expected_structural_valid
            and capstone.implementation_ready is expected_ready
            and capstone.campaign_complete
            is bool(expected_ready and _review_completes(
                review, digest, replay_certificate, work_review_audit,
                capstone.work_logs, capstone.artifact_hashes,
            ))
            and capstone.structural_digest == digest
        )
    except Exception:
        return False


def forge_artifact_omission(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    return replace(capstone, artifacts=capstone.artifacts[:-1])


def forge_duplicate_stable_id(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    rows = list(capstone.stable_records)
    rows[1] = replace(rows[1], identifier=rows[0].identifier)
    return replace(capstone, stable_records=tuple(rows))


def forge_branch_status_mismatch(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    rows = tuple(
        replace(item, branch="positive", exact_scope="forged positive branch")
        if item.work == 88 else item
        for item in capstone.verdicts
    )
    return replace(capstone, verdicts=rows)


def forge_stale_expected_count(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    evidence = tuple(
        replace(item, expected_checks=144) if item.work == 80 else item
        for item in capstone.evidence
    )
    children = tuple(
        replace(
            item, expected_checks=144,
            completion_fragment="Experiment 95 complete: 144 PASS, 0 FAIL",
        ) if item.work == 80 else item
        for item in capstone.child_gates
    )
    return replace(capstone, evidence=evidence, child_gates=children)


def forge_missing_source_hypothesis(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    rows = list(capstone.source_adapters)
    rows[0] = replace(rows[0], source_hypotheses=rows[0].source_hypotheses[:-1])
    return replace(capstone, source_adapters=tuple(rows))


def forge_broad_kernel_promotion(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    stable = tuple(
        replace(item, expected_status="refuted")
        if item.identifier == "rewrite.unrestricted-evaluation-connectivity"
        else item
        for item in capstone.stable_records
    )
    verdicts = tuple(
        replace(
            item,
            branch="negative_for_all_finite_locality",
            stable_statuses=tuple(
                (identifier, "refuted" if identifier
                 == "rewrite.unrestricted-evaluation-connectivity" else status)
                for identifier, status in item.stable_statuses
            ),
        ) if item.work == 88 else item
        for item in capstone.verdicts
    )
    return replace(capstone, stable_records=stable, verdicts=verdicts)


def forge_self_attestation(
    capstone: Audit4Capstone | None = None,
) -> Audit4Capstone:
    capstone = build_audit4_capstone() if capstone is None else capstone
    forged = IndependentReviewAttestation(
        IndependentReviewStatus.SIGNED_OFF,
        AUDIT4_WORKS,
        "caller pretending to be an independent reviewer",
        capstone.structural_digest,
        "0" * 64,
        "caller claims the mathematical attack passed",
        "caller claims the clean-cache attack passed",
        "runtime-supplied self-attestation",
    )
    return replace(
        capstone, independent_review=forged, campaign_complete=True,
    )


def adversarial_forgery_panel(
    capstone: Audit4Capstone | None = None,
) -> tuple[Audit4Capstone, ...]:
    capstone = build_audit4_capstone() if capstone is None else capstone
    ledger_rows = list(capstone.ledger_payloads)
    payload = json.loads(ledger_rows[0].canonical_payload_json)
    payload["scope"] += " [forged]"
    payload_json = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    )
    ledger_rows[0] = replace(
        ledger_rows[0], canonical_payload_json=payload_json,
        expected_payload_sha256=_sha256(payload),
    )
    coverage_rows = list(capstone.ledger_payloads)
    coverage_fields = coverage_rows[0].coverage_fields[:3] + ("forged human scope",)
    coverage_rows[0] = replace(
        coverage_rows[0], coverage_fields=coverage_fields,
        expected_coverage_sha256=_sha256(coverage_fields),
    )
    outcome_rows = list(capstone.detector_outcomes)
    outcome_rows[0] = replace(outcome_rows[0], disposition="proved-map")
    theory_rows = list(capstone.theory_claims)
    theory_rows[0] = replace(theory_rows[0], exact_heading="### 5.30 forged collision")
    prefix_rows = list(capstone.prefixes)
    prefix_rows[0] = replace(prefix_rows[0], human_four_field_sha256="0" * 64)
    hash_rows = list(capstone.artifact_hashes)
    exact_hash_index = next(index for index, row in enumerate(hash_rows)
                            if row.sha256 is not None)
    hash_rows[exact_hash_index] = replace(
        hash_rows[exact_hash_index], sha256="0" * 64,
    )
    backend_rows = list(capstone.backend_trust)
    backend_rows[0] = replace(backend_rows[0], expected_version="Python 0.0.0")
    log_rows = list(capstone.work_logs)
    forged_families = (
        ("forged evidence",), log_rows[0].verdict_fragments,
        log_rows[0].nonclaim_fragments, log_rows[0].review_fragments,
    )
    log_rows[0] = replace(
        log_rows[0], evidence_fragments=forged_families[0],
        fragment_digest=_sha256(forged_families),
    )
    nonclaim_rows = list(capstone.nonclaims)
    statements = nonclaim_rows[0].statements + ("forged promotion",)
    nonclaim_rows[0] = replace(
        nonclaim_rows[0], statements=statements,
        statements_sha256=_sha256(statements),
    )
    review_rows = list(capstone.reviews)
    review79 = review_rows[0]
    review_rows[0] = replace(
        review79, target_artifacts=review79.target_artifacts[:-1],
        target_digest=None, target_debt="FORGED_TARGET_OMISSION",
    )
    fake_certificate = PendingReplaySuiteCertificate(
        capstone.replay_certificate.required_gate_ids,
        "FORGED_PENDING_REPLAY_CERTIFICATE",
    )
    return (
        forge_artifact_omission(capstone),
        forge_duplicate_stable_id(capstone),
        forge_branch_status_mismatch(capstone),
        forge_stale_expected_count(capstone),
        forge_missing_source_hypothesis(capstone),
        forge_broad_kernel_promotion(capstone),
        forge_self_attestation(capstone),
        replace(capstone, structural_digest="0" * 64),
        replace(capstone, ledger_payloads=tuple(ledger_rows)),
        replace(capstone, ledger_payloads=tuple(coverage_rows)),
        replace(capstone, detector_outcomes=tuple(outcome_rows)),
        replace(capstone, detector_accounting=replace(
            capstone.detector_accounting,
            aggregate_digest="0" * 64, phase_debt=None,
        )),
        replace(capstone, theory_claims=tuple(theory_rows)),
        replace(capstone, prefixes=tuple(prefix_rows)),
        replace(capstone, artifact_hashes=tuple(hash_rows)),
        replace(capstone, backend_trust=tuple(backend_rows)),
        replace(capstone, work_logs=tuple(log_rows)),
        replace(capstone, nonclaims=tuple(nonclaim_rows)),
        replace(capstone, reviews=tuple(review_rows)),
        replace(capstone, replay_certificate=fake_certificate),
        replace(capstone, completion_states=tuple(reversed(
            capstone.completion_states
        ))),
        replace(capstone, work_review_audit=WorkReviewAudit((), (), ())),
    )

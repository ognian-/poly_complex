"""Work-88 branch-total classification of the frozen geometric kernel.

The classification in this module has one deliberately narrow conclusion.
For the exact Work-79 arithmetic-macroball class and the final Work-85 move
presentation, the Work-87 boundary invariant separates the certified objects
``K0`` and ``G(())`` although both evaluate to zero.  Consequently the final
presentation is incomplete and the selected machine verdict is
``negative_for_M_total``.

This is not a diagonal theorem about every finite local presentation.  It is
also not a theorem about the inherited Section-1 syntax: Work 80's ``pack``
and ``erase`` comparison is canonical-cone scoped and supplies neither
arbitrary-object coverage nor path transport.  Those two scope boundaries are
serialized below rather than inferred from prose.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path

import sympy as sp

from . import arithmetic_macroball as am
from . import kernel_falsifier as _work87
from .kernel_falsifier import (
    FROZEN_STRUCTURAL_IDS,
    FROZEN_VERTICAL_IDS,
    FROZEN_WORK84_CANDIDATE_DIGEST,
    FROZEN_WORK85_TOTAL_DIGEST,
    FixedPresentationInvariantCertificate,
    K0G0SeparationCertificate,
    ParametricCancellationCertificate,
    ParametricCancellationMember,
    SchemaProofScope,
    fixed_presentation_invariant,
    k0_g0_separation,
    parametric_cancellation_certificate,
)


__all__ = [
    "FROZEN_WORK87_SOURCE_SHA256",
    "REQUIRED_WORK87_EXPORTS",
    "GeometricKernelVerdict",
    "PremiseStatus",
    "PremiseRole",
    "InheritedConnectivityStatus",
    "Work87SourceBinding",
    "FixedPresentationScope",
    "CounterfamilyReplayCertificate",
    "PositiveBranchPayload",
    "NegativeMTotalPayload",
    "OpenBranchPayload",
    "BranchUnionCertificate",
    "VerdictDecision",
    "PackEraseComparisonCertificate",
    "InheritedConnectivityRecord",
    "PremiseRow",
    "PremiseMatrix",
    "GeometricKernelClassification",
    "replay_counterfamily",
    "build_geometric_kernel_classification",
]


# Updated only after the Work-87 implementation is frozen.  The Work-88
# source-binding verifier reads the installed source bytes again, so a stale
# imported certificate cannot hide a modified dependency.
FROZEN_WORK87_SOURCE_SHA256 = (
    "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9"
)

REQUIRED_WORK87_EXPORTS = (
    "FROZEN_WORK85_TOTAL_DIGEST",
    "FROZEN_WORK84_CANDIDATE_DIGEST",
    "FROZEN_VERTICAL_IDS",
    "FROZEN_STRUCTURAL_IDS",
    "SchemaProofScope",
    "FixedPresentationInvariantCertificate",
    "K0G0SeparationCertificate",
    "ParametricCancellationMember",
    "ParametricCancellationCertificate",
    "fixed_presentation_invariant",
    "k0_g0_separation",
    "parametric_cancellation_certificate",
)

LEDGER_IDENTIFIER = "geometry.kernel-finite-generation"
INHERITED_IDENTIFIER = "rewrite.unrestricted-evaluation-connectivity"


def _sha256(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _source_sha256(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("the Work-87 Python source path is unavailable")
    return hashlib.sha256(Path(source).read_bytes()).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


class GeometricKernelVerdict(str, Enum):
    POSITIVE = "positive"
    NEGATIVE_FOR_M_TOTAL = "negative_for_M_total"
    OPEN = "open"


class PremiseStatus(str, Enum):
    ESTABLISHED = "established"
    SUPPORTING = "supporting"
    UNAVAILABLE = "unavailable"


class PremiseRole(str, Enum):
    DECISIVE = "decisive"
    SUPPORTING = "supporting"
    OUT_OF_SCOPE = "out-of-scope"


class InheritedConnectivityStatus(str, Enum):
    PROVED = "proved"
    REFUTED = "refuted"
    OPEN = "open"


@dataclass(frozen=True)
class Work87SourceBinding:
    source_sha256: str
    required_exports: tuple[str, ...]
    final_presentation_digest: str
    invariant_digest: str
    witness_digest: str
    counterfamily_digest: str
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-work87-source-binding-v1",
            self.source_sha256,
            self.required_exports,
            self.final_presentation_digest,
            self.invariant_digest,
            self.witness_digest,
            self.counterfamily_digest,
        )

    def verifies(
        self,
        invariant: FixedPresentationInvariantCertificate,
        witness: K0G0SeparationCertificate,
        family: ParametricCancellationCertificate,
    ) -> bool:
        return (
            self.source_sha256 == FROZEN_WORK87_SOURCE_SHA256
            and _source_sha256(_work87) == self.source_sha256
            and self.required_exports == REQUIRED_WORK87_EXPORTS
            and len(self.required_exports) == len(set(self.required_exports))
            and all(name in _work87.__all__ and hasattr(_work87, name)
                    for name in self.required_exports)
            and self.final_presentation_digest == FROZEN_WORK85_TOTAL_DIGEST
            and type(invariant) is FixedPresentationInvariantCertificate
            and invariant.verifies()
            and self.invariant_digest == invariant.certificate_digest
            and type(witness) is K0G0SeparationCertificate
            and witness.verifies()
            and self.witness_digest == witness.certificate_digest
            and type(family) is ParametricCancellationCertificate
            and family.verifies()
            and self.counterfamily_digest == family.certificate_digest
            and self.binding_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class FixedPresentationScope:
    object_class: str
    locality_convention: str
    presentation_digest: str
    vertical_schema_ids: tuple[str, ...]
    horizontal_schema_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    admitted_step_scope: SchemaProofScope
    arbitrary_finite_path_length: bool
    arbitrary_intermediate_size: bool
    counterexample_quantifier: str
    all_finite_presentations_quantified: bool
    inherited_section1_syntax_quantified: bool
    scope_digest: str

    @property
    def vector(self) -> tuple[tuple[str, object], ...]:
        return (
            ("object-class", self.object_class),
            ("locality", self.locality_convention),
            ("presentation", self.presentation_digest),
            ("vertical", self.vertical_schema_ids),
            ("horizontal", self.horizontal_schema_ids),
            ("structural", self.structural_equation_ids),
            ("step-scope", self.admitted_step_scope.value),
            ("arbitrary-finite-path-length", self.arbitrary_finite_path_length),
            ("arbitrary-intermediate-size", self.arbitrary_intermediate_size),
            ("counterexample-quantifier", self.counterexample_quantifier),
            ("all-finite-presentations", self.all_finite_presentations_quantified),
            ("inherited-section1", self.inherited_section1_syntax_quantified),
        )

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return ("work88-fixed-presentation-scope-v1", self.vector)

    def verifies(self) -> bool:
        return (
            self.object_class
            == "Work-79 GBall objects with Work-87 replayable CertifiedGBallObject carriers"
            and self.locality_convention
            == "Work-79 bounded-support schemas with identity whiskering and no context generators"
            and self.presentation_digest == FROZEN_WORK85_TOTAL_DIGEST
            and self.presentation_digest != FROZEN_WORK84_CANDIDATE_DIGEST
            and self.vertical_schema_ids == FROZEN_VERTICAL_IDS
            and self.horizontal_schema_ids == ()
            and self.structural_equation_ids == FROZEN_STRUCTURAL_IDS
            and self.admitted_step_scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
            and type(self.arbitrary_finite_path_length) is bool
            and self.arbitrary_finite_path_length is True
            and type(self.arbitrary_intermediate_size) is bool
            and self.arbitrary_intermediate_size is True
            and self.counterexample_quantifier
            == "there exist certified equal-Phi endpoints with no frozen-M_total path"
            and type(self.all_finite_presentations_quantified) is bool
            and self.all_finite_presentations_quantified is False
            and type(self.inherited_section1_syntax_quantified) is bool
            and self.inherited_section1_syntax_quantified is False
            and self.scope_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class CounterfamilyReplayCertificate:
    degree: int
    family_digest: str
    member: ParametricCancellationMember
    source_u: tuple[tuple[int, tuple[int, ...]], ...]
    target_u: tuple[tuple[int, tuple[int, ...]], ...]
    common_phi_srepr: str
    detector_values_distinct: bool
    no_path_by_fixed_invariant: bool
    replay_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-symbolic-counterfamily-replay-v1",
            self.degree,
            self.family_digest,
            self.member.member_digest,
            self.source_u,
            self.target_u,
            self.common_phi_srepr,
            self.detector_values_distinct,
            self.no_path_by_fixed_invariant,
        )

    def verifies(self, family: ParametricCancellationCertificate) -> bool:
        if (
            type(self.degree) is not int
            or self.degree < 0
            or type(family) is not ParametricCancellationCertificate
            or not family.verifies()
            or self.family_digest != family.certificate_digest
            or type(self.member) is not ParametricCancellationMember
            or not self.member.verifies(family)
            or self.member.degree != self.degree
            or self.replay_digest != _sha256(self.canonical_payload)
        ):
            return False
        source = self.member.source.gball
        target = self.member.target.gball
        return (
            self.source_u == source.occurrence_tokens == self.member.source_u
            and self.target_u == target.occurrence_tokens == self.member.target_u
            and self.source_u != self.target_u
            and self.common_phi_srepr == self.member.common_phi_srepr
            and self.common_phi_srepr == sp.srepr(sp.Integer(0))
            and source.phi_srepr == target.phi_srepr == self.common_phi_srepr
            and type(self.detector_values_distinct) is bool
            and self.detector_values_distinct is True
            and (source.profile != target.profile
                 or source.occurrence_tokens != target.occurrence_tokens)
            and type(self.no_path_by_fixed_invariant) is bool
            and self.no_path_by_fixed_invariant is True
            and family.invariant.statement
            == "the independent (U occurrence bag, label/face-incidence profile) pair is preserved by every arbitrary finite path in frozen G_total"
        )


def replay_counterfamily(
    degree: int,
    family: ParametricCancellationCertificate | None = None,
) -> CounterfamilyReplayCertificate:
    if type(degree) is not int or degree < 0:
        raise TypeError("counterfamily degree must be one exact nonnegative integer")
    theorem = parametric_cancellation_certificate() if family is None else family
    if type(theorem) is not ParametricCancellationCertificate or not theorem.verifies():
        raise ValueError("counterfamily replay needs the exact Work-87 all-n theorem")
    member = theorem.instantiate(degree)
    source = member.source.gball
    target = member.target.gball
    provisional = CounterfamilyReplayCertificate(
        degree,
        theorem.certificate_digest,
        member,
        source.occurrence_tokens,
        target.occurrence_tokens,
        source.phi_srepr,
        (source.profile, source.occurrence_tokens)
        != (target.profile, target.occurrence_tokens),
        True,
        "",
    )
    result = CounterfamilyReplayCertificate(
        provisional.degree,
        provisional.family_digest,
        provisional.member,
        provisional.source_u,
        provisional.target_u,
        provisional.common_phi_srepr,
        provisional.detector_values_distinct,
        provisional.no_path_by_fixed_invariant,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(theorem):
        raise AssertionError("the symbolic counterfamily replay failed closed")
    return result


@dataclass(frozen=True)
class PositiveBranchPayload:
    universal_path_compiler_identifier: str
    occurrence_reduction_digest: str
    proves_every_certified_equal_phi_pair: bool

    def verifies(self) -> bool:
        # Work 88 selected the negative branch and publishes no positive
        # compiler.  A payload of this type can therefore never be admitted by
        # this frozen artifact.
        return False


@dataclass(frozen=True)
class NegativeMTotalPayload:
    invariant: FixedPresentationInvariantCertificate
    decisive_witness: K0G0SeparationCertificate
    supporting_counterfamily: ParametricCancellationCertificate
    equal_phi: bool
    detector_values_distinct: bool
    no_frozen_total_path: bool
    infinite_zero_phi_components_support: bool
    counterfamily_required_for_decisive_branch: bool
    negative_for_all_finite_locality: bool
    all_finite_locality_diagonal_certificate: None
    positive_path_compiler: None
    payload_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-negative-for-Mtotal-payload-v1",
            self.invariant.certificate_digest,
            self.decisive_witness.certificate_digest,
            self.supporting_counterfamily.certificate_digest,
            self.equal_phi,
            self.detector_values_distinct,
            self.no_frozen_total_path,
            self.infinite_zero_phi_components_support,
            self.counterfamily_required_for_decisive_branch,
            self.negative_for_all_finite_locality,
            self.all_finite_locality_diagonal_certificate,
            self.positive_path_compiler,
        )

    def verifies(self) -> bool:
        if (
            type(self.invariant) is not FixedPresentationInvariantCertificate
            or not self.invariant.verifies()
            or type(self.decisive_witness) is not K0G0SeparationCertificate
            or not self.decisive_witness.verifies()
            or self.decisive_witness.invariant != self.invariant
            or type(self.supporting_counterfamily)
            is not ParametricCancellationCertificate
            or not self.supporting_counterfamily.verifies()
            or self.supporting_counterfamily.invariant != self.invariant
            or self.payload_digest != _sha256(self.canonical_payload)
        ):
            return False
        source = self.decisive_witness.source.gball
        target = self.decisive_witness.target.gball
        return (
            type(self.equal_phi) is bool
            and self.equal_phi is True
            and source.phi_srepr == target.phi_srepr == sp.srepr(sp.Integer(0))
            and type(self.detector_values_distinct) is bool
            and self.detector_values_distinct is True
            and (source.profile, source.occurrence_tokens)
            != (target.profile, target.occurrence_tokens)
            and type(self.no_frozen_total_path) is bool
            and self.no_frozen_total_path is True
            and self.decisive_witness.no_frozen_total_path is True
            and type(self.infinite_zero_phi_components_support) is bool
            and self.infinite_zero_phi_components_support is True
            and self.supporting_counterfamily.infinite_zero_phi_components is True
            and type(self.counterfamily_required_for_decisive_branch) is bool
            and self.counterfamily_required_for_decisive_branch is False
            and type(self.negative_for_all_finite_locality) is bool
            and self.negative_for_all_finite_locality is False
            and self.all_finite_locality_diagonal_certificate is None
            and self.positive_path_compiler is None
            and replay_counterfamily(7, self.supporting_counterfamily).verifies(
                self.supporting_counterfamily
            )
        )


@dataclass(frozen=True)
class OpenBranchPayload:
    missing_lemmas: tuple[str, ...]
    strongest_scoped_evidence: tuple[str, ...]
    treats_unknown_as_negative: bool

    def verifies(self) -> bool:
        return (
            type(self.missing_lemmas) is tuple
            and bool(self.missing_lemmas)
            and all(type(item) is str and item for item in self.missing_lemmas)
            and type(self.strongest_scoped_evidence) is tuple
            and all(type(item) is str and item
                    for item in self.strongest_scoped_evidence)
            and type(self.treats_unknown_as_negative) is bool
            and self.treats_unknown_as_negative is False
        )


@dataclass(frozen=True)
class BranchUnionCertificate:
    admissible_verdicts: tuple[GeometricKernelVerdict, ...]
    selected_verdict: GeometricKernelVerdict
    payload_presence: tuple[bool, bool, bool]
    selected_payload_count: int
    union_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-exact-branch-union-v1",
            tuple(row.value for row in self.admissible_verdicts),
            self.selected_verdict.value,
            self.payload_presence,
            self.selected_payload_count,
        )

    def verifies(self) -> bool:
        return (
            self.admissible_verdicts == tuple(GeometricKernelVerdict)
            and self.selected_verdict is GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL
            and self.payload_presence == (False, True, False)
            and type(self.selected_payload_count) is int
            and self.selected_payload_count == sum(self.payload_presence) == 1
            and self.union_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class VerdictDecision:
    verdict: GeometricKernelVerdict
    positive: PositiveBranchPayload | None
    negative_for_m_total: NegativeMTotalPayload | None
    open: OpenBranchPayload | None
    branch_union: BranchUnionCertificate
    ledger_identifier: str
    permitted_conclusion: str
    decision_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        payload_digests = (
            None if self.positive is None else repr(self.positive),
            None if self.negative_for_m_total is None
            else self.negative_for_m_total.payload_digest,
            None if self.open is None else repr(self.open),
        )
        return (
            "work88-geometric-kernel-decision-v1",
            self.verdict.value,
            payload_digests,
            self.branch_union.union_digest,
            self.ledger_identifier,
            self.permitted_conclusion,
        )

    def verifies(self) -> bool:
        presence = (
            self.positive is not None,
            self.negative_for_m_total is not None,
            self.open is not None,
        )
        expected_index = tuple(GeometricKernelVerdict).index(self.verdict)
        payload_ok = (
            self.positive is None
            and type(self.negative_for_m_total) is NegativeMTotalPayload
            and self.negative_for_m_total.verifies()
            and self.open is None
        )
        return (
            type(self.verdict) is GeometricKernelVerdict
            and self.verdict is GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL
            and sum(presence) == 1
            and presence[expected_index]
            and payload_ok
            and type(self.branch_union) is BranchUnionCertificate
            and self.branch_union.verifies()
            and self.branch_union.selected_verdict is self.verdict
            and self.branch_union.payload_presence == presence
            and self.ledger_identifier == LEDGER_IDENTIFIER
            and self.permitted_conclusion
            == "the exact frozen Work-85 M_total does not generate every equal-Phi pair in the Work-79 certified arithmetic-macroball class"
            and self.decision_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class PackEraseComparisonCertificate:
    coverage: am.PackEraseCoverage
    exact_common_domain: str
    canonical_cone_endpoint_square: bool
    canonical_cone_phi_square: bool
    arbitrary_section1_object_coverage_available: bool
    inherited_path_transport_theorem_available: bool
    inherited_path_reflection_theorem_available: bool
    coextensive_claim: bool
    noncoverage_theorem_claimed: bool
    comparison_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-pack-erase-comparison-v1",
            self.coverage,
            self.exact_common_domain,
            self.canonical_cone_endpoint_square,
            self.canonical_cone_phi_square,
            self.arbitrary_section1_object_coverage_available,
            self.inherited_path_transport_theorem_available,
            self.inherited_path_reflection_theorem_available,
            self.coextensive_claim,
            self.noncoverage_theorem_claimed,
        )

    @staticmethod
    def _endpoint_square(endpoint: object) -> tuple[bool, bool]:
        macroball = endpoint.gball.semantic_macroball.rebuild()
        erased = am.erase(macroball)
        repacked = am.pack(erased)
        roundtrip = am.erase(repacked)
        endpoint_ok = (
            roundtrip == erased
            and repacked.semantic == macroball.semantic
            and repacked.carrier == macroball.carrier
        )
        phi_ok = (
            sp.expand(am.phi_section1(erased) - am.phi_semantic(macroball)) == 0
            and sp.expand(am.phi_semantic(repacked) - am.phi_section1(erased)) == 0
            and sp.expand(am.phi_section1(roundtrip) - am.phi_semantic(repacked)) == 0
        )
        return endpoint_ok, phi_ok

    def verifies(self, witness: K0G0SeparationCertificate) -> bool:
        if (
            type(self.coverage) is not am.PackEraseCoverage
            or self.coverage != am.PACK_ERASE_COVERAGE
            or self.exact_common_domain != self.coverage.exact_domain
            or type(witness) is not K0G0SeparationCertificate
            or not witness.verifies()
            or self.comparison_digest != _sha256(self.canonical_payload)
        ):
            return False
        source_square = self._endpoint_square(witness.source)
        target_square = self._endpoint_square(witness.target)
        return (
            type(self.canonical_cone_endpoint_square) is bool
            and self.canonical_cone_endpoint_square is True
            and source_square[0] and target_square[0]
            and type(self.canonical_cone_phi_square) is bool
            and self.canonical_cone_phi_square is True
            and source_square[1] and target_square[1]
            and type(self.arbitrary_section1_object_coverage_available) is bool
            and self.arbitrary_section1_object_coverage_available is False
            and type(self.inherited_path_transport_theorem_available) is bool
            and self.inherited_path_transport_theorem_available is False
            and type(self.inherited_path_reflection_theorem_available) is bool
            and self.inherited_path_reflection_theorem_available is False
            and type(self.coextensive_claim) is bool
            and self.coextensive_claim is False
            and self.coverage.coextensive is False
            and type(self.noncoverage_theorem_claimed) is bool
            and self.noncoverage_theorem_claimed is False
            and "no path transport" in self.coverage.debts[-1]
        )


@dataclass(frozen=True)
class InheritedConnectivityRecord:
    identifier: str
    status: InheritedConnectivityStatus
    missing_bridges: tuple[str, ...]
    frozen_classification_changes_status: bool
    unknown_treated_as_false: bool
    record_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-inherited-connectivity-record-v1",
            self.identifier,
            self.status.value,
            self.missing_bridges,
            self.frozen_classification_changes_status,
            self.unknown_treated_as_false,
        )

    def verifies(self, comparison: PackEraseComparisonCertificate) -> bool:
        return (
            self.identifier == INHERITED_IDENTIFIER
            and self.status is InheritedConnectivityStatus.OPEN
            and self.missing_bridges == (
                "arbitrary Section-1 object coverage by the Work-80 macroball syntax",
                "path transport from inherited moves to frozen macroball moves",
                "path reflection from frozen macroball moves to inherited moves",
            )
            and comparison.arbitrary_section1_object_coverage_available is False
            and comparison.inherited_path_transport_theorem_available is False
            and comparison.inherited_path_reflection_theorem_available is False
            and type(self.frozen_classification_changes_status) is bool
            and self.frozen_classification_changes_status is False
            and type(self.unknown_treated_as_false) is bool
            and self.unknown_treated_as_false is False
            and self.record_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class PremiseRow:
    identifier: str
    status: PremiseStatus
    role: PremiseRole
    evidence_digest: str | None
    statement: str


@dataclass(frozen=True)
class PremiseMatrix:
    rows: tuple[PremiseRow, ...]
    matrix_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return ("work88-exact-premise-matrix-v1", self.rows)

    def verifies(
        self,
        source: Work87SourceBinding,
        negative: NegativeMTotalPayload,
        comparison: PackEraseComparisonCertificate,
    ) -> bool:
        expected = (
            PremiseRow("final-frozen-presentation", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE, source.binding_digest,
                       "the exact final Work-85 digest and complete step grammar are bound"),
            PremiseRow("certified-K0-Gempty-endpoints", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE,
                       negative.decisive_witness.certificate_digest,
                       "both endpoint inhabitants and carrier adapters replay independently"),
            PremiseRow("all-Mv-occurrences", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE, negative.invariant.certificate_digest,
                       "the detector pair is preserved by every typed vertical occurrence"),
            PremiseRow("empty-Mh-family", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE, negative.invariant.certificate_digest,
                       "the frozen horizontal generator family is literally empty"),
            PremiseRow("all-Egeom-occurrences", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE, negative.invariant.certificate_digest,
                       "the detector pair is preserved by every whole-sphere structural occurrence"),
            PremiseRow("finite-path-induction", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE, negative.invariant.certificate_digest,
                       "preservation composes over arbitrary finite typed paths"),
            PremiseRow("equal-Phi-separating-pair", PremiseStatus.ESTABLISHED,
                       PremiseRole.DECISIVE,
                       negative.decisive_witness.certificate_digest,
                       "K0 and G(empty) have Phi=0 and different preserved profiles"),
            PremiseRow("all-n-cancellation-family", PremiseStatus.SUPPORTING,
                       PremiseRole.SUPPORTING,
                       negative.supporting_counterfamily.certificate_digest,
                       "the zero-Phi fibre has infinitely many frozen-M_total components"),
            PremiseRow("all-finite-locality-diagonal", PremiseStatus.UNAVAILABLE,
                       PremiseRole.OUT_OF_SCOPE, None,
                       "no b-indexed maximum-support diagonal theorem is supplied"),
            PremiseRow("pack-erase-coextensive-coverage", PremiseStatus.UNAVAILABLE,
                       PremiseRole.OUT_OF_SCOPE, None,
                       "Work-80 comparison maps cover only the canonical-cone domain"),
            PremiseRow("inherited-path-transport-reflection", PremiseStatus.UNAVAILABLE,
                       PremiseRole.OUT_OF_SCOPE, None,
                       "neither inherited path transport nor reflection is proved"),
        )
        return (
            self.rows == expected
            and len({row.identifier for row in self.rows}) == len(self.rows)
            and comparison.coextensive_claim is False
            and self.matrix_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class GeometricKernelClassification:
    source_binding: Work87SourceBinding
    scope: FixedPresentationScope
    decision: VerdictDecision
    pack_erase: PackEraseComparisonCertificate
    inherited_connectivity: InheritedConnectivityRecord
    premise_matrix: PremiseMatrix
    no_additional_connectivity_claim: bool
    no_coherence_claim: bool
    no_path_complexity_claim: bool
    classification_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work88-geometric-kernel-classification-v1",
            self.source_binding.binding_digest,
            self.scope.scope_digest,
            self.decision.decision_digest,
            self.pack_erase.comparison_digest,
            self.inherited_connectivity.record_digest,
            self.premise_matrix.matrix_digest,
            self.no_additional_connectivity_claim,
            self.no_coherence_claim,
            self.no_path_complexity_claim,
        )

    def verifies(self) -> bool:
        negative = self.decision.negative_for_m_total
        return (
            type(negative) is NegativeMTotalPayload
            and self.source_binding.verifies(
                negative.invariant,
                negative.decisive_witness,
                negative.supporting_counterfamily,
            )
            and self.scope.verifies()
            and self.scope.presentation_digest
            == self.source_binding.final_presentation_digest
            and self.decision.verifies()
            and self.pack_erase.verifies(negative.decisive_witness)
            and self.inherited_connectivity.verifies(self.pack_erase)
            and self.premise_matrix.verifies(
                self.source_binding, negative, self.pack_erase
            )
            and type(self.no_additional_connectivity_claim) is bool
            and self.no_additional_connectivity_claim is True
            and type(self.no_coherence_claim) is bool
            and self.no_coherence_claim is True
            and type(self.no_path_complexity_claim) is bool
            and self.no_path_complexity_claim is True
            and self.classification_digest == _sha256(self.canonical_payload)
        )


def _seal(record_type, provisional, digest_field: str, payload: object):
    values = {
        field: getattr(provisional, field)
        for field in provisional.__dataclass_fields__
    }
    values[digest_field] = _sha256(payload)
    return record_type(**values)


@lru_cache(maxsize=1)
def build_geometric_kernel_classification() -> GeometricKernelClassification:
    invariant = fixed_presentation_invariant()
    witness = k0_g0_separation()
    family = parametric_cancellation_certificate()

    source_provisional = Work87SourceBinding(
        FROZEN_WORK87_SOURCE_SHA256,
        REQUIRED_WORK87_EXPORTS,
        FROZEN_WORK85_TOTAL_DIGEST,
        invariant.certificate_digest,
        witness.certificate_digest,
        family.certificate_digest,
        "",
    )
    source = _seal(
        Work87SourceBinding, source_provisional, "binding_digest",
        source_provisional.canonical_payload,
    )

    scope_provisional = FixedPresentationScope(
        "Work-79 GBall objects with Work-87 replayable CertifiedGBallObject carriers",
        "Work-79 bounded-support schemas with identity whiskering and no context generators",
        FROZEN_WORK85_TOTAL_DIGEST,
        FROZEN_VERTICAL_IDS,
        (),
        FROZEN_STRUCTURAL_IDS,
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
        True,
        True,
        "there exist certified equal-Phi endpoints with no frozen-M_total path",
        False,
        False,
        "",
    )
    scope = _seal(
        FixedPresentationScope, scope_provisional, "scope_digest",
        scope_provisional.canonical_payload,
    )

    negative_provisional = NegativeMTotalPayload(
        invariant,
        witness,
        family,
        True,
        True,
        True,
        True,
        False,
        False,
        None,
        None,
        "",
    )
    negative = _seal(
        NegativeMTotalPayload, negative_provisional, "payload_digest",
        negative_provisional.canonical_payload,
    )

    union_provisional = BranchUnionCertificate(
        tuple(GeometricKernelVerdict),
        GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL,
        (False, True, False),
        1,
        "",
    )
    branch_union = _seal(
        BranchUnionCertificate, union_provisional, "union_digest",
        union_provisional.canonical_payload,
    )
    decision_provisional = VerdictDecision(
        GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL,
        None,
        negative,
        None,
        branch_union,
        LEDGER_IDENTIFIER,
        "the exact frozen Work-85 M_total does not generate every equal-Phi pair in the Work-79 certified arithmetic-macroball class",
        "",
    )
    decision = _seal(
        VerdictDecision, decision_provisional, "decision_digest",
        decision_provisional.canonical_payload,
    )

    pack_provisional = PackEraseComparisonCertificate(
        am.PACK_ERASE_COVERAGE,
        am.PACK_ERASE_COVERAGE.exact_domain,
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        "",
    )
    pack_erase = _seal(
        PackEraseComparisonCertificate, pack_provisional, "comparison_digest",
        pack_provisional.canonical_payload,
    )
    inherited_provisional = InheritedConnectivityRecord(
        INHERITED_IDENTIFIER,
        InheritedConnectivityStatus.OPEN,
        (
            "arbitrary Section-1 object coverage by the Work-80 macroball syntax",
            "path transport from inherited moves to frozen macroball moves",
            "path reflection from frozen macroball moves to inherited moves",
        ),
        False,
        False,
        "",
    )
    inherited = _seal(
        InheritedConnectivityRecord, inherited_provisional, "record_digest",
        inherited_provisional.canonical_payload,
    )

    rows = (
        PremiseRow("final-frozen-presentation", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, source.binding_digest,
                   "the exact final Work-85 digest and complete step grammar are bound"),
        PremiseRow("certified-K0-Gempty-endpoints", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, witness.certificate_digest,
                   "both endpoint inhabitants and carrier adapters replay independently"),
        PremiseRow("all-Mv-occurrences", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, invariant.certificate_digest,
                   "the detector pair is preserved by every typed vertical occurrence"),
        PremiseRow("empty-Mh-family", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, invariant.certificate_digest,
                   "the frozen horizontal generator family is literally empty"),
        PremiseRow("all-Egeom-occurrences", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, invariant.certificate_digest,
                   "the detector pair is preserved by every whole-sphere structural occurrence"),
        PremiseRow("finite-path-induction", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, invariant.certificate_digest,
                   "preservation composes over arbitrary finite typed paths"),
        PremiseRow("equal-Phi-separating-pair", PremiseStatus.ESTABLISHED,
                   PremiseRole.DECISIVE, witness.certificate_digest,
                   "K0 and G(empty) have Phi=0 and different preserved profiles"),
        PremiseRow("all-n-cancellation-family", PremiseStatus.SUPPORTING,
                   PremiseRole.SUPPORTING, family.certificate_digest,
                   "the zero-Phi fibre has infinitely many frozen-M_total components"),
        PremiseRow("all-finite-locality-diagonal", PremiseStatus.UNAVAILABLE,
                   PremiseRole.OUT_OF_SCOPE, None,
                   "no b-indexed maximum-support diagonal theorem is supplied"),
        PremiseRow("pack-erase-coextensive-coverage", PremiseStatus.UNAVAILABLE,
                   PremiseRole.OUT_OF_SCOPE, None,
                   "Work-80 comparison maps cover only the canonical-cone domain"),
        PremiseRow("inherited-path-transport-reflection", PremiseStatus.UNAVAILABLE,
                   PremiseRole.OUT_OF_SCOPE, None,
                   "neither inherited path transport nor reflection is proved"),
    )
    matrix_provisional = PremiseMatrix(rows, "")
    matrix = _seal(
        PremiseMatrix, matrix_provisional, "matrix_digest",
        matrix_provisional.canonical_payload,
    )

    provisional = GeometricKernelClassification(
        source,
        scope,
        decision,
        pack_erase,
        inherited,
        matrix,
        True,
        True,
        True,
        "",
    )
    result = _seal(
        GeometricKernelClassification, provisional, "classification_digest",
        provisional.canonical_payload,
    )
    if not result.verifies():
        raise AssertionError("the exact Work-88 classification failed replay")
    return result

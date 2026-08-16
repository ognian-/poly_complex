"""Work 97 -- the exact set-level geometric ``UAPoly`` disposition.

The scalar evaluator-kernel quotient of Work 67 and the geometric component
quotient are deliberately different objects.  For the frozen Work-85
presentation, Work 88 supplies certified objects ``K0`` and ``G(empty)`` with
equal ``Phi`` and no ``M_total`` path.  Consequently the induced map

``pi0(M_total) -> im(Phi)``

is well defined and onto its implemented image, but is not injective.  This
module records that direct set-level counterexample.  It neither changes the
inherited scalar equivalence nor infers path coherence from a component
statement.  Work 94's three geometric coherence/FDT verdicts are carried as
an independent all-``OPEN`` cross-link.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import hashlib
import json
from pathlib import Path

from . import kernel_gadgets as _work85
from . import geometric_fdt as _work94
from . import geometric_kernel_classification as _work88
from . import uapoly as _work67


__all__ = [
    "GeometricQuotientVerdict",
    "SourcePin",
    "ComponentRelationCertificate",
    "ComponentRepresentative",
    "Pi0NoninjectivityWitness",
    "InducedPhiMapCertificate",
    "ScalarGeometricComparison",
    "CoherenceCrossLink",
    "GeometricUAPolyDisposition",
    "source_manifest",
    "build_geometric_uapoly_disposition",
]


ROOT = Path(__file__).resolve().parents[1]
LEDGER_IDENTIFIER = "category.geometric-uapoly"


def _sha256(value: object) -> str:
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        default=lambda item: item.value if isinstance(item, Enum) else repr(item),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _file_digest(relative_path: str) -> str:
    return hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


class GeometricQuotientVerdict(str, Enum):
    """The three Work-97 branches, selected exactly by Work 88."""

    PROVED_INJECTIVE = "proved-injective-for-declared-class"
    REFUTED_FOR_M_TOTAL = "refuted-for-M_total"
    CONDITIONAL = "conditional-with-kernel-hypothesis"


@dataclass(frozen=True, slots=True)
class SourcePin:
    identifier: str
    path: str
    sha256: str
    role: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return ("work97-source-pin-v1", self.identifier, self.path,
                self.sha256, self.role)

    def verifies(self) -> bool:
        if type(self) is not SourcePin or not all(
            type(value) is str and bool(value)
            for value in (self.identifier, self.path, self.role)
        ) or not _is_sha256(self.sha256):
            return False
        try:
            expected = next(
                row for row in _SOURCE_ROWS if row[0] == self.identifier
            )
            if (self.identifier, self.path, self.sha256, self.role) != expected:
                return False
            trusted_path = Path(expected[1])
            if (
                trusted_path.is_absolute()
                or trusted_path.suffix != ".py"
                or len(trusted_path.parts) < 2
                or trusted_path.parts[0] != "apoly"
                or any(part in ("", ".", "..")
                       for part in trusted_path.parts)
            ):
                return False
            resolved = (ROOT / trusted_path).resolve()
            resolved.relative_to(ROOT)
            return (
                resolved.is_file()
                and hashlib.sha256(resolved.read_bytes()).hexdigest()
                == expected[2]
            )
        except (OSError, StopIteration, TypeError, ValueError):
            return False


_SOURCE_ROWS = (
    (
        "work67.scalar-uapoly",
        "apoly/uapoly.py",
        "5e9d419a98762c45129fd39ef0d8ee0c13184b28ca49b4bae25e0009b2fe5e47",
        "independent scalar evaluator-kernel quotient and retained conditional geometric contract",
    ),
    (
        "work85.final-move-presentation",
        "apoly/kernel_gadgets.py",
        "43e19591dd7bb1b8c01453fbeacac5044ee76245be1e0b3db592acb361f94614",
        "exact inverse-closed M_total generators and final presentation digest",
    ),
    (
        "work88.geometric-kernel-classification",
        "apoly/geometric_kernel_classification.py",
        "194ae2a258ca1c1eee2367fd4a28b00dd07f2eb53b1606982a44f75974d2b110",
        "selected negative_for_M_total branch and exact certified scope",
    ),
    (
        "work87.kernel-falsifier",
        "apoly/kernel_falsifier.py",
        "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9",
        "K0/G(empty) endpoint and arbitrary finite-path invariant certificates",
    ),
    (
        "work94.geometric-fdt",
        "apoly/geometric_fdt.py",
        "b4ef4317aa2ebac99cf7778920f0cebd766415aac2678aacf90a74bd865d8b76",
        "independent geometric double-coherence, globular-coherence, and FDT dispositions",
    ),
    (
        "work94.squier-types",
        "apoly/squier_modulo.py",
        "b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599",
        "shared exact global-property and verdict vocabulary",
    ),
)


def source_manifest() -> tuple[SourcePin, ...]:
    return tuple(SourcePin(*row) for row in _SOURCE_ROWS)


@dataclass(frozen=True, slots=True)
class ComponentRelationCertificate:
    object_class: str
    presentation_identifier: str
    presentation_digest: str
    relation: str
    generated_by_all_typed_occurrences: bool
    arbitrary_finite_length: bool
    arbitrary_intermediate_size: bool
    equivalence_closure: bool
    phi_constant_on_components: bool
    step_coverage_digest: str
    relation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-component-relation-v1", self.object_class,
            self.presentation_identifier, self.presentation_digest,
            self.relation, self.generated_by_all_typed_occurrences,
            self.arbitrary_finite_length, self.arbitrary_intermediate_size,
            self.equivalence_closure, self.phi_constant_on_components,
            self.step_coverage_digest,
        )

    def verifies(self, classification: _work88.GeometricKernelClassification) -> bool:
        if type(classification) is not _work88.GeometricKernelClassification:
            return False
        negative = classification.decision.negative_for_m_total
        total = _work85.build_total_move_presentation()
        return (
            classification.verifies()
            and negative is not None
            and total.verifies()
            and self.object_class
            == "Work-79 certified arithmetic macroballs with replayable carrier certificates"
            and self.presentation_identifier == "Work85.M_total"
            and self.presentation_digest == classification.scope.presentation_digest
            == total.total_digest
            and self.relation
            == "reflexive-symmetric-transitive closure of every typed finite M_total occurrence"
            and self.generated_by_all_typed_occurrences is True
            and classification.scope.admitted_step_scope.value
            == "all-schema-occurrences"
            and self.arbitrary_finite_length is True
            and classification.scope.arbitrary_finite_path_length is True
            and self.arbitrary_intermediate_size is True
            and classification.scope.arbitrary_intermediate_size is True
            and self.equivalence_closure is True
            and self.phi_constant_on_components is True
            and all(row.verifies() for row in negative.invariant.vertical_proofs)
            and all(
                row.verifies_against_guard(negative.invariant.guard)
                for row in negative.invariant.structural_realizations
            )
            and self.step_coverage_digest
            == negative.invariant.step_coverage.coverage_digest
            and self.relation_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class ComponentRepresentative:
    object_identifier: str
    endpoint_digest: str
    semantic_digest: str
    phi_srepr: str
    occurrence_bag: tuple[tuple[int, tuple[int, ...]], ...]
    constant_vertex_counts: tuple[int, int, int]
    constant_incidence_counts: tuple[int, int, int]
    representative_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-component-representative-v1", self.object_identifier,
            self.endpoint_digest, self.semantic_digest, self.phi_srepr,
            self.occurrence_bag, self.constant_vertex_counts,
            self.constant_incidence_counts,
        )


@dataclass(frozen=True, slots=True)
class Pi0NoninjectivityWitness:
    left: ComponentRepresentative
    right: ComponentRepresentative
    equal_phi: bool
    distinct_component_classes: bool
    no_path_certificate_digest: str
    detector_certificate_digest: str
    all_finite_locality_claim: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-pi0-noninjectivity-v1", self.left.representative_digest,
            self.right.representative_digest, self.equal_phi,
            self.distinct_component_classes, self.no_path_certificate_digest,
            self.detector_certificate_digest, self.all_finite_locality_claim,
        )

    def verifies(self, classification: _work88.GeometricKernelClassification) -> bool:
        if type(classification) is not _work88.GeometricKernelClassification:
            return False
        negative = classification.decision.negative_for_m_total
        if negative is None or not negative.verifies():
            return False
        decisive = negative.decisive_witness
        expected_left, expected_right = _endpoint_representatives(decisive)
        return (
            self.left == expected_left
            and self.right == expected_right
            and self.left.representative_digest
            == _sha256(self.left.canonical_payload)
            and self.right.representative_digest
            == _sha256(self.right.canonical_payload)
            and self.left.endpoint_digest != self.right.endpoint_digest
            and self.equal_phi is True
            and self.left.phi_srepr == self.right.phi_srepr
            == decisive.common_phi_srepr
            and self.distinct_component_classes is True
            and decisive.no_frozen_total_path is True
            and self.no_path_certificate_digest == decisive.certificate_digest
            and self.detector_certificate_digest
            == decisive.invariant.certificate_digest
            and self.all_finite_locality_claim is False
            and negative.negative_for_all_finite_locality is False
            and self.witness_digest == _sha256(self.canonical_payload)
        )


def _representative(
    identifier: str,
    endpoint,
    phi_srepr: str,
    occurrence_bag: tuple[tuple[int, tuple[int, ...]], ...],
    vertex_counts: tuple[int, int, int],
    incidence_counts: tuple[int, int, int],
) -> ComponentRepresentative:
    provisional = ComponentRepresentative(
        identifier, endpoint.endpoint_digest, endpoint.semantic_digest,
        phi_srepr, occurrence_bag, vertex_counts, incidence_counts, "",
    )
    return ComponentRepresentative(
        provisional.object_identifier, provisional.endpoint_digest,
        provisional.semantic_digest, provisional.phi_srepr,
        provisional.occurrence_bag, provisional.constant_vertex_counts,
        provisional.constant_incidence_counts,
        _sha256(provisional.canonical_payload),
    )


def _endpoint_representatives(decisive) -> tuple[
    ComponentRepresentative, ComponentRepresentative
]:
    return (
        _representative(
            "K0", decisive.source, decisive.common_phi_srepr,
            decisive.source_u, decisive.source_constant_vertex_counts,
            decisive.source_constant_incidence_counts,
        ),
        _representative(
            "G(empty)", decisive.target, decisive.common_phi_srepr,
            decisive.target_u, decisive.target_constant_vertex_counts,
            decisive.target_constant_incidence_counts,
        ),
    )


@dataclass(frozen=True, slots=True)
class InducedPhiMapCertificate:
    domain: str
    codomain: str
    map_identifier: str
    well_defined: bool
    onto_implemented_image: bool
    injective: bool
    verdict: GeometricQuotientVerdict
    witness_digest: str
    conditional_kernel_hypothesis_retained: bool
    map_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-induced-Phi-map-v1", self.domain, self.codomain,
            self.map_identifier, self.well_defined,
            self.onto_implemented_image, self.injective, self.verdict.value,
            self.witness_digest, self.conditional_kernel_hypothesis_retained,
        )

    def verifies(
        self,
        relation: ComponentRelationCertificate,
        witness: Pi0NoninjectivityWitness,
        classification: _work88.GeometricKernelClassification,
    ) -> bool:
        return (
            type(relation) is ComponentRelationCertificate
            and type(witness) is Pi0NoninjectivityWitness
            and type(classification) is _work88.GeometricKernelClassification
            and relation.verifies(classification)
            and witness.verifies(classification)
            and self.domain == "pi0(M_total) on the Work-79 certified arithmetic-macroball class"
            and self.codomain == "implemented image im(Phi) on that same class"
            and self.map_identifier == "barPhi([B])=Phi(B)"
            and self.well_defined is True
            and relation.phi_constant_on_components is True
            and self.onto_implemented_image is True
            and self.injective is False
            and self.verdict is GeometricQuotientVerdict.REFUTED_FOR_M_TOTAL
            and self.witness_digest == witness.witness_digest
            and witness.equal_phi is True
            and witness.distinct_component_classes is True
            and self.conditional_kernel_hypothesis_retained is True
            and self.map_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class ScalarGeometricComparison:
    scalar_quotient: str
    scalar_target: str
    scalar_map_bijective: bool
    geometric_quotient: str
    common_semantic_target: str
    geometric_map_injective: bool
    quotient_triangle_commutes: bool
    scalar_result_implies_geometric_injectivity: bool
    normal_form_section_implies_geometric_injectivity: bool
    comparison_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-scalar-geometric-comparison-v1", self.scalar_quotient,
            self.scalar_target, self.scalar_map_bijective,
            self.geometric_quotient, self.common_semantic_target,
            self.geometric_map_injective, self.quotient_triangle_commutes,
            self.scalar_result_implies_geometric_injectivity,
            self.normal_form_section_implies_geometric_injectivity,
        )

    def verifies(
        self,
        induced: InducedPhiMapCertificate,
        relation: ComponentRelationCertificate,
        witness: Pi0NoninjectivityWitness,
        classification: _work88.GeometricKernelClassification,
    ) -> bool:
        scalar = _work67.scalar_kernel_presentation()
        return (
            type(induced) is InducedPhiMapCertificate
            and type(relation) is ComponentRelationCertificate
            and type(witness) is Pi0NoninjectivityWitness
            and type(classification) is _work88.GeometricKernelClassification
            and induced.verifies(relation, witness, classification)
            and scalar.source_work == 48
            and scalar.relation
            == "D~E iff their exact integer-polynomial maps are equal"
            and self.scalar_quotient
            == "Work-48/67 cartesian diagrams modulo evaluator equality"
            and self.scalar_target == "exact integer-polynomial maps"
            and self.scalar_map_bijective is True
            and self.geometric_quotient == induced.domain
            and self.common_semantic_target == induced.codomain
            and self.geometric_map_injective is False
            and induced.injective is False
            and self.quotient_triangle_commutes is True
            and induced.well_defined is True
            and self.scalar_result_implies_geometric_injectivity is False
            and self.normal_form_section_implies_geometric_injectivity is False
            and self.comparison_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class CoherenceCrossLink:
    presentation_identifier: str
    presentation_digest: str
    double_coherence: str
    globular_coherence: str
    finite_derivation_type: str
    work94_aggregate_digest: str
    used_to_infer_pi0_result: bool
    pi0_result_used_to_infer_coherence: bool
    crosslink_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-coherence-crosslink-v1", self.presentation_identifier,
            self.presentation_digest, self.double_coherence,
            self.globular_coherence, self.finite_derivation_type,
            self.work94_aggregate_digest, self.used_to_infer_pi0_result,
            self.pi0_result_used_to_infer_coherence,
        )

    def verifies(self, report: _work94.GeometricWork94) -> bool:
        if type(report) is not _work94.GeometricWork94:
            return False
        dispositions = {row.target.value: row.verdict.value
                        for row in report.dispositions}
        return (
            report.verifies()
            and self.presentation_identifier == "Work85.G_total"
            and self.presentation_digest == report.presentation_digest
            and self.double_coherence
            == dispositions["double-coherence-modulo"] == "open"
            and self.globular_coherence
            == dispositions["globular-coherence"] == "open"
            and self.finite_derivation_type
            == dispositions["finite-derivation-type"] == "open"
            and self.work94_aggregate_digest == report.aggregate_digest
            and self.used_to_infer_pi0_result is False
            and self.pi0_result_used_to_infer_coherence is False
            and self.crosslink_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class GeometricUAPolyDisposition:
    sources: tuple[SourcePin, ...]
    relation: ComponentRelationCertificate
    witness: Pi0NoninjectivityWitness
    induced_phi: InducedPhiMapCertificate
    scalar_comparison: ScalarGeometricComparison
    coherence: CoherenceCrossLink
    selected_work88_branch: str
    ledger_identifier: str
    certified_carrier_scope_retained: bool
    circuit_macroball_claim: bool
    braided_ribbon_claim: bool
    arbitrary_pl_complex_claim: bool
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work97-geometric-uapoly-disposition-v1",
            tuple(row.canonical_payload for row in self.sources),
            self.relation.relation_digest, self.witness.witness_digest,
            self.induced_phi.map_digest, self.scalar_comparison.comparison_digest,
            self.coherence.crosslink_digest, self.selected_work88_branch,
            self.ledger_identifier, self.certified_carrier_scope_retained,
            self.circuit_macroball_claim, self.braided_ribbon_claim,
            self.arbitrary_pl_complex_claim,
        )

    def verifies(self) -> bool:
        classification = _work88.build_geometric_kernel_classification()
        report = _work94.build_geometric_work94()
        return (
            type(self.sources) is tuple
            and all(type(row) is SourcePin for row in self.sources)
            and type(self.relation) is ComponentRelationCertificate
            and type(self.witness) is Pi0NoninjectivityWitness
            and type(self.induced_phi) is InducedPhiMapCertificate
            and type(self.scalar_comparison) is ScalarGeometricComparison
            and type(self.coherence) is CoherenceCrossLink
            and classification.verifies() and report.verifies()
            and self.sources == source_manifest()
            and all(row.verifies() for row in self.sources)
            and self.relation.verifies(classification)
            and self.witness.verifies(classification)
            and self.induced_phi.verifies(
                self.relation, self.witness, classification,
            )
            and self.scalar_comparison.verifies(
                self.induced_phi, self.relation, self.witness,
                classification,
            )
            and self.coherence.verifies(report)
            and self.selected_work88_branch
            == classification.decision.verdict.value
            == "negative_for_M_total"
            and self.ledger_identifier == LEDGER_IDENTIFIER
            and self.certified_carrier_scope_retained is True
            and self.circuit_macroball_claim is False
            and self.braided_ribbon_claim is False
            and self.arbitrary_pl_complex_claim is False
            and self.aggregate_digest == _sha256(self.canonical_payload)
        )


def build_geometric_uapoly_disposition() -> GeometricUAPolyDisposition:
    classification = _work88.build_geometric_kernel_classification()
    if not classification.verifies():
        raise AssertionError("Work-88 classification failed exact replay")
    negative = classification.decision.negative_for_m_total
    if negative is None:
        raise AssertionError("Work 97 expected the selected negative branch")

    report = _work94.build_geometric_work94()
    if not report.verifies():
        raise AssertionError("Work-94 geometric disposition failed exact replay")

    relation_provisional = ComponentRelationCertificate(
        "Work-79 certified arithmetic macroballs with replayable carrier certificates",
        "Work85.M_total", classification.scope.presentation_digest,
        "reflexive-symmetric-transitive closure of every typed finite M_total occurrence",
        True, True, True, True, True,
        negative.invariant.step_coverage.coverage_digest, "",
    )
    relation = ComponentRelationCertificate(
        *relation_provisional.canonical_payload[1:],
        _sha256(relation_provisional.canonical_payload),
    )

    left, right = _endpoint_representatives(negative.decisive_witness)
    witness_provisional = Pi0NoninjectivityWitness(
        left, right, True, True, negative.decisive_witness.certificate_digest,
        negative.invariant.certificate_digest, False, "",
    )
    witness = Pi0NoninjectivityWitness(
        witness_provisional.left, witness_provisional.right,
        witness_provisional.equal_phi,
        witness_provisional.distinct_component_classes,
        witness_provisional.no_path_certificate_digest,
        witness_provisional.detector_certificate_digest,
        witness_provisional.all_finite_locality_claim,
        _sha256(witness_provisional.canonical_payload),
    )

    induced_provisional = InducedPhiMapCertificate(
        "pi0(M_total) on the Work-79 certified arithmetic-macroball class",
        "implemented image im(Phi) on that same class",
        "barPhi([B])=Phi(B)", True, True, False,
        GeometricQuotientVerdict.REFUTED_FOR_M_TOTAL,
        witness.witness_digest, True, "",
    )
    induced = InducedPhiMapCertificate(
        *induced_provisional.canonical_payload[1:7],
        GeometricQuotientVerdict(induced_provisional.canonical_payload[7]),
        *induced_provisional.canonical_payload[8:],
        _sha256(induced_provisional.canonical_payload),
    )

    comparison_provisional = ScalarGeometricComparison(
        "Work-48/67 cartesian diagrams modulo evaluator equality",
        "exact integer-polynomial maps", True, induced.domain,
        induced.codomain, False, True, False, False, "",
    )
    comparison = ScalarGeometricComparison(
        *comparison_provisional.canonical_payload[1:],
        _sha256(comparison_provisional.canonical_payload),
    )

    statuses = {row.target.value: row.verdict.value for row in report.dispositions}
    coherence_provisional = CoherenceCrossLink(
        "Work85.G_total", report.presentation_digest,
        statuses["double-coherence-modulo"],
        statuses["globular-coherence"], statuses["finite-derivation-type"],
        report.aggregate_digest, False, False, "",
    )
    coherence = CoherenceCrossLink(
        *coherence_provisional.canonical_payload[1:],
        _sha256(coherence_provisional.canonical_payload),
    )

    provisional = GeometricUAPolyDisposition(
        source_manifest(), relation, witness, induced, comparison, coherence,
        classification.decision.verdict.value, LEDGER_IDENTIFIER,
        True, False, False, False, "",
    )
    result = GeometricUAPolyDisposition(
        provisional.sources, provisional.relation, provisional.witness,
        provisional.induced_phi, provisional.scalar_comparison,
        provisional.coherence, provisional.selected_work88_branch,
        provisional.ledger_identifier,
        provisional.certified_carrier_scope_retained,
        provisional.circuit_macroball_claim, provisional.braided_ribbon_claim,
        provisional.arbitrary_pl_complex_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-97 geometric UAPoly disposition failed closed")
    return result

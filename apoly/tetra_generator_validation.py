"""Independent atomic validation for the Work-99 generators (Work 100).

Each of the sixteen reversible ground generators receives two separate
certificates:

* a face-by-face semantic certificate proving exact ``Phi`` preservation;
* a certified-carrier identity lift proving that the underlying oriented
  integer carrier is unchanged while exactly one semantic decoration changes.

The implementation rebuilds every endpoint from its bit word.  It does not
infer soundness from membership in the Work-99 universe and it does not yet
perform the candidate-presentation connectivity search assigned to Work 101.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import post_audit4_contracts as pc
from .proof_recognition import CarrierSnapshot, MacroballSnapshot


__all__ = [
    "WORK99_CONTRACT_DIGEST",
    "WORK99_SOURCE_SHA256",
    "SemanticValidationStatus",
    "CarrierValidationStatus",
    "FacePhiAudit",
    "PhiPreservationCertificate",
    "CertifiedCarrierIdentityLift",
    "GeneratorValidationDisposition",
    "AtomicGeneratorValidationReport",
    "certify_phi_preservation",
    "certify_carrier_identity_lift",
    "build_atomic_generator_validation",
]


WORK99_CONTRACT_DIGEST = (
    "a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3"
)
WORK99_SOURCE_SHA256 = (
    "4782cd92a45b97b81b57412a8e0d217f717546397d00762f54c9f2906e4478f4"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("post_audit4_contracts.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _generator_digest(generator: pc.GroundHorizontalGenerator) -> str:
    return _sha256(generator.canonical_payload)


def _factor_token(bit: int) -> str:
    if type(bit) is not int or bit not in (0, 1):
        raise TypeError("a semantic factor bit is the exact integer zero or one")
    return str(bit)


def _face_product(bits: tuple[int, ...], cycle: tuple[int, ...]) -> sp.Expr:
    result: sp.Expr = sp.Integer(1)
    for vertex in cycle:
        result *= sp.Integer(bits[vertex])
    return sp.expand(result)


def _generator_lookup(
    identifier: str,
) -> pc.GroundHorizontalGenerator | None:
    universe = pc.build_candidate_universe()
    return next((row for row in universe.generators if row.identifier == identifier), None)


class SemanticValidationStatus(str, Enum):
    PROVED_EXACT_FACEWISE = "proved-exact-facewise"


class CarrierValidationStatus(str, Enum):
    PROVED_CERTIFIED_IDENTITY_LIFT = "proved-certified-identity-lift"


@dataclass(frozen=True, order=True)
class FacePhiAudit:
    face_identifier: int
    cycle: tuple[int, int, int]
    source_factors: tuple[str, str, str]
    target_factors: tuple[str, str, str]
    source_product_srepr: str
    target_product_srepr: str
    changed_vertex_incident: bool
    shield_zero_vertices: tuple[int, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.face_identifier,
            self.cycle,
            self.source_factors,
            self.target_factors,
            self.source_product_srepr,
            self.target_product_srepr,
            self.changed_vertex_incident,
            self.shield_zero_vertices,
        )

    def verifies(self, generator: pc.GroundHorizontalGenerator) -> bool:
        if type(generator) is not pc.GroundHorizontalGenerator or not generator.verifies():
            return False
        if type(self.face_identifier) is not int or not 0 <= self.face_identifier < 4:
            return False
        expected_cycle = pc.TETRA_FACES[self.face_identifier]
        source = generator.lower_bits
        target = generator.upper_bits
        changed = generator.changed_vertex
        incident = changed in expected_cycle
        shields = tuple(
            vertex
            for vertex in expected_cycle
            if vertex != changed and source[vertex] == target[vertex] == 0
        )
        source_product = _face_product(source, expected_cycle)
        target_product = _face_product(target, expected_cycle)
        return (
            self.cycle == expected_cycle
            and self.source_factors
            == tuple(_factor_token(source[vertex]) for vertex in expected_cycle)
            and self.target_factors
            == tuple(_factor_token(target[vertex]) for vertex in expected_cycle)
            and self.source_product_srepr == sp.srepr(source_product)
            and self.target_product_srepr == sp.srepr(target_product)
            and self.source_product_srepr == self.target_product_srepr == "Integer(0)"
            and self.changed_vertex_incident is incident
            and self.shield_zero_vertices == shields
            and (not incident or bool(shields))
        )


def _build_face_audit(
    generator: pc.GroundHorizontalGenerator,
    face_identifier: int,
) -> FacePhiAudit:
    cycle = pc.TETRA_FACES[face_identifier]
    source = generator.lower_bits
    target = generator.upper_bits
    changed = generator.changed_vertex
    result = FacePhiAudit(
        face_identifier,
        cycle,
        tuple(_factor_token(source[vertex]) for vertex in cycle),
        tuple(_factor_token(target[vertex]) for vertex in cycle),
        sp.srepr(_face_product(source, cycle)),
        sp.srepr(_face_product(target, cycle)),
        changed in cycle,
        tuple(
            vertex
            for vertex in cycle
            if vertex != changed and source[vertex] == target[vertex] == 0
        ),
    )
    if not result.verifies(generator):
        raise AssertionError("a facewise Phi audit failed exact replay")
    return result


@dataclass(frozen=True)
class PhiPreservationCertificate:
    generator_identifier: str
    generator_digest: str
    source_state_identifier: str
    target_state_identifier: str
    source_macroball: MacroballSnapshot
    target_macroball: MacroballSnapshot
    face_audits: tuple[FacePhiAudit, ...]
    source_phi_srepr: str
    target_phi_srepr: str
    defect_srepr: str
    forward_facewise_equal: bool
    reverse_facewise_equal: bool
    status: SemanticValidationStatus
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work100-Phi-preservation-v1",
            self.generator_identifier,
            self.generator_digest,
            self.source_state_identifier,
            self.target_state_identifier,
            self.source_macroball.digest,
            self.target_macroball.digest,
            tuple(row.canonical_payload for row in self.face_audits),
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.defect_srepr,
            self.forward_facewise_equal,
            self.reverse_facewise_equal,
            self.status.value,
        )

    def verifies(self) -> bool:
        generator = _generator_lookup(self.generator_identifier)
        if generator is None:
            return False
        try:
            source = pc.tetra_macroball(generator.lower_bits)
            target = pc.tetra_macroball(generator.upper_bits)
            expected_rows = tuple(_build_face_audit(generator, index) for index in range(4))
            source_phi = sp.expand(am.phi_semantic(source))
            target_phi = sp.expand(am.phi_semantic(target))
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        facewise = all(
            row.source_product_srepr == row.target_product_srepr
            for row in expected_rows
        )
        return (
            generator.verifies()
            and self.generator_digest == _generator_digest(generator)
            and self.source_state_identifier == generator.lower_state_identifier
            and self.target_state_identifier == generator.upper_state_identifier
            and self.source_macroball == MacroballSnapshot.from_macroball(source)
            and self.target_macroball == MacroballSnapshot.from_macroball(target)
            and self.source_macroball.rebuild() == source
            and self.target_macroball.rebuild() == target
            and self.face_audits == expected_rows
            and all(row.verifies(generator) for row in self.face_audits)
            and sum(row.changed_vertex_incident for row in self.face_audits) == 3
            and self.source_phi_srepr == sp.srepr(source_phi) == "Integer(0)"
            and self.target_phi_srepr == sp.srepr(target_phi) == "Integer(0)"
            and self.defect_srepr == sp.srepr(sp.expand(source_phi - target_phi))
            == "Integer(0)"
            and self.forward_facewise_equal is facewise is True
            and self.reverse_facewise_equal is facewise is True
            and self.status is SemanticValidationStatus.PROVED_EXACT_FACEWISE
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def certify_phi_preservation(
    generator: pc.GroundHorizontalGenerator,
) -> PhiPreservationCertificate:
    if type(generator) is not pc.GroundHorizontalGenerator or not generator.verifies():
        raise TypeError("Phi certification needs one exact Work-99 generator")
    source = pc.tetra_macroball(generator.lower_bits)
    target = pc.tetra_macroball(generator.upper_bits)
    rows = tuple(_build_face_audit(generator, index) for index in range(4))
    source_phi = sp.expand(am.phi_semantic(source))
    target_phi = sp.expand(am.phi_semantic(target))
    provisional = PhiPreservationCertificate(
        generator.identifier,
        _generator_digest(generator),
        generator.lower_state_identifier,
        generator.upper_state_identifier,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        rows,
        sp.srepr(source_phi),
        sp.srepr(target_phi),
        sp.srepr(sp.expand(source_phi - target_phi)),
        all(row.source_product_srepr == row.target_product_srepr for row in rows),
        all(row.target_product_srepr == row.source_product_srepr for row in rows),
        SemanticValidationStatus.PROVED_EXACT_FACEWISE,
        "",
    )
    result = PhiPreservationCertificate(
        provisional.generator_identifier,
        provisional.generator_digest,
        provisional.source_state_identifier,
        provisional.target_state_identifier,
        provisional.source_macroball,
        provisional.target_macroball,
        provisional.face_audits,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.defect_srepr,
        provisional.forward_facewise_equal,
        provisional.reverse_facewise_equal,
        provisional.status,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-100 Phi certificate failed exact replay")
    return result


@lru_cache(maxsize=16)
def _certified_fibre(bits: tuple[int, int, int, int]) -> bf.CertifiedFibreCarrier:
    result = bf.canonical_fibre_carrier(pc.tetra_macroball(bits))
    if not result.verifies():
        raise AssertionError("a Work-100 endpoint fibre failed certification")
    return result


def _carrier_vertices(carrier: CarrierSnapshot) -> tuple[int, ...]:
    return tuple(sorted({vertex for tetrahedron in carrier.tetrahedra for vertex in tetrahedron}))


def _certified_ball_digest(carrier: bf.CertifiedFibreCarrier) -> str:
    ball = carrier.root_ball
    proof = ball.proof
    return _sha256((
        "work100-certified-root-ball-commitment-v1",
        ball.carrier.digest,
        ball.proof_kind,
        ball.locally_replayable,
        proof.macroball.digest,
        proof.abstract_digest,
        proof.oriented_integer_tetrahedra,
        proof.oriented_integer_boundary,
        proof.construction_theorem,
    ))


def _decoration_changes(
    source: bf.CertifiedFibreCarrier,
    target: bf.CertifiedFibreCarrier,
) -> tuple[int, ...]:
    before = {row[0]: row[1:] for row in source.current.decorations.semantic_labels}
    after = {row[0]: row[1:] for row in target.current.decorations.semantic_labels}
    if set(before) != set(after):
        raise ValueError("identity lift endpoints use different semantic boundary codes")
    return tuple(sorted(code for code in before if before[code] != after[code]))


@dataclass(frozen=True)
class CertifiedCarrierIdentityLift:
    generator_identifier: str
    generator_digest: str
    semantic_certificate_digest: str
    source: bf.CertifiedFibreCarrier
    target: bf.CertifiedFibreCarrier
    common_carrier: CarrierSnapshot
    common_carrier_digest: str
    identity_vertex_map: tuple[tuple[int, int], ...]
    common_oriented_tetrahedra: tuple[tuple[int, int, int, int], ...]
    common_boundary_chain: tuple[tuple[tuple[int, int, int], int], ...]
    changed_decoration_codes: tuple[int, ...]
    mesh_decorations_fixed: bool
    interior_decorations_fixed: bool
    forward_identity_replay: bool
    reverse_identity_replay: bool
    status: CarrierValidationStatus
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work100-certified-carrier-identity-lift-v1",
            self.generator_identifier,
            self.generator_digest,
            self.semantic_certificate_digest,
            self.source.base.digest,
            self.target.base.digest,
            self.source.current.digest,
            self.target.current.digest,
            _certified_ball_digest(self.source),
            _certified_ball_digest(self.target),
            self.common_carrier.digest,
            self.common_carrier_digest,
            self.identity_vertex_map,
            self.common_oriented_tetrahedra,
            self.common_boundary_chain,
            self.changed_decoration_codes,
            self.mesh_decorations_fixed,
            self.interior_decorations_fixed,
            self.forward_identity_replay,
            self.reverse_identity_replay,
            self.status.value,
        )

    def verifies(self, semantic: PhiPreservationCertificate | None = None) -> bool:
        generator = _generator_lookup(self.generator_identifier)
        if generator is None:
            return False
        if semantic is None:
            try:
                semantic = certify_phi_preservation(generator)
            except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
                return False
        try:
            source = _certified_fibre(generator.lower_bits)
            target = _certified_fibre(generator.upper_bits)
            vertices = _carrier_vertices(source.carrier)
            changes = _decoration_changes(source, target)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        common_identity = (
            source.carrier == target.carrier
            and source.current.oriented_tetrahedra == target.current.oriented_tetrahedra
            and source.current.boundary_chain == target.current.boundary_chain
        )
        return (
            generator.verifies()
            and semantic.verifies()
            and semantic.generator_identifier == generator.identifier
            and self.generator_digest == _generator_digest(generator)
            and self.semantic_certificate_digest == semantic.certificate_digest
            and self.source == source
            and self.target == target
            and self.source.verifies()
            and self.target.verifies()
            and self.source.steps == self.target.steps == ()
            and self.source.root_ball.verifies()
            and self.target.root_ball.verifies()
            and self.source.root_ball.carrier
            == self.target.root_ball.carrier
            == self.common_carrier
            and self.source.base.boundary_codes == self.target.base.boundary_codes
            and self.source.base.oriented_tau_chain == self.target.base.oriented_tau_chain
            and self.source.base.semantic_phi_srepr
            == self.target.base.semantic_phi_srepr
            == "Integer(0)"
            and self.common_carrier == source.carrier == target.carrier
            and self.common_carrier_digest
            == self.common_carrier.digest
            == source.carrier.digest
            == target.carrier.digest
            and self.identity_vertex_map == tuple((vertex, vertex) for vertex in vertices)
            and all(
                tuple(mapping[vertex] for vertex in tetrahedron) == tetrahedron
                for tetrahedron in source.carrier.tetrahedra
                for mapping in (dict(self.identity_vertex_map),)
            )
            and self.common_oriented_tetrahedra
            == source.current.oriented_tetrahedra
            == target.current.oriented_tetrahedra
            and self.common_boundary_chain
            == source.current.boundary_chain
            == target.current.boundary_chain
            and self.changed_decoration_codes == changes
            and len(changes) == 1
            and next(
                row.code for row in source.base.boundary_codes
                if row.sort == "semantic"
                and row.source_identifier == generator.changed_vertex
            ) in changes
            and self.mesh_decorations_fixed is True
            and source.current.decorations.mesh_policies
            == target.current.decorations.mesh_policies
            and self.interior_decorations_fixed is True
            and source.current.decorations.interior_policies
            == target.current.decorations.interior_policies
            and self.forward_identity_replay is common_identity is True
            and self.reverse_identity_replay is common_identity is True
            and self.status
            is CarrierValidationStatus.PROVED_CERTIFIED_IDENTITY_LIFT
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def certify_carrier_identity_lift(
    generator: pc.GroundHorizontalGenerator,
    semantic: PhiPreservationCertificate | None = None,
) -> CertifiedCarrierIdentityLift:
    if type(generator) is not pc.GroundHorizontalGenerator or not generator.verifies():
        raise TypeError("carrier certification needs one exact Work-99 generator")
    if semantic is None:
        semantic = certify_phi_preservation(generator)
    if type(semantic) is not PhiPreservationCertificate or not semantic.verifies():
        raise TypeError("carrier certification needs its exact semantic certificate")
    if semantic.generator_identifier != generator.identifier:
        raise ValueError("the semantic certificate names a different generator")
    source = _certified_fibre(generator.lower_bits)
    target = _certified_fibre(generator.upper_bits)
    common = source.carrier
    identity = tuple((vertex, vertex) for vertex in _carrier_vertices(common))
    changes = _decoration_changes(source, target)
    replay = (
        source.carrier == target.carrier
        and source.current.oriented_tetrahedra == target.current.oriented_tetrahedra
        and source.current.boundary_chain == target.current.boundary_chain
    )
    provisional = CertifiedCarrierIdentityLift(
        generator.identifier,
        _generator_digest(generator),
        semantic.certificate_digest,
        source,
        target,
        common,
        common.digest,
        identity,
        source.current.oriented_tetrahedra,
        source.current.boundary_chain,
        changes,
        source.current.decorations.mesh_policies
        == target.current.decorations.mesh_policies,
        source.current.decorations.interior_policies
        == target.current.decorations.interior_policies,
        replay,
        replay,
        CarrierValidationStatus.PROVED_CERTIFIED_IDENTITY_LIFT,
        "",
    )
    result = CertifiedCarrierIdentityLift(
        provisional.generator_identifier,
        provisional.generator_digest,
        provisional.semantic_certificate_digest,
        provisional.source,
        provisional.target,
        provisional.common_carrier,
        provisional.common_carrier_digest,
        provisional.identity_vertex_map,
        provisional.common_oriented_tetrahedra,
        provisional.common_boundary_chain,
        provisional.changed_decoration_codes,
        provisional.mesh_decorations_fixed,
        provisional.interior_decorations_fixed,
        provisional.forward_identity_replay,
        provisional.reverse_identity_replay,
        provisional.status,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(semantic):
        raise AssertionError("a Work-100 carrier identity lift failed exact replay")
    return result


@dataclass(frozen=True)
class GeneratorValidationDisposition:
    generator_identifier: str
    generator_digest: str
    semantic: PhiPreservationCertificate
    carrier: CertifiedCarrierIdentityLift
    semantic_status: SemanticValidationStatus
    carrier_status: CarrierValidationStatus
    accepted_for_work101: bool
    disposition_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.generator_identifier,
            self.generator_digest,
            self.semantic.certificate_digest,
            self.carrier.certificate_digest,
            self.semantic_status.value,
            self.carrier_status.value,
            self.accepted_for_work101,
        )

    def verifies(self, generator: pc.GroundHorizontalGenerator) -> bool:
        return (
            type(generator) is pc.GroundHorizontalGenerator
            and generator.verifies()
            and self.generator_identifier == generator.identifier
            and self.generator_digest == _generator_digest(generator)
            and self.semantic.verifies()
            and self.semantic.generator_identifier == generator.identifier
            and self.carrier.verifies(self.semantic)
            and self.carrier.generator_identifier == generator.identifier
            and self.semantic_status
            is self.semantic.status
            is SemanticValidationStatus.PROVED_EXACT_FACEWISE
            and self.carrier_status
            is self.carrier.status
            is CarrierValidationStatus.PROVED_CERTIFIED_IDENTITY_LIFT
            and self.accepted_for_work101 is True
            and self.disposition_digest == _sha256(self.canonical_payload)
        )


def _build_disposition(
    generator: pc.GroundHorizontalGenerator,
) -> GeneratorValidationDisposition:
    semantic = certify_phi_preservation(generator)
    carrier = certify_carrier_identity_lift(generator, semantic)
    provisional = GeneratorValidationDisposition(
        generator.identifier,
        _generator_digest(generator),
        semantic,
        carrier,
        semantic.status,
        carrier.status,
        True,
        "",
    )
    result = GeneratorValidationDisposition(
        provisional.generator_identifier,
        provisional.generator_digest,
        provisional.semantic,
        provisional.carrier,
        provisional.semantic_status,
        provisional.carrier_status,
        provisional.accepted_for_work101,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(generator):
        raise AssertionError("a Work-100 generator disposition failed replay")
    return result


@dataclass(frozen=True)
class AtomicGeneratorValidationReport:
    contract_digest: str
    universe_digest: str
    work99_source_sha256: str
    dispositions: tuple[GeneratorValidationDisposition, ...]
    accepted_generator_identifiers: tuple[str, ...]
    rejected_generator_identifiers: tuple[str, ...]
    semantic_proved_count: int
    carrier_proved_count: int
    accepted_count: int
    work99_obligations_discharged: tuple[str, ...]
    retained_obligations: tuple[str, ...]
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work100-atomic-generator-validation-v1",
            self.contract_digest,
            self.universe_digest,
            self.work99_source_sha256,
            tuple(row.disposition_digest for row in self.dispositions),
            self.accepted_generator_identifiers,
            self.rejected_generator_identifiers,
            self.semantic_proved_count,
            self.carrier_proved_count,
            self.accepted_count,
            self.work99_obligations_discharged,
            self.retained_obligations,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        try:
            contract = pc.build_post_audit4_contract()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        generators = contract.universe.generators
        expected_accepted = tuple(row.identifier for row in generators)
        return (
            contract.verifies()
            and self.contract_digest == contract.contract_digest == WORK99_CONTRACT_DIGEST
            and self.universe_digest == contract.universe.universe_digest
            and self.work99_source_sha256 == _source_sha256() == WORK99_SOURCE_SHA256
            and len(self.dispositions) == len(generators) == 16
            and tuple(row.generator_identifier for row in self.dispositions)
            == expected_accepted
            and len({row.generator_identifier for row in self.dispositions}) == 16
            and all(
                disposition.verifies(generator)
                for disposition, generator in zip(self.dispositions, generators)
            )
            and self.accepted_generator_identifiers == expected_accepted
            and self.rejected_generator_identifiers == ()
            and self.semantic_proved_count == 16
            == sum(
                row.semantic_status
                is SemanticValidationStatus.PROVED_EXACT_FACEWISE
                for row in self.dispositions
            )
            and self.carrier_proved_count == 16
            == sum(
                row.carrier_status
                is CarrierValidationStatus.PROVED_CERTIFIED_IDENTITY_LIFT
                for row in self.dispositions
            )
            and self.accepted_count == 16
            == sum(row.accepted_for_work101 for row in self.dispositions)
            and self.work99_obligations_discharged == (
                contract.universe.downstream_obligations[0],
                contract.universe.downstream_obligations[1],
            )
            and self.retained_obligations == (
                contract.universe.downstream_obligations[2],
                contract.universe.downstream_obligations[3],
            )
            and self.nonclaims == (
                "atomic soundness does not decide which candidate presentations connect K0 to G(empty)",
                "ground identity lifts do not provide a variable-context schema or relax Work-85 locality",
                "acceptance of all sixteen generators does not prove universal normalization or kernel completeness",
                "Work100 does not select or construct the versioned M_total presentation",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_atomic_generator_validation() -> AtomicGeneratorValidationReport:
    contract = pc.build_post_audit4_contract()
    dispositions = tuple(
        _build_disposition(generator) for generator in contract.universe.generators
    )
    accepted = tuple(row.generator_identifier for row in dispositions)
    discharged = contract.universe.downstream_obligations[:2]
    retained = contract.universe.downstream_obligations[2:]
    nonclaims = (
        "atomic soundness does not decide which candidate presentations connect K0 to G(empty)",
        "ground identity lifts do not provide a variable-context schema or relax Work-85 locality",
        "acceptance of all sixteen generators does not prove universal normalization or kernel completeness",
        "Work100 does not select or construct the versioned M_total presentation",
    )
    provisional = AtomicGeneratorValidationReport(
        contract.contract_digest,
        contract.universe.universe_digest,
        _source_sha256(),
        dispositions,
        accepted,
        (),
        len(dispositions),
        len(dispositions),
        len(dispositions),
        discharged,
        retained,
        nonclaims,
        "",
    )
    result = AtomicGeneratorValidationReport(
        provisional.contract_digest,
        provisional.universe_digest,
        provisional.work99_source_sha256,
        provisional.dispositions,
        provisional.accepted_generator_identifiers,
        provisional.rejected_generator_identifiers,
        provisional.semantic_proved_count,
        provisional.carrier_proved_count,
        provisional.accepted_count,
        provisional.work99_obligations_discharged,
        provisional.retained_obligations,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-100 atomic validation report failed exact replay")
    return result

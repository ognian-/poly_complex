"""Work-94 theorem adapters for coherence modulo and FDT of ``P_AC``.

This module does not infer a negative theorem from a failed sufficient
criterion.  It binds every premise used by the selected completion routes to
the exact Work-92/93 evidence, keeps double coherence, globular coherence,
and finite derivation type separate, and returns ``OPEN`` for all three.

The only positive coherence result retained here is the finite Work-72 ground
repair.  Its attaching word is checked nonabelianly as well as by integral
homology, but the scope is deliberately not promoted to ``P_AC``.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path

from . import ac_equation_proofs as pac
from . import ac_modulo_squares as squares
from . import audit4_contracts as contracts
from . import coherence_modulo as work72


FROZEN_WORK92_SOURCE_SHA256 = (
    "adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1"
)
FROZEN_WORK93_AC_SOURCE_SHA256 = (
    "f3c36100336e2c496767f5df13ec2067a80732027bb95418561e7f6d73b1f5ac"
)
FROZEN_WORK72_SOURCE_SHA256 = (
    "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5"
)
FROZEN_AUDIT4_CONTRACTS_SHA256 = (
    "5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74"
)


def _digest(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _module_digest(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("a pinned module needs a source file")
    return hashlib.sha256(Path(source).read_bytes()).hexdigest()


def _sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


class PresentationKind(str, Enum):
    PAC = "P_AC"
    GEOMETRIC_TOTAL = "G_total"


class GlobalProperty(str, Enum):
    DOUBLE_COHERENCE = "double-coherence-modulo"
    GLOBULAR_COHERENCE = "globular-coherence"
    FINITE_DERIVATION_TYPE = "finite-derivation-type"


class GlobalVerdict(str, Enum):
    PROVED = "proved"
    PROVED_NOT = "proved-not"
    OPEN = "open"


class PremiseDisposition(str, Enum):
    SATISFIED = "satisfied"
    FAILED_BY_WITNESS = "failed-by-witness"
    NOT_ESTABLISHED = "not-established"
    NOT_CONSTRUCTED = "not-constructed"
    INCOMPLETE = "incomplete"
    SCOPE_MISMATCH = "scope-mismatch"


class ComputadEvidenceKind(str, Enum):
    FINITE_SCHEMA_POLYGRAPH = "finite-schema-polygraph"
    EXACT_FINITE_INDEXING = "exact-finite-indexing-data"


class ScopedControlKind(str, Enum):
    POSITIVE_BOUNDED_REPAIR = "positive-bounded-repair"
    BOUNDARIES_WITHOUT_FILLERS = "boundaries-without-fillers"


class RelatorUse(str, Enum):
    RELATOR = "relator"
    INVERSE_RELATOR = "inverse-relator"


# Proof-bearing global promotions are source changes, not self-asserted hashes.
# Work 94 registers none: all six global properties remain open.
_REGISTERED_NONFDT_PROOFS: tuple[
    tuple[str, str, str, bool, bool], ...
] = ()
_REGISTERED_GLOBAL_PROOFS: tuple[
    tuple[
        PresentationKind, str, GlobalProperty, GlobalVerdict, str, str,
    ], ...
] = ()


def registered_nonfdt_proofs() -> tuple[
    tuple[str, str, str, bool, bool], ...
]:
    return _REGISTERED_NONFDT_PROOFS


def registered_global_proofs() -> tuple[
    tuple[
        PresentationKind, str, GlobalProperty, GlobalVerdict, str, str,
    ], ...
]:
    return _REGISTERED_GLOBAL_PROOFS


def _registered_artifact_replays(artifact: str, expected_sha256: str) -> bool:
    if type(artifact) is not str or not artifact or not _sha256(expected_sha256):
        return False
    root = Path(__file__).resolve().parents[1]
    candidate = (root / artifact).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return False
    return (
        candidate.is_file()
        and hashlib.sha256(candidate.read_bytes()).hexdigest() == expected_sha256
    )


@dataclass(frozen=True, slots=True)
class TheoremPremise:
    identifier: str
    disposition: PremiseDisposition
    exact_scope: str
    evidence_artifact: str
    evidence_sha256: str
    evidence: str
    needed_for: tuple[GlobalProperty, ...]

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.disposition) is PremiseDisposition
            and all(type(value) is str and bool(value) for value in (
                self.exact_scope, self.evidence_artifact, self.evidence,
            ))
            and _sha256(self.evidence_sha256)
            and type(self.needed_for) is tuple and bool(self.needed_for)
            and all(type(value) is GlobalProperty for value in self.needed_for)
            and len(set(self.needed_for)) == len(self.needed_for)
        )


@dataclass(frozen=True, slots=True)
class CriterionAdapter:
    """One sufficient theorem route with every premise classified."""

    identifier: str
    theorem_role: str
    target: GlobalProperty
    premise_ids: tuple[str, ...]
    satisfied_premises: tuple[str, ...]
    failed_premises: tuple[str, ...]
    unavailable_premises: tuple[str, ...]
    applicable: bool
    positive_conclusion: bool
    negative_conclusion: bool
    sufficient_only: bool
    adapter_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-theorem-adapter-v1", self.identifier, self.theorem_role,
            self.target.value, self.premise_ids, self.satisfied_premises,
            self.failed_premises, self.unavailable_premises,
            self.applicable, self.positive_conclusion,
            self.negative_conclusion, self.sufficient_only,
        )

    def verifies(self, premises: tuple[TheoremPremise, ...]) -> bool:
        lookup = {row.identifier: row for row in premises}
        if (
            len(lookup) != len(premises)
            or type(self.target) is not GlobalProperty
            or not self.identifier or not self.theorem_role
            or not self.premise_ids
            or len(set(self.premise_ids)) != len(self.premise_ids)
            or any(identifier not in lookup for identifier in self.premise_ids)
        ):
            return False
        satisfied = tuple(
            identifier for identifier in self.premise_ids
            if lookup[identifier].disposition is PremiseDisposition.SATISFIED
        )
        failed = tuple(
            identifier for identifier in self.premise_ids
            if lookup[identifier].disposition
            is PremiseDisposition.FAILED_BY_WITNESS
        )
        unavailable = tuple(
            identifier for identifier in self.premise_ids
            if lookup[identifier].disposition in (
                PremiseDisposition.NOT_ESTABLISHED,
                PremiseDisposition.NOT_CONSTRUCTED,
                PremiseDisposition.INCOMPLETE,
                PremiseDisposition.SCOPE_MISMATCH,
            )
        )
        applicable = not failed and not unavailable
        return (
            self.satisfied_premises == satisfied
            and self.failed_premises == failed
            and self.unavailable_premises == unavailable
            and self.applicable is applicable
            and self.positive_conclusion is applicable
            and self.negative_conclusion is False
            and self.sufficient_only is True
            and self.adapter_digest == _digest(self.canonical_payload)
        )


def _criterion(
    identifier: str,
    theorem_role: str,
    target: GlobalProperty,
    premise_ids: tuple[str, ...],
    premises: tuple[TheoremPremise, ...],
) -> CriterionAdapter:
    lookup = {row.identifier: row for row in premises}
    satisfied = tuple(
        item for item in premise_ids
        if lookup[item].disposition is PremiseDisposition.SATISFIED
    )
    failed = tuple(
        item for item in premise_ids
        if lookup[item].disposition is PremiseDisposition.FAILED_BY_WITNESS
    )
    unavailable = tuple(
        item for item in premise_ids
        if lookup[item].disposition in (
            PremiseDisposition.NOT_ESTABLISHED,
            PremiseDisposition.NOT_CONSTRUCTED,
            PremiseDisposition.INCOMPLETE,
            PremiseDisposition.SCOPE_MISMATCH,
        )
    )
    applicable = not failed and not unavailable
    provisional = CriterionAdapter(
        identifier, theorem_role, target, premise_ids, satisfied, failed,
        unavailable, applicable, applicable, False, True, "",
    )
    result = CriterionAdapter(
        provisional.identifier, provisional.theorem_role,
        provisional.target, provisional.premise_ids,
        provisional.satisfied_premises, provisional.failed_premises,
        provisional.unavailable_premises, provisional.applicable,
        provisional.positive_conclusion, provisional.negative_conclusion,
        provisional.sufficient_only, _digest(provisional.canonical_payload),
    )
    if not result.verifies(premises):
        raise AssertionError("theorem adapter failed exact premise replay")
    return result


@dataclass(frozen=True, slots=True)
class GlobularizationAdapter:
    """Typed local bridge from double-category data to globular data.

    Keeping these three obligations separate prevents an unavailable quotient
    construction from being hidden inside a prose blocker.  Failure to build
    this sufficient bridge has no negative metamathematical conclusion.
    """

    identifier: str
    presentation: PresentationKind
    presentation_digest: str
    source_double_coherence: PremiseDisposition
    quotient_compatibility: PremiseDisposition
    comparison_homotopies: PremiseDisposition
    source_double_evidence: str
    quotient_evidence: str
    comparison_evidence: str
    applicable: bool
    positive_conclusion: bool
    negative_conclusion: bool
    adapter_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-globularization-adapter-v1", self.identifier,
            self.presentation.value, self.presentation_digest,
            self.source_double_coherence.value,
            self.quotient_compatibility.value,
            self.comparison_homotopies.value,
            self.source_double_evidence, self.quotient_evidence,
            self.comparison_evidence, self.applicable,
            self.positive_conclusion, self.negative_conclusion,
        )

    def verifies(self) -> bool:
        obligations = (
            self.source_double_coherence,
            self.quotient_compatibility,
            self.comparison_homotopies,
        )
        applicable = all(
            row is PremiseDisposition.SATISFIED for row in obligations
        )
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.presentation) is PresentationKind
            and _sha256(self.presentation_digest)
            and all(type(row) is PremiseDisposition for row in obligations)
            and all(type(value) is str and bool(value) for value in (
                self.source_double_evidence, self.quotient_evidence,
                self.comparison_evidence,
            ))
            and self.applicable is applicable
            and self.positive_conclusion is applicable
            and self.negative_conclusion is False
            and self.adapter_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class FinitePresentationProfile:
    presentation: PresentationKind
    presentation_digest: str
    signature_generators: tuple[str, ...]
    rewrite_generators: tuple[str, ...]
    equation_generators: tuple[str, ...]
    resource_generators: tuple[str, ...]
    declared_relations: tuple[str, ...]
    finite_registry: bool
    finite_presentation: bool
    finite_computad: bool
    computad_evidence_kind: ComputadEvidenceKind | None
    computad_evidence: tuple[str, ...]
    registry_alone_proves_computad: bool
    all_derived_occurrences_enumerated: bool
    finite_convergence_proved: bool
    finite_homotopy_basis_supplied: bool
    profile_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-finiteness-profile-v1", self.presentation.value,
            self.presentation_digest, self.signature_generators,
            self.rewrite_generators, self.equation_generators,
            self.resource_generators, self.declared_relations,
            self.finite_registry, self.finite_presentation,
            self.finite_computad,
            (None if self.computad_evidence_kind is None
             else self.computad_evidence_kind.value),
            self.computad_evidence, self.registry_alone_proves_computad,
            self.all_derived_occurrences_enumerated,
            self.finite_convergence_proved,
            self.finite_homotopy_basis_supplied,
        )

    def verifies(self) -> bool:
        registries = (
            self.signature_generators, self.rewrite_generators,
            self.equation_generators, self.resource_generators,
            self.declared_relations,
        )
        presentation_specific = (
            (
                self.presentation is PresentationKind.PAC
                and self.finite_computad is False
                and self.computad_evidence_kind is None
            )
            or (
                self.presentation is PresentationKind.GEOMETRIC_TOTAL
                and self.finite_computad is True
                and self.computad_evidence_kind
                is ComputadEvidenceKind.EXACT_FINITE_INDEXING
            )
        )
        return (
            type(self.presentation) is PresentationKind
            and _sha256(self.presentation_digest)
            and all(type(rows) is tuple for rows in registries)
            and all(type(item) is str and bool(item)
                    for rows in registries for item in rows)
            and all(len(set(rows)) == len(rows) for rows in registries)
            and self.finite_registry is True
            and self.finite_presentation is True
            and type(self.finite_computad) is bool
            and presentation_specific
            and type(self.computad_evidence) is tuple
            and bool(self.computad_evidence)
            and all(type(item) is str and bool(item)
                    for item in self.computad_evidence)
            and self.registry_alone_proves_computad is False
            and self.all_derived_occurrences_enumerated is False
            and self.finite_convergence_proved is False
            and self.finite_homotopy_basis_supplied is False
            and self.profile_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class UniversalNonFDTWitness:
    """The minimum universal evidence that could support proved non-FDT."""

    presentation_digest: str
    quantifies_all_finite_candidate_homotopy_bases: bool
    identities_natural_system_not_finitely_generated: bool
    closed_under_all_contexts_substitutions_whiskerings: bool
    equivalent_universal_argument: bool
    proof_artifact: str
    proof_sha256: str
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-universal-non-FDT-witness-v1", self.presentation_digest,
            self.quantifies_all_finite_candidate_homotopy_bases,
            self.identities_natural_system_not_finitely_generated,
            self.closed_under_all_contexts_substitutions_whiskerings,
            self.equivalent_universal_argument, self.proof_artifact,
            self.proof_sha256,
        )

    def universal_route_satisfied(self) -> bool:
        universal_route = (
            self.identities_natural_system_not_finitely_generated is True
            or self.equivalent_universal_argument is True
        )
        return (
            type(self.quantifies_all_finite_candidate_homotopy_bases) is bool
            and type(self.identities_natural_system_not_finitely_generated) is bool
            and type(self.closed_under_all_contexts_substitutions_whiskerings) is bool
            and type(self.equivalent_universal_argument) is bool
            and self.quantifies_all_finite_candidate_homotopy_bases is True
            and self.closed_under_all_contexts_substitutions_whiskerings is True
            and universal_route
        )

    def verifies(self) -> bool:
        proof_key = (
            self.presentation_digest, self.proof_artifact, self.proof_sha256,
            self.identities_natural_system_not_finitely_generated,
            self.equivalent_universal_argument,
        )
        return (
            _sha256(self.presentation_digest)
            and self.universal_route_satisfied()
            and type(self.proof_artifact) is str and bool(self.proof_artifact)
            and _sha256(self.proof_sha256)
            and proof_key in registered_nonfdt_proofs()
            and _registered_artifact_replays(
                self.proof_artifact, self.proof_sha256
            )
            and self.witness_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class NonFDTGuard:
    presentation: PresentationKind
    presentation_digest: str
    current_atlas_digest: str
    current_atlas_scope: str
    current_atlas_independence_only: bool
    universal_witness: UniversalNonFDTWitness | None
    proved_non_fdt: bool
    guard_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-non-FDT-guard-v1", self.presentation.value,
            self.presentation_digest, self.current_atlas_digest,
            self.current_atlas_scope, self.current_atlas_independence_only,
            self.universal_witness, self.proved_non_fdt,
        )

    def verifies(self) -> bool:
        witness_ready = (
            self.universal_witness is not None
            and self.universal_witness.verifies()
            and self.universal_witness.presentation_digest
            == self.presentation_digest
        )
        return (
            type(self.presentation) is PresentationKind
            and _sha256(self.presentation_digest)
            and _sha256(self.current_atlas_digest)
            and type(self.current_atlas_scope) is str
            and bool(self.current_atlas_scope)
            and self.current_atlas_independence_only is True
            and self.proved_non_fdt is witness_ready
            and self.guard_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class GlobalDisposition:
    presentation: PresentationKind
    presentation_digest: str
    target: GlobalProperty
    verdict: GlobalVerdict
    blocking_premises: tuple[str, ...]
    strongest_scoped_result: str
    positive_proof_sha256: str | None
    negative_proof_sha256: str | None
    disposition_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-global-disposition-v1", self.presentation.value,
            self.presentation_digest, self.target.value, self.verdict.value,
            self.blocking_premises, self.strongest_scoped_result,
            self.positive_proof_sha256, self.negative_proof_sha256,
        )

    def verifies(self) -> bool:
        if (
            type(self.presentation) is not PresentationKind
            or type(self.target) is not GlobalProperty
            or type(self.verdict) is not GlobalVerdict
        ):
            return False
        if self.verdict is GlobalVerdict.PROVED:
            matches = tuple(
                row for row in registered_global_proofs()
                if row[:4] == (
                    self.presentation, self.presentation_digest, self.target,
                    self.verdict,
                ) and row[5] == self.positive_proof_sha256
            )
            proof_shape = (
                _sha256(self.positive_proof_sha256)
                and self.negative_proof_sha256 is None
                and not self.blocking_premises
                and len(matches) == 1
                and _registered_artifact_replays(
                    matches[0][4], matches[0][5]
                )
            )
        elif self.verdict is GlobalVerdict.PROVED_NOT:
            matches = tuple(
                row for row in registered_global_proofs()
                if row[:4] == (
                    self.presentation, self.presentation_digest, self.target,
                    self.verdict,
                ) and row[5] == self.negative_proof_sha256
            )
            proof_shape = (
                _sha256(self.negative_proof_sha256)
                and self.positive_proof_sha256 is None
                and not self.blocking_premises
                and len(matches) == 1
                and _registered_artifact_replays(
                    matches[0][4], matches[0][5]
                )
            )
        else:
            proof_shape = (
                self.positive_proof_sha256 is None
                and self.negative_proof_sha256 is None
                and bool(self.blocking_premises)
            )
        return (
            _sha256(self.presentation_digest)
            and type(self.blocking_premises) is tuple
            and len(set(self.blocking_premises))
            == len(self.blocking_premises)
            and all(type(item) is str and bool(item)
                    for item in self.blocking_premises)
            and type(self.strongest_scoped_result) is str
            and bool(self.strongest_scoped_result)
            and proof_shape
            and self.disposition_digest == _digest(self.canonical_payload)
        )


FreeLetter = tuple[str, int]
FreeWord = tuple[FreeLetter, ...]


@dataclass(frozen=True, slots=True)
class FreeWordReductionStep:
    """One contextual use of ``g^-1 = 1`` or its inverse relation."""

    before: FreeWord
    prefix: FreeWord
    applied_word: FreeWord
    suffix: FreeWord
    relator_use: RelatorUse
    after: FreeWord
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-free-word-step-v1", self.before, self.prefix,
            self.applied_word, self.suffix, self.relator_use.value,
            self.after,
        )

    def verifies(self) -> bool:
        expected = (
            (("g", -1),) if self.relator_use is RelatorUse.RELATOR
            else (("g", 1),)
        )
        return (
            all(
                type(word) is tuple
                and all(
                    type(letter) is tuple and len(letter) == 2
                    and letter[0] == "g" and letter[1] in (-1, 1)
                    for letter in word
                )
                for word in (
                    self.before, self.prefix, self.applied_word,
                    self.suffix, self.after,
                )
            )
            and type(self.relator_use) is RelatorUse
            and self.applied_word == expected
            and self.before == self.prefix + self.applied_word + self.suffix
            and self.after == self.prefix + self.suffix
            and self.step_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class FreeWordReduction:
    """An ordered, word-level decomposition, not an H1 calculation."""

    generator: str
    relator: FreeWord
    source_word: FreeWord
    target_word: FreeWord
    steps: tuple[FreeWordReductionStep, ...]
    uses_ordered_free_words: bool
    reduction_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-free-word-reduction-v1", self.generator,
            self.relator, self.source_word, self.target_word,
            tuple(row.step_digest for row in self.steps),
            self.uses_ordered_free_words,
        )

    def verifies(self) -> bool:
        chain = self.source_word
        for row in self.steps:
            if not row.verifies() or row.before != chain:
                return False
            chain = row.after
        return (
            self.generator == "g"
            and self.relator == (("g", -1),)
            and all(
                type(letter) is tuple and len(letter) == 2
                and letter[0] == self.generator and letter[1] in (-1, 1)
                for letter in self.source_word
            )
            and self.target_word == ()
            and chain == self.target_word
            and len(self.steps) == len(self.source_word)
            and self.uses_ordered_free_words is True
            and self.reduction_digest == _digest(self.canonical_payload)
        )


def work72_free_word_reduction(word: FreeWord) -> FreeWordReduction:
    """Reduce any finite ordered word in ``g^+-1`` by the primitive relator.

    Each step deletes the rightmost letter using ``g^-1 = 1`` or the inverse
    relation in its explicit word context.  This is a free-word/path proof,
    rather than an inference from the abelianized H1 calculation.
    """

    if type(word) is not tuple or any(
        type(letter) is not tuple or len(letter) != 2
        or letter[0] != "g" or letter[1] not in (-1, 1)
        for letter in word
    ):
        raise ValueError("a Work-72 free word uses only g with exponent +/-1")
    current = word
    steps: list[FreeWordReductionStep] = []
    while current:
        applied = (current[-1],)
        use = (
            RelatorUse.RELATOR
            if current[-1][1] == -1
            else RelatorUse.INVERSE_RELATOR
        )
        provisional = FreeWordReductionStep(
            current, current[:-1], applied, (), use, current[:-1], "",
        )
        step = FreeWordReductionStep(
            provisional.before, provisional.prefix,
            provisional.applied_word, provisional.suffix,
            provisional.relator_use, provisional.after,
            _digest(provisional.canonical_payload),
        )
        if not step.verifies():
            raise AssertionError("invalid Work-72 contextual relator step")
        steps.append(step)
        current = step.after
    provisional_reduction = FreeWordReduction(
        "g", (("g", -1),), word, (), tuple(steps), True, "",
    )
    result = FreeWordReduction(
        provisional_reduction.generator, provisional_reduction.relator,
        provisional_reduction.source_word, provisional_reduction.target_word,
        provisional_reduction.steps,
        provisional_reduction.uses_ordered_free_words,
        _digest(provisional_reduction.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-72 free-word reduction failed replay")
    return result


@dataclass(frozen=True, slots=True)
class ScopedRepairDisposition:
    identifier: str
    presentation_digest: str
    kind: ScopedControlKind
    finite_scope: str
    boundary_digests: tuple[str, ...]
    filler_digests: tuple[str, ...]
    h1_before: tuple[int, tuple[int, ...]]
    h1_after: tuple[int, tuple[int, ...]]
    free_group_generators: tuple[str, ...]
    attaching_words: tuple[tuple[tuple[str, int], ...], ...]
    generic_reducer_identifier: str
    path_decompositions: tuple[FreeWordReduction, ...]
    quotient_group: str
    primitive_relators: bool
    complete_for_scope: bool
    global_transfer: bool
    repair_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-scoped-repair-v1", self.identifier,
            self.presentation_digest, self.kind.value, self.finite_scope,
            self.boundary_digests, self.filler_digests, self.h1_before,
            self.h1_after, self.free_group_generators,
            self.attaching_words, self.generic_reducer_identifier,
            tuple(row.reduction_digest for row in self.path_decompositions),
            self.quotient_group,
            self.primitive_relators, self.complete_for_scope,
            self.global_transfer,
        )

    def verifies(self) -> bool:
        return (
            all(type(value) is str and bool(value) for value in (
                self.identifier, self.finite_scope, self.quotient_group,
            ))
            and _sha256(self.presentation_digest)
            and type(self.kind) is ScopedControlKind
            and all(_sha256(value)
                    for value in self.boundary_digests + self.filler_digests)
            and type(self.free_group_generators) is tuple
            and type(self.attaching_words) is tuple
            and self.generic_reducer_identifier
            == "squier_modulo.work72_free_word_reduction"
            and type(self.path_decompositions) is tuple
            and bool(self.path_decompositions)
            and all(row.verifies() for row in self.path_decompositions)
            and bool(self.attaching_words)
            and self.path_decompositions[0].source_word
            == self.attaching_words[0]
            and self.global_transfer is False
            and self.repair_digest == _digest(self.canonical_payload)
        )


_ADAPTER_KEYS = (
    "adapter.dupont-malbos-modulo",
    "adapter.squier-fdt",
    "adapter.guiraud-malbos-fdt",
)

_ADAPTER_THEOREMS = {
    "adapter.dupont-malbos-modulo":
        "dupont_malbos.coherent_completion_modulo",
    "adapter.squier-fdt":
        "squier_otto_kobayashi.finite_complete_implies_fdt",
    "adapter.guiraud-malbos-fdt":
        "guiraud_malbos.critical_branching_fdt",
}

_ADAPTER_TARGETS = {
    "adapter.dupont-malbos-modulo": GlobalProperty.DOUBLE_COHERENCE,
    "adapter.squier-fdt": GlobalProperty.FINITE_DERIVATION_TYPE,
    "adapter.guiraud-malbos-fdt": GlobalProperty.FINITE_DERIVATION_TYPE,
}

_ADAPTER_DISPOSITIONS = {
    "dm.raw-horizontal-vertical": PremiseDisposition.SATISFIED,
    "dm.convergence-modulo": PremiseDisposition.FAILED_BY_WITNESS,
    "dm.equation-actions": PremiseDisposition.NOT_CONSTRUCTED,
    "dm.import": PremiseDisposition.SATISFIED,
    "squier.finite-presentation": PremiseDisposition.SCOPE_MISMATCH,
    "squier.raw-convergence": PremiseDisposition.NOT_ESTABLISHED,
    "squier.raw-path-data": PremiseDisposition.NOT_ESTABLISHED,
    "squier.import": PremiseDisposition.SATISFIED,
    "gm.finite-computad": PremiseDisposition.SCOPE_MISMATCH,
    "gm.convergence": PremiseDisposition.NOT_ESTABLISHED,
    "gm.tietze": PremiseDisposition.INCOMPLETE,
    "gm.import": PremiseDisposition.SATISFIED,
}

_ADAPTER_EVIDENCE = {
    "dm.raw-horizontal-vertical": (
        "apoly/ac_modulo_squares.py", FROZEN_WORK93_AC_SOURCE_SHA256,
        "Work 92/93 retain literal horizontal S and vertical E^top paths",
    ),
    "dm.convergence-modulo": (
        "apoly/ac_equation_proofs.py", FROZEN_WORK92_SOURCE_SHA256,
        "S terminates, but the selected forward E has a two-cycle and the source-level modulo convergence package is not established",
    ),
    "dm.equation-actions": (
        "apoly/ac_modulo_squares.py", FROZEN_WORK93_AC_SOURCE_SHA256,
        "all 20 equation-action shells are open and have no Gamma fillers",
    ),
    "dm.import": (
        "apoly/audit4_contracts.py", FROZEN_AUDIT4_CONTRACTS_SHA256,
        "exact frozen Dupont-Malbos trust pin",
    ),
    "squier.finite-presentation": (
        "apoly/ac_equation_proofs.py", FROZEN_WORK92_SOURCE_SHA256,
        "P_AC is term rewriting modulo with resources, not yet translated to the source's finite string-presentation scope",
    ),
    "squier.raw-convergence": (
        "apoly/ac_equation_proofs.py", FROZEN_WORK92_SOURCE_SHA256,
        "raw termination and confluence at the source's string-rewriting scope are not established",
    ),
    "squier.raw-path-data": (
        "apoly/ac_modulo_squares.py", FROZEN_WORK93_AC_SOURCE_SHA256,
        "endpoint joins and finite boundaries do not supply the source derivation-graph homotopy relation",
    ),
    "squier.import": (
        "apoly/audit4_contracts.py", FROZEN_AUDIT4_CONTRACTS_SHA256,
        "exact frozen Squier-Otto-Kobayashi trust pin",
    ),
    "gm.finite-computad": (
        "apoly/ac_equation_proofs.py", FROZEN_WORK92_SOURCE_SHA256,
        "a finite schema registry is not yet a source-compatible finite computad encoding",
    ),
    "gm.convergence": (
        "apoly/ac_modulo_squares.py", FROZEN_WORK93_AC_SOURCE_SHA256,
        "complete critical branchings over arbitrary E^top prefixes and all required fillers are unavailable",
    ),
    "gm.tietze": (
        "apoly/ac_equation_proofs.py", FROZEN_WORK92_SOURCE_SHA256,
        "inverse generator maps and comparison homotopies are absent",
    ),
    "gm.import": (
        "apoly/audit4_contracts.py", FROZEN_AUDIT4_CONTRACTS_SHA256,
        "exact frozen Guiraud-Malbos trust pin",
    ),
}


def _adapter_manifest() -> tuple[contracts.SourceAdapter, ...]:
    lookup = {row.identifier: row for row in contracts.source_adapter_manifest()}
    return tuple(lookup[key] for key in _ADAPTER_KEYS)


@lru_cache(maxsize=1)
def pac_theorem_premises() -> tuple[TheoremPremise, ...]:
    rows = []
    for adapter in _adapter_manifest():
        target = _ADAPTER_TARGETS[adapter.identifier]
        for obligation in adapter.obligations:
            artifact, source_digest, evidence = _ADAPTER_EVIDENCE[
                obligation.identifier
            ]
            rows.append(TheoremPremise(
                obligation.identifier,
                _ADAPTER_DISPOSITIONS[obligation.identifier],
                obligation.local_predicate_id,
                artifact, source_digest, evidence, (target,),
            ))
    result = tuple(rows)
    expected_ids = tuple(
        obligation.identifier
        for adapter in _adapter_manifest()
        for obligation in adapter.obligations
    )
    if (
        tuple(row.identifier for row in result) != expected_ids
        or len(result) != 12
        or sum(row.disposition is PremiseDisposition.SATISFIED
               for row in result) != 4
        or not all(row.verifies() for row in result)
    ):
        raise AssertionError("P_AC source-adapter premise matrix is malformed")
    return result


@lru_cache(maxsize=1)
def pac_criterion_adapters() -> tuple[CriterionAdapter, ...]:
    premises = pac_theorem_premises()
    premise_ids = {
        adapter.identifier: tuple(row.identifier for row in adapter.obligations)
        for adapter in _adapter_manifest()
    }
    return tuple(
        _criterion(
            key, _ADAPTER_THEOREMS[key], _ADAPTER_TARGETS[key],
            premise_ids[key], premises,
        )
        for key in _ADAPTER_KEYS
    )


@lru_cache(maxsize=1)
def pac_finiteness_profile() -> FinitePresentationProfile:
    presentation = pac.build_pac_presentation()
    resource = presentation.resource_management
    signature = ("constant.0", "constant.1", "constructor.ADD/2",
                 "constructor.MUL/2")
    rewrites = tuple(f"R.{row.rule.value}" for row in presentation.r_generators)
    equations = tuple(f"E.{row.generator.value}" for row in presentation.e_generators)
    resources = tuple(row.identifier for row in resource.cells)
    provisional = FinitePresentationProfile(
        PresentationKind.PAC, presentation.presentation_digest,
        signature, rewrites, equations, resources, resource.relations,
        True, True, False, None,
        (
            "finite term, R, E, and resource registries are established",
            "the source-compatible finite computad translation remains an explicit adapter obligation",
        ),
        False, False, False, False, "",
    )
    result = FinitePresentationProfile(
        provisional.presentation, provisional.presentation_digest,
        provisional.signature_generators, provisional.rewrite_generators,
        provisional.equation_generators, provisional.resource_generators,
        provisional.declared_relations, provisional.finite_registry,
        provisional.finite_presentation, provisional.finite_computad,
        provisional.computad_evidence_kind, provisional.computad_evidence,
        provisional.registry_alone_proves_computad,
        provisional.all_derived_occurrences_enumerated,
        provisional.finite_convergence_proved,
        provisional.finite_homotopy_basis_supplied,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("P_AC finite-presentation profile failed replay")
    return result


@lru_cache(maxsize=1)
def pac_globularization_adapter() -> GlobularizationAdapter:
    presentation = pac.build_pac_presentation()
    provisional = GlobularizationAdapter(
        "PAC.local-double-to-globular",
        PresentationKind.PAC,
        presentation.presentation_digest,
        PremiseDisposition.NOT_ESTABLISHED,
        PremiseDisposition.NOT_CONSTRUCTED,
        PremiseDisposition.INCOMPLETE,
        "unrestricted double coherence for P_AC has not been established",
        "no quotient functor from the raw double presentation to a globular presentation has been constructed",
        "no comparison homotopies proving preservation and reflection of proof paths have been supplied",
        False, False, False, "",
    )
    result = GlobularizationAdapter(
        provisional.identifier, provisional.presentation,
        provisional.presentation_digest,
        provisional.source_double_coherence,
        provisional.quotient_compatibility,
        provisional.comparison_homotopies,
        provisional.source_double_evidence,
        provisional.quotient_evidence,
        provisional.comparison_evidence, provisional.applicable,
        provisional.positive_conclusion, provisional.negative_conclusion,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("P_AC globularization adapter failed replay")
    return result


@lru_cache(maxsize=1)
def work72_scoped_repair() -> ScopedRepairDisposition:
    presentation = pac.build_pac_presentation()
    atlas = squares.build_ac_square_atlas()
    comparison = atlas.work72_comparison
    filler = atlas.bounded_fillers[0]
    repaired = work72.candidate_fixture(attach_missing_cell=True)
    group = work72.fundamental_group_presentation(repaired)
    decompositions = tuple(work72_free_word_reduction(word) for word in (
        group.relators[0],
        (("g", 1), ("g", -1), ("g", 1), ("g", 1), ("g", -1)),
        (),
    ))
    provisional = ScopedRepairDisposition(
        "PAC.Work72.three-vertex-positive-repair",
        presentation.presentation_digest,
        ScopedControlKind.POSITIVE_BOUNDED_REPAIR,
        "only the selected three-vertex raw proof-path complex",
        (filler.boundary_digest,), (filler.filler_digest,),
        comparison.current_h1, comparison.repaired_h1,
        group.generators, group.relators,
        "squier_modulo.work72_free_word_reduction", decompositions,
        group.simplified_group,
        True, True, False, "",
    )
    result = ScopedRepairDisposition(
        provisional.identifier, provisional.presentation_digest,
        provisional.kind, provisional.finite_scope,
        provisional.boundary_digests, provisional.filler_digests,
        provisional.h1_before, provisional.h1_after,
        provisional.free_group_generators, provisional.attaching_words,
        provisional.generic_reducer_identifier,
        provisional.path_decompositions,
        provisional.quotient_group, provisional.primitive_relators,
        provisional.complete_for_scope, provisional.global_transfer,
        _digest(provisional.canonical_payload),
    )
    if not (
        result.verifies()
        and result.h1_before == (1, ()) and result.h1_after == (0, ())
        and result.free_group_generators == ("g",)
        and result.attaching_words == ((("g", -1),),)
        and result.quotient_group == "trivial group"
        and tuple(len(row.steps) for row in result.path_decompositions)
        == (1, 5, 0)
    ):
        raise AssertionError("bounded Work-72 repair failed nonabelian replay")
    return result


@lru_cache(maxsize=1)
def pac_nonfdt_guard() -> NonFDTGuard:
    presentation = pac.build_pac_presentation()
    atlas = squares.build_ac_square_atlas()
    provisional = NonFDTGuard(
        PresentationKind.PAC, presentation.presentation_digest,
        atlas.atlas_digest,
        "only the current 5/22/12/32 boundary cut, 20 open shells, and one bounded filler",
        True, None, False, "",
    )
    result = NonFDTGuard(
        provisional.presentation, provisional.presentation_digest,
        provisional.current_atlas_digest, provisional.current_atlas_scope,
        provisional.current_atlas_independence_only,
        provisional.universal_witness, provisional.proved_non_fdt,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("P_AC non-FDT guard failed replay")
    return result


def _open_disposition(
    presentation_digest: str,
    target: GlobalProperty,
    blockers: tuple[str, ...],
    strongest: str,
) -> GlobalDisposition:
    provisional = GlobalDisposition(
        PresentationKind.PAC, presentation_digest, target,
        GlobalVerdict.OPEN, blockers, strongest, None, None, "",
    )
    result = GlobalDisposition(
        provisional.presentation, provisional.presentation_digest,
        provisional.target, provisional.verdict,
        provisional.blocking_premises, provisional.strongest_scoped_result,
        provisional.positive_proof_sha256, provisional.negative_proof_sha256,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("open P_AC disposition failed replay")
    return result


@lru_cache(maxsize=1)
def pac_global_dispositions() -> tuple[GlobalDisposition, ...]:
    digest = pac.build_pac_presentation().presentation_digest
    globular = pac_globularization_adapter()
    globular_blockers = (
        "PAC.globular.source-double-coherence="
        f"{globular.source_double_coherence.value}@{globular.adapter_digest}",
        "PAC.globular.quotient-compatibility="
        f"{globular.quotient_compatibility.value}@{globular.adapter_digest}",
        "PAC.globular.comparison-homotopies="
        f"{globular.comparison_homotopies.value}@{globular.adapter_digest}",
    )
    return (
        _open_disposition(
            digest, GlobalProperty.DOUBLE_COHERENCE,
            (
                "dm.convergence-modulo",
                "dm.equation-actions",
            ),
            "the exact Work-93 raw path/boundary atlas plus the bounded Work-72 repair",
        ),
        _open_disposition(
            digest, GlobalProperty.GLOBULAR_COHERENCE,
            globular_blockers,
            "the bounded Work-72 repair only; no unrestricted quotient adapter",
        ),
        _open_disposition(
            digest, GlobalProperty.FINITE_DERIVATION_TYPE,
            (
                "squier.finite-presentation", "squier.raw-convergence",
                "squier.raw-path-data", "gm.finite-computad",
                "gm.convergence", "gm.tietze",
            ),
            "a finite schema registry and one finite ground homotopy repair",
        ),
    )


@dataclass(frozen=True, slots=True)
class PACWork94:
    presentation_digest: str
    audit4_contracts_sha256: str
    work92_source_sha256: str
    work93_source_sha256: str
    work72_source_sha256: str
    finiteness: FinitePresentationProfile
    work92_dispositions: tuple[pac.HypothesisDisposition, ...]
    work93_prerequisites: tuple[squares.PrerequisiteDisposition, ...]
    work93_census: tuple[squares.FamilyCensus, ...]
    work93_peiffer_residuals: tuple[squares.PeifferResidual, ...]
    premises: tuple[TheoremPremise, ...]
    adapters: tuple[CriterionAdapter, ...]
    globularization: GlobularizationAdapter
    dispositions: tuple[GlobalDisposition, ...]
    bounded_repair: ScopedRepairDisposition
    nonfdt_guard: NonFDTGuard
    coherent_completion_claim: bool
    fdt_claim: bool
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-PAC-aggregate-v1", self.presentation_digest,
            self.audit4_contracts_sha256, self.work92_source_sha256,
            self.work93_source_sha256,
            self.work72_source_sha256, self.finiteness.profile_digest,
            self.work92_dispositions, self.work93_prerequisites,
            self.work93_census,
            tuple(row.residual_digest for row in self.work93_peiffer_residuals),
            self.premises, tuple(row.adapter_digest for row in self.adapters),
            self.globularization.adapter_digest,
            tuple(row.disposition_digest for row in self.dispositions),
            self.bounded_repair.repair_digest, self.nonfdt_guard.guard_digest,
            self.coherent_completion_claim, self.fdt_claim,
        )

    def verifies(self) -> bool:
        presentation = pac.build_pac_presentation()
        atlas = squares.build_ac_square_atlas()
        expected_properties = tuple(GlobalProperty)
        return (
            presentation.verifies()
            and self.presentation_digest == presentation.presentation_digest
            and self.audit4_contracts_sha256
            == FROZEN_AUDIT4_CONTRACTS_SHA256
            and self.work92_source_sha256 == FROZEN_WORK92_SOURCE_SHA256
            and self.work93_source_sha256 == FROZEN_WORK93_AC_SOURCE_SHA256
            and self.work72_source_sha256 == FROZEN_WORK72_SOURCE_SHA256
            and _module_digest(contracts) == self.audit4_contracts_sha256
            and _module_digest(pac) == self.work92_source_sha256
            and _module_digest(squares) == self.work93_source_sha256
            and _module_digest(work72) == self.work72_source_sha256
            and self.finiteness == pac_finiteness_profile()
            and self.finiteness.verifies()
            and self.work92_dispositions == presentation.dispositions
            and len(self.work92_dispositions) == 11
            and all(row.verifies() for row in self.work92_dispositions)
            and self.work93_prerequisites == atlas.prerequisites
            and len(self.work93_prerequisites) == 5
            and all(row.verifies() for row in self.work93_prerequisites)
            and self.work93_census == atlas.census
            and len(self.work93_census) == 6
            and all(row.verifies() for row in self.work93_census)
            and self.work93_peiffer_residuals == atlas.peiffer_residuals
            and len(self.work93_peiffer_residuals) == 3
            and all(row.verifies() for row in self.work93_peiffer_residuals)
            and self.premises == pac_theorem_premises()
            and len(self.premises) == 12
            and sum(row.disposition is PremiseDisposition.SATISFIED
                    for row in self.premises) == 4
            and all(row.verifies() for row in self.premises)
            and self.adapters == pac_criterion_adapters()
            and all(row.verifies(self.premises) for row in self.adapters)
            and self.globularization == pac_globularization_adapter()
            and self.globularization.verifies()
            and self.globularization.presentation is PresentationKind.PAC
            and self.globularization.presentation_digest
            == self.presentation_digest
            and self.globularization.source_double_coherence
            is PremiseDisposition.NOT_ESTABLISHED
            and self.globularization.quotient_compatibility
            is PremiseDisposition.NOT_CONSTRUCTED
            and self.globularization.comparison_homotopies
            is PremiseDisposition.INCOMPLETE
            and self.globularization.applicable is False
            and self.globularization.negative_conclusion is False
            and self.dispositions == pac_global_dispositions()
            and tuple(row.target for row in self.dispositions)
            == expected_properties
            and all(row.verifies() and row.verdict is GlobalVerdict.OPEN
                    for row in self.dispositions)
            and self.bounded_repair == work72_scoped_repair()
            and self.bounded_repair.verifies()
            and self.nonfdt_guard == pac_nonfdt_guard()
            and self.nonfdt_guard.verifies()
            and self.nonfdt_guard.proved_non_fdt is False
            and self.coherent_completion_claim is False
            and self.fdt_claim is False
            and self.aggregate_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_pac_work94() -> PACWork94:
    presentation = pac.build_pac_presentation()
    atlas = squares.build_ac_square_atlas()
    provisional = PACWork94(
        presentation.presentation_digest,
        _module_digest(contracts),
        _module_digest(pac), _module_digest(squares), _module_digest(work72),
        pac_finiteness_profile(), presentation.dispositions,
        atlas.prerequisites, atlas.census, atlas.peiffer_residuals,
        pac_theorem_premises(),
        pac_criterion_adapters(), pac_globularization_adapter(),
        pac_global_dispositions(),
        work72_scoped_repair(), pac_nonfdt_guard(), False, False, "",
    )
    result = PACWork94(
        provisional.presentation_digest, provisional.audit4_contracts_sha256,
        provisional.work92_source_sha256,
        provisional.work93_source_sha256, provisional.work72_source_sha256,
        provisional.finiteness, provisional.work92_dispositions,
        provisional.work93_prerequisites, provisional.work93_census,
        provisional.work93_peiffer_residuals, provisional.premises,
        provisional.adapters,
        provisional.globularization, provisional.dispositions,
        provisional.bounded_repair,
        provisional.nonfdt_guard, provisional.coherent_completion_claim,
        provisional.fdt_claim, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-94 P_AC aggregate failed exact replay")
    return result


__all__ = [
    "FROZEN_WORK92_SOURCE_SHA256", "FROZEN_WORK93_AC_SOURCE_SHA256",
    "FROZEN_WORK72_SOURCE_SHA256", "FROZEN_AUDIT4_CONTRACTS_SHA256",
    "PresentationKind", "GlobalProperty",
    "GlobalVerdict", "PremiseDisposition", "ComputadEvidenceKind",
    "ScopedControlKind", "RelatorUse", "TheoremPremise",
    "CriterionAdapter", "GlobularizationAdapter",
    "FinitePresentationProfile", "UniversalNonFDTWitness", "NonFDTGuard",
    "registered_nonfdt_proofs", "registered_global_proofs",
    "GlobalDisposition", "FreeLetter", "FreeWord",
    "FreeWordReductionStep", "FreeWordReduction",
    "ScopedRepairDisposition", "PACWork94",
    "pac_theorem_premises", "pac_criterion_adapters",
    "pac_finiteness_profile", "pac_globularization_adapter",
    "work72_free_word_reduction", "work72_scoped_repair",
    "pac_nonfdt_guard", "pac_global_dispositions", "build_pac_work94",
]

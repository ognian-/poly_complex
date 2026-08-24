"""Work-111 occurrence-wallet lift audit and conditional locality obstruction.

Work 86 proves that four algebraic occurrence rules present coefficient
collection.  This module asks the separate geometric question required by
Audit 6.  It records three facts without conflating them:

* the generic rule-to-path adapter is valid and formalized in Lean;
* executable Work-80 ``G`` first sorts factors and occurrences, whereas the
  conditional Lean raw section retains the ordered list exactly; and
* a faithful degree-``n`` monomial contains one active face of valence
  ``n + 4``.  Under the additional ``BoundedFacePersistence`` premise, no
  uniformly bounded finite schema registry can discharge opposite pairs in
  every degree through the current face-atomic encoding.

The no-go theorem has an explicit face-incidence-closure premise.  An exact
accepted Work-79 schema witnesses that the executable finite AST does *not*
derive this premise, so the concrete Work-79/v3.1 lift remains open.  The
theorem is also not an assertion about enriched encodings, input-dependent
schemas, or Morse-localized polynomial wallets.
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
from . import audit4_contracts as a4
from . import collared_zero_pachner as cz
from . import defect_wallet as dw
from . import geometric_normalization as gn
from . import versioned_geometric_presentation as vp


__all__ = [
    "WORK111_DISPOSITION_IDENTIFIER",
    "RejectedLiftStatus",
    "CanonicalSectionWord",
    "SectionRepresentationSplit",
    "SwapIdentityLift",
    "ClosedFaceLocalityContract",
    "Work79IncidenceGap",
    "SchemaBoundRow",
    "FiniteSchemaBudget",
    "OppositePairChallenge",
    "UniformFiniteLocalityNoGo",
    "MinimalEnrichmentRoute",
    "Work111Report",
    "canonical_section_word",
    "realize_canonical_section",
    "build_section_representation_split",
    "build_swap_identity_lift",
    "build_work79_incidence_gap",
    "build_finite_schema_budget",
    "build_opposite_pair_challenge",
    "build_uniform_finite_locality_no_go",
    "build_minimal_enrichment_route",
    "build_work111_report",
]


WORK111_DISPOSITION_IDENTIFIER = (
    "audit6/work111/occurrence-wallet-finite-locality-disposition/v1"
)
WORK80_PYTHON_SHA256 = (
    "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"
)
WORK80_LEAN_SHA256 = (
    "0411a9fef1a7c9376b44faf245a6a110a301fd31fe0082fff49ef7fc58d207b3"
)
WORK86_PYTHON_SHA256 = (
    "8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9"
)
WORK86_LEAN_SHA256 = (
    "ffa48b8c36e32cc8c4e0f766d4cdef36162eb454ec9833991782cb2cd0756ffd"
)
AUDIT4_CONTRACTS_SHA256 = (
    "5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74"
)
COLLARED_ZERO_PACHNER_SHA256 = (
    "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50"
)
DEFECT_WALLET_SHA256 = (
    "16350e8f20e84f4db69a35da21906b7d54680bbaed121d7013555eb35ad70952"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _valid_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _word_payload(word: gn.OccurrenceWord) -> tuple[tuple[int, tuple[int, ...]], ...]:
    if type(word) is not gn.OccurrenceWord:
        raise TypeError("an occurrence payload needs one exact Work-86 word")
    return tuple((row.sign, row.atoms) for row in word.occurrences)


def _srepr(value: sp.Expr) -> str:
    return sp.srepr(sp.expand(value))


@dataclass(frozen=True)
class CanonicalSectionWord:
    """The exact quotient consumed by executable Work-80 ``G``."""

    entries: tuple[tuple[int, tuple[int, ...]], ...]

    def __post_init__(self) -> None:
        if (
            type(self.entries) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not int
                or row[0] not in (-1, 1)
                or type(row[1]) is not tuple
                or any(type(atom) is not int or atom < 0 for atom in row[1])
                for row in self.entries
            )
        ):
            raise TypeError("canonical section entries are exact signed atom tuples")
        if tuple(sorted(self.entries)) != self.entries:
            raise ValueError("a canonical section word must be occurrence-sorted")
        if any(tuple(sorted(atoms)) != atoms for _, atoms in self.entries):
            raise ValueError("every canonical section occurrence must be factor-sorted")


def canonical_section_word(word: gn.OccurrenceWord) -> CanonicalSectionWord:
    """Replay both Python canonicalizations without calling ``G`` or ``Phi``."""

    if type(word) is not gn.OccurrenceWord:
        raise TypeError("canonical section erasure needs one exact Work-86 word")
    return CanonicalSectionWord(tuple(sorted(
        (row.sign, tuple(sorted(row.atoms))) for row in word.occurrences
    )))


def realize_canonical_section(word: gn.OccurrenceWord) -> am.Macroball:
    """Map an ordered Work-86 word through the executable canonical-bag section."""

    canonical = canonical_section_word(word)
    return am.G(tuple(
        am.SignedOccurrence(sign, atoms) for sign, atoms in canonical.entries
    ))


class RejectedLiftStatus(str, Enum):
    CANONICAL_QUOTIENT_IDENTITY = "canonical-quotient-identity-only"
    CONDITIONAL_FACE_PERSISTENCE_NO_GO = "conditional-face-persistence-no-go"
    FAITHFUL_GEOMETRIC_LIFT_OPEN = "faithful-geometric-lift-open"
    FAITHFUL_ORDERED_PORT_LIFT_OPEN = "faithful-ordered-port-lift-open"


@dataclass(frozen=True)
class SectionRepresentationSplit:
    python_source_sha256: str
    lean_source_sha256: str
    python_sorts_factors: bool
    python_sorts_occurrences: bool
    lean_raw_section_decodes_exact_list: bool
    lean_section_coverage_conditional: bool
    common_faithful_section_claim_available: bool
    split_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.python_source_sha256,
            self.lean_source_sha256,
            self.python_sorts_factors,
            self.python_sorts_occurrences,
            self.lean_raw_section_decodes_exact_list,
            self.lean_section_coverage_conditional,
            self.common_faithful_section_claim_available,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        root = Path(__file__).resolve().parents[1]
        python_path = root / "apoly/arithmetic_macroball.py"
        lean_path = root / "env-lean/EnvLean/ArithmeticMacroball.lean"
        python_source = python_path.read_text()
        lean_source = lean_path.read_text()
        return (
            self.python_source_sha256 == WORK80_PYTHON_SHA256
            == _file_sha256(python_path)
            and self.lean_source_sha256 == WORK80_LEAN_SHA256
            == _file_sha256(lean_path)
            and self.python_sorts_factors is True
            and self.python_sorts_occurrences is True
            and self.lean_raw_section_decodes_exact_list is True
            and self.lean_section_coverage_conditional is True
            and self.common_faithful_section_claim_available is False
            and 'object.__setattr__(self, "atoms", tuple(sorted(self.atoms)))'
            in python_source
            and 'object.__setattr__(self, "occurrences", tuple(sorted(self.occurrences)))'
            in python_source
            and "bag = raw_occurrence_bag(occurrences)" in python_source
            and "occurrenceList_G_of_coverageWitness" in lean_source
            and "occurrenceList (G implementation occurrences).sphere.boundary ="
            in lean_source
            and "FormalZeroPortSectionCoverageDebt" in lean_source
            and self.split_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_section_representation_split() -> SectionRepresentationSplit:
    provisional = SectionRepresentationSplit(
        WORK80_PYTHON_SHA256,
        WORK80_LEAN_SHA256,
        True,
        True,
        True,
        True,
        False,
        "",
    )
    result = SectionRepresentationSplit(
        provisional.python_source_sha256,
        provisional.lean_source_sha256,
        provisional.python_sorts_factors,
        provisional.python_sorts_occurrences,
        provisional.lean_raw_section_decodes_exact_list,
        provisional.lean_section_coverage_conditional,
        provisional.common_faithful_section_claim_available,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-80 section representation split failed replay")
    return result


@dataclass(frozen=True)
class SwapIdentityLift:
    kind: gn.OccurrenceRuleKind
    step: gn.OccurrenceStep
    source_canonical: CanonicalSectionWord
    target_canonical: CanonicalSectionWord
    source_macroball_digest: str
    target_macroball_digest: str
    status: RejectedLiftStatus
    lift_length: int
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            _word_payload(self.step.source),
            _word_payload(self.step.target),
            self.step.word_index,
            self.step.factor_index,
            self.source_canonical.entries,
            self.target_canonical.entries,
            self.source_macroball_digest,
            self.target_macroball_digest,
            self.status.value,
            self.lift_length,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if self.kind not in (
            gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP,
            gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
        ):
            return False
        try:
            source = realize_canonical_section(self.step.source)
            target = realize_canonical_section(self.step.target)
        except (TypeError, ValueError, AssertionError):
            return False
        return (
            self.step.kind is self.kind
            and self.step.verifies()
            and self.step.source != self.step.target
            and self.source_canonical == canonical_section_word(self.step.source)
            and self.target_canonical == canonical_section_word(self.step.target)
            and self.source_canonical == self.target_canonical
            and self.source_macroball_digest == source.canonical_digest()
            and self.target_macroball_digest == target.canonical_digest()
            and source == target
            and self.source_macroball_digest == self.target_macroball_digest
            and self.status is RejectedLiftStatus.CANONICAL_QUOTIENT_IDENTITY
            and self.lift_length == 0
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_swap_identity_lift(step: gn.OccurrenceStep) -> SwapIdentityLift:
    if (
        type(step) is not gn.OccurrenceStep
        or not step.verifies()
        or step.kind not in (
            gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP,
            gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
        )
    ):
        raise TypeError("a quotient identity needs one verified Work-86 swap")
    source_canonical = canonical_section_word(step.source)
    target_canonical = canonical_section_word(step.target)
    if source_canonical != target_canonical:
        raise ValueError("the supplied swap does not vanish under canonical erasure")
    source = realize_canonical_section(step.source)
    target = realize_canonical_section(step.target)
    provisional = SwapIdentityLift(
        step.kind,
        step,
        source_canonical,
        target_canonical,
        source.canonical_digest(),
        target.canonical_digest(),
        RejectedLiftStatus.CANONICAL_QUOTIENT_IDENTITY,
        0,
        "",
    )
    result = SwapIdentityLift(
        provisional.kind,
        provisional.step,
        provisional.source_canonical,
        provisional.target_canonical,
        provisional.source_macroball_digest,
        provisional.target_macroball_digest,
        provisional.status,
        provisional.lift_length,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-111 quotient identity failed replay")
    return result


@dataclass(frozen=True)
class ClosedFaceLocalityContract:
    bound_policy: a4.BoundPolicy
    face_selection: str
    shared_label_rule: str
    unchanged_context_rule: str
    structural_rule: str
    vertical_rule: str
    relation_to_executable_work79: str
    forbidden_shortcuts: tuple[str, ...]
    contract_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.bound_policy.value,
            self.face_selection,
            self.shared_label_rule,
            self.unchanged_context_rule,
            self.structural_rule,
            self.vertical_rule,
            self.relation_to_executable_work79,
            self.forbidden_shortcuts,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.bound_policy is a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE
            and self.face_selection
            == "a changed semantic face carries its complete finite vertex/edge incidence in the selected closed patch"
            and self.shared_label_rule
            == "an interface semantic vertex and its label agree literally before and after"
            and self.unchanged_context_rule
            == "the complement is literal and no cell or label in it is changed or deleted"
            and self.structural_rule
            == "declared oriented reindexings preserve active-face valence and lineage"
            and self.vertical_rule
            == "vertical carrier moves preserve the literal semantic boundary"
            and self.relation_to_executable_work79
            == "strict additional premise: executable Work-79 LocalSchema does not derive complete ambient face incidence or BoundedFacePersistence"
            and self.forbidden_shortcuts == (
                "no atom-list or cyclic-face metavariable may hide changed incidence",
                "no whole occurrence may be deleted through a bounded port as context",
                "no requested target, Phi oracle, or polynomial equality guard is admitted",
            )
            and self.contract_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def _build_closed_face_locality_contract() -> ClosedFaceLocalityContract:
    provisional = ClosedFaceLocalityContract(
        a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
        "a changed semantic face carries its complete finite vertex/edge incidence in the selected closed patch",
        "an interface semantic vertex and its label agree literally before and after",
        "the complement is literal and no cell or label in it is changed or deleted",
        "declared oriented reindexings preserve active-face valence and lineage",
        "vertical carrier moves preserve the literal semantic boundary",
        "strict additional premise: executable Work-79 LocalSchema does not derive complete ambient face incidence or BoundedFacePersistence",
        (
            "no atom-list or cyclic-face metavariable may hide changed incidence",
            "no whole occurrence may be deleted through a bounded port as context",
            "no requested target, Phi oracle, or polynomial equality guard is admitted",
        ),
        "",
    )
    result = ClosedFaceLocalityContract(
        provisional.bound_policy,
        provisional.face_selection,
        provisional.shared_label_rule,
        provisional.unchanged_context_rule,
        provisional.structural_rule,
        provisional.vertical_rule,
        provisional.relation_to_executable_work79,
        provisional.forbidden_shortcuts,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the closed-face locality contract failed replay")
    return result


def _work79_opaque_face_delete_schema() -> a4.LocalSchema:
    """One exact Work-79 AST accepted without recording face incidence."""

    zero = a4.LabelTerm(a4.LabelTermKind.CONSTANT, "0")
    before = a4.FinitePatchPattern(
        nodes=(
            a4.PatchNode("v", a4.PatchNodeSort.SEMANTIC_VERTEX, zero),
            a4.PatchNode("f", a4.PatchNodeSort.FACE, None),
        ),
        incidences=(),
        interface_nodes=("v",),
    )
    after = a4.FinitePatchPattern(
        nodes=(a4.PatchNode("v", a4.PatchNodeSort.SEMANTIC_VERTEX, zero),),
        incidences=(),
        interface_nodes=("v",),
    )
    return a4.LocalSchema(
        "mh_work111_adversarial_opaque_face_delete",
        "mh_work111_adversarial_incidence_gap",
        a4.GeneratorLevel.SCHEMA,
        before,
        after,
        a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )


@dataclass(frozen=True)
class Work79IncidenceGap:
    work79_source_sha256: str
    schema_identifier: str
    schema_digest: str
    changed_incidence_bound: int
    before_face_count: int
    before_recorded_face_incidence_count: int
    after_face_count: int
    accepted_by_work79_syntax: bool
    complete_face_incidence_derived: bool
    bounded_face_persistence_derived: bool
    conclusion: str
    gap_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work79_source_sha256,
            self.schema_identifier,
            self.schema_digest,
            self.changed_incidence_bound,
            self.before_face_count,
            self.before_recorded_face_incidence_count,
            self.after_face_count,
            self.accepted_by_work79_syntax,
            self.complete_face_incidence_derived,
            self.bounded_face_persistence_derived,
            self.conclusion,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        root = Path(__file__).resolve().parents[1]
        schema = _work79_opaque_face_delete_schema()
        before_faces = tuple(
            row.identifier for row in schema.before.nodes
            if row.sort is a4.PatchNodeSort.FACE
        )
        after_faces = tuple(
            row.identifier for row in schema.after.nodes
            if row.sort is a4.PatchNodeSort.FACE
        )
        face_incidence = tuple(
            row for row in schema.before.incidences
            if row.lower in before_faces or row.upper in before_faces
        )
        return (
            self.work79_source_sha256 == AUDIT4_CONTRACTS_SHA256
            == _file_sha256(root / "apoly/audit4_contracts.py")
            and self.schema_identifier == schema.identifier
            == "mh_work111_adversarial_opaque_face_delete"
            and self.schema_digest == a4._schema_payload_digest(schema)
            and self.changed_incidence_bound == schema.bound.changed_incidence_bound == 2
            and self.before_face_count == len(before_faces) == 1
            and self.before_recorded_face_incidence_count == len(face_incidence) == 0
            and self.after_face_count == len(after_faces) == 0
            and self.accepted_by_work79_syntax is True
            and self.complete_face_incidence_derived is False
            and self.bounded_face_persistence_derived is False
            and self.conclusion
            == "Work-79 finite-AST well-formedness alone permits deletion of an opaque FACE node, so the conditional face-persistence theorem is not instantiated for Work-79 or v3.1"
            and self.gap_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work79_incidence_gap() -> Work79IncidenceGap:
    root = Path(__file__).resolve().parents[1]
    schema = _work79_opaque_face_delete_schema()
    provisional = Work79IncidenceGap(
        _file_sha256(root / "apoly/audit4_contracts.py"),
        schema.identifier,
        a4._schema_payload_digest(schema),
        schema.bound.changed_incidence_bound,
        1,
        0,
        0,
        True,
        False,
        False,
        "Work-79 finite-AST well-formedness alone permits deletion of an opaque FACE node, so the conditional face-persistence theorem is not instantiated for Work-79 or v3.1",
        "",
    )
    result = Work79IncidenceGap(
        provisional.work79_source_sha256,
        provisional.schema_identifier,
        provisional.schema_digest,
        provisional.changed_incidence_bound,
        provisional.before_face_count,
        provisional.before_recorded_face_incidence_count,
        provisional.after_face_count,
        provisional.accepted_by_work79_syntax,
        provisional.complete_face_incidence_derived,
        provisional.bounded_face_persistence_derived,
        provisional.conclusion,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the exact Work-79 incidence-gap witness failed replay")
    return result


@dataclass(frozen=True, order=True)
class SchemaBoundRow:
    identifier: str
    family_identifier: str
    changed_incidence_bound: int
    outer_interface_bound: int
    schema_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.family_identifier,
            self.changed_incidence_bound,
            self.outer_interface_bound,
            self.schema_digest,
        )

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str
            and bool(self.identifier)
            and type(self.family_identifier) is str
            and bool(self.family_identifier)
            and type(self.changed_incidence_bound) is int
            and self.changed_incidence_bound > 0
            and type(self.outer_interface_bound) is int
            and self.outer_interface_bound > 0
            and _valid_digest(self.schema_digest)
        )


def _schema_bound_row(schema: a4.LocalSchema) -> SchemaBoundRow:
    if type(schema) is not a4.LocalSchema:
        raise TypeError("a schema-bound row needs one exact Work-79 schema")
    return SchemaBoundRow(
        schema.identifier,
        schema.family_identifier,
        schema.bound.changed_incidence_bound,
        schema.bound.outer_interface_bound,
        a4._schema_payload_digest(schema),
    )


def _registered_contextual_schemas() -> tuple[a4.LocalSchema, ...]:
    collared = cz.build_collared_v3_presentation()
    wallets = dw.build_defect_wallet_presentation()
    return (
        *(row.local_schema for row in collared.schema_cells),
        *(row.local_schema for row in wallets.schemas),
    )


@dataclass(frozen=True)
class FiniteSchemaBudget:
    rows: tuple[SchemaBoundRow, ...]
    contextual_changed_incidence_max: int
    contextual_schema_count: int
    retained_ground_v2_count: int
    retained_structural_equation_count: int
    retained_vertical_schema_count: int
    tetrahedral_reindex_family_count: int
    scope: str
    whole_presentation_bound_certified: bool
    vertical_boundary_effect: str
    budget_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            tuple(row.canonical_payload for row in self.rows),
            self.contextual_changed_incidence_max,
            self.contextual_schema_count,
            self.retained_ground_v2_count,
            self.retained_structural_equation_count,
            self.retained_vertical_schema_count,
            self.tetrahedral_reindex_family_count,
            self.scope,
            self.whole_presentation_bound_certified,
            self.vertical_boundary_effect,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        expected = tuple(_schema_bound_row(row) for row in _registered_contextual_schemas())
        collared = cz.build_collared_v3_presentation()
        predecessor = vp.build_versioned_presentation_report()
        return (
            self.rows == expected
            and len(self.rows) == len({row.identifier for row in self.rows}) == 10
            and all(row.verifies() for row in self.rows)
            and self.contextual_changed_incidence_max
            == max(row.changed_incidence_bound for row in self.rows)
            == 124
            and self.contextual_schema_count == len(self.rows) == 10
            and self.retained_ground_v2_count
            == collared.retained_v2_directed_count == 4
            and self.retained_structural_equation_count
            == collared.retained_v2_structural_count
            == predecessor.total.computad.structural_equation_count == 2
            and self.retained_vertical_schema_count
            == predecessor.total.computad.vertical_schema_count == 4
            and self.tetrahedral_reindex_family_count == 1
            and collared.tetrahedral_reindex_family.verifies()
            and self.scope
            == "the four Work-109 and six Work-110 contextual LocalSchema rows only"
            and self.whole_presentation_bound_certified is False
            and self.vertical_boundary_effect
            == "the inherited Work-82 vertical schemas fix the semantic boundary literally, but their ambient face-persistence action is not certified here"
            and self.budget_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_finite_schema_budget() -> FiniteSchemaBudget:
    rows = tuple(_schema_bound_row(row) for row in _registered_contextual_schemas())
    provisional = FiniteSchemaBudget(
        rows,
        max(row.changed_incidence_bound for row in rows),
        len(rows),
        cz.build_collared_v3_presentation().retained_v2_directed_count,
        cz.build_collared_v3_presentation().retained_v2_structural_count,
        vp.build_versioned_presentation_report().total.computad.vertical_schema_count,
        1,
        "the four Work-109 and six Work-110 contextual LocalSchema rows only",
        False,
        "the inherited Work-82 vertical schemas fix the semantic boundary literally, but their ambient face-persistence action is not certified here",
        "",
    )
    result = FiniteSchemaBudget(
        provisional.rows,
        provisional.contextual_changed_incidence_max,
        provisional.contextual_schema_count,
        provisional.retained_ground_v2_count,
        provisional.retained_structural_equation_count,
        provisional.retained_vertical_schema_count,
        provisional.tetrahedral_reindex_family_count,
        provisional.scope,
        provisional.whole_presentation_bound_certified,
        provisional.vertical_boundary_effect,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-111 finite schema budget failed replay")
    return result


@dataclass(frozen=True)
class OppositePairChallenge:
    schema_bound: int
    degree: int
    atoms: tuple[int, ...]
    source_word: gn.OccurrenceWord
    target_word: gn.OccurrenceWord
    cancellation_step: gn.OccurrenceStep
    source_semantic_digest: str
    target_semantic_digest: str
    source_active_face_valences: tuple[int, int]
    target_active_face_count: int
    required_face_incidence_lower_bound: int
    source_phi_srepr: str
    target_phi_srepr: str
    source_collection_zero: bool
    target_literal_empty: bool
    challenge_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.schema_bound,
            self.degree,
            self.atoms,
            _word_payload(self.source_word),
            _word_payload(self.target_word),
            self.cancellation_step.kind.value,
            self.cancellation_step.word_index,
            self.source_semantic_digest,
            self.target_semantic_digest,
            self.source_active_face_valences,
            self.target_active_face_count,
            self.required_face_incidence_lower_bound,
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.source_collection_zero,
            self.target_literal_empty,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if type(self.schema_bound) is not int or self.schema_bound < 0:
            return False
        expected_degree = self.schema_bound + 1
        expected_atoms = (0,) * expected_degree
        expected_source_word = gn.OccurrenceWord((
            gn.OrderedSignedOccurrence(1, expected_atoms),
            gn.OrderedSignedOccurrence(-1, expected_atoms),
        ))
        expected_target_word = gn.OccurrenceWord(())
        expected_step = gn.OccurrenceStep(
            gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
            expected_source_word,
            expected_target_word,
            0,
        )
        try:
            source = realize_canonical_section(expected_source_word)
            target = realize_canonical_section(expected_target_word)
        except (TypeError, ValueError, AssertionError):
            return False
        active_source = tuple(
            len(face.cycle) for face in source.semantic.faces
            if am.face_is_active(source.semantic, face.identifier)
        )
        active_target = tuple(
            face for face in target.semantic.faces
            if am.face_is_active(target.semantic, face.identifier)
        )
        source_bag = am.raw_occurrence_bag(am.u_occurrences(source))
        target_bag = am.raw_occurrence_bag(am.u_occurrences(target))
        expected_bag = am.raw_occurrence_bag((
            am.SignedOccurrence(1, expected_atoms),
            am.SignedOccurrence(-1, expected_atoms),
        ))
        return (
            self.degree == expected_degree
            and self.atoms == expected_atoms
            and self.source_word == expected_source_word
            and self.target_word == expected_target_word
            and self.cancellation_step == expected_step
            and self.cancellation_step.verifies()
            and self.source_word.coefficient_table.entries == ()
            and self.target_word.coefficient_table.entries == ()
            and source_bag == expected_bag
            and target_bag == am.OccurrenceBag(())
            and self.source_semantic_digest == source.semantic.canonical_digest()
            and self.target_semantic_digest == target.semantic.canonical_digest()
            and self.source_semantic_digest != self.target_semantic_digest
            and self.source_active_face_valences == active_source
            == (expected_degree + 4, expected_degree + 4)
            and self.target_active_face_count == len(active_target) == 0
            and self.required_face_incidence_lower_bound == expected_degree + 4
            and self.required_face_incidence_lower_bound > self.schema_bound
            and self.source_phi_srepr == _srepr(am.phi_semantic(source))
            == self.target_phi_srepr == _srepr(am.phi_semantic(target))
            == _srepr(sp.Integer(0))
            and self.source_collection_zero is True
            and self.target_literal_empty is True
            and self.target_word.occurrences == ()
            and not am.u_occurrences(target)
            and self.challenge_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def build_opposite_pair_challenge(schema_bound: int) -> OppositePairChallenge:
    if type(schema_bound) is not int or schema_bound < 0:
        raise TypeError("a finite-locality challenge needs an exact nonnegative bound")
    degree = schema_bound + 1
    atoms = (0,) * degree
    source_word = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, atoms),
        gn.OrderedSignedOccurrence(-1, atoms),
    ))
    target_word = gn.OccurrenceWord(())
    step = gn.OccurrenceStep(
        gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
        source_word,
        target_word,
        0,
    )
    source = realize_canonical_section(source_word)
    target = realize_canonical_section(target_word)
    active_valences = tuple(
        len(face.cycle) for face in source.semantic.faces
        if am.face_is_active(source.semantic, face.identifier)
    )
    provisional = OppositePairChallenge(
        schema_bound,
        degree,
        atoms,
        source_word,
        target_word,
        step,
        source.semantic.canonical_digest(),
        target.semantic.canonical_digest(),
        active_valences,
        sum(am.face_is_active(target.semantic, face.identifier)
            for face in target.semantic.faces),
        degree + 4,
        _srepr(am.phi_semantic(source)),
        _srepr(am.phi_semantic(target)),
        source_word.coefficient_table.entries == (),
        target_word.occurrences == () and not am.u_occurrences(target),
        "",
    )
    result = OppositePairChallenge(
        provisional.schema_bound,
        provisional.degree,
        provisional.atoms,
        provisional.source_word,
        provisional.target_word,
        provisional.cancellation_step,
        provisional.source_semantic_digest,
        provisional.target_semantic_digest,
        provisional.source_active_face_valences,
        provisional.target_active_face_count,
        provisional.required_face_incidence_lower_bound,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.source_collection_zero,
        provisional.target_literal_empty,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("an opposite-pair challenge failed exact replay")
    return result


@dataclass(frozen=True)
class UniformFiniteLocalityNoGo:
    locality: ClosedFaceLocalityContract
    work79_incidence_gap: Work79IncidenceGap
    symbolic_degree_formula: str
    symbolic_active_face_valence_formula: str
    first_touch_argument: tuple[str, ...]
    current_budget: FiniteSchemaBudget
    current_challenge: OppositePairChallenge
    statuses: tuple[tuple[str, RejectedLiftStatus], ...]
    promoted_universal_collection_zero_discharge: bool
    unpromoted_extension_identifier: str
    theorem_name: str
    no_go_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.locality.contract_digest,
            self.work79_incidence_gap.gap_digest,
            self.symbolic_degree_formula,
            self.symbolic_active_face_valence_formula,
            self.first_touch_argument,
            self.current_budget.budget_digest,
            self.current_challenge.challenge_digest,
            tuple((name, status.value) for name, status in self.statuses),
            self.promoted_universal_collection_zero_discharge,
            self.unpromoted_extension_identifier,
            self.theorem_name,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        expected_statuses = (
            (gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP.value,
             RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN),
            (gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP.value,
             RejectedLiftStatus.FAITHFUL_ORDERED_PORT_LIFT_OPEN),
            (gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION.value,
             RejectedLiftStatus.CONDITIONAL_FACE_PERSISTENCE_NO_GO),
            (gn.OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH.value,
             RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN),
        )
        return (
            self.locality == _build_closed_face_locality_contract()
            and self.locality.verifies()
            and self.work79_incidence_gap == build_work79_incidence_gap()
            and self.work79_incidence_gap.verifies()
            and self.symbolic_degree_formula == "challenge_degree(B)=B+1"
            and self.symbolic_active_face_valence_formula
            == "valence(base(challenge_degree(B)))=B+5>B"
            and self.first_touch_argument == (
                "under BoundedFacePersistence, the source contains two distinct protected active degree-(B+1) base faces",
                "a path to the literal empty wallet must first change, delete, subdivide, or redecorate one tracked base face",
                "closed-face selection then carries at least B+5 vertex-face incidences",
                "this exceeds the uniform changed-incidence bound B",
                "structural reindexing preserves the tracked face and vertical moves preserve the semantic boundary",
            )
            and self.current_budget == build_finite_schema_budget()
            and self.current_budget.verifies()
            and self.current_challenge
            == build_opposite_pair_challenge(
                self.current_budget.contextual_changed_incidence_max
            )
            and self.current_challenge.verifies()
            and self.statuses == expected_statuses
            and self.promoted_universal_collection_zero_discharge is False
            and self.unpromoted_extension_identifier
            == "M_total/post-audit5/occurrence-wallet/v3.2/not-promoted"
            and self.theorem_name
            == "no_uniform_bounded_oppositePair_discharge"
            and self.no_go_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_uniform_finite_locality_no_go() -> UniformFiniteLocalityNoGo:
    budget = build_finite_schema_budget()
    statuses = (
        (gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP.value,
         RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN),
        (gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP.value,
         RejectedLiftStatus.FAITHFUL_ORDERED_PORT_LIFT_OPEN),
        (gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION.value,
         RejectedLiftStatus.CONDITIONAL_FACE_PERSISTENCE_NO_GO),
        (gn.OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH.value,
         RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN),
    )
    provisional = UniformFiniteLocalityNoGo(
        _build_closed_face_locality_contract(),
        build_work79_incidence_gap(),
        "challenge_degree(B)=B+1",
        "valence(base(challenge_degree(B)))=B+5>B",
        (
            "under BoundedFacePersistence, the source contains two distinct protected active degree-(B+1) base faces",
            "a path to the literal empty wallet must first change, delete, subdivide, or redecorate one tracked base face",
            "closed-face selection then carries at least B+5 vertex-face incidences",
            "this exceeds the uniform changed-incidence bound B",
            "structural reindexing preserves the tracked face and vertical moves preserve the semantic boundary",
        ),
        budget,
        build_opposite_pair_challenge(budget.contextual_changed_incidence_max),
        statuses,
        False,
        "M_total/post-audit5/occurrence-wallet/v3.2/not-promoted",
        "no_uniform_bounded_oppositePair_discharge",
        "",
    )
    result = UniformFiniteLocalityNoGo(
        provisional.locality,
        provisional.work79_incidence_gap,
        provisional.symbolic_degree_formula,
        provisional.symbolic_active_face_valence_formula,
        provisional.first_touch_argument,
        provisional.current_budget,
        provisional.current_challenge,
        provisional.statuses,
        provisional.promoted_universal_collection_zero_discharge,
        provisional.unpromoted_extension_identifier,
        provisional.theorem_name,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-111 uniform finite-locality no-go failed replay")
    return result


@dataclass(frozen=True)
class MinimalEnrichmentRoute:
    identifier: str
    construction: tuple[str, ...]
    required_scope_changes: tuple[str, ...]
    first_unproved_bridge: str
    permitted_claim: str
    forbidden_claim: str
    route_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.construction,
            self.required_scope_changes,
            self.first_unproved_bridge,
            self.permitted_claim,
            self.forbidden_claim,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.identifier == "audit6/minimal-factorized-wallet-enrichment/v1"
            and self.construction == (
                "replace each active high-valence monomial face by bounded sign, factor, seam, and port tiles in an enriched wallet syntax",
                "compile factor swaps by adjacent tile switches and opposite cancellation by a degree-linear zipper/peeling path",
                "use a fixed port spine for occurrence swaps and a fixed leaf-pruning rule for literal terminal emptiness",
                "or transfer the polynomial weight to a tree-cotree Morse critical two-cell in the Work-113 localization",
            )
            and self.required_scope_changes == (
                "the wallet object is factorized or polynomially weighted rather than the literal Work-80 active macroface",
                "the category explicitly localizes at the new tiling/Morse comparison cells",
                "reflection to literal vertex-product geometry remains a separate theorem",
            )
            and self.first_unproved_bridge
            == "a literal bounded-cell comparison from the current high-valence Work-80 G face to the modular or Morse wallet"
            and self.permitted_claim
            == "a global classification may be proved in the explicitly enriched or Morse-localized category"
            and self.forbidden_claim
            == "the enrichment cannot be reported as a path in the original finite Work-79 face-atomic category"
            and self.route_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_minimal_enrichment_route() -> MinimalEnrichmentRoute:
    provisional = MinimalEnrichmentRoute(
        "audit6/minimal-factorized-wallet-enrichment/v1",
        (
            "replace each active high-valence monomial face by bounded sign, factor, seam, and port tiles in an enriched wallet syntax",
            "compile factor swaps by adjacent tile switches and opposite cancellation by a degree-linear zipper/peeling path",
            "use a fixed port spine for occurrence swaps and a fixed leaf-pruning rule for literal terminal emptiness",
            "or transfer the polynomial weight to a tree-cotree Morse critical two-cell in the Work-113 localization",
        ),
        (
            "the wallet object is factorized or polynomially weighted rather than the literal Work-80 active macroface",
            "the category explicitly localizes at the new tiling/Morse comparison cells",
            "reflection to literal vertex-product geometry remains a separate theorem",
        ),
        "a literal bounded-cell comparison from the current high-valence Work-80 G face to the modular or Morse wallet",
        "a global classification may be proved in the explicitly enriched or Morse-localized category",
        "the enrichment cannot be reported as a path in the original finite Work-79 face-atomic category",
        "",
    )
    result = MinimalEnrichmentRoute(
        provisional.identifier,
        provisional.construction,
        provisional.required_scope_changes,
        provisional.first_unproved_bridge,
        provisional.permitted_claim,
        provisional.forbidden_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the minimal enrichment route failed replay")
    return result


def _factor_swap_fixture() -> gn.OccurrenceStep:
    source = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, (3, 1, 2)),
        gn.OrderedSignedOccurrence(-1, (7,)),
    ))
    target = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, (1, 3, 2)),
        gn.OrderedSignedOccurrence(-1, (7,)),
    ))
    return gn.OccurrenceStep(
        gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP,
        source,
        target,
        0,
        0,
    )


def _occurrence_swap_fixture() -> gn.OccurrenceStep:
    left = gn.OrderedSignedOccurrence(1, (3, 1))
    right = gn.OrderedSignedOccurrence(-1, (2,))
    tail = gn.OrderedSignedOccurrence(1, ())
    return gn.OccurrenceStep(
        gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
        gn.OccurrenceWord((left, right, tail)),
        gn.OccurrenceWord((right, left, tail)),
        0,
    )


@dataclass(frozen=True)
class Work111Report:
    identifier: str
    predecessor_presentation_digest: str
    foundation_source_pins: tuple[tuple[str, str], ...]
    work80_python_sha256: str
    work80_lean_sha256: str
    work86_python_sha256: str
    work86_lean_sha256: str
    lean_source_sha256: str
    lean_theorems: tuple[str, ...]
    representation_split: SectionRepresentationSplit
    swap_identities: tuple[SwapIdentityLift, SwapIdentityLift]
    no_go: UniformFiniteLocalityNoGo
    challenge_panel: tuple[OppositePairChallenge, ...]
    enrichment_route: MinimalEnrichmentRoute
    disposition: str
    scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.predecessor_presentation_digest,
            self.foundation_source_pins,
            self.work80_python_sha256,
            self.work80_lean_sha256,
            self.work86_python_sha256,
            self.work86_lean_sha256,
            self.lean_source_sha256,
            self.lean_theorems,
            self.representation_split.split_digest,
            tuple(row.certificate_digest for row in self.swap_identities),
            self.no_go.no_go_digest,
            tuple(row.challenge_digest for row in self.challenge_panel),
            self.enrichment_route.route_digest,
            self.disposition,
            self.scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        root = Path(__file__).resolve().parents[1]
        lean_path = root / "env-lean/EnvLean/OccurrenceWalletObstruction.lean"
        lean_source = lean_path.read_text()
        expected_panel = tuple(
            build_opposite_pair_challenge(bound) for bound in (1, 4, 16, 124)
        )
        return (
            self.identifier == WORK111_DISPOSITION_IDENTIFIER
            and self.predecessor_presentation_digest
            == dw.build_defect_wallet_presentation().presentation_digest
            == "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de"
            and self.foundation_source_pins == (
                ("apoly/audit4_contracts.py", AUDIT4_CONTRACTS_SHA256),
                ("apoly/collared_zero_pachner.py", COLLARED_ZERO_PACHNER_SHA256),
                ("apoly/defect_wallet.py", DEFECT_WALLET_SHA256),
            )
            and all(_file_sha256(root / path) == digest
                    for path, digest in self.foundation_source_pins)
            and self.work80_python_sha256 == WORK80_PYTHON_SHA256
            == _file_sha256(root / "apoly/arithmetic_macroball.py")
            and self.work80_lean_sha256 == WORK80_LEAN_SHA256
            == _file_sha256(root / "env-lean/EnvLean/ArithmeticMacroball.lean")
            and self.work86_python_sha256 == WORK86_PYTHON_SHA256
            == _file_sha256(root / "apoly/geometric_normalization.py")
            and self.work86_lean_sha256 == WORK86_LEAN_SHA256
            == _file_sha256(root / "env-lean/EnvLean/GeometricKernelReduction.lean")
            and self.lean_source_sha256 == _file_sha256(lean_path)
            and self.lean_theorems == (
                "map_occurrenceConnected",
                "collectionZero_wallet_reduces_canonicalEmpty",
                "canonicalWord_adjacentFactorSwap",
                "canonicalWord_adjacentOccurrenceSwap",
                "faithfulRawSection_decodes_exactly",
                "challengeFace_exceeds_bound",
                "work80_challenge_base_exceeds_bound",
                "faceProtected_path",
                "no_path_to_faceAbsent",
                "no_uniform_bounded_oppositePair_discharge",
            )
            and all(f"theorem {name}" in lean_source for name in self.lean_theorems)
            and self.representation_split == build_section_representation_split()
            and self.representation_split.verifies()
            and self.swap_identities == (
                build_swap_identity_lift(_factor_swap_fixture()),
                build_swap_identity_lift(_occurrence_swap_fixture()),
            )
            and all(row.verifies() for row in self.swap_identities)
            and self.no_go == build_uniform_finite_locality_no_go()
            and self.no_go.verifies()
            and self.challenge_panel == expected_panel
            and tuple(row.schema_bound for row in self.challenge_panel)
            == (1, 4, 16, 124)
            and all(row.verifies() for row in self.challenge_panel)
            and self.enrichment_route == build_minimal_enrichment_route()
            and self.enrichment_route.verifies()
            and self.disposition
            == "conditional-face-persistence-obstruction; concrete-work79-occurrence-lift-open"
            and self.scope
            == "the Work-80 face-atomic G encoding under the additional BoundedFacePersistence premise; executable Work-79 and the concrete v3.1 Pachner relation are not instantiated"
            and self.nonclaims == (
                "the canonical Python swap identities are quotient identities, not faithful ordered-wallet cells",
                "faithful factor, ordered occurrence-port, and opposite-pair birth lifts remain open",
                "only opposite-pair cancellation is ruled out, and only conditionally on BoundedFacePersistence",
                "BoundedFacePersistence is stronger than the Work-79 finite AST and is not instantiated for the concrete v3.1 relation",
                "the value 124 bounds only ten contextual Work-109/110 schemas, not the whole inherited presentation",
                "the no-go does not apply to an explicitly factorized, input-dependent, infinite, or Morse-localized wallet category",
                "the generic Lean adapter is conditional on actual geometric lifts and does not construct them",
                "no geometric-kernel completeness theorem or arbitrary-sphere normalization theorem is used or proved",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work111_report() -> Work111Report:
    root = Path(__file__).resolve().parents[1]
    lean_path = root / "env-lean/EnvLean/OccurrenceWalletObstruction.lean"
    lean_theorems = (
        "map_occurrenceConnected",
        "collectionZero_wallet_reduces_canonicalEmpty",
        "canonicalWord_adjacentFactorSwap",
        "canonicalWord_adjacentOccurrenceSwap",
        "faithfulRawSection_decodes_exactly",
        "challengeFace_exceeds_bound",
        "work80_challenge_base_exceeds_bound",
        "faceProtected_path",
        "no_path_to_faceAbsent",
        "no_uniform_bounded_oppositePair_discharge",
    )
    nonclaims = (
        "the canonical Python swap identities are quotient identities, not faithful ordered-wallet cells",
        "faithful factor, ordered occurrence-port, and opposite-pair birth lifts remain open",
        "only opposite-pair cancellation is ruled out, and only conditionally on BoundedFacePersistence",
        "BoundedFacePersistence is stronger than the Work-79 finite AST and is not instantiated for the concrete v3.1 relation",
        "the value 124 bounds only ten contextual Work-109/110 schemas, not the whole inherited presentation",
        "the no-go does not apply to an explicitly factorized, input-dependent, infinite, or Morse-localized wallet category",
        "the generic Lean adapter is conditional on actual geometric lifts and does not construct them",
        "no geometric-kernel completeness theorem or arbitrary-sphere normalization theorem is used or proved",
    )
    provisional = Work111Report(
        WORK111_DISPOSITION_IDENTIFIER,
        dw.build_defect_wallet_presentation().presentation_digest,
        (
            ("apoly/audit4_contracts.py", AUDIT4_CONTRACTS_SHA256),
            ("apoly/collared_zero_pachner.py", COLLARED_ZERO_PACHNER_SHA256),
            ("apoly/defect_wallet.py", DEFECT_WALLET_SHA256),
        ),
        WORK80_PYTHON_SHA256,
        WORK80_LEAN_SHA256,
        WORK86_PYTHON_SHA256,
        WORK86_LEAN_SHA256,
        _file_sha256(lean_path),
        lean_theorems,
        build_section_representation_split(),
        (
            build_swap_identity_lift(_factor_swap_fixture()),
            build_swap_identity_lift(_occurrence_swap_fixture()),
        ),
        build_uniform_finite_locality_no_go(),
        tuple(build_opposite_pair_challenge(bound) for bound in (1, 4, 16, 124)),
        build_minimal_enrichment_route(),
        "conditional-face-persistence-obstruction; concrete-work79-occurrence-lift-open",
        "the Work-80 face-atomic G encoding under the additional BoundedFacePersistence premise; executable Work-79 and the concrete v3.1 Pachner relation are not instantiated",
        nonclaims,
        "",
    )
    result = Work111Report(
        provisional.identifier,
        provisional.predecessor_presentation_digest,
        provisional.foundation_source_pins,
        provisional.work80_python_sha256,
        provisional.work80_lean_sha256,
        provisional.work86_python_sha256,
        provisional.work86_lean_sha256,
        provisional.lean_source_sha256,
        provisional.lean_theorems,
        provisional.representation_split,
        provisional.swap_identities,
        provisional.no_go,
        provisional.challenge_panel,
        provisional.enrichment_route,
        provisional.disposition,
        provisional.scope,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-111 report failed exact replay")
    return result

"""Exact Work-112 disposition of the selected literal ``v3.1`` category.

Work 111 showed that generic Work-79 finite-AST well-formedness does not imply
face persistence.  This module proves a different statement: it recursively
opens the *selected* ``v3.1 -> v3 -> v2 -> Work85`` manifests and dispatches
only their six typed step variants.  Every contextual changed face in the ten
new schemas is a semantic triangle, the four retained horizontal cells are
ground tetrahedral cells, vertical moves fix the semantic base, and the
structural rows are total label-preserving cellular reindexings.

Consequently two semantic invariants survive every literal path:

* ``active_polygon_spectrum`` -- the multiset of valences of active semantic
  macrofaces of valence at least four; and
* ``polygon_spectrum`` -- the same multiset without the activity filter.

The first separates every ``G([+x^n,-x^n])`` from literal empty and separates
different degrees.  The second independently separates all-zero polygonal
prisms.  Both families lie in the exact ``Phi=0`` fibre.  No bounded-face
premise, path search, or finite-panel extrapolation is used.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sympy as sp

from . import arithmetic_macroball as am
from . import audit4_contracts as a4
from . import boundary_fibration as bf
from . import collared_zero_pachner as cz
from . import defect_wallet as dw
from . import kernel_falsifier as kf
from . import versioned_geometric_presentation as vp
from .proof_recognition import MacroballSnapshot


__all__ = [
    "V31_PRESENTATION_IDENTIFIER",
    "V31_PRESENTATION_DIGEST",
    "V31StepKind",
    "LadderStatus",
    "active_polygon_spectrum",
    "polygon_spectrum",
    "active_polygon_words",
    "SchemaFaceCensus",
    "GeneratorInventoryRow",
    "V31GeneratorInventory",
    "FamilyInvariantProof",
    "V31TotalStep",
    "V31TotalPath",
    "V31InvariantCertificate",
    "CancellationSpectrumWitness",
    "CancellationFamilyTheorem",
    "PrismSpectrumWitness",
    "PrismFamilyTheorem",
    "LiteralComponentInjectionCertificate",
    "TypedLadderArrow",
    "LiteralFibredDisposition",
    "certified_object",
    "build_generator_inventory",
    "build_v31_invariant",
    "build_cancellation_witness",
    "build_cancellation_family_theorem",
    "all_zero_prism_macroball",
    "build_prism_witness",
    "build_prism_family_theorem",
    "build_representative_steps",
    "build_literal_fibred_disposition",
]


V31_PRESENTATION_IDENTIFIER = dw.DEFECT_WALLET_PRESENTATION_IDENTIFIER
V31_PRESENTATION_DIGEST = (
    "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de"
)
WORK109_PRESENTATION_DIGEST = (
    "bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af"
)
WORK102_PRESENTATION_DIGEST = (
    "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1"
)

FROZEN_SOURCE_PINS = (
    ("apoly/arithmetic_macroball.py",
     "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"),
    ("apoly/boundary_fibration.py",
     "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"),
    ("apoly/versioned_geometric_presentation.py",
     "ab281b689f158af72f943dada0db9ba8a9bf151f5a17c0787c41d51c775a5580"),
    ("apoly/collared_zero_pachner.py",
     "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50"),
    ("apoly/defect_wallet.py",
     "16350e8f20e84f4db69a35da21906b7d54680bbaed121d7013555eb35ad70952"),
    ("apoly/occurrence_wallet_obstruction.py",
     "9adcda559740342d14f092a510608afb675b05874d1f25c491adda6cf25e085d"),
    ("apoly/kernel_falsifier.py",
     "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9"),
    ("apoly/global_completion_contracts.py",
     "0344042b0c0cf893579b473c96810d08cc20867426562058e4c830938e663b47"),
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _srepr(value: sp.Expr) -> str:
    return sp.srepr(sp.expand(value))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _minimal_rotation(values: tuple[object, ...]) -> tuple[object, ...]:
    if not values:
        raise ValueError("a face word cannot be empty")
    return min(values[index:] + values[:index] for index in range(len(values)))


def _semantic(value: object) -> am.SemanticSphere:
    if type(value) is am.SemanticSphere:
        return value
    if type(value) is am.Macroball:
        return value.semantic
    if type(value) is MacroballSnapshot:
        return value.rebuild().semantic
    if type(value) is kf.CertifiedGBallObject:
        return value.semantic_macroball.rebuild().semantic
    raise TypeError("a Work-112 spectrum needs an exact semantic object")


def active_polygon_words(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot
    | kf.CertifiedGBallObject,
) -> tuple[tuple[tuple[str, int | None], ...], ...]:
    """Cyclic label words of active semantic macrofaces of valence >= 4.

    These are semantic faces, never triangles of the tagged refinement
    ``tau(S)``.  Multiplicity is retained and opposite signs are not
    cancelled.
    """

    sphere = _semantic(value)
    labels = sphere.label_map
    rows = []
    for face in sphere.faces:
        if len(face.cycle) < 4 or not am.face_is_active(sphere, face.identifier):
            continue
        word = tuple(
            (labels[vertex].kind.value, labels[vertex].atom_code)
            for vertex in face.cycle
        )
        rows.append(_minimal_rotation(word))
    return tuple(sorted(rows))


def active_polygon_spectrum(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot
    | kf.CertifiedGBallObject,
) -> tuple[int, ...]:
    """Valence multiset underlying :func:`active_polygon_words`."""

    return tuple(sorted(len(word) for word in active_polygon_words(value)))


def polygon_spectrum(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot
    | kf.CertifiedGBallObject,
) -> tuple[int, ...]:
    """All semantic macroface valences >= 4, with multiplicity."""

    sphere = _semantic(value)
    return tuple(sorted(
        len(face.cycle) for face in sphere.faces if len(face.cycle) >= 4
    ))


def certified_object(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot
    | bf.CertifiedFibreCarrier,
) -> kf.CertifiedGBallObject:
    """Build the Work-87 common endpoint type without resetting a supplied
    certified vertical history.
    """

    if type(value) is bf.CertifiedFibreCarrier:
        return kf.certified_gball_object(value)
    if type(value) is MacroballSnapshot:
        value = value.rebuild()
    if type(value) is am.SemanticSphere:
        value = am.canonical_macroball(value)
    if type(value) is not am.Macroball:
        raise TypeError("a literal endpoint needs a sphere, macroball, snapshot, or fibre")
    return kf.certified_gball_object(bf.canonical_fibre_carrier(value))


class V31StepKind(str, Enum):
    VERTICAL = "work82-vertical"
    V2_HORIZONTAL = "retained-v2-ground-horizontal"
    WORK85_STRUCTURAL = "retained-work85-total-structural"
    ZERO_PACHNER = "work109-collared-zero-pachner"
    TETRA_REINDEX = "work109-all-zero-tetra-reindex"
    WALLET_COMPOUND = "work110-wallet-compound"


@dataclass(frozen=True)
class GeneratorInventoryRow:
    kind: V31StepKind
    registry_identifier: str
    entry_ids: tuple[str, ...]
    slot_count: int
    occurrence_scope: str
    preservation_basis: str
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.registry_identifier,
            self.entry_ids,
            self.slot_count,
            self.occurrence_scope,
            self.preservation_basis,
        )

    def verifies(self) -> bool:
        return (
            type(self.kind) is V31StepKind
            and type(self.registry_identifier) is str
            and bool(self.registry_identifier)
            and type(self.entry_ids) is tuple
            and bool(self.entry_ids)
            and len(self.entry_ids) == len(set(self.entry_ids))
            and all(type(identifier) is str and identifier for identifier in self.entry_ids)
            and self.slot_count == len(self.entry_ids)
            and type(self.occurrence_scope) is str and bool(self.occurrence_scope)
            and type(self.preservation_basis) is str and bool(self.preservation_basis)
            and self.row_digest == _sha256(self.canonical_payload)
        )


def _inventory_row(
    kind: V31StepKind,
    registry: str,
    entry_ids: tuple[str, ...],
    scope: str,
    basis: str,
) -> GeneratorInventoryRow:
    provisional = GeneratorInventoryRow(
        kind, registry, entry_ids, len(entry_ids), scope, basis, ""
    )
    result = replace(provisional, row_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("a Work-112 inventory row failed replay")
    return result


def _face_degrees(pattern: a4.FinitePatchPattern) -> tuple[int, ...]:
    if type(pattern) is not a4.FinitePatchPattern:
        raise TypeError("a face census needs one exact Work-79 finite pattern")
    face_ids = {
        node.identifier for node in pattern.nodes
        if node.sort is a4.PatchNodeSort.FACE
    }
    counts = Counter(
        incidence.upper for incidence in pattern.incidences
        if incidence.upper in face_ids
    )
    return tuple(sorted(counts.get(identifier, 0) for identifier in face_ids))


@dataclass(frozen=True)
class SchemaFaceCensus:
    kind: V31StepKind
    schema_identifier: str
    schema_digest: str
    source_face_degrees: tuple[int, ...]
    target_face_degrees: tuple[int, ...]
    maximum_changed_face_valence: int
    context_policy: str
    census_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.schema_identifier,
            self.schema_digest,
            self.source_face_degrees,
            self.target_face_degrees,
            self.maximum_changed_face_valence,
            self.context_policy,
        )

    def _schema(self) -> a4.LocalSchema | None:
        if self.kind is V31StepKind.ZERO_PACHNER:
            matches = tuple(
                row.local_schema
                for row in cz.build_collared_v3_presentation().schema_cells
                if row.local_schema.identifier == self.schema_identifier
                and row.schema_digest == self.schema_digest
            )
        elif self.kind is V31StepKind.WALLET_COMPOUND:
            matches = tuple(
                row.local_schema
                for row in dw.build_defect_wallet_presentation().schemas
                if row.local_schema.identifier == self.schema_identifier
                and row.schema_digest == self.schema_digest
            )
        else:
            return None
        return matches[0] if len(matches) == 1 else None

    def verifies(self) -> bool:
        schema = self._schema()
        if schema is None:
            return False
        source = _face_degrees(schema.before)
        target = _face_degrees(schema.after)
        expected_context = {
            V31StepKind.ZERO_PACHNER:
                "typed occurrence partitions both face maps into triangular changed disks and one literal unchanged complement with common labels",
            V31StepKind.WALLET_COMPOUND:
                "typed occurrence partitions both face maps into triangular selected disks and the same certified literal wallet context",
        }[self.kind]
        return (
            source and target
            and self.source_face_degrees == source
            and self.target_face_degrees == target
            and set(source + target) == {3}
            and self.maximum_changed_face_valence == max(source + target) == 3
            and self.context_policy == expected_context
            and self.census_digest == _sha256(self.canonical_payload)
        )


def _schema_census(kind: V31StepKind, row: object) -> SchemaFaceCensus:
    schema = row.local_schema
    context = {
        V31StepKind.ZERO_PACHNER:
            "typed occurrence partitions both face maps into triangular changed disks and one literal unchanged complement with common labels",
        V31StepKind.WALLET_COMPOUND:
            "typed occurrence partitions both face maps into triangular selected disks and the same certified literal wallet context",
    }[kind]
    source = _face_degrees(schema.before)
    target = _face_degrees(schema.after)
    provisional = SchemaFaceCensus(
        kind,
        schema.identifier,
        row.schema_digest,
        source,
        target,
        max(source + target),
        context,
        "",
    )
    result = replace(
        provisional, census_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work-112 triangular schema census failed replay")
    return result


def _expected_inventory_rows() -> tuple[GeneratorInventoryRow, ...]:
    v2 = vp.build_versioned_total_move_presentation()
    v3 = cz.build_collared_v3_presentation()
    v31 = dw.build_defect_wallet_presentation()
    return (
        _inventory_row(
            V31StepKind.VERTICAL,
            "boundary_fibration.M_V",
            tuple(row.identifier for row in bf.M_V),
            "all verified occurrences in every certified fibre; identity-only vertical whiskering",
            "source.base equals target.base, so the semantic sphere and both polygon spectra are literal",
        ),
        _inventory_row(
            V31StepKind.V2_HORIZONTAL,
            v2.horizontal.identifier,
            tuple(row.identifier for row in v2.horizontal.certified_lifts),
            "four fixed whole-tetrahedron cells with no context or variable whiskering",
            "every endpoint semantic face is triangular, so both polygon spectra are empty",
        ),
        _inventory_row(
            V31StepKind.WORK85_STRUCTURAL,
            "E_geom/Work85/orientation-preserving-reindex",
            v2.computad.structural_equation_ids,
            "total label- and orientation-preserving cellular reindex occurrences",
            "the total face bijection preserves cycles, labels, activity, valence, and multiplicity",
        ),
        _inventory_row(
            V31StepKind.ZERO_PACHNER,
            v3.identifier,
            tuple(row.local_schema.identifier for row in v3.schema_cells),
            "all typed Work109 occurrences in arbitrary literal unchanged semantic complements",
            "all changed endpoint faces are triangles and the complete complement with common labels is literal",
        ),
        _inventory_row(
            V31StepKind.TETRA_REINDEX,
            v3.tetrahedral_reindex_family.identifier,
            (v3.tetrahedral_reindex_family.identifier,),
            "all verifying instances of the bounded all-zero oriented tetrahedral reindex family",
            "both whole-sphere endpoints have exactly four triangular semantic faces",
        ),
        _inventory_row(
            V31StepKind.WALLET_COMPOUND,
            v31.identifier,
            tuple(row.local_schema.identifier for row in v31.schemas),
            "all typed Work110 compound occurrences in certified disjoint-ID literal wallet contexts",
            "all selected endpoint faces are triangles and the same complete context cycles and labels are literal",
        ),
    )


@dataclass(frozen=True)
class V31GeneratorInventory:
    presentation_identifier: str
    presentation_digest: str
    work109_identifier: str
    work109_digest: str
    work102_identifier: str
    work102_digest: str
    work85_digest: str
    rows: tuple[GeneratorInventoryRow, ...]
    contextual_schema_census: tuple[SchemaFaceCensus, ...]
    retained_v2_generator_digests: tuple[str, ...]
    total_registered_slots: int
    exact_horizontal_directed_count: int
    exact_vertical_schema_count: int
    exact_old_structural_count: int
    exact_new_structural_family_count: int
    excluded_rows: tuple[str, ...]
    source_pins: tuple[tuple[str, str], ...]
    recursive_manifest_complete: bool
    inventory_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-v31-recursive-generator-inventory-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.work109_identifier,
            self.work109_digest,
            self.work102_identifier,
            self.work102_digest,
            self.work85_digest,
            tuple(row.row_digest for row in self.rows),
            tuple(row.census_digest for row in self.contextual_schema_census),
            self.retained_v2_generator_digests,
            self.total_registered_slots,
            self.exact_horizontal_directed_count,
            self.exact_vertical_schema_count,
            self.exact_old_structural_count,
            self.exact_new_structural_family_count,
            self.excluded_rows,
            self.source_pins,
            self.recursive_manifest_complete,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        try:
            v31 = dw.build_defect_wallet_presentation()
            v3 = cz.build_collared_v3_presentation()
            v2 = vp.build_versioned_total_move_presentation()
            old = kf.fixed_presentation_invariant()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        expected_rows = _expected_inventory_rows()
        expected_census = tuple(
            _schema_census(V31StepKind.ZERO_PACHNER, row)
            for row in v3.schema_cells
        ) + tuple(
            _schema_census(V31StepKind.WALLET_COMPOUND, row)
            for row in v31.schemas
        )
        root = _root()
        return (
            v31.verifies() and v3.verifies() and v2.verifies() and old.verifies()
            and self.presentation_identifier == v31.identifier
            == V31_PRESENTATION_IDENTIFIER
            and self.presentation_digest == v31.presentation_digest
            == V31_PRESENTATION_DIGEST
            and self.work109_identifier == v3.identifier
            and self.work109_digest == v31.predecessor_presentation_digest
            == v3.presentation_digest == WORK109_PRESENTATION_DIGEST
            and self.work102_identifier == v3.predecessor_identifier
            == v2.identifier
            and self.work102_digest == v3.predecessor_digest
            == v2.total_digest == WORK102_PRESENTATION_DIGEST
            and self.work85_digest == v2.predecessor_total_digest
            == old.guard.accepted_digest == kf.FROZEN_WORK85_TOTAL_DIGEST
            and self.rows == expected_rows
            and tuple(row.kind for row in self.rows) == tuple(V31StepKind)
            and all(row.verifies() for row in self.rows)
            and self.contextual_schema_census == expected_census
            and len(self.contextual_schema_census) == 10
            and all(row.verifies() for row in self.contextual_schema_census)
            and all(row.maximum_changed_face_valence == 3
                    for row in self.contextual_schema_census)
            and tuple(
                (len(row.source_face_degrees), len(row.target_face_degrees))
                for row in self.contextual_schema_census
            ) == ((2, 2), (2, 2), (1, 3), (3, 1),
                  (9, 13), (13, 9), (13, 13), (13, 13), (13, 9), (9, 13))
            and self.retained_v2_generator_digests
            == tuple(row.lift_digest for row in v2.horizontal.certified_lifts)
            and self.total_registered_slots == sum(row.slot_count for row in self.rows)
            == 21
            and self.exact_horizontal_directed_count
            == sum(row.slot_count for row in self.rows
                   if row.kind in (V31StepKind.V2_HORIZONTAL,
                                   V31StepKind.ZERO_PACHNER,
                                   V31StepKind.WALLET_COMPOUND))
            == 14
            and self.exact_vertical_schema_count == len(bf.M_V) == 4
            and self.exact_old_structural_count
            == len(v2.computad.structural_equation_ids) == 2
            and self.exact_new_structural_family_count == 1
            and self.excluded_rows == (
                "arbitrary Work-79 LocalSchema values, including opaque-face-delete",
                "Work-110 raw M_debt flips and category-coboundary bookkeeping",
                "Work-86 occurrence rules without an independently registered geometric lift",
                "the unpromoted v3.2 occurrence-wallet extension",
                "tagged-refinement tau(S) triangles treated as semantic macrofaces",
            )
            and self.source_pins == FROZEN_SOURCE_PINS
            and all((root / path).is_file()
                    and hashlib.sha256((root / path).read_bytes()).hexdigest() == digest
                    for path, digest in self.source_pins)
            and self.recursive_manifest_complete is True
            and self.inventory_digest == _sha256(self.canonical_payload)
        )

    def row(self, kind: V31StepKind) -> GeneratorInventoryRow:
        matches = tuple(row for row in self.rows if row.kind is kind)
        if len(matches) != 1:
            raise ValueError("the recursive inventory lost a unique step variant")
        return matches[0]


@lru_cache(maxsize=1)
def build_generator_inventory() -> V31GeneratorInventory:
    v31 = dw.build_defect_wallet_presentation()
    v3 = cz.build_collared_v3_presentation()
    v2 = vp.build_versioned_total_move_presentation()
    rows = _expected_inventory_rows()
    census = tuple(
        _schema_census(V31StepKind.ZERO_PACHNER, row)
        for row in v3.schema_cells
    ) + tuple(
        _schema_census(V31StepKind.WALLET_COMPOUND, row)
        for row in v31.schemas
    )
    provisional = V31GeneratorInventory(
        v31.identifier,
        v31.presentation_digest,
        v3.identifier,
        v3.presentation_digest,
        v2.identifier,
        v2.total_digest,
        v2.predecessor_total_digest,
        rows,
        census,
        tuple(row.lift_digest for row in v2.horizontal.certified_lifts),
        sum(row.slot_count for row in rows),
        14,
        4,
        2,
        1,
        (
            "arbitrary Work-79 LocalSchema values, including opaque-face-delete",
            "Work-110 raw M_debt flips and category-coboundary bookkeeping",
            "Work-86 occurrence rules without an independently registered geometric lift",
            "the unpromoted v3.2 occurrence-wallet extension",
            "tagged-refinement tau(S) triangles treated as semantic macrofaces",
        ),
        FROZEN_SOURCE_PINS,
        True,
        "",
    )
    result = replace(
        provisional, inventory_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the exhaustive Work-112 v3.1 inventory failed replay")
    return result


def _family_invariant_spec(
    kind: V31StepKind,
) -> tuple[str, str, tuple[str, ...]]:
    """Exact geometric data sent to the matching Lean constructor."""

    return {
        V31StepKind.VERTICAL: (
            "V31SemanticStep.vertical",
            "one verified VerticalMoveOccurrence bound to its certified source and transported target",
            (
                "the occurrence fixes FibreBase literally",
                "both certified endpoints rebuild that same semantic sphere",
                "H, P, and Phi equality follow from semantic identity",
            ),
        ),
        V31StepKind.V2_HORIZONTAL: (
            "V31SemanticStep.v2Ground",
            "one exact retained DirectedCertifiedLift with its ground endpoints",
            (
                "every source and target semantic face has valence below four",
                "the two cutoff-four spectra are therefore empty",
                "the certified ground lift supplies Phi equality",
            ),
        ),
        V31StepKind.WORK85_STRUCTURAL: (
            "V31SemanticStep.structural",
            "one guarded whole-sphere structural occurrence with a total oriented cellular isomorphism",
            (
                "the total face map is a bijection preserving oriented cycles",
                "the total vertex map preserves every label and hence activity",
                "transport derives H, P, and Phi equality",
            ),
        ),
        V31StepKind.ZERO_PACHNER: (
            "V31SemanticStep.zeroPachner",
            "one registered Work109 occurrence with exact source and target",
            (
                "selected source and target faces are all semantic triangles",
                "the remaining face cycles and their vertex labels are one literal common context",
                "zero changed-face products derive Phi equality",
            ),
        ),
        V31StepKind.TETRA_REINDEX: (
            "V31SemanticStep.tetraReindex",
            "one verifying member of the registered all-zero tetrahedral reindex family",
            (
                "every endpoint semantic face has valence below four",
                "the two cutoff-four spectra are therefore empty",
                "the all-zero reindex certificate supplies Phi equality",
            ),
        ),
        V31StepKind.WALLET_COMPOUND: (
            "V31SemanticStep.walletCompound",
            "one registered Work110 compound occurrence with exact augmented endpoints",
            (
                "selected source and target faces are all semantic triangles",
                "all remaining face cycles and incident labels are one literal wallet context",
                "the independently checked wallet balance derives Phi equality",
            ),
        ),
    }[kind]


@dataclass(frozen=True)
class FamilyInvariantProof:
    """Digest-bound bridge from one raw Python variant to one Lean constructor."""

    kind: V31StepKind
    inventory_row_digest: str
    lean_constructor: str
    admission_basis: str
    derived_obligations: tuple[str, ...]
    proof_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-family-invariant-proof-v1",
            self.kind.value,
            self.inventory_row_digest,
            self.lean_constructor,
            self.admission_basis,
            self.derived_obligations,
        )

    def verifies(self, inventory: V31GeneratorInventory) -> bool:
        if (
            type(inventory) is not V31GeneratorInventory
            or not inventory.verifies()
            or type(self.kind) is not V31StepKind
        ):
            return False
        constructor, admission, obligations = _family_invariant_spec(self.kind)
        lean_path = _root() / "env-lean/EnvLean/LiteralFibredDisposition.lean"
        return (
            self.inventory_row_digest == inventory.row(self.kind).row_digest
            and self.lean_constructor == constructor
            and self.admission_basis == admission
            and self.derived_obligations == obligations
            and lean_path.is_file()
            and f"| {constructor.split('.')[-1]}" in lean_path.read_text()
            and self.proof_digest == _sha256(self.canonical_payload)
        )


def _build_family_invariant_proofs(
    inventory: V31GeneratorInventory,
) -> tuple[FamilyInvariantProof, ...]:
    rows = []
    for kind in V31StepKind:
        constructor, admission, obligations = _family_invariant_spec(kind)
        provisional = FamilyInvariantProof(
            kind,
            inventory.row(kind).row_digest,
            constructor,
            admission,
            obligations,
            "",
        )
        result = replace(
            provisional, proof_digest=_sha256(provisional.canonical_payload)
        )
        if not result.verifies(inventory):
            raise AssertionError("a Work-112 family invariant proof failed replay")
        rows.append(result)
    return tuple(rows)


def _vertical_id(kind: bf.VerticalMoveKind) -> str | None:
    matches = tuple(row.identifier for row in bf.M_V if row.kind is kind)
    return matches[0] if len(matches) == 1 else None


def _payload_digest(value: object) -> str:
    fields = (
        "step_digest",
        "lift_digest",
        "occurrence_digest",
        "certificate_digest",
    )
    for field in fields:
        digest = getattr(value, field, None)
        if type(digest) is str and len(digest) == 64:
            return digest
    if type(value) is bf.VerticalMoveOccurrence:
        return _sha256((
            value.kind.value,
            value.source.digest,
            value.target.digest,
            value.site,
            value.inverse_site,
            value.guard.digest,
        ))
    raise TypeError("a typed v3.1 payload lacks a stable digest")


@dataclass(frozen=True)
class V31TotalStep:
    kind: V31StepKind
    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    vertical_occurrence: bf.VerticalMoveOccurrence | None
    v2_horizontal: vp.DirectedCertifiedLift | None
    work85_structural: kf.WholeSphereStructuralOccurrence | None
    zero_pachner: cz.CertifiedZeroPachnerStep | None
    tetra_reindex: cz.TetrahedralReindexCertificate | None
    wallet_compound: dw.CertifiedWalletPachnerStep | None
    active_spectrum: tuple[int, ...]
    polygon_spectrum_value: tuple[int, ...]
    step_digest: str

    @property
    def payloads(self) -> tuple[object, ...]:
        return tuple(value for value in (
            self.vertical_occurrence,
            self.v2_horizontal,
            self.work85_structural,
            self.zero_pachner,
            self.tetra_reindex,
            self.wallet_compound,
        ) if value is not None)

    @property
    def canonical_admission_payload(self) -> tuple[object, ...]:
        return (
            "work112-v31-raw-step-v1",
            self.kind.value,
            self.source.object_digest,
            self.target.object_digest,
            tuple(_payload_digest(value) for value in self.payloads),
        )

    @property
    def admission_digest(self) -> str:
        return _sha256(self.canonical_admission_payload)

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-v31-total-step-certificate-v2",
            self.admission_digest,
            self.active_spectrum,
            self.polygon_spectrum_value,
        )

    def admits(self, inventory: V31GeneratorInventory | None = None) -> bool:
        """Spectrum-blind admission into the exact raw ``v3.1`` relation.

        This dispatcher adds only the recursive registry, typed payload, and
        literal endpoint checks.  It does not inspect cached ``H``/``P``
        metadata or add wrapper-level endpoint equality guards.  Intrinsic
        registered-payload contracts are unchanged: in particular, some
        Work-109/110 payload verifiers already certify ``Phi`` equality.  The
        two spectrum equalities are conclusions of
        :meth:`V31InvariantCertificate.proves_step`, which also revalidates
        ``Phi`` from the common endpoints.
        """

        actual_inventory = (
            build_generator_inventory() if inventory is None else inventory
        )
        if (
            type(actual_inventory) is not V31GeneratorInventory
            or not actual_inventory.verifies()
            or type(self.kind) is not V31StepKind
            or type(self.source) is not kf.CertifiedGBallObject
            or not self.source.verifies()
            or type(self.target) is not kf.CertifiedGBallObject
            or not self.target.verifies()
            or len(self.payloads) != 1
        ):
            return False
        row = actual_inventory.row(self.kind)
        if self.kind is V31StepKind.VERTICAL:
            occurrence = self.vertical_occurrence
            if (
                type(occurrence) is not bf.VerticalMoveOccurrence
                or not occurrence.verifies()
                or _vertical_id(occurrence.kind) not in row.entry_ids
                or occurrence.source != self.source.certified_fibre.current
            ):
                return False
            try:
                target = certified_object(
                    bf.transport_vertical(self.source.certified_fibre, occurrence)
                )
            except (TypeError, ValueError, AssertionError):
                return False
            return self.target == target and occurrence.source.base == occurrence.target.base
        if self.kind is V31StepKind.V2_HORIZONTAL:
            lift = self.v2_horizontal
            return (
                type(lift) is vp.DirectedCertifiedLift
                and lift in vp.build_versioned_horizontal_presentation().certified_lifts
                and lift.identifier in row.entry_ids
                and lift.verifies()
                and self.source == certified_object(lift.source_fibre)
                and self.target == certified_object(lift.target_fibre)
            )
        if self.kind is V31StepKind.WORK85_STRUCTURAL:
            occurrence = self.work85_structural
            old = kf.fixed_presentation_invariant()
            return (
                type(occurrence) is kf.WholeSphereStructuralOccurrence
                and occurrence.equation.identifier in row.entry_ids
                and occurrence.verifies_against_guard(old.guard)
                and self.source == occurrence.source
                and self.target == occurrence.target
            )
        if self.kind is V31StepKind.ZERO_PACHNER:
            step = self.zero_pachner
            if type(step) is not cz.CertifiedZeroPachnerStep or not step.verifies():
                return False
            matches = tuple(
                cell for cell in cz.build_collared_v3_presentation().schema_cells
                if cell.kind is step.occurrence.kind
            )
            return (
                len(matches) == 1
                and matches[0].local_schema.identifier in row.entry_ids
                and matches[0].schema_digest == step.occurrence.schema_digest
                and self.source == certified_object(step.source)
                and self.target == certified_object(step.target)
            )
        if self.kind is V31StepKind.TETRA_REINDEX:
            certificate = self.tetra_reindex
            return (
                type(certificate) is cz.TetrahedralReindexCertificate
                and certificate.family_identifier in row.entry_ids
                and certificate.verifies()
                and self.source == certified_object(certificate.source)
                and self.target == certified_object(certificate.target)
            )
        if self.kind is not V31StepKind.WALLET_COMPOUND:
            return False
        step = self.wallet_compound
        if type(step) is not dw.CertifiedWalletPachnerStep or not step.verifies():
            return False
        matches = tuple(
            schema for schema in dw.build_defect_wallet_presentation().schemas
            if schema.kind is step.occurrence.kind
        )
        return (
            len(matches) == 1
            and matches[0].local_schema.identifier in row.entry_ids
            and matches[0].schema_digest == step.occurrence.schema_digest
            and self.source == certified_object(step.source)
            and self.target == certified_object(step.target)
        )

    def verifies(
        self,
        theorem_or_inventory: "V31InvariantCertificate | V31GeneratorInventory | None"
        = None,
    ) -> bool:
        """Verify the raw step and its separately derived invariant witness."""

        if type(theorem_or_inventory) is V31InvariantCertificate:
            theorem = theorem_or_inventory
            inventory = theorem.inventory
        else:
            theorem = build_v31_invariant()
            inventory = (
                theorem.inventory if theorem_or_inventory is None
                else theorem_or_inventory
            )
        return (
            type(inventory) is V31GeneratorInventory
            and theorem.inventory == inventory
            and self.admits(inventory)
            and theorem.proves_step(self)
            and self.active_spectrum == active_polygon_spectrum(self.source)
            and self.active_spectrum == active_polygon_spectrum(self.target)
            and self.polygon_spectrum_value == polygon_spectrum(self.source)
            and self.polygon_spectrum_value == polygon_spectrum(self.target)
            and self.source.phi_srepr == self.target.phi_srepr
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _seal_step(
    kind: V31StepKind,
    source: kf.CertifiedGBallObject,
    target: kf.CertifiedGBallObject,
    *,
    vertical_occurrence: bf.VerticalMoveOccurrence | None = None,
    v2_horizontal: vp.DirectedCertifiedLift | None = None,
    work85_structural: kf.WholeSphereStructuralOccurrence | None = None,
    zero_pachner: cz.CertifiedZeroPachnerStep | None = None,
    tetra_reindex: cz.TetrahedralReindexCertificate | None = None,
    wallet_compound: dw.CertifiedWalletPachnerStep | None = None,
    inventory: V31GeneratorInventory | None = None,
) -> V31TotalStep:
    provisional = V31TotalStep(
        kind,
        source,
        target,
        vertical_occurrence,
        v2_horizontal,
        work85_structural,
        zero_pachner,
        tetra_reindex,
        wallet_compound,
        active_polygon_spectrum(source),
        polygon_spectrum(source),
        "",
    )
    result = replace(
        provisional, step_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(inventory):
        raise AssertionError("a typed Work-112 total step failed replay")
    return result


def _vertical_step(
    source: kf.CertifiedGBallObject,
    occurrence: bf.VerticalMoveOccurrence,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    target = certified_object(bf.transport_vertical(source.certified_fibre, occurrence))
    return _seal_step(
        V31StepKind.VERTICAL,
        source,
        target,
        vertical_occurrence=occurrence,
        inventory=inventory,
    )


def _v2_step(
    lift: vp.DirectedCertifiedLift,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    return _seal_step(
        V31StepKind.V2_HORIZONTAL,
        certified_object(lift.source_fibre),
        certified_object(lift.target_fibre),
        v2_horizontal=lift,
        inventory=inventory,
    )


def _work85_step(
    occurrence: kf.WholeSphereStructuralOccurrence,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    return _seal_step(
        V31StepKind.WORK85_STRUCTURAL,
        occurrence.source,
        occurrence.target,
        work85_structural=occurrence,
        inventory=inventory,
    )


def _zero_step(
    step: cz.CertifiedZeroPachnerStep,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    return _seal_step(
        V31StepKind.ZERO_PACHNER,
        certified_object(step.source),
        certified_object(step.target),
        zero_pachner=step,
        inventory=inventory,
    )


def _tetra_step(
    certificate: cz.TetrahedralReindexCertificate,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    return _seal_step(
        V31StepKind.TETRA_REINDEX,
        certified_object(certificate.source),
        certified_object(certificate.target),
        tetra_reindex=certificate,
        inventory=inventory,
    )


def _wallet_step(
    step: dw.CertifiedWalletPachnerStep,
    inventory: V31GeneratorInventory,
) -> V31TotalStep:
    return _seal_step(
        V31StepKind.WALLET_COMPOUND,
        certified_object(step.source),
        certified_object(step.target),
        wallet_compound=step,
        inventory=inventory,
    )


@dataclass(frozen=True)
class V31TotalPath:
    invariant_digest: str
    source: kf.CertifiedGBallObject
    steps: tuple[V31TotalStep, ...]
    target: kf.CertifiedGBallObject
    length: int
    active_spectrum: tuple[int, ...]
    polygon_spectrum_value: tuple[int, ...]
    phi_srepr: str
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-v31-total-path-v1",
            self.invariant_digest,
            self.source.object_digest,
            tuple(step.admission_digest for step in self.steps),
            self.target.object_digest,
            self.length,
            self.active_spectrum,
            self.polygon_spectrum_value,
            self.phi_srepr,
        )

    def verifies(self, theorem: "V31InvariantCertificate") -> bool:
        if (
            type(theorem) is not V31InvariantCertificate
            or not theorem.verifies()
            or self.invariant_digest != theorem.certificate_digest
            or type(self.source) is not kf.CertifiedGBallObject
            or not self.source.verifies()
            or type(self.steps) is not tuple
            or any(type(step) is not V31TotalStep
                   or not step.admits(theorem.inventory)
                   or not theorem.proves_step(step)
                   for step in self.steps)
            or type(self.target) is not kf.CertifiedGBallObject
            or not self.target.verifies()
            or self.length != len(self.steps)
            or self.active_spectrum != active_polygon_spectrum(self.source)
            or self.active_spectrum != active_polygon_spectrum(self.target)
            or self.polygon_spectrum_value != polygon_spectrum(self.source)
            or self.polygon_spectrum_value != polygon_spectrum(self.target)
            or self.phi_srepr != self.source.phi_srepr
            or self.phi_srepr != self.target.phi_srepr
            or self.path_digest != _sha256(self.canonical_payload)
        ):
            return False
        if not self.steps:
            return self.source == self.target
        return (
            self.source == self.steps[0].source
            and self.target == self.steps[-1].target
            and all(left.target == right.source
                    for left, right in zip(self.steps, self.steps[1:]))
        )


@dataclass(frozen=True)
class V31InvariantCertificate:
    inventory: V31GeneratorInventory
    cutoff: int
    contextual_schema_census_digests: tuple[str, ...]
    ground_v2_generator_digests: tuple[str, ...]
    structural_transport_ids: tuple[str, ...]
    vertical_schema_ids: tuple[str, ...]
    family_proofs: tuple[FamilyInvariantProof, ...]
    statements: tuple[str, ...]
    derivation: tuple[str, ...]
    arbitrary_finite_path_length: bool
    opaque_work79_schema_admitted: bool
    raw_debt_admitted: bool
    lean_source_sha256: str
    lean_theorems: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-v31-polygon-spectrum-invariant-v2",
            self.inventory.inventory_digest,
            self.cutoff,
            self.contextual_schema_census_digests,
            self.ground_v2_generator_digests,
            self.structural_transport_ids,
            self.vertical_schema_ids,
            tuple(row.proof_digest for row in self.family_proofs),
            self.statements,
            self.derivation,
            self.arbitrary_finite_path_length,
            self.opaque_work79_schema_admitted,
            self.raw_debt_admitted,
            self.lean_source_sha256,
            self.lean_theorems,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        lean_path = _root() / "env-lean/EnvLean/LiteralFibredDisposition.lean"
        expected_lean = (
            "triangularReplacement_preserves_longActiveSpectrum",
            "triangularReplacement_preserves_longPolygonSpectrum",
            "v31SemanticStep_preserves_longActiveSpectrum",
            "v31SemanticStep_preserves_longPolygonSpectrum",
            "v31SemanticStep_preserves_H",
            "v31SemanticStep_preserves_P",
            "spectrum_eq_of_path",
            "no_path_of_spectrum_ne",
            "spectrum_eq_of_eqvGen",
            "component_eq_implies_spectrum_eq",
            "no_component_eq_of_spectrum_ne",
            "cancellationValenceSpectrum_injective",
            "no_cancellationFamily_source_reaches_empty",
            "cancellationFamily_pairwise_separated",
            "prismLongValenceSpectrum_injective",
            "no_prismFamily_source_reaches_empty",
            "prismFamily_pairwise_separated",
            "cancellationFamily_component_injection",
        )
        return (
            self.inventory == build_generator_inventory()
            and self.inventory.verifies()
            and self.cutoff == 4
            and self.contextual_schema_census_digests
            == tuple(row.census_digest
                     for row in self.inventory.contextual_schema_census)
            and self.ground_v2_generator_digests
            == self.inventory.retained_v2_generator_digests
            and self.structural_transport_ids
            == self.inventory.row(V31StepKind.WORK85_STRUCTURAL).entry_ids
            and self.vertical_schema_ids
            == self.inventory.row(V31StepKind.VERTICAL).entry_ids
            and self.family_proofs
            == _build_family_invariant_proofs(self.inventory)
            and tuple(row.kind for row in self.family_proofs)
            == tuple(V31StepKind)
            and all(row.verifies(self.inventory) for row in self.family_proofs)
            and self.statements == (
                "active semantic macroface valences at least four form a multiset invariant of every exact v3.1 step and finite path",
                "all semantic macroface valences at least four form a multiset invariant of every exact v3.1 step and finite path",
                "Phi is preserved by every exact v3.1 step and finite path",
            )
            and self.derivation == (
                "the recursive manifest is an exhaustive six-variant typed sum with 21 registered slots",
                "raw admission adds only typed payload membership and exact endpoint binding, without wrapper-level H, P, or Phi guards; intrinsic registered-payload checks remain unchanged",
                "all ten contextual LocalSchema endpoint censuses have maximum semantic changed-face valence three",
                "typed Work109 and Work110 occurrences additionally prove a literal complete complement and common labels",
                "the four v2 horizontal payloads are exact ground tetrahedral lifts with no context closure",
                "vertical occurrences keep FibreBase literal and both structural variants preserve whole face cycles and labels",
                "the six derived one-step equalities close by reflexive-transitive path induction and by EqvGen induction for zigzag components",
            )
            and self.arbitrary_finite_path_length is True
            and self.opaque_work79_schema_admitted is False
            and self.raw_debt_admitted is False
            and lean_path.is_file()
            and self.lean_source_sha256
            == hashlib.sha256(lean_path.read_bytes()).hexdigest()
            and self.lean_theorems == expected_lean
            and all(f"theorem {name}" in lean_path.read_text()
                    for name in self.lean_theorems)
            and self.certificate_digest == _sha256(self.canonical_payload)
        )

    def family_proof(self, kind: V31StepKind) -> FamilyInvariantProof:
        matches = tuple(row for row in self.family_proofs if row.kind is kind)
        if len(matches) != 1:
            raise ValueError("the invariant lost one unique six-family proof")
        return matches[0]

    def proves_step(self, step: V31TotalStep) -> bool:
        """Derive ``H``/``P`` and revalidate ``Phi`` after wrapper admission.

        Every branch replays the geometric premise of its matching Lean
        constructor.  Endpoint spectrum equality is checked only in the final
        conclusion below, never while deciding whether ``step`` is admitted.
        """

        if (
            not self.verifies()
            or type(step) is not V31TotalStep
            or not step.admits(self.inventory)
        ):
            return False
        proof = self.family_proof(step.kind)
        if not proof.verifies(self.inventory):
            return False
        try:
            source = step.source.semantic_macroball.rebuild().semantic
            target = step.target.semantic_macroball.rebuild().semantic
            source_faces = source.face_map
            target_faces = target.face_map
            source_labels = source.label_map
            target_labels = target.label_map
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False

        branch_ok = False
        if step.kind is V31StepKind.VERTICAL:
            occurrence = step.vertical_occurrence
            branch_ok = (
                occurrence.source.base == occurrence.target.base
                == step.source.certified_fibre.base
                == step.target.certified_fibre.base
                and source == target
            )
        elif step.kind is V31StepKind.V2_HORIZONTAL:
            branch_ok = (
                all(len(face.cycle) < self.cutoff
                    for face in source.faces + target.faces)
                and step.v2_horizontal.verifies()
            )
        elif step.kind is V31StepKind.WORK85_STRUCTURAL:
            occurrence = step.work85_structural
            old = kf.fixed_presentation_invariant()
            vertex_map = dict(occurrence.semantic_isomorphism.vertex_map)
            face_map = dict(occurrence.semantic_isomorphism.face_map)
            branch_ok = (
                kf.verify_whole_structural_invariant(occurrence, old.guard)
                and set(vertex_map) == set(source_labels)
                and set(vertex_map.values()) == set(target_labels)
                and set(face_map) == set(source_faces)
                and set(face_map.values()) == set(target_faces)
                and all(
                    source_labels[identifier]
                    == target_labels[vertex_map[identifier]]
                    for identifier in source_labels
                )
                and all(
                    _minimal_rotation(tuple(
                        vertex_map[identifier] for identifier in face.cycle
                    ))
                    == target_faces[face_map[face.identifier]].cycle
                    for face in source.faces
                )
            )
        elif step.kind is V31StepKind.ZERO_PACHNER:
            occurrence = step.zero_pachner.occurrence
            source_selected = dict(occurrence.source_selected_faces)
            target_selected = dict(occurrence.target_selected_faces)
            unchanged = occurrence.unchanged_face_ids
            common_vertices = set(source_labels) & set(target_labels)
            branch_ok = (
                all(len(cycle) < self.cutoff
                    for cycle in (*source_selected.values(),
                                  *target_selected.values()))
                and set(source_faces) == set(source_selected) | set(unchanged)
                and set(target_faces) == set(target_selected) | set(unchanged)
                and all(source_faces[identifier].cycle
                        == target_faces[identifier].cycle
                        for identifier in unchanged)
                and all(source_labels[identifier] == target_labels[identifier]
                        for identifier in common_vertices)
                and all(am.semantic_face_product(source, identifier) == 0
                        for identifier in source_selected)
                and all(am.semantic_face_product(target, identifier) == 0
                        for identifier in target_selected)
            )
        elif step.kind is V31StepKind.TETRA_REINDEX:
            branch_ok = all(
                len(face.cycle) < self.cutoff
                for face in source.faces + target.faces
            )
        elif step.kind is V31StepKind.WALLET_COMPOUND:
            occurrence = step.wallet_compound.occurrence
            source_selected = dict(occurrence.source_disk.selected_faces)
            target_selected = dict(occurrence.target_disk.selected_faces)
            unchanged = occurrence.source.unchanged_context_face_ids
            context_vertices = {
                vertex
                for identifier in unchanged
                for vertex in source_faces[identifier].cycle
            }
            branch_ok = (
                occurrence.source.unchanged_context_face_ids
                == occurrence.target.unchanged_context_face_ids
                and all(len(cycle) < self.cutoff
                        for cycle in (*source_selected.values(),
                                      *target_selected.values()))
                and set(source_faces) == set(source_selected) | set(unchanged)
                and set(target_faces) == set(target_selected) | set(unchanged)
                and all(source_faces[identifier].cycle
                        == target_faces[identifier].cycle
                        for identifier in unchanged)
                and context_vertices <= set(source_labels) & set(target_labels)
                and all(source_labels[identifier] == target_labels[identifier]
                        for identifier in context_vertices)
                and occurrence.source.augmented_phi_srepr
                == occurrence.target.augmented_phi_srepr
            )

        return (
            branch_ok
            and active_polygon_spectrum(step.source)
            == active_polygon_spectrum(step.target)
            and polygon_spectrum(step.source) == polygon_spectrum(step.target)
            and step.source.phi_srepr == step.target.phi_srepr
        )

    def certify_path(
        self,
        source: kf.CertifiedGBallObject,
        steps: tuple[V31TotalStep, ...],
    ) -> V31TotalPath:
        if not self.verifies():
            raise ValueError("a v3.1 path needs the exact invariant certificate")
        if type(source) is not kf.CertifiedGBallObject or not source.verifies():
            raise TypeError("a v3.1 path needs one certified source")
        if type(steps) is not tuple:
            raise TypeError("v3.1 path steps form one immutable tuple")
        target = source if not steps else steps[-1].target
        provisional = V31TotalPath(
            self.certificate_digest,
            source,
            steps,
            target,
            len(steps),
            active_polygon_spectrum(source),
            polygon_spectrum(source),
            source.phi_srepr,
            "",
        )
        result = replace(
            provisional, path_digest=_sha256(provisional.canonical_payload)
        )
        if not result.verifies(self):
            raise ValueError("the supplied exact v3.1 steps do not compose")
        return result


@lru_cache(maxsize=1)
def build_v31_invariant() -> V31InvariantCertificate:
    inventory = build_generator_inventory()
    lean_path = _root() / "env-lean/EnvLean/LiteralFibredDisposition.lean"
    provisional = V31InvariantCertificate(
        inventory,
        4,
        tuple(row.census_digest for row in inventory.contextual_schema_census),
        inventory.retained_v2_generator_digests,
        inventory.row(V31StepKind.WORK85_STRUCTURAL).entry_ids,
        inventory.row(V31StepKind.VERTICAL).entry_ids,
        _build_family_invariant_proofs(inventory),
        (
            "active semantic macroface valences at least four form a multiset invariant of every exact v3.1 step and finite path",
            "all semantic macroface valences at least four form a multiset invariant of every exact v3.1 step and finite path",
            "Phi is preserved by every exact v3.1 step and finite path",
        ),
        (
            "the recursive manifest is an exhaustive six-variant typed sum with 21 registered slots",
            "raw admission adds only typed payload membership and exact endpoint binding, without wrapper-level H, P, or Phi guards; intrinsic registered-payload checks remain unchanged",
            "all ten contextual LocalSchema endpoint censuses have maximum semantic changed-face valence three",
            "typed Work109 and Work110 occurrences additionally prove a literal complete complement and common labels",
            "the four v2 horizontal payloads are exact ground tetrahedral lifts with no context closure",
            "vertical occurrences keep FibreBase literal and both structural variants preserve whole face cycles and labels",
            "the six derived one-step equalities close by reflexive-transitive path induction and by EqvGen induction for zigzag components",
        ),
        True,
        False,
        False,
        hashlib.sha256(lean_path.read_bytes()).hexdigest(),
        (
            "triangularReplacement_preserves_longActiveSpectrum",
            "triangularReplacement_preserves_longPolygonSpectrum",
            "v31SemanticStep_preserves_longActiveSpectrum",
            "v31SemanticStep_preserves_longPolygonSpectrum",
            "v31SemanticStep_preserves_H",
            "v31SemanticStep_preserves_P",
            "spectrum_eq_of_path",
            "no_path_of_spectrum_ne",
            "spectrum_eq_of_eqvGen",
            "component_eq_implies_spectrum_eq",
            "no_component_eq_of_spectrum_ne",
            "cancellationValenceSpectrum_injective",
            "no_cancellationFamily_source_reaches_empty",
            "cancellationFamily_pairwise_separated",
            "prismLongValenceSpectrum_injective",
            "no_prismFamily_source_reaches_empty",
            "prismFamily_pairwise_separated",
            "cancellationFamily_component_injection",
        ),
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-112 v3.1 invariant failed replay")
    return result


@lru_cache(maxsize=1)
def build_representative_steps() -> tuple[V31TotalStep, ...]:
    """One exact typed payload for every one of the 21 inventory slots.

    These fixtures test dispatcher nonvacuity.  Universality comes from the
    typed occurrence contracts and schema census, not from this finite tuple.
    """

    inventory = build_generator_inventory()

    root_object = certified_object(am.G(()))
    root_neighbors = bf.vertical_neighbors(root_object.certified_fibre.current)
    one_four_occurrence = min(
        (row for row in root_neighbors
         if row.kind is bf.VerticalMoveKind.ONE_FOUR),
        key=lambda row: (row.site, row.inverse_site),
    )
    one_four = _vertical_step(root_object, one_four_occurrence, inventory)
    four_one_occurrence = one_four_occurrence.inverse()
    four_one = _vertical_step(one_four.target, four_one_occurrence, inventory)
    two_three = _vertical_step(
        root_object,
        min((row for row in root_neighbors
             if row.kind is bf.VerticalMoveKind.TWO_THREE),
            key=lambda row: (row.site, row.inverse_site)),
        inventory,
    )
    three_two = _vertical_step(
        root_object,
        min((row for row in root_neighbors
             if row.kind is bf.VerticalMoveKind.THREE_TWO),
            key=lambda row: (row.site, row.inverse_site)),
        inventory,
    )
    vertical = (one_four, four_one, two_three, three_two)
    if tuple(_vertical_id(row.vertical_occurrence.kind) for row in vertical) \
            != inventory.row(V31StepKind.VERTICAL).entry_ids:
        raise AssertionError("the vertical fixtures do not cover the exact M_V order")

    v2 = tuple(
        _v2_step(row, inventory)
        for row in vp.build_versioned_horizontal_presentation().certified_lifts
    )
    old = tuple(
        _work85_step(row, inventory)
        for row in kf.fixed_presentation_invariant().structural_realizations
    )

    work109_samples = cz.build_work109_report().arbitrary_context_samples
    z22, z13, z31 = work109_samples
    z22_reverse = cz.instantiate_inverse(z22)
    zero_by_kind = {
        row.occurrence.kind: row
        for row in (z22, z22_reverse, z13, z31)
    }
    zero = tuple(
        _zero_step(zero_by_kind[kind], inventory)
        for kind in cz.ZeroPachnerKind
    )
    tetra = (_tetra_step(
        cz.compile_bipyramid_normalization(3).terminal_reindex,
        inventory,
    ),)

    wallet_forward = dw.build_work110_report().canonical_pilot.steps
    wallet_all = tuple(
        row for pair in zip(
            wallet_forward,
            tuple(dw.instantiate_inverse(row) for row in wallet_forward),
        ) for row in pair
    )
    wallet_by_kind = {row.occurrence.kind: row for row in wallet_all}
    wallet = tuple(
        _wallet_step(wallet_by_kind[kind], inventory)
        for kind in dw.WalletCellKind
    )

    result = vertical + v2 + old + zero + tetra + wallet
    if (
        len(result) != inventory.total_registered_slots == 21
        or Counter(row.kind for row in result)
        != Counter({row.kind: row.slot_count for row in inventory.rows})
        or not all(row.verifies(inventory) for row in result)
    ):
        raise AssertionError("the representative v3.1 typed sum is incomplete")
    return result


@dataclass(frozen=True)
class CancellationSpectrumWitness:
    degree: int
    atoms: tuple[int, ...]
    source: kf.CertifiedGBallObject
    empty: kf.CertifiedGBallObject
    source_occurrences: tuple[am.SignedOccurrence, ...]
    empty_occurrences: tuple[am.SignedOccurrence, ...]
    source_active_spectrum: tuple[int, int]
    empty_active_spectrum: tuple[int, ...]
    source_polygon_spectrum: tuple[int, int]
    source_phi_srepr: str
    empty_phi_srepr: str
    collection_zero: bool
    no_v31_path_by_invariant: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-cancellation-spectrum-witness-v1",
            self.degree,
            self.atoms,
            self.source.object_digest,
            self.empty.object_digest,
            tuple((row.sign, row.atoms) for row in self.source_occurrences),
            tuple((row.sign, row.atoms) for row in self.empty_occurrences),
            self.source_active_spectrum,
            self.empty_active_spectrum,
            self.source_polygon_spectrum,
            self.source_phi_srepr,
            self.empty_phi_srepr,
            self.collection_zero,
            self.no_v31_path_by_invariant,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if type(self.degree) is not int or self.degree < 0:
            return False
        atoms = (0,) * self.degree
        source_macroball = am.G((
            am.SignedOccurrence(1, atoms),
            am.SignedOccurrence(-1, atoms),
        ))
        empty_macroball = am.G(())
        source = certified_object(source_macroball)
        empty = certified_object(empty_macroball)
        source_u = am.u_occurrences(source_macroball)
        empty_u = am.u_occurrences(empty_macroball)
        expected_spectrum = (self.degree + 4, self.degree + 4)
        return (
            self.atoms == atoms
            and self.source == source
            and self.empty == empty
            and self.source_occurrences == source_u
            and am.raw_occurrence_bag(source_u) == am.raw_occurrence_bag((
                am.SignedOccurrence(1, atoms),
                am.SignedOccurrence(-1, atoms),
            ))
            and self.empty_occurrences == empty_u == ()
            and self.source_active_spectrum
            == active_polygon_spectrum(source) == expected_spectrum
            and self.empty_active_spectrum
            == active_polygon_spectrum(empty) == ()
            and self.source_polygon_spectrum
            == polygon_spectrum(source) == expected_spectrum
            and self.source_phi_srepr == source.phi_srepr
            == self.empty_phi_srepr == empty.phi_srepr
            == _srepr(sp.Integer(0))
            and self.collection_zero
            is (sp.expand(sum((row.polynomial() for row in source_u),
                             sp.Integer(0))) == 0)
            is True
            and self.no_v31_path_by_invariant is True
            and build_v31_invariant().verifies()
            and self.source_active_spectrum != self.empty_active_spectrum
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def build_cancellation_witness(degree: int) -> CancellationSpectrumWitness:
    if type(degree) is not int or degree < 0:
        raise TypeError("a cancellation witness degree is an exact nonnegative integer")
    atoms = (0,) * degree
    source_macroball = am.G((
        am.SignedOccurrence(1, atoms),
        am.SignedOccurrence(-1, atoms),
    ))
    empty_macroball = am.G(())
    source = certified_object(source_macroball)
    empty = certified_object(empty_macroball)
    provisional = CancellationSpectrumWitness(
        degree,
        atoms,
        source,
        empty,
        am.u_occurrences(source_macroball),
        am.u_occurrences(empty_macroball),
        active_polygon_spectrum(source),
        active_polygon_spectrum(empty),
        polygon_spectrum(source),
        source.phi_srepr,
        empty.phi_srepr,
        True,
        True,
        "",
    )
    result = replace(
        provisional, witness_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work-112 cancellation witness failed replay")
    return result


@dataclass(frozen=True)
class LiteralComponentInjectionCertificate:
    """Formal adapter from spectrum separation to the actual zigzag quotient."""

    presentation_digest: str
    invariant_digest: str
    component_relation: str
    source_family: str
    lean_theorem: str
    proof_dependencies: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-literal-component-injection-v1",
            self.presentation_digest,
            self.invariant_digest,
            self.component_relation,
            self.source_family,
            self.lean_theorem,
            self.proof_dependencies,
        )

    def verifies(self, invariant: V31InvariantCertificate | None = None) -> bool:
        theorem = build_v31_invariant() if invariant is None else invariant
        lean_path = _root() / "env-lean/EnvLean/LiteralFibredDisposition.lean"
        return (
            type(theorem) is V31InvariantCertificate
            and theorem.verifies()
            and self.presentation_digest == V31_PRESENTATION_DIGEST
            and self.invariant_digest == theorem.certificate_digest
            and self.component_relation
            == "Quotient of Relation.EqvGen for the admitted exact v3.1 six-way relation"
            and self.source_family
            == "n |-> G([+x_1^n,-x_1^n]) for every n in Nat"
            and self.lean_theorem == "cancellationFamily_component_injection"
            and self.lean_theorem in theorem.lean_theorems
            and self.proof_dependencies == (
                "six-family dispatch derives H equality for every spectrum-blind admitted step",
                "EqvGen induction transports H through relation, symmetry, reflexivity, and transitivity",
                "injectivity of cancellationValenceSpectrum converts equal quotient classes to equal degrees",
            )
            and lean_path.is_file()
            and "Quotient.exact sameComponent" in lean_path.read_text()
            and f"theorem {self.lean_theorem}" in lean_path.read_text()
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_component_injection_certificate(
    invariant: V31InvariantCertificate,
) -> LiteralComponentInjectionCertificate:
    provisional = LiteralComponentInjectionCertificate(
        V31_PRESENTATION_DIGEST,
        invariant.certificate_digest,
        "Quotient of Relation.EqvGen for the admitted exact v3.1 six-way relation",
        "n |-> G([+x_1^n,-x_1^n]) for every n in Nat",
        "cancellationFamily_component_injection",
        (
            "six-family dispatch derives H equality for every spectrum-blind admitted step",
            "EqvGen induction transports H through relation, symmetry, reflexivity, and transitivity",
            "injectivity of cancellationValenceSpectrum converts equal quotient classes to equal degrees",
        ),
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(invariant):
        raise AssertionError("the Work-112 component injection failed replay")
    return result


@dataclass(frozen=True)
class CancellationFamilyTheorem:
    presentation_digest: str
    invariant_digest: str
    degree_domain: str
    spectrum_formula: str
    phi_formula: str
    panel_degrees: tuple[int, ...]
    panel: tuple[CancellationSpectrumWitness, ...]
    every_member_separated_from_empty: bool
    pairwise_separated: bool
    component_injection: LiteralComponentInjectionCertificate
    proof_basis: tuple[str, ...]
    theorem_digest: str

    @property
    def countable_component_injection(self) -> bool:
        """Derived property; no stored Boolean is trusted."""

        return self.component_injection.verifies()

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-cancellation-family-theorem-v2",
            self.presentation_digest,
            self.invariant_digest,
            self.degree_domain,
            self.spectrum_formula,
            self.phi_formula,
            self.panel_degrees,
            tuple(row.witness_digest for row in self.panel),
            self.every_member_separated_from_empty,
            self.pairwise_separated,
            self.component_injection.certificate_digest,
            self.proof_basis,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        invariant = build_v31_invariant()
        expected_panel = tuple(
            build_cancellation_witness(degree) for degree in self.panel_degrees
        )
        return (
            self.presentation_digest == V31_PRESENTATION_DIGEST
            and self.invariant_digest == invariant.certificate_digest
            and self.degree_domain == "every exact integer degree n>=0"
            and self.spectrum_formula
            == "H(G([+x_1^n,-x_1^n]))=(n+4,n+4); H(G(empty))=()"
            and self.phi_formula
            == "Phi(G([+x_1^n,-x_1^n]))=Phi(G(empty))=0"
            and self.panel_degrees == (0, 1, 2, 5, 125)
            and self.panel == expected_panel
            and all(row.verifies() for row in self.panel)
            and tuple(row.source_active_spectrum for row in self.panel)
            == ((4, 4), (5, 5), (6, 6), (9, 9), (129, 129))
            and self.every_member_separated_from_empty is True
            and self.pairwise_separated is True
            and self.component_injection
            == _build_component_injection_certificate(invariant)
            and self.component_injection.verifies(invariant)
            and self.countable_component_injection is True
            and self.proof_basis == (
                "the executable Work80 constructor gives two active base macrofaces of exact valence n+4 and exact Phi zero for every n",
                "the exhaustive spectrum-blind v3.1 dispatch theorem derives H preservation along arbitrary finite paths",
                "the Lean all-n theorem derives an injection into the EqvGen zigzag component quotient",
                "the finite panel audits constructors only and is not the source of the universal quantifier",
            )
            and self.theorem_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_cancellation_family_theorem() -> CancellationFamilyTheorem:
    invariant = build_v31_invariant()
    degrees = (0, 1, 2, 5, 125)
    provisional = CancellationFamilyTheorem(
        V31_PRESENTATION_DIGEST,
        invariant.certificate_digest,
        "every exact integer degree n>=0",
        "H(G([+x_1^n,-x_1^n]))=(n+4,n+4); H(G(empty))=()",
        "Phi(G([+x_1^n,-x_1^n]))=Phi(G(empty))=0",
        degrees,
        tuple(build_cancellation_witness(degree) for degree in degrees),
        True,
        True,
        _build_component_injection_certificate(invariant),
        (
            "the executable Work80 constructor gives two active base macrofaces of exact valence n+4 and exact Phi zero for every n",
            "the exhaustive spectrum-blind v3.1 dispatch theorem derives H preservation along arbitrary finite paths",
            "the Lean all-n theorem derives an injection into the EqvGen zigzag component quotient",
            "the finite panel audits constructors only and is not the source of the universal quantifier",
        ),
        "",
    )
    result = replace(
        provisional, theorem_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-112 cancellation family theorem failed replay")
    return result


@lru_cache(maxsize=None)
def all_zero_prism_macroball(side_count: int) -> am.Macroball:
    """The oriented boundary of an all-zero ``side_count``-gonal prism.

    ``side_count >= 4`` is load-bearing for the triangle-free family: the
    triangular prism has semantic triangles and admits a Work-109 Z13 cell.
    """

    if type(side_count) is not int or side_count < 4:
        raise ValueError("the inert polygonal prism family requires exact n>=4")
    bottom = tuple(range(side_count))
    top = tuple(range(side_count, 2 * side_count))
    cycles = (
        (bottom[0], *tuple(reversed(bottom[1:]))),
        top,
    ) + tuple(
        (
            index,
            (index + 1) % side_count,
            side_count + ((index + 1) % side_count),
            side_count + index,
        )
        for index in range(side_count)
    )
    sphere = am.SemanticSphere(
        tuple(
            am.SemanticVertex(identifier, am.AtomicLabel.zero())
            for identifier in range(2 * side_count)
        ),
        tuple(
            am.SemanticFace(identifier, cycle)
            for identifier, cycle in enumerate(cycles)
        ),
        f"work112-all-zero-{side_count}-prism",
    )
    return am.canonical_macroball(sphere)


@dataclass(frozen=True)
class PrismSpectrumWitness:
    side_count: int
    prism: kf.CertifiedGBallObject
    empty: kf.CertifiedGBallObject
    vertices: int
    edges: int
    faces: int
    tau_triangles: int
    carrier_tetrahedra: int
    semantic_triangle_count: int
    prism_polygon_spectrum: tuple[int, ...]
    empty_polygon_spectrum: tuple[int, ...]
    prism_active_spectrum: tuple[int, ...]
    prism_phi_srepr: str
    empty_phi_srepr: str
    no_v31_path_by_invariant: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-all-zero-prism-spectrum-witness-v1",
            self.side_count,
            self.prism.object_digest,
            self.empty.object_digest,
            self.vertices,
            self.edges,
            self.faces,
            self.tau_triangles,
            self.carrier_tetrahedra,
            self.semantic_triangle_count,
            self.prism_polygon_spectrum,
            self.empty_polygon_spectrum,
            self.prism_active_spectrum,
            self.prism_phi_srepr,
            self.empty_phi_srepr,
            self.no_v31_path_by_invariant,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if type(self.side_count) is not int or self.side_count < 4:
            return False
        macroball = all_zero_prism_macroball(self.side_count)
        empty_macroball = am.G(())
        prism = certified_object(macroball)
        empty = certified_object(empty_macroball)
        expected_spectrum = tuple(sorted(
            (4,) * self.side_count + (self.side_count, self.side_count)
        ))
        return (
            self.prism == prism
            and self.empty == empty
            and self.vertices == len(macroball.semantic.vertices)
            == 2 * self.side_count
            and self.edges == macroball.semantic.edge_count == 3 * self.side_count
            and self.faces == len(macroball.semantic.faces) == self.side_count + 2
            and self.tau_triangles == len(am.tau(macroball.semantic).triangles)
            == 6 * self.side_count
            and self.carrier_tetrahedra == len(macroball.carrier.tetrahedra)
            == 6 * self.side_count
            and self.semantic_triangle_count
            == sum(len(face.cycle) == 3 for face in macroball.semantic.faces) == 0
            and self.prism_polygon_spectrum
            == polygon_spectrum(prism) == expected_spectrum
            and len(self.prism_polygon_spectrum) == self.side_count + 2
            and self.empty_polygon_spectrum == polygon_spectrum(empty) == ()
            and self.prism_active_spectrum
            == active_polygon_spectrum(prism) == ()
            and self.prism_phi_srepr == prism.phi_srepr
            == self.empty_phi_srepr == empty.phi_srepr
            == _srepr(sp.Integer(0))
            and am.u_occurrences(macroball) == ()
            and self.no_v31_path_by_invariant is True
            and build_v31_invariant().verifies()
            and self.prism_polygon_spectrum != self.empty_polygon_spectrum
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def build_prism_witness(side_count: int) -> PrismSpectrumWitness:
    macroball = all_zero_prism_macroball(side_count)
    empty = am.G(())
    prism_object = certified_object(macroball)
    empty_object = certified_object(empty)
    provisional = PrismSpectrumWitness(
        side_count,
        prism_object,
        empty_object,
        len(macroball.semantic.vertices),
        macroball.semantic.edge_count,
        len(macroball.semantic.faces),
        len(am.tau(macroball.semantic).triangles),
        len(macroball.carrier.tetrahedra),
        sum(len(face.cycle) == 3 for face in macroball.semantic.faces),
        polygon_spectrum(prism_object),
        polygon_spectrum(empty_object),
        active_polygon_spectrum(prism_object),
        prism_object.phi_srepr,
        empty_object.phi_srepr,
        True,
        "",
    )
    result = replace(
        provisional, witness_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work-112 prism witness failed replay")
    return result


@dataclass(frozen=True)
class PrismFamilyTheorem:
    presentation_digest: str
    invariant_digest: str
    domain: str
    shape_formula: tuple[str, ...]
    spectrum_formula: str
    phi_formula: str
    panel_sizes: tuple[int, ...]
    panel: tuple[PrismSpectrumWitness, ...]
    every_member_separated_from_empty: bool
    pairwise_separated: bool
    proof_basis: tuple[str, ...]
    theorem_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work112-prism-family-theorem-v1",
            self.presentation_digest,
            self.invariant_digest,
            self.domain,
            self.shape_formula,
            self.spectrum_formula,
            self.phi_formula,
            self.panel_sizes,
            tuple(row.witness_digest for row in self.panel),
            self.every_member_separated_from_empty,
            self.pairwise_separated,
            self.proof_basis,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        invariant = build_v31_invariant()
        expected = tuple(build_prism_witness(n) for n in self.panel_sizes)
        return (
            self.presentation_digest == V31_PRESENTATION_DIGEST
            and self.invariant_digest == invariant.certificate_digest
            and self.domain == "every exact integer side count n>=4"
            and self.shape_formula == (
                "vertices=2*n", "edges=3*n", "faces=n+2",
                "semantic_triangles=0", "tau_triangles=6*n",
                "carrier_tetrahedra=6*n",
            )
            and self.spectrum_formula
            == "P(P_n)=sort(replicate(n,4) ++ [n,n]); P(G(empty))=()"
            and self.phi_formula == "Phi(P_n)=Phi(G(empty))=0"
            and self.panel_sizes == (4, 5, 8, 16)
            and self.panel == expected
            and all(row.verifies() for row in self.panel)
            and tuple(len(row.prism_polygon_spectrum) for row in self.panel)
            == tuple(n + 2 for n in self.panel_sizes)
            and self.every_member_separated_from_empty is True
            and self.pairwise_separated is True
            and self.proof_basis == (
                "the oriented n-prism constructor has two n-gons and n quadrilateral side faces, with no semantic triangle for n>=4",
                "all labels are literal zero, so U is empty and Phi is zero while the activity-filtered spectrum is intentionally empty",
                "the exhaustive exact v3.1 theorem preserves the activity-free polygon spectrum P along every finite path",
                "the Lean multiset cardinality n+2 proves the prism spectra pairwise injective; panels audit constructors only",
            )
            and self.theorem_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_prism_family_theorem() -> PrismFamilyTheorem:
    invariant = build_v31_invariant()
    sizes = (4, 5, 8, 16)
    provisional = PrismFamilyTheorem(
        V31_PRESENTATION_DIGEST,
        invariant.certificate_digest,
        "every exact integer side count n>=4",
        (
            "vertices=2*n", "edges=3*n", "faces=n+2",
            "semantic_triangles=0", "tau_triangles=6*n",
            "carrier_tetrahedra=6*n",
        ),
        "P(P_n)=sort(replicate(n,4) ++ [n,n]); P(G(empty))=()",
        "Phi(P_n)=Phi(G(empty))=0",
        sizes,
        tuple(build_prism_witness(n) for n in sizes),
        True,
        True,
        (
            "the oriented n-prism constructor has two n-gons and n quadrilateral side faces, with no semantic triangle for n>=4",
            "all labels are literal zero, so U is empty and Phi is zero while the activity-filtered spectrum is intentionally empty",
            "the exhaustive exact v3.1 theorem preserves the activity-free polygon spectrum P along every finite path",
            "the Lean multiset cardinality n+2 proves the prism spectra pairwise injective; panels audit constructors only",
        ),
        "",
    )
    result = replace(
        provisional, theorem_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-112 prism family theorem failed replay")
    return result


class LadderStatus(str, Enum):
    PROVED = "proved"
    CONDITIONAL_EXTERNAL = "conditional-external"
    OPEN = "open"
    REFUTED_V31 = "refuted-for-exact-v3.1"


@dataclass(frozen=True)
class TypedLadderArrow:
    identifier: str
    source: str
    target: str
    status: LadderStatus
    evidence: str
    first_non_unconditional: bool
    first_refuted: bool

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.source,
            self.target,
            self.status.value,
            self.evidence,
            self.first_non_unconditional,
            self.first_refuted,
        )

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.source) is str and bool(self.source)
            and type(self.target) is str and bool(self.target)
            and type(self.status) is LadderStatus
            and type(self.evidence) is str and bool(self.evidence)
            and type(self.first_non_unconditional) is bool
            and type(self.first_refuted) is bool
        )


def _ladder() -> tuple[TypedLadderArrow, ...]:
    return (
        TypedLadderArrow(
            "certified-carrier-projection",
            "certified Work81/82 fibre carrier B",
            "admitted Work80 semantic sphere S",
            LadderStatus.PROVED,
            "the dependent FibreBase and CertifiedGBallObject reconstruct S literally",
            False,
            False,
        ),
        TypedLadderArrow(
            "carrier-fibre-connectivity",
            "B in Fib(S)",
            "canonical cone C(S)",
            LadderStatus.CONDITIONAL_EXTERNAL,
            "Work82 reducesToCanonical_relative requires the pinned PL-ball uniqueness, Casali, and relative Pachner adapters",
            True,
            False,
        ),
        TypedLadderArrow(
            "semantic-section-reduction",
            "canonical cone C(S)",
            "section object G(U(S))",
            LadderStatus.REFUTED_V31,
            "the all-zero n-prisms have raw U empty, so G(U(P_n)) is literal empty while invariant P(P_n) is nonempty; cancellation objects are not used here because raw U retains their opposite pair",
            False,
            True,
        ),
        TypedLadderArrow(
            "occurrence-classification",
            "raw ordered occurrence words",
            "collected coefficient tables",
            LadderStatus.PROVED,
            "Work86 proves equivalence generated by factor swap, occurrence swap, cancellation, and birth",
            False,
            False,
        ),
        TypedLadderArrow(
            "all-four-cartesian-occurrence-lifts",
            "one Work86 occurrence step in every context",
            "one literal v3.1 geometric path",
            LadderStatus.REFUTED_V31,
            "a faithful opposite-pair cancellation lift would connect a nonempty active polygon spectrum to empty; factor swap, ordered occurrence swap, and birth remain separately open",
            False,
            False,
        ),
        TypedLadderArrow(
            "component-classification-by-Phi",
            "pi0 of the literal v3.1 category",
            "image of Phi",
            LadderStatus.REFUTED_V31,
            "the Phi-zero fibre contains a countable injected family of pairwise separated cancellation components",
            False,
            False,
        ),
    )


@dataclass(frozen=True)
class LiteralFibredDisposition:
    identifier: str
    presentation_identifier: str
    presentation_digest: str
    inventory: V31GeneratorInventory
    invariant: V31InvariantCertificate
    cancellation_family: CancellationFamilyTheorem
    prism_family: PrismFamilyTheorem
    ladder: tuple[TypedLadderArrow, ...]
    representative_step_digests: tuple[str, ...]
    disposition: str
    strongest_original_category_theorem: str
    scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.presentation_identifier,
            self.presentation_digest,
            self.inventory.inventory_digest,
            self.invariant.certificate_digest,
            self.cancellation_family.theorem_digest,
            self.prism_family.theorem_digest,
            tuple(row.canonical_payload for row in self.ladder),
            self.representative_step_digests,
            self.disposition,
            self.strongest_original_category_theorem,
            self.scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        steps = build_representative_steps()
        expected_ladder = _ladder()
        return (
            self.identifier == "literal-fibred-disposition/work112/v3.1"
            and self.presentation_identifier == V31_PRESENTATION_IDENTIFIER
            and self.presentation_digest == V31_PRESENTATION_DIGEST
            and self.inventory == build_generator_inventory()
            and self.inventory.verifies()
            and self.invariant == build_v31_invariant()
            and self.invariant.verifies()
            and self.cancellation_family == build_cancellation_family_theorem()
            and self.cancellation_family.verifies()
            and self.prism_family == build_prism_family_theorem()
            and self.prism_family.verifies()
            and self.ladder == expected_ladder
            and all(row.verifies() for row in self.ladder)
            and sum(row.first_non_unconditional for row in self.ladder) == 1
            and next(row.identifier for row in self.ladder
                     if row.first_non_unconditional)
            == "carrier-fibre-connectivity"
            and sum(row.first_refuted for row in self.ladder) == 1
            and next(row.identifier for row in self.ladder if row.first_refuted)
            == "semantic-section-reduction"
            and self.representative_step_digests
            == tuple(row.step_digest for row in steps)
            and len(self.representative_step_digests) == 21
            and self.disposition
            == "refuted-literal-v3.1-geometric-kernel; phi-zero-fibre-has-countable-polygon-spectrum-moduli"
            and self.strongest_original_category_theorem
            == "every spectrum-blind admitted literal v3.1 path preserves Phi, active polygon spectrum H, and polygon spectrum P; Phi is therefore sound on zigzag components but not injective, and its zero fibre has at least countably many components"
            and self.scope
            == "the exact recursively expanded M_total/post-audit5/defect-wallet-pilot/v3.1 relation on certified Work80/82 objects, with only its six typed step variants"
            and self.nonclaims == (
                "the Work82 arbitrary-carrier counit remains conditional on its named external PL adapters",
                "the countable families give lower bounds and do not enumerate every literal component",
                "factor swap, ordered occurrence swap, and birth remain individually open even though the all-four lift is refuted by cancellation",
                "no claim is transferred to an enriched, Morse-localized, or future presentation",
                "no exact path complexity or arbitrary carrier transcript is supplied",
                "no coherence, convergence, finite derivation type, or higher-cell completeness follows",
                "Python's sorted occurrence quotient identities are not faithful ordered geometric lifts",
                "tagged-refinement triangles are never treated as semantic macrofaces",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_literal_fibred_disposition() -> LiteralFibredDisposition:
    inventory = build_generator_inventory()
    invariant = build_v31_invariant()
    steps = build_representative_steps()
    provisional = LiteralFibredDisposition(
        "literal-fibred-disposition/work112/v3.1",
        V31_PRESENTATION_IDENTIFIER,
        V31_PRESENTATION_DIGEST,
        inventory,
        invariant,
        build_cancellation_family_theorem(),
        build_prism_family_theorem(),
        _ladder(),
        tuple(row.step_digest for row in steps),
        "refuted-literal-v3.1-geometric-kernel; phi-zero-fibre-has-countable-polygon-spectrum-moduli",
        "every spectrum-blind admitted literal v3.1 path preserves Phi, active polygon spectrum H, and polygon spectrum P; Phi is therefore sound on zigzag components but not injective, and its zero fibre has at least countably many components",
        "the exact recursively expanded M_total/post-audit5/defect-wallet-pilot/v3.1 relation on certified Work80/82 objects, with only its six typed step variants",
        (
            "the Work82 arbitrary-carrier counit remains conditional on its named external PL adapters",
            "the countable families give lower bounds and do not enumerate every literal component",
            "factor swap, ordered occurrence swap, and birth remain individually open even though the all-four lift is refuted by cancellation",
            "no claim is transferred to an enriched, Morse-localized, or future presentation",
            "no exact path complexity or arbitrary carrier transcript is supplied",
            "no coherence, convergence, finite derivation type, or higher-cell completeness follows",
            "Python's sorted occurrence quotient identities are not faithful ordered geometric lifts",
            "tagged-refinement triangles are never treated as semantic macrofaces",
        ),
        "",
    )
    result = replace(provisional, report_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the Work-112 literal fibred disposition failed replay")
    return result

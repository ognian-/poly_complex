"""Work-94 scoped coherence and FDT dispositions for exact ``G_total``.

The frozen Work-85 presentation is a genuinely finite schema-level computad,
but that fact does not choose an ``R/E/S`` role assignment, prove convergence,
construct coherence fillers, or import a Squier/Guiraud--Malbos theorem at a
different source scope.  This module therefore keeps double coherence,
globular coherence, and finite derivation type independently ``OPEN``.

The Work-93 vertical square and structural round trips remain exact ground
boundaries with no promoted fillers.  Orienting every inverse-closed ``M_v``
occurrence in its displayed direction is also tested explicitly: one retained
occurrence and its inverse form a directed two-cycle, rejecting only that
provisional orientation role.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path

from . import audit4_contracts as contracts
from . import boundary_fibration as bf
from . import geometric_interchange as interchange
from . import kernel_gadgets as gadgets
from . import squier_modulo as shared


FROZEN_AUDIT4_CONTRACTS_SHA256 = (
    "5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74"
)
FROZEN_WORK85_SOURCE_SHA256 = (
    "43e19591dd7bb1b8c01453fbeacac5044ee76245be1e0b3db592acb361f94614"
)
FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256 = (
    "e75abbcde4e53a2086a05b19410960e46602aad9ab18711f217acfc2e67cd35c"
)
FROZEN_SQUIER_MODULO_SOURCE_SHA256 = (
    "b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599"
)
FROZEN_GTOTAL_DIGEST = (
    "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
)
FROZEN_GEOMETRIC_ATLAS_DIGEST = (
    "0467218e898366d78794d8d0ce0aa0cd95cd8051cd4868a5c5e059e5dc2419d9"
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


@dataclass(frozen=True, slots=True)
class GeometricRoleAdapter:
    """Incomplete local assignment of the geometric data to ``R/E/S``."""

    identifier: str
    presentation_digest: str
    r_role_candidates: tuple[str, ...]
    e_role_candidates: tuple[str, ...]
    s_role_candidates: tuple[str, ...]
    horizontal_move_candidates: tuple[str, ...]
    r_role: shared.PremiseDisposition
    e_role: shared.PremiseDisposition
    s_role: shared.PremiseDisposition
    orientation_selected: bool
    complete: bool
    double_coherence_conclusion: bool
    fdt_conclusion: bool
    evidence: tuple[str, ...]
    adapter_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-Gtotal-R-E-S-role-adapter-v1", self.identifier,
            self.presentation_digest, self.r_role_candidates,
            self.e_role_candidates, self.s_role_candidates,
            self.horizontal_move_candidates, self.r_role.value,
            self.e_role.value, self.s_role.value,
            self.orientation_selected, self.complete,
            self.double_coherence_conclusion, self.fdt_conclusion,
            self.evidence,
        )

    def verifies(self) -> bool:
        total = gadgets.build_total_move_presentation()
        mv_ids = tuple(row.identifier for row in bf.M_V)
        equation_ids = tuple(
            row.identifier for row in total.structural_theory.equations
        )
        return (
            self.identifier == "Gtotal.local-R-E-S-role-adapter"
            and self.presentation_digest == total.total_digest
            == FROZEN_GTOTAL_DIGEST
            and self.r_role_candidates == mv_ids
            and self.e_role_candidates == equation_ids
            and self.s_role_candidates == ()
            and self.horizontal_move_candidates == ()
            and self.r_role is shared.PremiseDisposition.NOT_ESTABLISHED
            and self.e_role is shared.PremiseDisposition.SATISFIED
            and self.s_role is shared.PremiseDisposition.NOT_CONSTRUCTED
            and self.orientation_selected is False
            and self.complete is False
            and self.double_coherence_conclusion is False
            and self.fdt_conclusion is False
            and self.evidence == (
                "M_v has four inverse-closed schemas, but no convergent orientation role has been selected",
                "E_geom has exactly two frozen structural equation generators",
                "the derived S family and its raw path semantics have not been constructed",
                "the exact Work-85 horizontal move family M_h is empty",
            )
            and self.adapter_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def geometric_role_adapter() -> GeometricRoleAdapter:
    total = gadgets.build_total_move_presentation()
    provisional = GeometricRoleAdapter(
        "Gtotal.local-R-E-S-role-adapter", total.total_digest,
        tuple(row.identifier for row in bf.M_V),
        tuple(row.identifier for row in total.structural_theory.equations),
        (), (),
        shared.PremiseDisposition.NOT_ESTABLISHED,
        shared.PremiseDisposition.SATISFIED,
        shared.PremiseDisposition.NOT_CONSTRUCTED,
        False, False, False, False,
        (
            "M_v has four inverse-closed schemas, but no convergent orientation role has been selected",
            "E_geom has exactly two frozen structural equation generators",
            "the derived S family and its raw path semantics have not been constructed",
            "the exact Work-85 horizontal move family M_h is empty",
        ),
        "",
    )
    result = GeometricRoleAdapter(
        provisional.identifier, provisional.presentation_digest,
        provisional.r_role_candidates, provisional.e_role_candidates,
        provisional.s_role_candidates,
        provisional.horizontal_move_candidates, provisional.r_role,
        provisional.e_role, provisional.s_role,
        provisional.orientation_selected, provisional.complete,
        provisional.double_coherence_conclusion, provisional.fdt_conclusion,
        provisional.evidence, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("G_total R/E/S role adapter failed replay")
    return result


@lru_cache(maxsize=1)
def geometric_finiteness_profile() -> shared.FinitePresentationProfile:
    total = gadgets.build_total_move_presentation()
    computad = total.g_total
    indexing = computad.indexing
    if indexing is None:
        raise AssertionError("the frozen G_total lost its finite indexing data")
    resources = tuple(
        f"label:{row}" for row in indexing.label_generators
    ) + tuple(
        f"context:{row}" for row in indexing.context_generators
    ) + tuple(
        f"substitution:{row}" for row in indexing.substitution_generators
    ) + tuple(
        f"whiskering:{row}" for row in indexing.whiskering_generators
    )
    provisional = shared.FinitePresentationProfile(
        shared.PresentationKind.GEOMETRIC_TOTAL, total.total_digest,
        (
            "object.certified-fibre-carrier",
            "object.ground-semantic-patch-regression",
        ),
        tuple(row.identifier for row in computad.vertical_schema_generators)
        + tuple(row.identifier for row in computad.horizontal_schema_generators),
        tuple(row.identifier for row in total.structural_theory.equations),
        resources, (), True, True, True,
        shared.ComputadEvidenceKind.EXACT_FINITE_INDEXING,
        indexing.derivation + (
            f"finite-indexing-presentation={indexing.presentation_digest}",
            "finite computad is an internal Work-85 theorem, not an inferred source-adapter discharge",
        ),
        False, False, False, False, "",
    )
    result = shared.FinitePresentationProfile(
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
    if not (
        computad.finite_computad is True and computad.verifies()
        and result.verifies()
    ):
        raise AssertionError("G_total finite-computad profile failed replay")
    return result


@dataclass(frozen=True, slots=True)
class GeometricFamilyPremise:
    identifier: str
    family: interchange.GeometricFamily
    schema_pair_count: int
    boundary_count: int
    filler_count: int
    completeness: interchange.GeometricCompleteness
    vacuous: bool
    disposition: shared.PremiseDisposition
    needed_for: tuple[shared.GlobalProperty, ...]
    exact_scope: str
    residual: str
    evidence_sha256: str
    premise_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-geometric-family-premise-v1", self.identifier,
            self.family.value, self.schema_pair_count, self.boundary_count,
            self.filler_count, self.completeness.value, self.vacuous,
            self.disposition.value,
            tuple(row.value for row in self.needed_for), self.exact_scope,
            self.residual, self.evidence_sha256,
        )

    def verifies(self) -> bool:
        census = {
            row.family: row for row in interchange.geometric_family_census()
        }
        row = census.get(self.family)
        expected_needed = (
            shared.GlobalProperty.DOUBLE_COHERENCE,
            shared.GlobalProperty.FINITE_DERIVATION_TYPE,
        )
        return (
            row is not None and row.verifies()
            and self.identifier == _FAMILY_PREMISE_IDS.get(self.family)
            and self.schema_pair_count == row.schema_pair_count
            and self.boundary_count == row.constructed_boundary_count
            and self.filler_count == row.filler_count
            and self.completeness is row.completeness
            and self.vacuous is row.vacuous
            and self.exact_scope == row.exact_scope
            and self.residual == row.residual
            and self.disposition is _FAMILY_DISPOSITIONS.get(self.family)
            and self.needed_for == expected_needed
            and self.evidence_sha256 == FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256
            and self.premise_digest == _digest(self.canonical_payload)
        )


_FAMILY_PREMISE_IDS = {
    interchange.GeometricFamily.VERTICAL_VERTICAL:
        "Gtotal.VV.occurrence-completeness",
    interchange.GeometricFamily.HORIZONTAL_HORIZONTAL:
        "Gtotal.HH.exact-empty-Mh-vacuity",
    interchange.GeometricFamily.VERTICAL_HORIZONTAL:
        "Gtotal.MvMh.exact-empty-Mh-vacuity",
    interchange.GeometricFamily.STRUCTURAL_MOVE:
        "Gtotal.structural-move.action-squares",
    interchange.GeometricFamily.PEIFFER:
        "Gtotal.Peiffer.all-context-fillers",
    interchange.GeometricFamily.EQUATION_COHERENCE:
        "Gtotal.equation-coherence.fillers",
}

_FAMILY_DISPOSITIONS = {
    interchange.GeometricFamily.VERTICAL_VERTICAL:
        shared.PremiseDisposition.NOT_ESTABLISHED,
    interchange.GeometricFamily.HORIZONTAL_HORIZONTAL:
        shared.PremiseDisposition.SATISFIED,
    interchange.GeometricFamily.VERTICAL_HORIZONTAL:
        shared.PremiseDisposition.SATISFIED,
    interchange.GeometricFamily.STRUCTURAL_MOVE:
        shared.PremiseDisposition.NOT_CONSTRUCTED,
    interchange.GeometricFamily.PEIFFER:
        shared.PremiseDisposition.NOT_CONSTRUCTED,
    interchange.GeometricFamily.EQUATION_COHERENCE:
        shared.PremiseDisposition.NOT_CONSTRUCTED,
}


@lru_cache(maxsize=1)
def geometric_family_premises() -> tuple[GeometricFamilyPremise, ...]:
    needed = (
        shared.GlobalProperty.DOUBLE_COHERENCE,
        shared.GlobalProperty.FINITE_DERIVATION_TYPE,
    )
    rows = []
    for census in interchange.geometric_family_census():
        provisional = GeometricFamilyPremise(
            _FAMILY_PREMISE_IDS[census.family], census.family,
            census.schema_pair_count, census.constructed_boundary_count,
            census.filler_count, census.completeness, census.vacuous,
            _FAMILY_DISPOSITIONS[census.family], needed,
            census.exact_scope, census.residual,
            FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256, "",
        )
        rows.append(GeometricFamilyPremise(
            provisional.identifier, provisional.family,
            provisional.schema_pair_count, provisional.boundary_count,
            provisional.filler_count, provisional.completeness,
            provisional.vacuous, provisional.disposition,
            provisional.needed_for, provisional.exact_scope,
            provisional.residual, provisional.evidence_sha256,
            _digest(provisional.canonical_payload),
        ))
    result = tuple(rows)
    if not (
        len(result) == 6 and all(row.verifies() for row in result)
        and tuple((row.schema_pair_count, row.boundary_count, row.filler_count)
                  for row in result)
        == ((16, 1, 0), (0, 0, 0), (0, 0, 0),
            (8, 0, 0), (16, 1, 0), (2, 2, 0))
        and sum(row.disposition is shared.PremiseDisposition.SATISFIED
                for row in result) == 2
    ):
        raise AssertionError("G_total family premise matrix failed replay")
    return result


@lru_cache(maxsize=1)
def geometric_completion_premises() -> tuple[shared.TheoremPremise, ...]:
    both = (
        shared.GlobalProperty.DOUBLE_COHERENCE,
        shared.GlobalProperty.FINITE_DERIVATION_TYPE,
    )
    rows = (
        shared.TheoremPremise(
            "Gtotal.selected-convergent-orientation",
            shared.PremiseDisposition.NOT_ESTABLISHED,
            "the exact inverse-closed M_v and empty M_h presentation",
            "apoly/geometric_interchange.py",
            FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
            "no terminating and confluent directed role has been selected; the all-M_v trial is only one rejected choice",
            both,
        ),
        shared.TheoremPremise(
            "Gtotal.double-coherence",
            shared.PremiseDisposition.NOT_ESTABLISHED,
            "all raw G_total proof paths under a selected R/E/S role",
            "apoly/geometric_interchange.py",
            FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
            "one VV boundary and two equation round trips do not supply all fillers",
            (shared.GlobalProperty.GLOBULAR_COHERENCE,),
        ),
        shared.TheoremPremise(
            "Gtotal.finite-homotopy-basis",
            shared.PremiseDisposition.NOT_CONSTRUCTED,
            "all identities among relations of the exact finite computad",
            "apoly/geometric_interchange.py",
            FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
            "the current atlas contains boundaries but zero geometric coherence fillers",
            (shared.GlobalProperty.FINITE_DERIVATION_TYPE,),
        ),
        shared.TheoremPremise(
            "Gtotal.finite-Tietze-comparison",
            shared.PremiseDisposition.INCOMPLETE,
            "a finite comparison with any presentation carrying a proved homotopy basis",
            "apoly/geometric_interchange.py",
            FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
            "both generator maps and all comparison homotopies are absent",
            (shared.GlobalProperty.FINITE_DERIVATION_TYPE,),
        ),
    )
    if not all(row.verifies() for row in rows):
        raise AssertionError("G_total completion premise rows failed replay")
    return rows


_SOURCE_ADAPTER_KEYS = (
    "adapter.dupont-malbos-modulo",
    "adapter.squier-fdt",
    "adapter.guiraud-malbos-fdt",
)


@dataclass(frozen=True, slots=True)
class NoSourcedAdapterInference:
    """Records that no PAC/source theorem was translated to ``G_total``."""

    presentation_digest: str
    candidate_adapter_ids: tuple[str, ...]
    theorem_keys: tuple[str, ...]
    imported_conclusion_types: tuple[str, ...]
    object_maps: tuple[str, ...]
    hypothesis_translations: tuple[str, ...]
    comparison_homotopies: tuple[str, ...]
    inferred_adapter_ids: tuple[str, ...]
    source_adapter_inferred: bool
    reason: str
    audit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-Gtotal-no-source-adapter-inference-v1",
            self.presentation_digest, self.candidate_adapter_ids,
            self.theorem_keys, self.imported_conclusion_types,
            self.object_maps, self.hypothesis_translations,
            self.comparison_homotopies, self.inferred_adapter_ids,
            self.source_adapter_inferred, self.reason,
        )

    def verifies(self) -> bool:
        lookup = {
            row.identifier: row for row in contracts.source_adapter_manifest()
        }
        selected = tuple(lookup[key] for key in _SOURCE_ADAPTER_KEYS)
        return (
            self.presentation_digest == FROZEN_GTOTAL_DIGEST
            and self.candidate_adapter_ids
            == tuple(row.identifier for row in selected)
            and self.theorem_keys == tuple(row.theorem_key for row in selected)
            and self.imported_conclusion_types
            == tuple(row.imported_conclusion_type for row in selected)
            and self.object_maps == ()
            and self.hypothesis_translations == ()
            and self.comparison_homotopies == ()
            and self.inferred_adapter_ids == ()
            and self.source_adapter_inferred is False
            and self.reason
            == "no source-compatible object map, R/E/S hypothesis translation, or comparison homotopy was constructed for G_total"
            and self.audit_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def no_sourced_adapter_inference() -> NoSourcedAdapterInference:
    lookup = {row.identifier: row for row in contracts.source_adapter_manifest()}
    selected = tuple(lookup[key] for key in _SOURCE_ADAPTER_KEYS)
    provisional = NoSourcedAdapterInference(
        FROZEN_GTOTAL_DIGEST,
        tuple(row.identifier for row in selected),
        tuple(row.theorem_key for row in selected),
        tuple(row.imported_conclusion_type for row in selected),
        (), (), (), (), False,
        "no source-compatible object map, R/E/S hypothesis translation, or comparison homotopy was constructed for G_total",
        "",
    )
    result = NoSourcedAdapterInference(
        provisional.presentation_digest, provisional.candidate_adapter_ids,
        provisional.theorem_keys, provisional.imported_conclusion_types,
        provisional.object_maps, provisional.hypothesis_translations,
        provisional.comparison_homotopies,
        provisional.inferred_adapter_ids,
        provisional.source_adapter_inferred, provisional.reason,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("G_total no-source-adapter audit failed replay")
    return result


_GEOMETRIC_OBLIGATION_DISPOSITIONS = {
    "dm.raw-horizontal-vertical": shared.PremiseDisposition.NOT_ESTABLISHED,
    "dm.convergence-modulo": shared.PremiseDisposition.NOT_ESTABLISHED,
    "dm.equation-actions": shared.PremiseDisposition.NOT_CONSTRUCTED,
    "dm.import": shared.PremiseDisposition.SATISFIED,
    "squier.finite-presentation": shared.PremiseDisposition.SCOPE_MISMATCH,
    "squier.raw-convergence": shared.PremiseDisposition.NOT_ESTABLISHED,
    "squier.raw-path-data": shared.PremiseDisposition.NOT_ESTABLISHED,
    "squier.import": shared.PremiseDisposition.SATISFIED,
    "gm.finite-computad": shared.PremiseDisposition.SATISFIED,
    "gm.convergence": shared.PremiseDisposition.NOT_ESTABLISHED,
    "gm.tietze": shared.PremiseDisposition.INCOMPLETE,
    "gm.import": shared.PremiseDisposition.SATISFIED,
}

_GEOMETRIC_LOCAL_PREDICATES = {
    "dm.raw-horizontal-vertical": "geometric_fdt.unified_raw_double_paths",
    "dm.convergence-modulo": "geometric_fdt.selected_convergence_modulo",
    "dm.equation-actions": "geometric_fdt.complete_structural_action_squares",
    "dm.import": "source_trust.dupont_malbos_pin",
    "squier.finite-presentation": "geometric_fdt.finite_string_presentation_translation",
    "squier.raw-convergence": "geometric_fdt.raw_string_termination_confluence",
    "squier.raw-path-data": "geometric_fdt.derivation_graph_homotopy_translation",
    "squier.import": "source_trust.squier_pin",
    "gm.finite-computad": "geometric_fdt.exact_internal_finite_computad",
    "gm.convergence": "geometric_fdt.complete_geometric_critical_branchings",
    "gm.tietze": "geometric_fdt.finite_tietze_comparison",
    "gm.import": "source_trust.guiraud_malbos_pin",
}

_GEOMETRIC_OBLIGATION_EVIDENCE = {
    "dm.raw-horizontal-vertical": "vertical carrier paths and ground structural paths have not been unified under one checked R/E/S double presentation",
    "dm.convergence-modulo": "no selected geometric orientation has a termination-and-confluence-modulo proof",
    "dm.equation-actions": "all eight structural-equation/move action squares are unconstructed",
    "dm.import": "the exact Dupont-Malbos source pin is present in the frozen Audit-4 manifest",
    "squier.finite-presentation": "the finite geometric computad has not been translated to the source finite string-presentation scope",
    "squier.raw-convergence": "raw string-rewriting termination and confluence are not established for G_total",
    "squier.raw-path-data": "ground geometric paths do not supply the source derivation-graph homotopy data",
    "squier.import": "the exact Squier-Otto-Kobayashi source pin is present in the frozen Audit-4 manifest",
    "gm.finite-computad": "Work 85 derives exact finite indexing data and verifies G_total.finite_computad",
    "gm.convergence": "the 16 VV schema pairs and required all-context fillers are not completely classified",
    "gm.tietze": "no finite comparison maps and homotopies to a completed presentation are supplied",
    "gm.import": "the exact Guiraud-Malbos source pin is present in the frozen Audit-4 manifest",
}


@dataclass(frozen=True, slots=True)
class GeometricSourceObligation:
    adapter_identifier: str
    theorem_key: str
    obligation_identifier: str
    source_predicate_id: str
    geometric_predicate_id: str
    disposition: shared.PremiseDisposition
    evidence_artifact: str
    evidence_sha256: str
    evidence: str
    complete_adapter_inferred: bool
    obligation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-Gtotal-source-obligation-audit-v1",
            self.adapter_identifier, self.theorem_key,
            self.obligation_identifier, self.source_predicate_id,
            self.geometric_predicate_id, self.disposition.value,
            self.evidence_artifact, self.evidence_sha256, self.evidence,
            self.complete_adapter_inferred,
        )

    def verifies(self) -> bool:
        manifest = {
            row.identifier: row for row in contracts.source_adapter_manifest()
        }
        adapter = manifest.get(self.adapter_identifier)
        if adapter is None:
            return False
        obligations = {row.identifier: row for row in adapter.obligations}
        obligation = obligations.get(self.obligation_identifier)
        expected_artifact = (
            "apoly/audit4_contracts.py"
            if self.obligation_identifier.endswith(".import")
            else (
                "apoly/kernel_gadgets.py"
                if self.obligation_identifier == "gm.finite-computad"
                else "apoly/geometric_interchange.py"
            )
        )
        expected_sha = {
            "apoly/audit4_contracts.py": FROZEN_AUDIT4_CONTRACTS_SHA256,
            "apoly/kernel_gadgets.py": FROZEN_WORK85_SOURCE_SHA256,
            "apoly/geometric_interchange.py":
                FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
        }[expected_artifact]
        return (
            obligation is not None
            and self.theorem_key == adapter.theorem_key
            and self.source_predicate_id == obligation.local_predicate_id
            and self.geometric_predicate_id
            == _GEOMETRIC_LOCAL_PREDICATES[self.obligation_identifier]
            and self.disposition
            is _GEOMETRIC_OBLIGATION_DISPOSITIONS[self.obligation_identifier]
            and self.evidence_artifact == expected_artifact
            and self.evidence_sha256 == expected_sha
            and self.evidence
            == _GEOMETRIC_OBLIGATION_EVIDENCE[self.obligation_identifier]
            and self.complete_adapter_inferred is False
            and self.obligation_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def geometric_source_obligation_matrix() \
        -> tuple[GeometricSourceObligation, ...]:
    manifest = {
        row.identifier: row for row in contracts.source_adapter_manifest()
    }
    rows = []
    for key in _SOURCE_ADAPTER_KEYS:
        adapter = manifest[key]
        for obligation in adapter.obligations:
            artifact = (
                "apoly/audit4_contracts.py"
                if obligation.identifier.endswith(".import")
                else (
                    "apoly/kernel_gadgets.py"
                    if obligation.identifier == "gm.finite-computad"
                    else "apoly/geometric_interchange.py"
                )
            )
            source_sha = {
                "apoly/audit4_contracts.py": FROZEN_AUDIT4_CONTRACTS_SHA256,
                "apoly/kernel_gadgets.py": FROZEN_WORK85_SOURCE_SHA256,
                "apoly/geometric_interchange.py":
                    FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
            }[artifact]
            provisional = GeometricSourceObligation(
                adapter.identifier, adapter.theorem_key,
                obligation.identifier, obligation.local_predicate_id,
                _GEOMETRIC_LOCAL_PREDICATES[obligation.identifier],
                _GEOMETRIC_OBLIGATION_DISPOSITIONS[obligation.identifier],
                artifact, source_sha,
                _GEOMETRIC_OBLIGATION_EVIDENCE[obligation.identifier],
                False, "",
            )
            rows.append(GeometricSourceObligation(
                provisional.adapter_identifier, provisional.theorem_key,
                provisional.obligation_identifier,
                provisional.source_predicate_id,
                provisional.geometric_predicate_id,
                provisional.disposition, provisional.evidence_artifact,
                provisional.evidence_sha256, provisional.evidence,
                provisional.complete_adapter_inferred,
                _digest(provisional.canonical_payload),
            ))
    result = tuple(rows)
    if not (
        len(result) == 12 and all(row.verifies() for row in result)
        and sum(row.disposition is shared.PremiseDisposition.SATISFIED
                for row in result) == 4
        and next(row for row in result
                 if row.obligation_identifier == "gm.finite-computad")
        .disposition is shared.PremiseDisposition.SATISFIED
        and not any(row.complete_adapter_inferred for row in result)
    ):
        raise AssertionError("G_total 12-obligation source matrix failed replay")
    return result


@lru_cache(maxsize=1)
def geometric_globularization_adapter() -> shared.GlobularizationAdapter:
    provisional = shared.GlobularizationAdapter(
        "Gtotal.local-double-to-globular",
        shared.PresentationKind.GEOMETRIC_TOTAL,
        FROZEN_GTOTAL_DIGEST,
        shared.PremiseDisposition.NOT_ESTABLISHED,
        shared.PremiseDisposition.NOT_CONSTRUCTED,
        shared.PremiseDisposition.INCOMPLETE,
        "unrestricted double coherence for exact G_total has not been established",
        "no quotient functor from the geometric double presentation to a globular presentation has been constructed",
        "no comparison homotopies proving preservation and reflection of geometric proof paths have been supplied",
        False, False, False, "",
    )
    result = shared.GlobularizationAdapter(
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
        raise AssertionError("G_total globularization adapter failed replay")
    return result


@dataclass(frozen=True, slots=True)
class BlankPresentationTransfer:
    pac_presentation_digest: str
    geometric_presentation_digest: str
    work93_comparison_digest: str
    forward_object_map: tuple[str, ...]
    reverse_object_map: tuple[str, ...]
    forward_generator_map: tuple[str, ...]
    reverse_generator_map: tuple[str, ...]
    comparison_homotopies: tuple[str, ...]
    finite_tietze_equivalence: bool
    double_coherence_transfer: bool
    fdt_transfer: bool
    transfer_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-blank-PAC-Gtotal-transfer-v1",
            self.pac_presentation_digest, self.geometric_presentation_digest,
            self.work93_comparison_digest, self.forward_object_map,
            self.reverse_object_map, self.forward_generator_map,
            self.reverse_generator_map, self.comparison_homotopies,
            self.finite_tietze_equivalence,
            self.double_coherence_transfer, self.fdt_transfer,
        )

    def verifies(self) -> bool:
        comparison = interchange.pac_geometric_comparison()
        empty_rows = (
            self.forward_object_map, self.reverse_object_map,
            self.forward_generator_map, self.reverse_generator_map,
            self.comparison_homotopies,
        )
        return (
            comparison.verifies()
            and self.pac_presentation_digest
            == comparison.pac_presentation_digest
            and self.geometric_presentation_digest
            == comparison.geometric_presentation_digest
            == FROZEN_GTOTAL_DIGEST
            and self.work93_comparison_digest == comparison.comparison_digest
            and all(row == () for row in empty_rows)
            and self.finite_tietze_equivalence is False
            and self.double_coherence_transfer is False
            and self.fdt_transfer is False
            and self.transfer_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def blank_pac_geometric_transfer() -> BlankPresentationTransfer:
    comparison = interchange.pac_geometric_comparison()
    provisional = BlankPresentationTransfer(
        comparison.pac_presentation_digest,
        comparison.geometric_presentation_digest,
        comparison.comparison_digest,
        (), (), (), (), (), False, False, False, "",
    )
    result = BlankPresentationTransfer(
        provisional.pac_presentation_digest,
        provisional.geometric_presentation_digest,
        provisional.work93_comparison_digest,
        provisional.forward_object_map, provisional.reverse_object_map,
        provisional.forward_generator_map, provisional.reverse_generator_map,
        provisional.comparison_homotopies,
        provisional.finite_tietze_equivalence,
        provisional.double_coherence_transfer, provisional.fdt_transfer,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("blank PAC/G_total transfer failed replay")
    return result


@dataclass(frozen=True, slots=True)
class GeometricScopedControl:
    identifier: str
    presentation_digest: str
    kind: shared.ScopedControlKind
    exact_ground_scope: str
    boundary_digests: tuple[str, ...]
    filler_digests: tuple[str, ...]
    boundary_registry_complete_for_scope: bool
    occurrence_complete: bool
    global_transfer: bool
    coherence_claim: bool
    nonfdt_claim: bool
    control_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-geometric-scoped-control-v1", self.identifier,
            self.presentation_digest, self.kind.value,
            self.exact_ground_scope, self.boundary_digests,
            self.filler_digests,
            self.boundary_registry_complete_for_scope,
            self.occurrence_complete, self.global_transfer,
            self.coherence_claim, self.nonfdt_claim,
        )

    def verifies(self) -> bool:
        atlas = interchange.build_geometric_square_atlas()
        if self.identifier == "Gtotal.Work93.VV-ground-boundary":
            expected_boundaries = tuple(
                row.square_digest for row in atlas.vv_peiffer
            )
            expected_scope = (
                "the one retained certified commuting 2->3/2->3 occurrence pair"
            )
            expected_complete = True
            expected_occurrence_complete = False
        elif self.identifier == "Gtotal.Work93.Egeom-ground-roundtrips":
            expected_boundaries = tuple(
                row.boundary_digest for row in atlas.equation_boundaries
            )
            expected_scope = (
                "both inverse round trips in the exact two-generator ground E_geom registry"
            )
            expected_complete = True
            expected_occurrence_complete = True
        else:
            return False
        return (
            self.presentation_digest == atlas.total_presentation_digest
            == FROZEN_GTOTAL_DIGEST
            and self.kind is shared.ScopedControlKind.BOUNDARIES_WITHOUT_FILLERS
            and self.exact_ground_scope == expected_scope
            and self.boundary_digests == expected_boundaries
            and bool(self.boundary_digests)
            and all(_sha256(row) for row in self.boundary_digests)
            and self.filler_digests == ()
            and self.boundary_registry_complete_for_scope
            is expected_complete
            and self.occurrence_complete is expected_occurrence_complete
            and self.global_transfer is False
            and self.coherence_claim is False
            and self.nonfdt_claim is False
            and self.control_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def geometric_scoped_controls() -> tuple[GeometricScopedControl, ...]:
    atlas = interchange.build_geometric_square_atlas()
    provisional = (
        GeometricScopedControl(
            "Gtotal.Work93.VV-ground-boundary",
            atlas.total_presentation_digest,
            shared.ScopedControlKind.BOUNDARIES_WITHOUT_FILLERS,
            "the one retained certified commuting 2->3/2->3 occurrence pair",
            tuple(row.square_digest for row in atlas.vv_peiffer), (),
            True, False, False, False, False, "",
        ),
        GeometricScopedControl(
            "Gtotal.Work93.Egeom-ground-roundtrips",
            atlas.total_presentation_digest,
            shared.ScopedControlKind.BOUNDARIES_WITHOUT_FILLERS,
            "both inverse round trips in the exact two-generator ground E_geom registry",
            tuple(row.boundary_digest for row in atlas.equation_boundaries), (),
            True, True, False, False, False, "",
        ),
    )
    result = tuple(GeometricScopedControl(
        row.identifier, row.presentation_digest, row.kind,
        row.exact_ground_scope, row.boundary_digests, row.filler_digests,
        row.boundary_registry_complete_for_scope, row.occurrence_complete,
        row.global_transfer, row.coherence_claim, row.nonfdt_claim,
        _digest(row.canonical_payload),
    ) for row in provisional)
    if not all(row.verifies() for row in result):
        raise AssertionError("G_total scoped ground controls failed replay")
    return result


@dataclass(frozen=True, slots=True)
class AllMvOrientationTrial:
    identifier: str
    presentation_digest: str
    mv_manifest_digest: str
    retained_occurrence: bf.VerticalMoveOccurrence
    retained_reverse: bf.VerticalMoveOccurrence
    directed_edges: tuple[tuple[str, str], ...]
    selected_role: str
    directed_two_cycle: bool
    selected_role_well_founded: bool
    role_accepted: bool
    rejects_only_this_role: bool
    global_nontermination_claim: bool
    noncoherence_claim: bool
    nonfdt_claim: bool
    trial_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        forward = self.retained_occurrence
        reverse = self.retained_reverse
        occurrence_rows = tuple(
            (
                row.kind.value, row.site, row.inverse_site,
                row.source.digest, row.target.digest, row.guard.digest,
                row.schema_digest,
            )
            for row in (forward, reverse)
        )
        return (
            "work94-all-Mv-orientation-trial-v1", self.identifier,
            self.presentation_digest, self.mv_manifest_digest,
            occurrence_rows, self.directed_edges, self.selected_role,
            self.directed_two_cycle, self.selected_role_well_founded,
            self.role_accepted, self.rejects_only_this_role,
            self.global_nontermination_claim, self.noncoherence_claim,
            self.nonfdt_claim,
        )

    def verifies(self) -> bool:
        forward = self.retained_occurrence
        reverse = self.retained_reverse
        manifest_kinds = {row.kind for row in bf.M_V}
        expected_edges = (
            (forward.source.digest, forward.target.digest),
            (reverse.source.digest, reverse.target.digest),
        )
        return (
            self.identifier == "Gtotal.trial.orient-all-Mv-as-displayed"
            and self.presentation_digest == FROZEN_GTOTAL_DIGEST
            and self.mv_manifest_digest == bf.M_V_DIGEST
            and forward.verifies() and reverse.verifies()
            and forward.schema_digest == reverse.schema_digest
            == self.mv_manifest_digest
            and forward.kind in manifest_kinds
            and reverse.kind in manifest_kinds
            and reverse == forward.inverse()
            and reverse.kind is forward.kind.inverse
            and forward.source == reverse.target
            and forward.target == reverse.source
            and forward.source != forward.target
            and self.directed_edges == expected_edges
            and self.directed_edges[0][0] == self.directed_edges[1][1]
            and self.directed_edges[0][1] == self.directed_edges[1][0]
            and self.selected_role
            == "treat every admitted inverse-closed M_v occurrence in its displayed direction as a descending R step"
            and self.directed_two_cycle is True
            and self.selected_role_well_founded is False
            and self.role_accepted is False
            and self.rejects_only_this_role is True
            and self.global_nontermination_claim is False
            and self.noncoherence_claim is False
            and self.nonfdt_claim is False
            and self.trial_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def all_mv_orientation_trial() -> AllMvOrientationTrial:
    forward = interchange.vertical_peiffer_square().left_route.first
    reverse = forward.inverse()
    edges = (
        (forward.source.digest, forward.target.digest),
        (reverse.source.digest, reverse.target.digest),
    )
    provisional = AllMvOrientationTrial(
        "Gtotal.trial.orient-all-Mv-as-displayed",
        FROZEN_GTOTAL_DIGEST, bf.M_V_DIGEST, forward, reverse, edges,
        "treat every admitted inverse-closed M_v occurrence in its displayed direction as a descending R step",
        True, False, False, True, False, False, False, "",
    )
    result = AllMvOrientationTrial(
        provisional.identifier, provisional.presentation_digest,
        provisional.mv_manifest_digest, provisional.retained_occurrence,
        provisional.retained_reverse, provisional.directed_edges,
        provisional.selected_role, provisional.directed_two_cycle,
        provisional.selected_role_well_founded, provisional.role_accepted,
        provisional.rejects_only_this_role,
        provisional.global_nontermination_claim,
        provisional.noncoherence_claim, provisional.nonfdt_claim,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("all-M_v orientation trial failed replay")
    return result


@lru_cache(maxsize=1)
def geometric_nonfdt_guard() -> shared.NonFDTGuard:
    atlas = interchange.build_geometric_square_atlas()
    provisional = shared.NonFDTGuard(
        shared.PresentationKind.GEOMETRIC_TOTAL,
        atlas.total_presentation_digest, atlas.atlas_digest,
        "only one VV fixture, two ground E_geom round trips, and zero admitted geometric fillers",
        True, None, False, "",
    )
    result = shared.NonFDTGuard(
        provisional.presentation, provisional.presentation_digest,
        provisional.current_atlas_digest, provisional.current_atlas_scope,
        provisional.current_atlas_independence_only,
        provisional.universal_witness, provisional.proved_non_fdt,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("G_total non-FDT guard failed replay")
    return result


def _blocker(
    identifier: str,
    disposition: shared.PremiseDisposition,
    evidence_digest: str,
) -> str:
    if not identifier or not _sha256(evidence_digest):
        raise ValueError("a geometric blocker needs an id and exact digest")
    return f"{identifier}={disposition.value}@{evidence_digest}"


def _open_geometric_disposition(
    target: shared.GlobalProperty,
    blockers: tuple[str, ...],
    strongest: str,
) -> shared.GlobalDisposition:
    provisional = shared.GlobalDisposition(
        shared.PresentationKind.GEOMETRIC_TOTAL, FROZEN_GTOTAL_DIGEST,
        target, shared.GlobalVerdict.OPEN, blockers, strongest,
        None, None, "",
    )
    result = shared.GlobalDisposition(
        provisional.presentation, provisional.presentation_digest,
        provisional.target, provisional.verdict,
        provisional.blocking_premises, provisional.strongest_scoped_result,
        provisional.positive_proof_sha256, provisional.negative_proof_sha256,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("open G_total disposition failed replay")
    return result


@lru_cache(maxsize=1)
def geometric_global_dispositions() -> tuple[shared.GlobalDisposition, ...]:
    role = geometric_role_adapter()
    families = {row.identifier: row for row in geometric_family_premises()}
    completion = {
        row.identifier: row for row in geometric_completion_premises()
    }
    source_audit = no_sourced_adapter_inference()
    globular = geometric_globularization_adapter()
    family_blockers = tuple(
        _blocker(row.identifier, row.disposition, row.premise_digest)
        for row in families.values()
        if row.disposition is not shared.PremiseDisposition.SATISFIED
    )
    double_blockers = (
        _blocker("Gtotal.R-role", role.r_role, role.adapter_digest),
        _blocker("Gtotal.S-role", role.s_role, role.adapter_digest),
        _blocker(
            "Gtotal.selected-convergent-orientation",
            completion["Gtotal.selected-convergent-orientation"].disposition,
            completion["Gtotal.selected-convergent-orientation"].evidence_sha256,
        ),
    ) + family_blockers
    globular_blockers = (
        _blocker(
            "Gtotal.globular.source-double-coherence",
            globular.source_double_coherence, globular.adapter_digest,
        ),
        _blocker(
            "Gtotal.globular.quotient-compatibility",
            globular.quotient_compatibility, globular.adapter_digest,
        ),
        _blocker(
            "Gtotal.globular.comparison-homotopies",
            globular.comparison_homotopies, globular.adapter_digest,
        ),
    )
    fdt_blockers = double_blockers + (
        _blocker(
            "Gtotal.finite-homotopy-basis",
            completion["Gtotal.finite-homotopy-basis"].disposition,
            completion["Gtotal.finite-homotopy-basis"].evidence_sha256,
        ),
        _blocker(
            "Gtotal.finite-Tietze-comparison",
            completion["Gtotal.finite-Tietze-comparison"].disposition,
            completion["Gtotal.finite-Tietze-comparison"].evidence_sha256,
        ),
        _blocker(
            "Gtotal.complete-sourced-adapter",
            shared.PremiseDisposition.NOT_CONSTRUCTED,
            source_audit.audit_digest,
        ),
    )
    return (
        _open_geometric_disposition(
            shared.GlobalProperty.DOUBLE_COHERENCE, double_blockers,
            "one exact VV boundary and two ground equation boundaries, with no promoted fillers",
        ),
        _open_geometric_disposition(
            shared.GlobalProperty.GLOBULAR_COHERENCE,
            globular_blockers,
            "typed double-to-globular obligations remain missing independently of the ground boundary controls",
        ),
        _open_geometric_disposition(
            shared.GlobalProperty.FINITE_DERIVATION_TYPE, fdt_blockers,
            "G_total is an exact finite computad, but convergence and a finite homotopy basis remain unproved",
        ),
    )


@dataclass(frozen=True, slots=True)
class GeometricWork94:
    presentation_digest: str
    atlas_digest: str
    audit4_contracts_sha256: str
    work85_source_sha256: str
    work93_source_sha256: str
    squier_modulo_source_sha256: str
    finiteness: shared.FinitePresentationProfile
    role_adapter: GeometricRoleAdapter
    family_premises: tuple[GeometricFamilyPremise, ...]
    completion_premises: tuple[shared.TheoremPremise, ...]
    source_obligations: tuple[GeometricSourceObligation, ...]
    source_adapter_audit: NoSourcedAdapterInference
    globularization: shared.GlobularizationAdapter
    scoped_controls: tuple[GeometricScopedControl, ...]
    all_mv_trial: AllMvOrientationTrial
    pac_transfer: BlankPresentationTransfer
    nonfdt_guard: shared.NonFDTGuard
    dispositions: tuple[shared.GlobalDisposition, ...]
    double_coherence_claim: bool
    globular_coherence_claim: bool
    fdt_claim: bool
    nonfdt_claim: bool
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work94-Gtotal-aggregate-v1", self.presentation_digest,
            self.atlas_digest, self.audit4_contracts_sha256,
            self.work85_source_sha256, self.work93_source_sha256,
            self.squier_modulo_source_sha256, self.finiteness.profile_digest,
            self.role_adapter.adapter_digest,
            tuple(row.premise_digest for row in self.family_premises),
            self.completion_premises,
            tuple(row.obligation_digest for row in self.source_obligations),
            self.source_adapter_audit.audit_digest,
            self.globularization.adapter_digest,
            tuple(row.control_digest for row in self.scoped_controls),
            self.all_mv_trial.trial_digest, self.pac_transfer.transfer_digest,
            self.nonfdt_guard.guard_digest,
            tuple(row.disposition_digest for row in self.dispositions),
            self.double_coherence_claim, self.globular_coherence_claim,
            self.fdt_claim, self.nonfdt_claim,
        )

    def verifies(self) -> bool:
        total = gadgets.build_total_move_presentation()
        atlas = interchange.build_geometric_square_atlas()
        expected_properties = tuple(shared.GlobalProperty)
        return (
            total.verifies() and atlas.verifies()
            and self.presentation_digest == total.total_digest
            == atlas.total_presentation_digest == FROZEN_GTOTAL_DIGEST
            and self.atlas_digest == atlas.atlas_digest
            == FROZEN_GEOMETRIC_ATLAS_DIGEST
            and self.audit4_contracts_sha256
            == FROZEN_AUDIT4_CONTRACTS_SHA256
            and self.work85_source_sha256 == FROZEN_WORK85_SOURCE_SHA256
            and self.work93_source_sha256
            == FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256
            and self.squier_modulo_source_sha256
            == FROZEN_SQUIER_MODULO_SOURCE_SHA256
            and _module_digest(contracts) == self.audit4_contracts_sha256
            and _module_digest(gadgets) == self.work85_source_sha256
            and _module_digest(interchange) == self.work93_source_sha256
            and _module_digest(shared) == self.squier_modulo_source_sha256
            and self.finiteness == geometric_finiteness_profile()
            and self.finiteness.verifies()
            and self.finiteness.finite_computad is True
            and self.finiteness.registry_alone_proves_computad is False
            and self.role_adapter == geometric_role_adapter()
            and self.role_adapter.verifies()
            and self.family_premises == geometric_family_premises()
            and len(self.family_premises) == 6
            and all(row.verifies() for row in self.family_premises)
            and self.completion_premises == geometric_completion_premises()
            and all(row.verifies() for row in self.completion_premises)
            and self.source_obligations
            == geometric_source_obligation_matrix()
            and len(self.source_obligations) == 12
            and all(row.verifies() for row in self.source_obligations)
            and sum(
                row.disposition is shared.PremiseDisposition.SATISFIED
                for row in self.source_obligations
            ) == 4
            and self.source_adapter_audit == no_sourced_adapter_inference()
            and self.source_adapter_audit.verifies()
            and self.source_adapter_audit.source_adapter_inferred is False
            and self.globularization == geometric_globularization_adapter()
            and self.globularization.verifies()
            and self.globularization.presentation
            is shared.PresentationKind.GEOMETRIC_TOTAL
            and self.globularization.presentation_digest
            == self.presentation_digest
            and self.globularization.applicable is False
            and self.globularization.negative_conclusion is False
            and self.scoped_controls == geometric_scoped_controls()
            and len(self.scoped_controls) == 2
            and all(row.verifies() for row in self.scoped_controls)
            and not any(row.filler_digests for row in self.scoped_controls)
            and self.all_mv_trial == all_mv_orientation_trial()
            and self.all_mv_trial.verifies()
            and self.all_mv_trial.role_accepted is False
            and self.pac_transfer == blank_pac_geometric_transfer()
            and self.pac_transfer.verifies()
            and self.pac_transfer.finite_tietze_equivalence is False
            and self.nonfdt_guard == geometric_nonfdt_guard()
            and self.nonfdt_guard.verifies()
            and self.nonfdt_guard.proved_non_fdt is False
            and self.dispositions == geometric_global_dispositions()
            and tuple(row.target for row in self.dispositions)
            == expected_properties
            and all(
                row.verifies() and row.verdict is shared.GlobalVerdict.OPEN
                for row in self.dispositions
            )
            and not any(
                self.all_mv_trial.trial_digest in blocker
                for row in self.dispositions
                for blocker in row.blocking_premises
            )
            and self.double_coherence_claim is False
            and self.globular_coherence_claim is False
            and self.fdt_claim is False and self.nonfdt_claim is False
            and self.aggregate_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_geometric_work94() -> GeometricWork94:
    atlas = interchange.build_geometric_square_atlas()
    provisional = GeometricWork94(
        atlas.total_presentation_digest, atlas.atlas_digest,
        _module_digest(contracts), _module_digest(gadgets),
        _module_digest(interchange), _module_digest(shared),
        geometric_finiteness_profile(), geometric_role_adapter(),
        geometric_family_premises(), geometric_completion_premises(),
        geometric_source_obligation_matrix(),
        no_sourced_adapter_inference(),
        geometric_globularization_adapter(), geometric_scoped_controls(),
        all_mv_orientation_trial(), blank_pac_geometric_transfer(),
        geometric_nonfdt_guard(), geometric_global_dispositions(),
        False, False, False, False, "",
    )
    result = GeometricWork94(
        provisional.presentation_digest, provisional.atlas_digest,
        provisional.audit4_contracts_sha256,
        provisional.work85_source_sha256, provisional.work93_source_sha256,
        provisional.squier_modulo_source_sha256, provisional.finiteness,
        provisional.role_adapter, provisional.family_premises,
        provisional.completion_premises, provisional.source_obligations,
        provisional.source_adapter_audit, provisional.globularization,
        provisional.scoped_controls, provisional.all_mv_trial,
        provisional.pac_transfer, provisional.nonfdt_guard,
        provisional.dispositions, provisional.double_coherence_claim,
        provisional.globular_coherence_claim, provisional.fdt_claim,
        provisional.nonfdt_claim, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-94 G_total aggregate failed exact replay")
    return result


__all__ = [
    "FROZEN_AUDIT4_CONTRACTS_SHA256", "FROZEN_WORK85_SOURCE_SHA256",
    "FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256",
    "FROZEN_SQUIER_MODULO_SOURCE_SHA256", "FROZEN_GTOTAL_DIGEST",
    "FROZEN_GEOMETRIC_ATLAS_DIGEST", "GeometricRoleAdapter",
    "GeometricFamilyPremise", "NoSourcedAdapterInference",
    "GeometricSourceObligation", "BlankPresentationTransfer",
    "GeometricScopedControl", "AllMvOrientationTrial", "GeometricWork94",
    "geometric_role_adapter", "geometric_finiteness_profile",
    "geometric_family_premises", "geometric_completion_premises",
    "geometric_source_obligation_matrix", "no_sourced_adapter_inference",
    "geometric_globularization_adapter", "blank_pac_geometric_transfer",
    "geometric_scoped_controls", "all_mv_orientation_trial",
    "geometric_nonfdt_guard", "geometric_global_dispositions",
    "build_geometric_work94",
]

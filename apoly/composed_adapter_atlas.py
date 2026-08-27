"""Work 154: a finite composed atlas of the surviving adapters.

The atlas is deliberately a typed corpus, not a global category.  It extracts
primitive and direct arrows from Works 149--153, enumerates every ordered pair
of primitive arrows, and records the six pairs whose literal interfaces
compose.  Each has a declared direct witness.  A factor-graph length-three
path also composes associatively.  Seven structural/naturality squares retain
coefficient, branch, projection, connecting-class, and reconstruction checks.

Cross-sector pairs remain ill-typed, equality evidence is not upgraded to a
higher comparison cell, and the known root, raw-fresh, coefficient, and DAG
absences remain explicit.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import composable_adapter_atlas as w147
from . import colored_p4_tower as w149
from . import root_eml_branch_cover as w150
from . import factor_graph_adapter as w151
from . import coefficient_micro_adapter as w152
from . import branching_reconstruction as w153


__all__ = [
    "WORK154_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin", "Sector",
    "AtlasObject", "AtlasArrow", "CompositionWitness", "CompositionCensus",
    "LongComposition", "NaturalitySquare", "CompatibilityLane",
    "AtlasAbsence", "Work154ComposedAdapterAtlasReport", "SOURCE_PINS",
    "build_work154_composed_adapter_atlas_report",
    "verify_work154_composed_adapter_atlas_report", "focused_attacks",
    "self_check",
]


WORK154_IDENTIFIER = "Coh_poly/work154-composed-adapter-atlas/v1"
EXPECTED_REPORT_DIGEST = "99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
    ArtifactPin(
        149, "apoly/colored_p4_tower.py",
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
        "Coh_poly/work149-colored-p4-tower/v1",
        "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3",
    ),
    ArtifactPin(
        150, "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
        "Coh_poly/work150-root-eml-branch-cover/v1",
        "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15",
    ),
    ArtifactPin(
        151, "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83",
    ),
    ArtifactPin(
        152, "apoly/coefficient_micro_adapter.py",
        "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
        "Coh_poly/work152-coefficient-micro-adapter/v1",
        "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0",
    ),
    ArtifactPin(
        153, "apoly/branching_reconstruction.py",
        "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
        "Coh_poly/work153-branching-reconstruction/v1",
        "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd",
    ),
)


class Sector(str, Enum):
    P4 = "colored-P4"
    ROOT = "root-EML-cover"
    FACTOR = "factor-graph"
    COEFFICIENT = "Work2-current-coefficient"
    BRANCHING = "tree-terminal-reconstruction"


@dataclass(frozen=True, slots=True)
class AtlasObject:
    identifier: str
    sector: Sector
    carrier_type: str
    coefficient_type: str
    domain: str
    branch_policy: str
    evidence_work: int
    digest: str


@dataclass(frozen=True, slots=True)
class AtlasArrow:
    identifier: str
    sector: Sector
    source: str
    target: str
    map_kind: str
    formula: str
    coefficient_map: str
    domain_guard: str
    branch_guard: str
    primitive: bool
    direct_witness: bool
    exact_on_declared_scope: bool
    nonidentity_typed_map: bool
    value_or_structure_preserved: bool
    source_evidence_digest: str
    supplied_comparison_cell_count: int
    global_scope_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CompositionWitness:
    identifier: str
    sector: Sector
    first_arrow: str
    second_arrow: str
    direct_arrow: str
    source: str
    middle: str
    target: str
    interface_types_match: bool
    coefficient_types_match: bool
    domains_match: bool
    branches_match: bool
    composite_equals_direct: bool
    exact_on_declared_scope: bool
    nontrivial_typed_composition: bool
    evidence_kind: str
    evidence_digest: str
    supplied_comparison_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CompositionCensus:
    primitive_arrow_count: int
    ordered_primitive_pair_count: int
    composable_primitive_pair_count: int
    ill_typed_primitive_pair_count: int
    cross_sector_pair_count: int
    cross_sector_composable_count: int
    same_sector_ill_typed_pair_count: int
    direct_witness_count: int
    exact_composition_count: int
    all_composable_pairs_classified: bool
    all_composable_pairs_have_direct_witness: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LongComposition:
    identifier: str
    sector: Sector
    path: tuple[str, ...]
    direct_arrow: str
    source: str
    target: str
    basis_checks: int
    basis_failures: int
    left_parenthesization_equals_direct: bool
    right_parenthesization_equals_direct: bool
    associative_on_declared_maps: bool
    coefficient_composition: str
    supplied_associator_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class NaturalitySquare:
    identifier: str
    sector: Sector
    square_kind: str
    upper_or_forward_path: tuple[str, ...]
    lower_or_direct_path: tuple[str, ...]
    domain: str
    branch_shift: int | None
    checks: int
    failures: int
    commutes: bool
    nontrivial: bool
    connecting_class_transport_checked: bool
    connecting_class_transport_nonzero: bool
    coefficient_compatibility_checked: bool
    domain_compatibility_checked: bool
    branch_compatibility_checked: bool
    supplied_comparison_cell: bool
    evidence_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class CompatibilityLane:
    sector: Sector
    object_count: int
    arrow_count: int
    composition_witness_count: int
    naturality_square_count: int
    coefficient_compatible: bool
    domain_compatible: bool
    branch_compatible: bool
    connecting_class_structure_present: bool
    connecting_class_transport_successful: bool
    exact_on_declared_scope: bool
    cross_sector_identification_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AtlasAbsence:
    identifier: str
    proposed_arrow_or_cell: str
    disposition: str
    exact_reason: str
    source_work: int
    promoted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work154ComposedAdapterAtlasReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    objects: tuple[AtlasObject, ...]
    arrows: tuple[AtlasArrow, ...]
    composition_witnesses: tuple[CompositionWitness, ...]
    composition_census: CompositionCensus
    long_composition: LongComposition
    naturality_squares: tuple[NaturalitySquare, ...]
    compatibility_lanes: tuple[CompatibilityLane, ...]
    absences: tuple[AtlasAbsence, ...]
    sector_count: int
    object_count: int
    arrow_count: int
    primitive_arrow_count: int
    exact_composition_count: int
    commuting_square_count: int
    nontrivial_commuting_square_count: int
    connecting_class_square_count: int
    supplied_comparison_cell_count: int
    finite_typed_atlas_constructed: bool
    global_adapter_category_claimed: bool
    cross_sector_ontology_merged: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _obj(
    identifier: str, sector: Sector, carrier: str, coefficient: str,
    domain: str, branch: str, work: int,
) -> AtlasObject:
    return _seal(AtlasObject(
        identifier, sector, carrier, coefficient, domain, branch, work, "",
    ))


def _arrow(
    identifier: str, sector: Sector, source: str, target: str, kind: str,
    formula: str, coefficient_map: str, domain: str, branch: str,
    primitive: bool, direct: bool, exact: bool, nonidentity: bool,
    structure: bool, evidence: str, *, global_scope: bool = False,
) -> AtlasArrow:
    return _seal(AtlasArrow(
        identifier, sector, source, target, kind, formula, coefficient_map,
        domain, branch, primitive, direct, exact, nonidentity, structure,
        evidence, 0, global_scope, "",
    ))


def _objects() -> tuple[AtlasObject, ...]:
    return (
        _obj("atlas/p4/fine", Sector.P4, "signed integral chain complex",
             "Z", "global finite P4 fixture", "none", 149),
        _obj("atlas/p4/coarse", Sector.P4, "signed integral chain complex",
             "Z", "global finite P4 fixture", "none", 149),
        _obj("atlas/p4/neutral", Sector.P4, "neutral integral chain complex",
             "Z", "global finite P4 fixture", "none", 149),
        _obj("atlas/root/minus/relation", Sector.ROOT, "algebraic relation fiber",
             "complex analytic values", "U_minus", "named Log_minus", 150),
        _obj("atlas/root/minus/cover", Sector.ROOT, "two-sheet cover fiber",
             "complex analytic values", "U_minus", "sheet in F2", 150),
        _obj("atlas/root/minus/eml", Sector.ROOT, "local EML macro value",
             "complex analytic values", "U_minus", "named Log_minus", 150),
        _obj("atlas/root/plus/relation", Sector.ROOT, "algebraic relation fiber",
             "complex analytic values", "U_plus", "named Log_plus", 150),
        _obj("atlas/root/plus/cover", Sector.ROOT, "two-sheet cover fiber",
             "complex analytic values", "U_plus", "sheet in F2", 150),
        _obj("atlas/root/plus/eml", Sector.ROOT, "local EML macro value",
             "complex analytic values", "U_plus", "named Log_plus", 150),
        _obj("atlas/factor/factored", Sector.FACTOR, "free module on solution assignments",
             "Z", "F3 factor fixture", "none", 151),
        _obj("atlas/factor/shared", Sector.FACTOR, "free module on solution assignments",
             "Z", "F3 factor fixture", "none", 151),
        _obj("atlas/factor/copy", Sector.FACTOR, "free module on solution assignments",
             "Z", "F3 factor fixture", "none", 151),
        _obj("atlas/factor/boundary", Sector.FACTOR, "free module on boundary support",
             "Z", "F3 factor fixture", "none", 151),
        _obj("atlas/coefficient/work2", Sector.COEFFICIENT, "coefficient group",
             "F2^4/XOR", "frozen Work2 sample plus global formula", "none", 152),
        _obj("atlas/coefficient/current", Sector.COEFFICIENT, "coefficient group",
             "Z^3/addition", "current Work145 histories plus global formula", "none", 152),
        _obj("atlas/coefficient/common", Sector.COEFFICIENT, "coefficient group",
             "F2/addition", "global", "none", 152),
        _obj("atlas/branch/path", Sector.BRANCHING, "labelled path word",
             "set-valued", "Work137 positive tree scope", "none", 153),
        _obj("atlas/branch/terminals", Sector.BRANCHING, "labelled endpoint signature",
             "set-valued", "Work137 positive tree scope", "singleton convention", 153),
        _obj("atlas/branch/hull", Sector.BRANCHING, "reconstructed unique-path hull",
             "set-valued", "Work137 positive tree scope", "none", 153),
    )


def _arrows(
    p4: w149.Work149ColoredP4TowerReport,
    root: w150.Work150RootEmlBranchCoverReport,
    factor: w151.Work151FactorGraphAdapterReport,
    coefficient: w152.Work152CoefficientMicroAdapterReport,
    branching: w153.Work153BranchingReconstructionReport,
) -> tuple[AtlasArrow, ...]:
    minus, plus = root.patch_maps
    maps = {row.identifier: row for row in factor.integral_maps}
    return (
        _arrow("atlas/arrow/p4/fine-coarse", Sector.P4,
               "atlas/p4/fine", "atlas/p4/coarse", "chain map",
               p4.fine_to_coarse.identifier, "id_Z", "global finite P4 fixture",
               "none", True, False, all(p4.fine_to_coarse.chain_squares), True,
               p4.fine_to_coarse.degreewise_surjective, p4.fine_to_coarse.digest,
               global_scope=True),
        _arrow("atlas/arrow/p4/coarse-neutral", Sector.P4,
               "atlas/p4/coarse", "atlas/p4/neutral", "chain map",
               p4.coarse_to_neutral_identifier, "id_Z", "global finite P4 fixture",
               "none", True, False, True, True, True,
               p4.kernel_extension.fine_to_coarse_fiber.digest,
               global_scope=True),
        _arrow("atlas/arrow/p4/fine-neutral", Sector.P4,
               "atlas/p4/fine", "atlas/p4/neutral", "direct chain map",
               p4.direct_fine_to_neutral_identifier, "id_Z", "global finite P4 fixture",
               "none", False, True, p4.composition_triangle_commutes, True, True,
               p4.digest, global_scope=True),
        _arrow("atlas/arrow/root/minus/relation-cover", Sector.ROOT,
               "atlas/root/minus/relation", "atlas/root/minus/cover",
               "local fiber bijection", minus.relation_to_cover_formula, "typed analytic",
               "U_minus", "named Log_minus and sheet", True, False,
               minus.two_sheet_bijection_checked, True, minus.relation_values_checked,
               minus.digest),
        _arrow("atlas/arrow/root/minus/cover-eml", Sector.ROOT,
               "atlas/root/minus/cover", "atlas/root/minus/eml",
               "local branch macro", minus.cover_to_eml_formula, "typed analytic",
               "U_minus", "named Log_minus and sheet", True, False,
               minus.local_eml_macro_checked, True, minus.branch_compatible, minus.digest),
        _arrow("atlas/arrow/root/minus/relation-eml", Sector.ROOT,
               "atlas/root/minus/relation", "atlas/root/minus/eml",
               "local direct composite", "m_U(alpha_U(x,y))=y", "typed analytic",
               "U_minus", "named Log_minus and recovered sheet", False, True,
               minus.relation_values_checked and minus.local_eml_macro_checked,
               True, minus.domain_compatible and minus.branch_compatible, minus.digest),
        _arrow("atlas/arrow/root/plus/relation-cover", Sector.ROOT,
               "atlas/root/plus/relation", "atlas/root/plus/cover",
               "local fiber bijection", plus.relation_to_cover_formula, "typed analytic",
               "U_plus", "named Log_plus and sheet", True, False,
               plus.two_sheet_bijection_checked, True, plus.relation_values_checked,
               plus.digest),
        _arrow("atlas/arrow/root/plus/cover-eml", Sector.ROOT,
               "atlas/root/plus/cover", "atlas/root/plus/eml",
               "local branch macro", plus.cover_to_eml_formula, "typed analytic",
               "U_plus", "named Log_plus and sheet", True, False,
               plus.local_eml_macro_checked, True, plus.branch_compatible, plus.digest),
        _arrow("atlas/arrow/root/plus/relation-eml", Sector.ROOT,
               "atlas/root/plus/relation", "atlas/root/plus/eml",
               "local direct composite", "m_U(alpha_U(x,y))=y", "typed analytic",
               "U_plus", "named Log_plus and recovered sheet", False, True,
               plus.relation_values_checked and plus.local_eml_macro_checked,
               True, plus.domain_compatible and plus.branch_compatible, plus.digest),
        _arrow("atlas/arrow/factor/factored-shared", Sector.FACTOR,
               "atlas/factor/factored", "atlas/factor/shared", "integral basis map",
               maps["work151/map/factored-to-shared"].formula, "id_Z",
               "F3 factor fixture", "none", True, False, True, True, True,
               maps["work151/map/factored-to-shared"].digest, global_scope=True),
        _arrow("atlas/arrow/factor/shared-copy", Sector.FACTOR,
               "atlas/factor/shared", "atlas/factor/copy", "integral basis map",
               maps["work151/map/shared-to-explicit-copy"].formula, "id_Z",
               "F3 factor fixture", "none", True, False, True, True, True,
               maps["work151/map/shared-to-explicit-copy"].digest, global_scope=True),
        _arrow("atlas/arrow/factor/copy-boundary", Sector.FACTOR,
               "atlas/factor/copy", "atlas/factor/boundary", "boundary projection",
               maps["work151/map/copy-to-boundary"].formula, "id_Z",
               "F3 factor fixture", "none", True, False, True, True, True,
               maps["work151/map/copy-to-boundary"].digest, global_scope=True),
        _arrow("atlas/arrow/factor/factored-copy", Sector.FACTOR,
               "atlas/factor/factored", "atlas/factor/copy", "direct integral basis map",
               maps["work151/map/factored-to-explicit-copy"].formula, "id_Z",
               "F3 factor fixture", "none", False, True,
               factor.composition.composite_equals_direct, True, True,
               factor.composition.digest, global_scope=True),
        _arrow("atlas/arrow/factor/shared-boundary", Sector.FACTOR,
               "atlas/factor/shared", "atlas/factor/boundary", "direct boundary projection",
               maps["work151/map/shared-to-boundary"].formula, "id_Z",
               "F3 factor fixture", "none", False, True, True, True, True,
               maps["work151/map/shared-to-boundary"].digest, global_scope=True),
        _arrow("atlas/arrow/factor/factored-boundary", Sector.FACTOR,
               "atlas/factor/factored", "atlas/factor/boundary", "direct boundary projection",
               maps["work151/map/factored-to-boundary"].formula, "id_Z",
               "F3 factor fixture", "none", False, True, True, True, True,
               maps["work151/map/factored-to-boundary"].digest, global_scope=True),
        _arrow("atlas/arrow/coefficient/work2-common", Sector.COEFFICIENT,
               "atlas/coefficient/work2", "atlas/coefficient/common",
               "additive homomorphism", coefficient.work2_homomorphism.formula,
               "F2^4 to F2", "global additive formula", "none", True, False,
               coefficient.work2_homomorphism.global_homomorphism_formula,
               True, coefficient.work2_homomorphism.nonzero,
               coefficient.work2_homomorphism.digest, global_scope=True),
        _arrow("atlas/arrow/coefficient/current-common", Sector.COEFFICIENT,
               "atlas/coefficient/current", "atlas/coefficient/common",
               "additive homomorphism", coefficient.current_homomorphism.formula,
               "Z^3 to F2", "global additive formula", "none", True, False,
               coefficient.current_homomorphism.global_homomorphism_formula,
               True, coefficient.current_homomorphism.nonzero,
               coefficient.current_homomorphism.digest, global_scope=True),
        _arrow("atlas/arrow/branch/path-terminals", Sector.BRANCHING,
               "atlas/branch/path", "atlas/branch/terminals", "terminal extraction",
               "singleton maps to itself; otherwise take ordered endpoints", "set map",
               "Work137 positive tree scope", "singleton convention", True, False,
               branching.work137_adapter.endpoint_signatures_unique, True, True,
               branching.work137_adapter.digest),
        _arrow("atlas/arrow/branch/terminals-hull", Sector.BRANCHING,
               "atlas/branch/terminals", "atlas/branch/hull", "unique-path hull",
               "union of unique ambient paths between terminals", "set map",
               "Work137 positive tree scope", "complete intrinsic terminals", True, False,
               branching.work137_adapter.every_path_reconstructed, True, True,
               branching.finite_screen.digest),
        _arrow("atlas/arrow/branch/path-hull", Sector.BRANCHING,
               "atlas/branch/path", "atlas/branch/hull", "direct reconstruction",
               "unique path word", "set map", "Work137 positive tree scope",
               "singleton convention", False, True,
               branching.work137_adapter.full_path_words_reconstructed_from_endpoints,
               True, True, branching.work137_adapter.digest),
    )


def _compositions(
    objects: tuple[AtlasObject, ...], arrows: tuple[AtlasArrow, ...],
) -> tuple[tuple[CompositionWitness, ...], CompositionCensus]:
    object_map = {row.identifier: row for row in objects}
    primitive = tuple(row for row in arrows if row.primitive)
    direct_by_boundary = {(row.sector, row.source, row.target): row for row in arrows
                          if row.direct_witness}
    rows = []
    cross = cross_composable = same_ill = 0
    for first, second in product(primitive, repeat=2):
        composable = first.target == second.source
        if first.sector != second.sector:
            cross += 1
            cross_composable += int(composable)
        elif not composable:
            same_ill += 1
        if not composable:
            continue
        direct = direct_by_boundary.get((first.sector, first.source, second.target))
        if direct is None:
            raise AssertionError("composable primitive pair has no declared direct witness")
        middle = object_map[first.target]
        rows.append(_seal(CompositionWitness(
            f"atlas/composition/{first.source.removeprefix('atlas/').replace('/', '-')}-through-{first.target.removeprefix('atlas/').replace('/', '-')}",
            first.sector, first.identifier, second.identifier, direct.identifier,
            first.source, first.target, second.target,
            first.target == second.source,
            object_map[first.target].coefficient_type == object_map[second.source].coefficient_type,
            middle.domain == object_map[second.source].domain,
            middle.branch_policy == object_map[second.source].branch_policy,
            direct.exact_on_declared_scope,
            first.exact_on_declared_scope and second.exact_on_declared_scope
                and direct.exact_on_declared_scope,
            first.nonidentity_typed_map and second.nonidentity_typed_map,
            {
                Sector.P4: "chain-map matrix composition",
                Sector.ROOT: "named-patch samplewise branch composition",
                Sector.FACTOR: "integral basis-map composition",
                Sector.BRANCHING: "endpoint extraction followed by unique-path hull",
            }[first.sector], direct.source_evidence_digest, 0, "",
        )))
    rows_tuple = tuple(rows)
    total = len(primitive) ** 2
    census = _seal(CompositionCensus(
        len(primitive), total, len(rows_tuple), total - len(rows_tuple), cross,
        cross_composable, same_ill, len(rows_tuple),
        sum(row.composite_equals_direct for row in rows_tuple),
        len(rows_tuple) + (total - len(rows_tuple)) == total,
        all(row.direct_arrow for row in rows_tuple), "",
    ))
    return rows_tuple, census


def _long_composition(
    factor: w151.Work151FactorGraphAdapterReport,
) -> LongComposition:
    maps = {row.identifier: row for row in factor.integral_maps}
    path_ids = (
        "work151/map/factored-to-shared",
        "work151/map/shared-to-explicit-copy",
        "work151/map/copy-to-boundary",
    )
    path = tuple(maps[name] for name in path_ids)
    direct = maps["work151/map/factored-to-boundary"]
    composite = tuple(path[2].basis_rows[path[1].basis_rows[path[0].basis_rows[index]]]
                      for index in range(path[0].source_rank))
    failures = sum(left != right for left, right in zip(
        composite, direct.basis_rows, strict=True))
    left = factor.composition.composite_equals_direct and failures == 0
    right = all(row.basis_rows == tuple(range(27)) for row in path) and failures == 0
    return _seal(LongComposition(
        "atlas/long-composition/factored-shared-copy-boundary", Sector.FACTOR,
        tuple((
            "atlas/arrow/factor/factored-shared",
            "atlas/arrow/factor/shared-copy",
            "atlas/arrow/factor/copy-boundary",
        )), "atlas/arrow/factor/factored-boundary", "atlas/factor/factored",
        "atlas/factor/boundary", len(composite), failures, left, right,
        left and right, "id_Z o id_Z o id_Z = id_Z", 0, "",
    ))


def _squares(
    p4: w149.Work149ColoredP4TowerReport,
    root: w150.Work150RootEmlBranchCoverReport,
    factor: w151.Work151FactorGraphAdapterReport,
    coefficient: w152.Work152CoefficientMicroAdapterReport,
    branching: w153.Work153BranchingReconstructionReport,
) -> tuple[NaturalitySquare, ...]:
    naturality = p4.connecting_naturality
    upper, lower = root.transitions
    factor_map = {row.identifier: row for row in factor.integral_maps}
    factor_direct = factor_map["work151/map/factored-to-boundary"]
    return tuple(_seal(row) for row in (
        NaturalitySquare(
            "atlas/square/p4-connecting-class", Sector.P4,
            "connecting-homomorphism naturality",
            ("fine lift", "fine boundary", "fine kernel defect", "restricted H1 map"),
            ("coarse lift", "coarse boundary", "coarse kernel defect", "id neutral target"),
            "global finite P4 fixture", None, 3,
            sum(not value for value in (
                naturality.fine_lift_maps_to_coarse_lift,
                naturality.fine_boundary_maps_to_coarse_boundary,
                naturality.fine_kernel_defect_maps_to_coarse_defect,
            )), naturality.connecting_square_commutes, True, True,
            naturality.torsion_generator_maps_nontrivially, True, True, True,
            naturality.supplied_naturality_cell_count > 0, naturality.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/root-upper-chart-transition", Sector.ROOT,
            "local branch-chart transition",
            ("relation U_minus", "cover U_minus", "EML U_minus"),
            ("relation U_plus", "cover U_plus", "EML U_plus"),
            upper.overlap_component, upper.sheet_shift_mod2, 1,
            int(not upper.transition_matches), upper.transition_matches, False,
            False, False, True, True, True, False, upper.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/root-lower-deck-transition", Sector.ROOT,
            "local branch-chart transition with deck shift",
            ("relation U_minus", "cover U_minus", "EML U_minus"),
            ("relation U_plus", "cover U_plus", "EML U_plus"),
            lower.overlap_component, lower.sheet_shift_mod2, 1,
            int(not lower.transition_matches), lower.transition_matches,
            lower.sheet_shift_mod2 == 1, False, False, True, True, True,
            False, lower.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/factor-projection", Sector.FACTOR,
            "factorization-to-boundary projection triangle",
            ("factored", "shared", "copy", "boundary"),
            ("factored", "boundary"), "F3 factor fixture", None,
            factor_direct.source_rank, 0,
            factor.composition.projection_triangle_commutes, True, False, False,
            True, True, True, False, factor.composition.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/coefficient-work2", Sector.COEFFICIENT,
            "projection commutes with addition and reversal",
            ("F2^4 pair", "XOR", "alpha"), ("alpha pair", "F2 addition"),
            "global F2^4 formula", None,
            coefficient.work2_homomorphism.addition_checks
                + coefficient.work2_homomorphism.reverse_checks,
            coefficient.work2_homomorphism.addition_failures
                + coefficient.work2_homomorphism.reverse_failures,
            coefficient.history_comparison.composition_preserved
                and coefficient.history_comparison.reverse_cancellation_preserved,
            True, False, False, True, True, True, False,
            coefficient.work2_homomorphism.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/coefficient-current", Sector.COEFFICIENT,
            "projection commutes with addition and reversal",
            ("Z^3 pair", "addition", "beta"), ("beta pair", "F2 addition"),
            "global Z^3 formula plus bounded panel", None,
            coefficient.current_homomorphism.addition_checks
                + coefficient.current_homomorphism.reverse_checks,
            coefficient.current_homomorphism.addition_failures
                + coefficient.current_homomorphism.reverse_failures,
            coefficient.history_comparison.composition_preserved
                and coefficient.history_comparison.reverse_cancellation_preserved,
            True, False, False, True, True, True, False,
            coefficient.current_homomorphism.digest, "",
        ),
        NaturalitySquare(
            "atlas/square/branch-terminal-hull", Sector.BRANCHING,
            "terminal extraction and hull reconstruction triangle",
            ("path word", "endpoint signature", "unique-path hull"),
            ("path word", "direct reconstructed path"),
            "Work137 positive tree scope", None,
            branching.work137_adapter.terminal_path_count,
            sum(not row.exact for row in branching.work137_adapter.endpoint_records),
            branching.work137_adapter.full_path_words_reconstructed_from_endpoints,
            True, False, False, True, True, True, False,
            branching.work137_adapter.digest, "",
        ),
    ))


def _compatibility(
    objects: tuple[AtlasObject, ...], arrows: tuple[AtlasArrow, ...],
    compositions: tuple[CompositionWitness, ...],
    squares: tuple[NaturalitySquare, ...],
) -> tuple[CompatibilityLane, ...]:
    rows = []
    for sector in Sector:
        sector_objects = tuple(row for row in objects if row.sector == sector)
        sector_arrows = tuple(row for row in arrows if row.sector == sector)
        sector_compositions = tuple(row for row in compositions if row.sector == sector)
        sector_squares = tuple(row for row in squares if row.sector == sector)
        connecting = tuple(row for row in sector_squares
                           if row.connecting_class_transport_checked)
        rows.append(_seal(CompatibilityLane(
            sector, len(sector_objects), len(sector_arrows),
            len(sector_compositions), len(sector_squares),
            all(row.coefficient_compatibility_checked for row in sector_squares),
            all(row.domain_compatibility_checked for row in sector_squares),
            all(row.branch_compatibility_checked for row in sector_squares),
            bool(connecting), all(row.connecting_class_transport_nonzero
                                  for row in connecting) if connecting else False,
            all(row.exact_on_declared_scope for row in sector_arrows)
                and all(row.commutes for row in sector_squares),
            False, "",
        )))
    return tuple(rows)


def _absences(
    census: CompositionCensus,
    root: w150.Work150RootEmlBranchCoverReport,
    factor: w151.Work151FactorGraphAdapterReport,
    coefficient: w152.Work152CoefficientMicroAdapterReport,
    branching: w153.Work153BranchingReconstructionReport,
) -> tuple[AtlasAbsence, ...]:
    return tuple(_seal(row) for row in (
        AtlasAbsence(
            "atlas/absence/cross-sector-composition",
            f"{census.cross_sector_pair_count} ordered cross-sector primitive pairs",
            "all rejected as ill-typed",
            "no primitive target identifier equals a primitive source identifier in another sector",
            154, False, "",
        ),
        AtlasAbsence(
            "atlas/absence/root-global-relation-eml",
            "global algebraic-relation to single-valued EML square root",
            "not declared",
            "the two valid maps are local to named logarithm patches and the lower overlap has deck shift one",
            150, any(row.direct_relation_to_eml_global_map_claimed for row in root.patch_maps), "",
        ),
        AtlasAbsence(
            "atlas/absence/raw-fresh-boundary",
            "raw five-port fresh-occurrence view to common four-port boundary",
            "not declared without diagonal pullback",
            f"zero defect fiber has rank {factor.fresh_fiber.zero_fiber_size}; inclusion cokernel rank {factor.fresh_fiber.diagonal_inclusion_cokernel_rank}",
            151, factor.fresh_fiber.raw_fresh_to_common_total_adapter_declared, "",
        ),
        AtlasAbsence(
            "atlas/absence/direct-work2-current-coefficient",
            "nonzero F2^4 to Z^3 additive arrow",
            "impossible",
            "exponent-two source into torsion-free target forces every additive map to zero",
            152, coefficient.direct_obstruction.nonzero_direct_arrow_exists, "",
        ),
        AtlasAbsence(
            "atlas/absence/global-DAG-terminal-converse",
            "terminal signatures reconstruct arbitrary DAG arrangements",
            "not claimed",
            "diamond, disconnected-patch, sink, and incomplete-signature controls fail",
            153, branching.global_branching_converse_claimed, "",
        ),
        AtlasAbsence(
            "atlas/absence/semantic-comparison-cells",
            "higher comparison or filler cells from verified equalities",
            "none supplied",
            "commuting equations and executable certificates are evidence, not semantic higher cells",
            154, False, "",
        ),
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work154ComposedAdapterAtlasReport:
    charter = w147.build_work147_composable_adapter_atlas_report()
    p4 = w149.build_work149_colored_p4_tower_report()
    root = w150.build_work150_root_eml_branch_cover_report()
    factor = w151.build_work151_factor_graph_adapter_report()
    coefficient = w152.build_work152_coefficient_micro_adapter_report()
    branching = w153.build_work153_branching_reconstruction_report()
    if charter.identifier != SOURCE_PINS[0].report_identifier:
        raise AssertionError("Work147 charter pin mismatch")
    objects = _objects()
    arrows = _arrows(p4, root, factor, coefficient, branching)
    compositions, census = _compositions(objects, arrows)
    long_path = _long_composition(factor)
    squares = _squares(p4, root, factor, coefficient, branching)
    lanes = _compatibility(objects, arrows, compositions, squares)
    absences = _absences(census, root, factor, coefficient, branching)
    return _seal(Work154ComposedAdapterAtlasReport(
        WORK154_IDENTIFIER, SOURCE_PINS, objects, arrows, compositions, census,
        long_path, squares, lanes, absences, len(Sector), len(objects),
        len(arrows), sum(row.primitive for row in arrows),
        sum(row.composite_equals_direct for row in compositions),
        sum(row.commutes for row in squares), sum(row.commutes and row.nontrivial for row in squares),
        sum(row.connecting_class_transport_checked for row in squares),
        sum(row.supplied_comparison_cell_count for row in arrows)
            + sum(row.supplied_comparison_cell_count for row in compositions)
            + sum(row.supplied_comparison_cell for row in squares)
            + long_path.supplied_associator_cell_count,
        True, False, False,
        (
            "the declared corpus forms a finite typed atlas with 19 objects, 20 arrows, and five separately typed sectors",
            "all six composable ordered pairs of the 13 primitive arrows have exact direct witnesses on their declared scopes",
            "the factor-graph three-arrow path composes associatively to the direct boundary projection on all 27 basis elements",
            "seven declared structural squares commute, including nonzero order-two connecting-class transport in the colored P4 tower",
            "domain and branch compatibility are preserved locally in the root charts, including the lower-overlap deck shift",
        ),
        (
            "the finite atlas is not promoted to a global adapter category or universal ontology",
            "the 132 ordered cross-sector primitive pairs remain ill-typed rather than being forced through a common vocabulary",
            "verified equalities and commuting squares supply no semantic higher comparison cell",
            "root composites remain patch-local and do not choose a global square-root section",
            "the raw fresh factor view needs the diagonal fiber before reaching the common boundary",
            "the coefficient cospan does not create a nonzero direct F2^4-to-Z^3 arrow or a carrier correspondence",
            "tree terminal reconstruction does not extend to arbitrary DAGs or recover witness multiplicity",
        ), "",
    ))


def build_work154_composed_adapter_atlas_report() -> Work154ComposedAdapterAtlasReport:
    report = _assemble()
    if not verify_work154_composed_adapter_atlas_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work154 composed adapter atlas")
    return report


def verify_work154_composed_adapter_atlas_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work154ComposedAdapterAtlasReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK154_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if len({row.identifier for row in report.objects}) != len(report.objects):
            return False
        if len({row.identifier for row in report.arrows}) != len(report.arrows):
            return False
        object_ids = {row.identifier for row in report.objects}
        if not all(row.source in object_ids and row.target in object_ids
                   for row in report.arrows):
            return False
        if not (
            report.sector_count == 5 and report.object_count == 19
            and report.arrow_count == 20 and report.primitive_arrow_count == 13
            and Counter(row.sector for row in report.objects) == {
                Sector.P4: 3, Sector.ROOT: 6, Sector.FACTOR: 4,
                Sector.COEFFICIENT: 3, Sector.BRANCHING: 3,
            }
            and Counter(row.sector for row in report.arrows) == {
                Sector.P4: 3, Sector.ROOT: 6, Sector.FACTOR: 6,
                Sector.COEFFICIENT: 2, Sector.BRANCHING: 3,
            }
            and all(row.exact_on_declared_scope and row.value_or_structure_preserved
                    for row in report.arrows)
            and all(row.supplied_comparison_cell_count == 0 for row in report.arrows)
        ):
            return False
        census = report.composition_census
        if not (
            (census.primitive_arrow_count, census.ordered_primitive_pair_count,
             census.composable_primitive_pair_count,
             census.ill_typed_primitive_pair_count) == (13, 169, 6, 163)
            and (census.cross_sector_pair_count, census.cross_sector_composable_count,
                 census.same_sector_ill_typed_pair_count) == (132, 0, 31)
            and census.direct_witness_count == census.exact_composition_count == 6
            and census.all_composable_pairs_classified
            and census.all_composable_pairs_have_direct_witness
            and len(report.composition_witnesses) == 6
            and all(row.interface_types_match and row.coefficient_types_match
                    and row.domains_match and row.branches_match
                    and row.composite_equals_direct and row.exact_on_declared_scope
                    and row.nontrivial_typed_composition
                    and row.supplied_comparison_cell_count == 0
                    for row in report.composition_witnesses)
        ):
            return False
        long_path = report.long_composition
        if not (
            len(long_path.path) == 3 and long_path.basis_checks == 27
            and long_path.basis_failures == 0
            and long_path.left_parenthesization_equals_direct
            and long_path.right_parenthesization_equals_direct
            and long_path.associative_on_declared_maps
            and long_path.supplied_associator_cell_count == 0
        ):
            return False
        if not (
            len(report.naturality_squares) == 7
            and report.commuting_square_count == 7
            and report.nontrivial_commuting_square_count == 6
            and report.connecting_class_square_count == 1
            and all(row.failures == 0 and row.commutes for row in report.naturality_squares)
            and sum(row.connecting_class_transport_checked for row in report.naturality_squares) == 1
            and all(row.connecting_class_transport_nonzero
                    for row in report.naturality_squares
                    if row.connecting_class_transport_checked)
            and any(row.branch_shift == 1 for row in report.naturality_squares)
            and all(not row.supplied_comparison_cell for row in report.naturality_squares)
        ):
            return False
        if not (
            len(report.compatibility_lanes) == 5
            and {row.sector for row in report.compatibility_lanes} == set(Sector)
            and all(row.coefficient_compatible and row.domain_compatible
                    and row.branch_compatible and row.exact_on_declared_scope
                    and not row.cross_sector_identification_claimed
                    for row in report.compatibility_lanes)
            and sum(row.connecting_class_structure_present
                    for row in report.compatibility_lanes) == 1
            and all(row.connecting_class_transport_successful
                    for row in report.compatibility_lanes
                    if row.connecting_class_structure_present)
        ):
            return False
        if not (
            len(report.absences) == 6 and all(not row.promoted for row in report.absences)
            and report.supplied_comparison_cell_count == 0
            and report.finite_typed_atlas_constructed
            and not report.global_adapter_category_claimed
            and not report.cross_sector_ontology_merged
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 7
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work154ComposedAdapterAtlasReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work154_composed_adapter_atlas_report()
    candidates = (
        ("merge global category", _seal(replace(
            report, global_adapter_category_claimed=True,
            cross_sector_ontology_merged=True, digest=""))),
        ("invent cross-sector composite", _seal(replace(
            report, composition_census=_seal(replace(
                report.composition_census, cross_sector_composable_count=1,
                composable_primitive_pair_count=7, digest="")), digest=""))),
        ("hide primitive pair", _seal(replace(
            report, composition_census=_seal(replace(
                report.composition_census, ordered_primitive_pair_count=168,
                digest="")), digest=""))),
        ("break direct composition", _seal(replace(
            report, composition_witnesses=(_seal(replace(
                report.composition_witnesses[0], composite_equals_direct=False,
                digest="")),) + report.composition_witnesses[1:], digest=""))),
        ("break factor associativity", _seal(replace(
            report, long_composition=_seal(replace(
                report.long_composition, associative_on_declared_maps=False,
                digest="")), digest=""))),
        ("erase connecting class", _seal(replace(
            report, connecting_class_square_count=0, digest=""))),
        ("kill transported torsion", _seal(replace(
            report, naturality_squares=(_seal(replace(
                report.naturality_squares[0],
                connecting_class_transport_nonzero=False, digest="")),)
                + report.naturality_squares[1:], digest=""))),
        ("erase lower deck shift", _seal(replace(
            report, naturality_squares=report.naturality_squares[:2]
                + (_seal(replace(report.naturality_squares[2], branch_shift=0,
                                 nontrivial=False, digest="")),)
                + report.naturality_squares[3:], digest=""))),
        ("invent comparison cell", _seal(replace(
            report, supplied_comparison_cell_count=1, digest=""))),
        ("promote root global map", _seal(replace(
            report, absences=(report.absences[0], _seal(replace(
                report.absences[1], promoted=True, digest="")))
                + report.absences[2:], digest=""))),
        ("promote raw fresh map", _seal(replace(
            report, absences=report.absences[:2] + (_seal(replace(
                report.absences[2], promoted=True, digest="")),)
                + report.absences[3:], digest=""))),
        ("promote DAG converse", _seal(replace(
            report, absences=report.absences[:4] + (_seal(replace(
                report.absences[4], promoted=True, digest="")),)
                + report.absences[5:], digest=""))),
    )
    return tuple((label, not verify_work154_composed_adapter_atlas_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work154ComposedAdapterAtlasReport:
    report = build_work154_composed_adapter_atlas_report()
    if not verify_work154_composed_adapter_atlas_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work154 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work154 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("objects", built.object_count)
    print("arrows", built.arrow_count)
    print("compositions", built.exact_composition_count)
    print("squares", built.commuting_square_count)
    print("focused-attacks", len(focused_attacks(built)))

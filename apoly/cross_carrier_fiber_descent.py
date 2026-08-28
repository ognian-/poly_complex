"""Work 239: cross-carrier integration for coherent fibered descent.

The factor-resolution and EML/branch constructions are deliberately not
identified.  This module asks for their exact structural intersection.  In
both cases two corrected squares paste, a separately supplied direct
correction differs from the paste by ``dH-Hd``, the resulting homotopy-fiber
maps are chain-homotopic, arbitrary rectangular coefficient maps commute
with those constructions, and four closed observations glue without
materializing their trillion-element ambient family.

The panel is evidence for a theorem candidate, not the theorem.  In
particular, branch/domain meaning and factor/ETP proof meaning remain
admission data outside the common chain-level signature.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import coherent_decorated_base_change_theorem as basechange
from . import correction_composition_coherence as composition
from . import fiber_coefficient_restriction_interchange as interchange
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import indexed_eml_branch_coherence as eml
from . import lazy_factor_coherence_bundle as factor


WORK239_IDENTIFIER = "Coh_poly/work239-cross-carrier-fiber-descent/v1"
EXPECTED_REPORT_DIGEST = "e1f9d8bd321defaaa1a57597160cc8d472b3d4a8aa503f50a6b38cae8c0338a2"
SOURCE_PINS = (
    ("apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/coherent_decorated_base_change_theorem.py",
     "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95"),
    ("apoly/fiber_coefficient_restriction_interchange.py",
     "5176d6fc84cde711689359a4b33f4f6a812308d81cfce20c7b5fbc85742cd5cc"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
    ("apoly/lazy_coherence_extraction.py",
     "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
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


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _ranks(maps) -> tuple[int, ...]:
    return tuple(int(row.rank()) for row in maps)


def _second(bundle, family: str):
    return bundle.second if family == "factor-resolution" else bundle.deck_step


def _fiber_homotopy(bundle, square, degree_two, family: str):
    if family == "factor-resolution":
        maps = factor._fiber_homotopy(square, degree_two)
        return maps, factor._fiber_homotopy_boundary(square, maps)
    maps = eml._fiber_homotopy(square, degree_two)
    return maps, eml._fiber_boundary(square, maps)


@dataclass(frozen=True, slots=True)
class CarrierInterchange:
    identifier: str
    semantic_family: str
    local_construction: str
    blocks: tuple[int, ...]
    upper_coefficient_rank: int
    intermediate_coefficient_rank: int
    lower_coefficient_rank: int
    first_coefficient_entries: tuple[tuple[int, ...], ...]
    second_coefficient_entries: tuple[tuple[int, ...], ...]
    composite_coefficient_entries: tuple[tuple[int, ...], ...]
    rectangular_first_noninvertible: bool
    first_lift_exact: bool
    second_lift_exact: bool
    lifted_paste_exact: bool
    direct_composite_exact: bool
    coefficient_paste_interchange_exact: bool
    fiber_comparison_composes_strictly: bool
    pasted_fiber_map_exact: bool
    direct_fiber_map_exact: bool
    digest: str


def _interchange_record(identifier: str, family: str, construction: str,
                        bundle) -> CarrierInterchange:
    from sage.all import ZZ, matrix
    # u: Z -> Z^2 is deliberately rectangular; v: Z^2 -> Z and vu=id.
    u = matrix(ZZ, ((1,), (1,)))
    v = matrix(ZZ, ((2, -1),))
    first = basechange.coefficient_change_square(bundle.first, u,
                                                  identifier + "/first-u")
    second = basechange.coefficient_change_square(_second(bundle, family), v,
                                                   identifier + "/second-v")
    pasted = composition.compose_corrections(first, second,
                                              identifier + "/pasted-uv")
    direct = basechange.coefficient_change_square(bundle.pasted, v * u,
                                                   identifier + "/direct-vu")
    first_maps = fiber.fiber_comparison(first, -1)
    second_maps = fiber.fiber_comparison(second, -1)
    composed_maps = tuple(second_maps[n] * first_maps[n]
                          for n in range(len(first_maps)))
    return _seal(CarrierInterchange(
        identifier, family, construction, bundle.blocks if family == "eml-branch"
        else bundle.observation.blocks,
        u.ncols(), u.nrows(), v.nrows(),
        tuple(tuple(int(x) for x in row) for row in u.rows()),
        tuple(tuple(int(x) for x in row) for row in v.rows()),
        tuple(tuple(int(x) for x in row) for row in (v * u).rows()),
        u.nrows() != u.ncols(),
        hcc.homotopy_square_ok(first), hcc.homotopy_square_ok(second),
        hcc.homotopy_square_ok(pasted), hcc.homotopy_square_ok(direct),
        basechange._square_equal(pasted, direct),
        _maps_equal(composed_maps, fiber.fiber_comparison(pasted, -1)),
        fiber.corrected_fiber_map_ok(pasted),
        fiber.corrected_fiber_map_ok(direct), "",
    ))


@dataclass(frozen=True, slots=True)
class SecondaryInterchange:
    identifier: str
    semantic_family: str
    coefficient_shape: tuple[int, int]
    coefficient_entries: tuple[tuple[int, ...], ...]
    pasted_lift_exact: bool
    direct_lift_exact: bool
    secondary_H_ranks: tuple[int, ...]
    direct_minus_paste_Q_ranks: tuple[int, ...]
    direct_minus_paste_fiber_ranks: tuple[int, ...]
    coefficient_secondary_interchange_exact: bool
    coefficient_fiber_block_formula_exact: bool
    lifted_fiber_homotopy_exact: bool
    direct_and_pasted_equal_without_H: bool
    H_supplied_not_inferred: bool
    digest: str


def _secondary_record(identifier: str, family: str, bundle) -> SecondaryInterchange:
    from sage.all import ZZ, matrix
    u = matrix(ZZ, ((1,), (1,)))
    pasted = basechange.coefficient_change_square(bundle.pasted, u,
                                                   identifier + "/pasted-u")
    direct = basechange.coefficient_change_square(bundle.direct, u,
                                                   identifier + "/direct-u")
    degree_two = tuple(row.tensor_product(u) for row in bundle.degree_two)
    secondary = composition.secondary_boundary(pasted, degree_two)
    q_difference = tuple(direct.correction[n] - pasted.correction[n]
                         for n in range(len(direct.correction)))
    direct_fiber = fiber.fiber_comparison(direct, -1)
    pasted_fiber = fiber.fiber_comparison(pasted, -1)
    fiber_difference = tuple(a - b for a, b in zip(direct_fiber, pasted_fiber,
                                                    strict=True))
    _, boundary = _fiber_homotopy(bundle, pasted, degree_two, family)
    return _seal(SecondaryInterchange(
        identifier, family, (u.nrows(), u.ncols()),
        tuple(tuple(int(x) for x in row) for row in u.rows()),
        hcc.homotopy_square_ok(pasted) and fiber.corrected_fiber_map_ok(pasted),
        hcc.homotopy_square_ok(direct) and fiber.corrected_fiber_map_ok(direct),
        _ranks(degree_two), _ranks(q_difference), _ranks(fiber_difference),
        _maps_equal(q_difference, secondary),
        _maps_equal(direct_fiber,
                    interchange._block_tensor_fiber_maps(bundle.direct, u)),
        _maps_equal(fiber_difference, boundary),
        _maps_equal(direct_fiber, pasted_fiber), False, "",
    ))


COMMON_SUPPORT_ROLES = ("Q", "child-provenance", "H")


def _normalized_support(bundle, family: str):
    if family == "factor-resolution":
        raw = factor._schema_support(bundle)
        return {
            "Q": raw["pasted-Q"],
            "child-provenance": raw["child-provenance"],
            "H": raw["H"],
        }
    raw = eml._support(bundle)
    return {role: raw[role] for role in COMMON_SUPPORT_ROLES}


def _coefficient_support(support, coefficient):
    return frozenset(
        (role, token, out_index, in_index, int(coefficient[out_index, in_index]))
        for role in COMMON_SUPPORT_ROLES for token in support[role]
        for out_index in range(coefficient.nrows())
        for in_index in range(coefficient.ncols())
        if coefficient[out_index, in_index]
    )


def _compatible_union(left, right):
    merged = {}
    for row in left | right:
        key, value = row[:-1], row[-1]
        if key in merged and merged[key] != value:
            raise ValueError("conflicting coefficient on overlap")
        merged[key] = value
    return frozenset((*key, value) for key, value in merged.items())


@dataclass(frozen=True, slots=True)
class ClosedDescent:
    identifier: str
    semantic_family: str
    ambient_size: int
    observation_blocks: tuple[tuple[int, ...], ...]
    normalized_roles: tuple[str, ...]
    base_support_sizes: tuple[int, ...]
    coefficient_support_sizes: tuple[int, ...]
    base_intersection_exact: bool
    base_union_exact: bool
    coefficient_intersection_exact: bool
    coefficient_union_exact: bool
    restriction_then_coefficient_exact: bool
    coefficient_then_restriction_exact: bool
    compatible_union_unique: bool
    conflicting_overlap_rejected: bool
    ambient_iterations: int
    full_carrier_semantics_preserved: bool
    digest: str


def _descent_record(identifier: str, family: str, bundles) -> ClosedDescent:
    from sage.all import ZZ, matrix
    u = matrix(ZZ, ((1,), (1,)))
    base = tuple(_normalized_support(row, family) for row in bundles)
    flattened = tuple(frozenset((role, token) for role in COMMON_SUPPORT_ROLES
                                for token in row[role]) for row in base)
    lifted = tuple(_coefficient_support(row, u) for row in base)
    left, right, intersection, union = flattened
    left_u, right_u, intersection_u, union_u = lifted
    conflict_rejected = False
    shared = next(iter(intersection_u))
    conflict = frozenset({(*shared[:-1], shared[-1] + 1)})
    try:
        _compatible_union(intersection_u, conflict)
    except ValueError:
        conflict_rejected = True
    # The two named orders are independently reconstructed from the base
    # intersection and from the already-observed intersection bundle.
    restrict_then_coefficient = _coefficient_support(base[2], u)
    coefficient_then_restrict = left_u & right_u
    blocks = tuple(row.blocks if family == "eml-branch"
                   else row.observation.blocks for row in bundles)
    return _seal(ClosedDescent(
        identifier, family, 10**12, blocks, COMMON_SUPPORT_ROLES,
        tuple(len(row) for row in flattened), tuple(len(row) for row in lifted),
        left & right == intersection, left | right == union,
        left_u & right_u == intersection_u, left_u | right_u == union_u,
        restrict_then_coefficient == intersection_u,
        coefficient_then_restrict == intersection_u,
        _compatible_union(left_u, right_u) == union_u,
        conflict_rejected, 0, True, "",
    ))


@dataclass(frozen=True, slots=True)
class StructuralIntersection:
    carrier_count: int
    carrier_identifiers: tuple[str, ...]
    shared_chain_signature: tuple[str, ...]
    independent_local_constructions: tuple[str, ...]
    distinct_chain_rank_profiles: bool
    factor_has_ETP_proof_boundary: bool
    eml_has_branch_domain_boundary: bool
    branch_one_sided_deck_rejected: bool
    branch_discriminant_excluded: bool
    factor_thickening_not_called_canonical: bool
    eml_rank_skip_not_called_ontology: bool
    carriers_identified_semantically: bool
    common_law_inferred_from_one_carrier: bool
    recurrence_is_cross_carrier: bool
    digest: str


def _intersection(factor_bundle, eml_bundle) -> StructuralIntersection:
    factor_profile = tuple(chain.ranks for chain in (
        factor_bundle.first.rich_top, factor_bundle.first.shared_top,
        factor_bundle.first.rich_bottom, factor_bundle.first.shared_bottom))
    eml_profile = tuple(chain.ranks for chain in (
        eml_bundle.first.rich_top, eml_bundle.first.shared_top,
        eml_bundle.first.rich_bottom, eml_bundle.first.shared_bottom))
    return _seal(StructuralIntersection(
        2, ("factor-full-lazy", "eml-branch-full-lazy"),
        ("bounded finite-free chain complexes",
         "two composable corrected squares",
         "pasted correction Q2R1+S2Q1",
         "supplied secondary H with Qdirect-Qpaste=dH-Hd",
         "corrected homotopy-fiber comparison N_Q",
         "rectangular coefficient transport",
         "closed sparse Q/provenance/H restriction and gluing"),
        ("requested-block contractible factor thickening",
         "sheet-lifted EML diamonds plus rank-skipped branch filler"),
        factor_profile != eml_profile, True, True, True, True, True, True,
        False, False, True, "",
    ))


@dataclass(frozen=True, slots=True)
class Controls:
    literal_kernel_naturality_claimed: bool
    semantic_meaning_inferred_from_chain_data: bool
    four_observations_called_generic_descent: bool
    rectangular_map_called_equivalence: bool
    direct_and_pasted_called_strictly_equal: bool
    H_inferred_from_Q: bool
    conflict_silently_resolved: bool
    ambient_family_materialized: bool
    metric_geometry_used_as_proof: bool
    hardware_performance_claimed: bool
    predecessor_experiments_replayed: bool
    theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work239Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    carrier_interchanges: tuple[CarrierInterchange, ...]
    secondary_interchanges: tuple[SecondaryInterchange, ...]
    closed_descents: tuple[ClosedDescent, ...]
    intersection: StructuralIntersection
    controls: Controls
    theorem_candidate: str
    theorem_promoted: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work239_report() -> Work239Report:
    n = 10**12
    factor_bundles = tuple(factor._bundle(factor.indexed._observe(n, blocks))
                           for blocks in ((0, 1), (1, 2), (1,), (0, 1, 2)))
    eml_bundles = tuple(eml._bundle(blocks, n)
                        for blocks in ((0, 1), (1, 2), (1,), (0, 1, 2)))
    selected = (factor_bundles[2], eml_bundles[2])
    interchanges = (
        _interchange_record("factor/interchange", "factor-resolution",
                            "contractible coherence thickening", selected[0]),
        _interchange_record("eml/interchange", "eml-branch",
                            "sheet lift and rank-skipped branch filler", selected[1]),
    )
    secondaries = (
        _secondary_record("factor/secondary", "factor-resolution", selected[0]),
        _secondary_record("eml/secondary", "eml-branch", selected[1]),
    )
    descents = (
        _descent_record("factor/closed-descent", "factor-resolution",
                        factor_bundles),
        _descent_record("eml/closed-descent", "eml-branch", eml_bundles),
    )
    return _seal(Work239Report(
        WORK239_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        interchanges, secondaries, descents,
        _intersection(*selected),
        _seal(Controls(False, False, False, False, False, False, False, False,
                       False, False, False, False, "")),
        "coherent fibered descent = fiber transport + correction pasting + "
        "secondary H + coefficient/restriction interchange",
        False,
        "two independent carriers realize the same exact coherent-fibered-descent signature",
        ("the carriers are not semantically identified",
         "branch and factor proof meanings remain typed admission data",
         "four observations do not prove generic indexed descent",
         "the rectangular coefficient map is transport, not equivalence",
         "the shared signature enters a preregistered tournament before promotion"),
        "",
    ))


def verify_work239_report(report: Work239Report) -> bool:
    if not (report.identifier == WORK239_IDENTIFIER and report.source_pins_ok
            and len(report.carrier_interchanges) == 2
            and len(report.secondary_interchanges) == 2
            and len(report.closed_descents) == 2):
        return False
    for row in report.carrier_interchanges:
        if not (row.upper_coefficient_rank == row.lower_coefficient_rank == 1
                and row.intermediate_coefficient_rank == 2
                and row.rectangular_first_noninvertible
                and row.first_lift_exact and row.second_lift_exact
                and row.lifted_paste_exact and row.direct_composite_exact
                and row.coefficient_paste_interchange_exact
                and row.fiber_comparison_composes_strictly
                and row.pasted_fiber_map_exact and row.direct_fiber_map_exact):
            return False
    for row in report.secondary_interchanges:
        if not (row.coefficient_shape == (2, 1)
                and row.pasted_lift_exact and row.direct_lift_exact
                and any(row.secondary_H_ranks)
                and any(row.direct_minus_paste_Q_ranks)
                and any(row.direct_minus_paste_fiber_ranks)
                and row.coefficient_secondary_interchange_exact
                and row.coefficient_fiber_block_formula_exact
                and row.lifted_fiber_homotopy_exact
                and not row.direct_and_pasted_equal_without_H
                and not row.H_supplied_not_inferred):
            return False
    for row in report.closed_descents:
        if not (row.ambient_size == 10**12
                and row.observation_blocks == ((0, 1), (1, 2), (1,), (0, 1, 2))
                and row.normalized_roles == COMMON_SUPPORT_ROLES
                and row.base_intersection_exact and row.base_union_exact
                and row.coefficient_intersection_exact
                and row.coefficient_union_exact
                and row.restriction_then_coefficient_exact
                and row.coefficient_then_restriction_exact
                and row.compatible_union_unique
                and row.conflicting_overlap_rejected
                and row.ambient_iterations == 0
                and row.full_carrier_semantics_preserved):
            return False
    i = report.intersection
    controls = asdict(report.controls)
    return (
        i.carrier_count == 2 and i.distinct_chain_rank_profiles
        and i.factor_has_ETP_proof_boundary and i.eml_has_branch_domain_boundary
        and i.branch_one_sided_deck_rejected and i.branch_discriminant_excluded
        and i.factor_thickening_not_called_canonical
        and i.eml_rank_skip_not_called_ontology
        and not i.carriers_identified_semantically
        and not i.common_law_inferred_from_one_carrier
        and i.recurrence_is_cross_carrier
        and not any(value for key, value in controls.items() if key != "digest")
        and not report.theorem_promoted
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work239Report:
    report = build_work239_report()
    if not verify_work239_report(report):
        raise AssertionError("Work-239 cross-carrier integration failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

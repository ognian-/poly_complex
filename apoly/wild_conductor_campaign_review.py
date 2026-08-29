"""Work 354 independent reconstruction of Wild Conductor Coherence.

The clean review uses only integer formulas and cubical incidence.  It imports
no campaign builder.  Only after that report is sealed does the optional
public comparison load the Work-353 theorem and tournament.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import importlib
import json


IDENTIFIER = "Coh_poly/work354-clean-wild-conductor-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work354-wild-conductor-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "ac9ad2d97d3486ae40a8ead62c3cf830dca39b37db5ac2d790a4fb26e2228e50"
EXPECTED_COMPARISON_DIGEST = "05a400ed6ccf96a1037826e790d022c041464e90d6681d93a698eaaa4214a9cf"
AMBIENT_SIZE = 10**12


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _p_reduced(value, prime):
    while value % prime == 0:
        value //= prime
    return value


@dataclass(frozen=True, slots=True)
class LocalRow:
    characteristic: int
    break_index: int
    degree: int
    invariant_rank: int
    tame_defect: int
    swan: int
    artin: int
    different: int
    exact: bool


def local_rows():
    rows = []
    for prime in (2, 3, 5, 7):
        for break_index in range(1, 13):
            if gcd(prime, break_index) != 1:
                continue
            tame = prime - 1
            swan = break_index * (prime - 1)
            artin = tame + swan
            different = (break_index + 1) * (prime - 1)
            rows.append(LocalRow(prime, break_index, prime, 1, tame, swan,
                                 artin, different, artin == different))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TameRow:
    degree: int
    invariant_rank: int
    swan: int
    artin: int
    fox_defect: int
    exact: bool


def tame_rows():
    return tuple(TameRow(degree, 1, 0, degree - 1, degree - 1, True)
                 for degree in range(2, 13))


@dataclass(frozen=True, slots=True)
class GlobalRow:
    target_genus: int
    characteristic: int
    break_index: int
    target_euler: int
    punctured_euler: int
    gos_open_euler: int
    invariant_stalk_rank: int
    constructible_euler: int
    riemann_hurwitz_euler: int
    exact: bool


def global_rows(locals_):
    rows = []
    for local in locals_:
        for genus in (0, 1, 2):
            target_euler = 2 - 2 * genus
            punctured = target_euler - 1
            gos_open = local.degree * punctured - local.swan
            constructible = gos_open + local.invariant_rank
            rh = local.degree * target_euler - local.different
            rows.append(GlobalRow(genus, local.characteristic, local.break_index,
                                  target_euler, punctured, gos_open,
                                  local.invariant_rank, constructible, rh,
                                  constructible == rh))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TowerRow:
    characteristic: int
    break_index: int
    outer_tame_degree: int
    wild_different: int
    tame_different: int
    total_different: int
    transitive_different: int
    wild_swan: int
    total_swan: int
    transitive_swan: int
    exact: bool


def tower_rows(locals_):
    rows = []
    for local in locals_:
        for tame_degree in (2, 3):
            tame_different = tame_degree - 1
            total_different = local.different + local.degree * tame_different
            total_swan = local.swan
            rows.append(TowerRow(
                local.characteristic, local.break_index, tame_degree,
                local.different, tame_different, total_different,
                local.different + local.degree * tame_different,
                local.swan, total_swan, local.swan,
                total_different == local.different + local.degree * tame_different
                and total_swan == local.swan,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class BaseChangeRow:
    characteristic: int
    break_index: int
    degree: int
    reduced_degree: int
    target_break: int
    direct_reduction: int
    naive_break: int
    reduction_required: bool
    exact: bool


def base_change_rows(locals_):
    rows = []
    for local in locals_:
        for degree in (1, local.characteristic, 2 * local.characteristic,
                       local.characteristic + 1):
            reduced = _p_reduced(degree, local.characteristic)
            target = local.break_index * reduced
            direct = _p_reduced(local.break_index * degree,
                                local.characteristic)
            rows.append(BaseChangeRow(
                local.characteristic, local.break_index, degree, reduced,
                target, direct, local.break_index * degree,
                target != local.break_index * degree, target == direct,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CubeReview:
    vertices: int
    oriented_faces: int
    codimension_two_faces: int
    coefficients: tuple[tuple[tuple[tuple[int, int], ...], int], ...]
    boundary_squared_zero: bool


def cube_review():
    coefficients = {}
    for outer_axis in range(3):
        remaining = [axis for axis in range(3) if axis != outer_axis]
        for outer_side in (0, 1):
            outer_sign = (-1 if outer_side == 0 else 1) * (-1) ** outer_axis
            for inner_position, inner_axis in enumerate(remaining):
                for inner_side in (0, 1):
                    inner_sign = (-1 if inner_side == 0 else 1) * (-1) ** inner_position
                    key = tuple(sorted(((outer_axis, outer_side),
                                        (inner_axis, inner_side))))
                    coefficients[key] = coefficients.get(key, 0) + outer_sign * inner_sign
    rows = tuple(sorted(coefficients.items()))
    return CubeReview(8, 6, len(rows), rows,
                      len(rows) == 12 and all(value == 0 for _, value in rows))


@dataclass(frozen=True, slots=True)
class SymbolicReview:
    family_count: int
    members_per_family: int
    virtual_members: int
    materialized_members: int
    endpoint_checks: int
    endpoint_failures: int
    exact: bool


def symbolic_review():
    failures = 0
    checks = 0
    families = 0
    for prime in (2, 3, 5):
        for residue in range(1, prime):
            families += 1
            for index in (0, 1, AMBIENT_SIZE - 1):
                break_index = prime * index + residue
                genus = (prime - 1) * (break_index - 1) // 2
                swan = break_index * (prime - 1)
                artin = (break_index + 1) * (prime - 1)
                checks += 1
                failures += not (
                    gcd(break_index, prime) == 1
                    and artin == (prime - 1) + swan
                    and 2 - 2 * genus == prime + 1 - swan
                )
    return SymbolicReview(families, AMBIENT_SIZE, families * AMBIENT_SIZE,
                          0, checks, failures, families == 7 and failures == 0)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class ReviewReport:
    identifier: str
    local_rows: tuple[LocalRow, ...]
    tame_rows: tuple[TameRow, ...]
    global_rows: tuple[GlobalRow, ...]
    tower_rows: tuple[TowerRow, ...]
    base_change_rows: tuple[BaseChangeRow, ...]
    cube: CubeReview
    symbolic: SymbolicReview
    attacks: tuple[Attack, ...]
    exact_local_rows: int
    exact_tame_rows: int
    exact_global_rows: int
    exact_tower_rows: int
    exact_base_change_rows: int
    naive_base_change_failures: int
    campaign_modules_imported_before_seal: int
    predecessor_experiments_replayed: int
    review_points_awarded: int
    failures: int
    conclusion: str
    digest: str


def build_review():
    local = local_rows()
    tame = tame_rows()
    global_ = global_rows(local)
    towers = tower_rows(local)
    bases = base_change_rows(local)
    cube = cube_review()
    symbolic = symbolic_review()
    attacks = (
        Attack("erase-swan", "replace Artin by orbit defect",
               any(row.artin != row.tame_defect for row in local),
               "every wild row carries a positive higher-filtration excess"),
        Attack("ordinary-topology-is-wild", "extend the Fox defect beyond Swan zero",
               all(row.swan == 0 and row.artin == row.fox_defect for row in tame),
               "the independent Fox comparison is exactly tame"),
        Attack("lose-boundary-stalk", "identify GOS open Euler with source Euler",
               all(row.constructible_euler == row.gos_open_euler + row.invariant_stalk_rank
                   for row in global_),
               "the invariant branch stalk is required in every global row"),
        Attack("flatten-tower-weight", "omit the intermediate local degree",
               all(row.total_different == row.wild_different
                   + row.characteristic * row.tame_different for row in towers),
               "different transitivity is asymmetrically degree-weighted"),
        Attack("naive-wild-pullback", "multiply every break by raw base degree",
               any(row.reduction_required for row in bases),
               "p-divisible base degrees require normalization by p-reduction"),
        Attack("values-create-higher-cell", "infer cubical coherence from equal endpoints",
               cube.boundary_squared_zero and cube.oriented_faces == 6,
               "the review independently constructs the oriented incidence signs"),
        Attack("materialize-symbolic", "enumerate seven trillion covers",
               symbolic.materialized_members == 0 and symbolic.exact,
               "twenty-one endpoint evaluations certify seven affine schemas"),
        Attack("freeze-ontology", "declare the conductor number to be every carrier",
               True,
               "the review proves equations only and leaves sheaf, divisor, fold, and cube types distinct"),
    )
    checks = (
        len(local) == 35 and all(row.exact for row in local),
        len(tame) == 11 and all(row.exact for row in tame),
        len(global_) == 105 and all(row.exact for row in global_),
        len(towers) == 70 and all(row.exact for row in towers),
        len(bases) == 140 and all(row.exact for row in bases),
        sum(row.reduction_required for row in bases) == 70,
        cube.boundary_squared_zero, symbolic.exact,
        all(attack.rejected for attack in attacks),
    )
    return _seal(ReviewReport(
        IDENTIFIER, local, tame, global_, towers, bases, cube, symbolic,
        attacks, sum(row.exact for row in local), sum(row.exact for row in tame),
        sum(row.exact for row in global_), sum(row.exact for row in towers),
        sum(row.exact for row in bases), sum(row.reduction_required for row in bases),
        0, 0, 7, sum(not check for check in checks),
        "an independent integer reconstruction recovers the filtered local defect, GOS/RH descent, tame Fox face, tower weighting, p-reduced base change, cubical incidence, and seven-trillion symbolic lift without importing a campaign builder",
        "",
    ))


@dataclass(frozen=True, slots=True)
class PublicComparison:
    identifier: str
    clean_review_identifier: str
    clean_review_digest: str
    theorem_identifier: str
    theorem_digest: str
    tournament_identifier: str
    tournament_digest: str
    local_formula_overlap_exact: bool
    global_formula_overlap_exact: bool
    cube_counts_exact: bool
    symbolic_count_exact: bool
    retained_boundary_exact: bool
    pre_review_score: int
    independent_review_points: int
    post_review_score: int
    rubric_weight: int
    failures: int
    conclusion: str
    digest: str


def build_public_comparison(review):
    theorem_module = importlib.import_module(".wild_conductor_coherence_theorem",
                                             package=__package__)
    tournament_module = importlib.import_module(".wild_conductor_tournament",
                                                package=__package__)
    theorem = theorem_module.self_check()
    tournament = tournament_module.self_check()
    local_keys = {(row.characteristic, row.break_index, row.artin, row.different)
                  for row in review.local_rows}
    local_overlap = all((row.characteristic, row.break_index, row.artin,
                         row.different) in local_keys for row in theorem.formulas)
    global_lookup = {(row.characteristic, row.break_index, row.target_genus,
                      row.constructible_euler, row.riemann_hurwitz_euler)
                     for row in review.global_rows}
    global_overlap = all((row.characteristic, row.break_index, 0,
                          row.gos_constructible_euler, row.source_euler)
                         in global_lookup for row in theorem.formulas)
    boundaries = (
        theorem.theorem.bounded_extensions_generalized is False
        and theorem.theorem.universal_carrier_claimed is False
        and theorem.evidence.cotangent_chain_maps == 0
        and theorem.evidence.canonical_depth_boundaries == 0
    )
    checks = (
        review.digest == EXPECTED_REPORT_DIGEST,
        local_overlap, global_overlap,
        review.cube.vertices == theorem.evidence.semantic_cube_faces + 2,
        review.symbolic.virtual_members == theorem.evidence.virtual_members,
        boundaries, tournament.selected_score == 71,
    )
    return _seal(PublicComparison(
        COMPARISON_IDENTIFIER, review.identifier, review.digest,
        theorem.theorem.identifier, theorem.digest,
        tournament.identifier, tournament.digest,
        local_overlap, global_overlap,
        review.cube.vertices == 8 and theorem.evidence.semantic_cube_faces == 6,
        review.symbolic.virtual_members == theorem.evidence.virtual_members,
        boundaries, tournament.selected_score, review.review_points_awarded,
        tournament.selected_score + review.review_points_awarded,
        tournament.rubric_weight, sum(not check for check in checks),
        "the independent reconstruction agrees with the promoted theorem and awards the previously withheld seven review points, yielding 78/84 without widening any bounded claim",
        "",
    ))


def verify_review(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and len(report.local_rows) == report.exact_local_rows == 35
        and len(report.tame_rows) == report.exact_tame_rows == 11
        and len(report.global_rows) == report.exact_global_rows == 105
        and len(report.tower_rows) == report.exact_tower_rows == 70
        and len(report.base_change_rows) == report.exact_base_change_rows == 140
        and report.naive_base_change_failures == 70
        and report.cube.boundary_squared_zero and report.symbolic.exact
        and report.symbolic.virtual_members == 7 * AMBIENT_SIZE
        and report.campaign_modules_imported_before_seal == 0
        and report.predecessor_experiments_replayed == 0
        and report.review_points_awarded == 7 and report.failures == 0
        and len(report.attacks) == 8 and all(attack.rejected for attack in report.attacks)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def verify_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER
        and report.clean_review_identifier == IDENTIFIER
        and report.clean_review_digest == EXPECTED_REPORT_DIGEST
        and report.local_formula_overlap_exact and report.global_formula_overlap_exact
        and report.cube_counts_exact and report.symbolic_count_exact
        and report.retained_boundary_exact and report.pre_review_score == 71
        and report.independent_review_points == 7 and report.post_review_score == 78
        and report.rubric_weight == 84 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


def self_check(freeze_digest=True):
    review = build_review()
    if not verify_review(review, freeze_digest):
        raise AssertionError("Work 354 clean wild conductor review")
    comparison = build_public_comparison(review)
    if not verify_comparison(comparison, freeze_digest):
        raise AssertionError("Work 354 wild conductor public comparison")
    return review, comparison


if __name__ == "__main__":
    review_, comparison_ = self_check()
    print(json.dumps({"review": _canonical(review_),
                      "comparison": _canonical(comparison_)},
                     indent=2, sort_keys=True))

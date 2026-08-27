"""Work 148: two exact colored refinements of neutral ``P4``.

The coarse source remembers one lineage for each of the six edges of ``K4``.
The fine source adds a second, proof-distinct lineage over edge ``01``.  Both
sources retain colors after contractions and admit literal signed forgetting
maps to the neutral occurrence complex.  The module computes the degreewise
kernels as saturated integral lattices and evaluates the Work-138 transparent
order-two class through the resulting short exact sequences.

The important outcome is deliberately map-level: in both refinements the
neutral torsion generator has a nonzero order-two connecting defect.  It does
not lift to colored homology.  No all-color or all-arity theorem is inferred.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
from typing import Iterable

from . import colored_factorization_fibers as w144
from . import integral_chain as ic
from . import occurrence_fiber as occ
from . import operation_fold as of


__all__ = [
    "WORK148_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "RefinementKind", "KernelDegree", "KernelComplex", "ClassProfile",
    "LiftDefect", "ColoredP4Refinement", "RefinementComparison",
    "Work148ColoredP4Report", "SOURCE_PINS", "TARGET_CYCLE_ENTRIES",
    "TARGET_FILLER_ENTRIES", "build_work148_colored_p4_report",
    "verify_work148_colored_p4_report", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]

WORK148_IDENTIFIER = "Coh_poly/work148-colored-p4-refinements/v1"
EXPECTED_REPORT_DIGEST = "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str | None
    report_digest: str | None


SOURCE_PINS = (
    ArtifactPin(
        138, "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
        "Coh_poly/work138-occurrence-partition-fiber/v1",
        "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
    ),
    ArtifactPin(
        146, "apoly/typed_defect_ladder.py",
        "6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582",
        "Coh_poly/work146-typed-defect-ladder/v1",
        "432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549",
    ),
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
    ArtifactPin(
        0, "apoly/integral_chain.py",
        "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780",
        None, None,
    ),
    ArtifactPin(
        0, "apoly/occurrence_fiber.py",
        "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8",
        None, None,
    ),
)


# Work 138's transparent singleton-stabilized class, transported to the
# operational occurrence basis.  The target checks below replay dz=0 and
# dy=2z rather than trusting these sparse rows by name.
TARGET_CYCLE_ENTRIES = ((30, 1), (31, -1), (32, 1))
TARGET_FILLER_ENTRIES = (
    (0, 2), (1, -1), (2, -1), (3, 1), (4, 1), (6, 1), (7, -1),
    (8, -1), (9, -1), (10, -1), (12, -1), (13, -1), (14, 1),
)


class RefinementKind(str, Enum):
    COARSE = "one-lineage-per-k4-edge"
    FINE = "duplicated-01-lineage"


@dataclass(frozen=True, slots=True)
class KernelDegree:
    degree: int
    source_rank: int
    target_rank: int
    pivot_columns: tuple[int, ...]
    free_columns: tuple[int, ...]
    basis_matrix: Matrix
    rank: int
    saturated: bool
    inclusion_killed_by_forgetting: bool
    digest: str


@dataclass(frozen=True, slots=True)
class KernelComplex:
    identifier: str
    degrees: tuple[KernelDegree, ...]
    boundaries: tuple[Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    cokernel_chain_ranks: tuple[int, ...]
    inclusion_chain_squares_checked: bool
    short_exact_degree_checks: tuple[bool, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ClassProfile:
    degree: int
    closed: bool
    kernel_coordinates: tuple[tuple[int, int], ...]
    smith_coordinates: tuple[tuple[int, int], ...]
    torsion_residues: tuple[tuple[int, int, int], ...]
    free_coordinates: tuple[tuple[int, int], ...]
    zero_class: bool
    exact_order: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class LiftDefect:
    identifier: str
    target_cycle: tuple[tuple[int, int], ...]
    target_filler: tuple[tuple[int, int], ...]
    target_cycle_closed: bool
    target_double_is_boundary: bool
    target_class_exact_order: int
    chosen_signed_section_lift: tuple[tuple[int, int], ...]
    lift_maps_to_target_cycle: bool
    lift_boundary: tuple[tuple[int, int], ...]
    forgotten_lift_boundary: tuple[tuple[int, int], ...]
    kernel_defect_coordinates: tuple[tuple[int, int], ...]
    defect_profile: ClassProfile
    lifted_target_filler: tuple[tuple[int, int], ...]
    double_defect_filler_source: tuple[tuple[int, int], ...]
    double_defect_filler_kernel_coordinates: tuple[tuple[int, int], ...]
    double_defect_equation_checked: bool
    all_source_two_cycles_map_to_zero_homology: bool
    neutral_class_has_colored_homology_lift: bool
    connecting_injective: bool
    connecting_hits_entire_kernel_torsion: bool
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredP4Refinement:
    identifier: str
    kind: RefinementKind
    edge_lineages: tuple[tuple[str, tuple[int, int]], ...]
    colored_complex: w144.ColoredChainRecord
    forgetting_degrees: tuple[w144.ForgetfulDegreeMap, ...]
    forgetting_chain_map_checked: bool
    degreewise_surjective: bool
    degreewise_injective: bool
    kernel: KernelComplex
    lift_defect: LiftDefect
    source_homology: tuple[tuple[int, tuple[int, ...]], ...]
    target_homology: tuple[tuple[int, tuple[int, ...]], ...]
    homology_map_in_degree_two_is_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RefinementComparison:
    coarse_identifier: str
    fine_identifier: str
    same_vertex_states: bool
    nonisomorphic_axis_count: bool
    nonisomorphic_chain_ranks: bool
    nonisomorphic_homology: bool
    common_neutral_target: bool
    common_connecting_order: int
    both_connecting_classes_nonzero: bool
    both_connecting_classes_exhaust_kernel_torsion: bool
    torsion_disposition: str
    fine_to_coarse_map_constructed: bool
    global_colored_theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work148ColoredP4Report:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    neutral_identifier: str
    neutral_digest: str
    neutral_chain_ranks: tuple[int, ...]
    neutral_boundary_ranks: tuple[int, ...]
    neutral_homology: tuple[tuple[int, tuple[int, ...]], ...]
    coarse: ColoredP4Refinement
    fine: ColoredP4Refinement
    comparison: RefinementComparison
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


def _tuple_matrix(value) -> Matrix:
    return tuple(tuple(int(entry) for entry in row) for row in value.rows())


def _sage_matrix(entries: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix

    if rows == 0:
        return matrix(ZZ, 0, columns)
    if columns == 0:
        return matrix(ZZ, rows, 0)
    return matrix(ZZ, entries)


def _dense(rank: int, entries: Iterable[tuple[int, int]]):
    from sage.all import ZZ, vector

    result = vector(ZZ, rank)
    for index, coefficient in entries:
        result[index] = coefficient
    return result


def _sparse(vector) -> tuple[tuple[int, int], ...]:
    return tuple((index, int(value)) for index, value in enumerate(vector) if value)


def _edge_lineages(kind: RefinementKind) -> tuple[tuple[str, tuple[int, int]], ...]:
    base = (
        ("01a" if kind is RefinementKind.FINE else "01", (0, 1)),
        ("02", (0, 2)), ("03", (0, 3)), ("12", (1, 2)),
        ("13", (1, 3)), ("23", (2, 3)),
    )
    return base + (("01b", (0, 1)),) if kind is RefinementKind.FINE else base


def _axes(kind: RefinementKind) -> tuple[w144.RankedColorAxis, ...]:
    operation = of.Tag("work148", "colored-k4-edge-lineage", 1)
    return tuple(of._seal(w144.RankedColorAxis(
        index, f"work148/{kind.value}/axis/{name}", operation,
        ("k4-edge-lineage", name), endpoints,
        tuple(of.OccurrenceRef(
            f"work148/{kind.value}", str(position),
        ) for position in endpoints),  # type: ignore[arg-type]
        w144._occurrence_degree(), None,
        "occurrence-fold degree is distinct from dimensional RankRef", "",
    )) for index, (name, endpoints) in enumerate(_edge_lineages(kind)))


def _kernel_degree(degree_map: w144.ForgetfulDegreeMap) -> KernelDegree:
    from sage.all import ZZ, matrix, vector

    source_rank = degree_map.source_rank
    target_rank = degree_map.target_rank
    forgetting = _sage_matrix(degree_map.matrix, target_rank, source_rank)
    pivot_columns: list[int] = []
    free_columns: list[int] = []
    vectors = []
    signed_basis = True
    for column in range(source_rank):
        nonzero = [(row, int(forgetting[row, column]))
                   for row in range(target_rank) if forgetting[row, column]]
        signed_basis = signed_basis and len(nonzero) == 1 and abs(nonzero[0][1]) == 1
    for row in range(target_rank):
        columns = [column for column in range(source_rank) if forgetting[row, column]]
        if not columns:
            raise AssertionError("forgetting map is not surjective on basis rows")
        pivot = columns[0]
        pivot_columns.append(pivot)
        pivot_sign = int(forgetting[row, pivot])
        for column in columns[1:]:
            item = vector(ZZ, source_rank)
            item[column] = 1
            item[pivot] = -int(forgetting[row, column]) * pivot_sign
            if forgetting * item != 0:
                raise AssertionError("kernel basis vector escaped forgetting map")
            free_columns.append(column)
            vectors.append(item)
    basis = matrix(ZZ, source_rank, len(vectors),
                   lambda row, column: vectors[column][row])
    saturated = (
        signed_basis and len(pivot_columns) == target_rank
        and len(set(pivot_columns)) == target_rank
        and len(free_columns) == source_rank - target_rank
        and tuple(sorted(pivot_columns + free_columns)) == tuple(range(source_rank))
    )
    return _seal(KernelDegree(
        degree_map.degree, source_rank, target_rank, tuple(pivot_columns),
        tuple(free_columns), _tuple_matrix(basis), basis.ncols(), saturated,
        forgetting * basis == 0, "",
    ))


def _kernel_coordinates(degree: KernelDegree, source_vector):
    from sage.all import ZZ, vector

    coordinates = vector(ZZ, [source_vector[column]
                              for column in degree.free_columns])
    basis = _sage_matrix(degree.basis_matrix, degree.source_rank, degree.rank)
    if basis * coordinates != source_vector:
        raise AssertionError("source vector does not lie in declared kernel")
    return coordinates


def _kernel_complex(
    identifier: str, colored: w144.ColoredChainRecord,
    forgetting: tuple[w144.ForgetfulDegreeMap, ...],
) -> KernelComplex:
    from sage.all import ZZ, matrix

    degrees = tuple(_kernel_degree(row) for row in forgetting)
    source_boundaries = tuple(matrix(ZZ, boundary)
                              for boundary in colored.chain_certificate.boundaries)
    basis = tuple(_sage_matrix(
        row.basis_matrix, row.source_rank, row.rank,
    ) for row in degrees)
    kernel_boundaries = []
    inclusion_checks = []
    for degree in range(1, len(degrees)):
        image = source_boundaries[degree - 1] * basis[degree]
        if degrees[degree - 1].rank == 0:
            coordinates = matrix(ZZ, 0, degrees[degree].rank)
        elif degrees[degree].rank == 0:
            coordinates = matrix(ZZ, degrees[degree - 1].rank, 0)
        else:
            rational = basis[degree - 1].solve_right(image)
            if any(value.denominator() != 1 for value in rational.list()):
                raise AssertionError("kernel boundary coordinates are nonintegral")
            coordinates = matrix(ZZ, rational)
        inclusion_checks.append(basis[degree - 1] * coordinates == image)
        kernel_boundaries.append(_tuple_matrix(coordinates))
    chain_ranks = tuple(row.rank for row in degrees)
    certificate = ic.build_integral_chain_certificate(
        f"{identifier}/kernel-chain", chain_ranks, tuple(kernel_boundaries),
    )
    exact_checks = tuple(
        row.saturated and row.inclusion_killed_by_forgetting
        and forgetting[index].matrix_rank == row.target_rank
        and row.rank == row.source_rank - row.target_rank
        for index, row in enumerate(degrees)
    )
    return _seal(KernelComplex(
        f"{identifier}/kernel", degrees, tuple(kernel_boundaries), certificate,
        chain_ranks, certificate.boundary_ranks,
        tuple((row.free_rank, row.torsion) for row in certificate.homology),
        tuple(row.target_rank - forgetting[index].matrix_rank
              for index, row in enumerate(degrees)),
        all(inclusion_checks), exact_checks, "",
    ))


def _class_profile(
    certificate: ic.IntegralChainCertificate, degree: int, chain_vector,
) -> ClassProfile:
    from sage.all import ZZ, matrix, vector

    homology = certificate.homology[degree]
    boundary = (
        _sage_matrix(certificate.boundaries[degree - 1],
                     certificate.chain_ranks[degree - 1],
                     certificate.chain_ranks[degree])
        if degree else matrix(ZZ, 0, certificate.chain_ranks[0])
    )
    closed = boundary * chain_vector == 0
    kernel = _sage_matrix(
        homology.kernel_basis_rows, homology.kernel_rank,
        certificate.chain_ranks[degree],
    ).transpose()
    if homology.kernel_rank:
        rational = kernel.solve_right(chain_vector)
        if any(value.denominator() != 1 for value in rational):
            raise AssertionError("closed chain has nonintegral kernel coordinates")
        coordinates = vector(ZZ, rational)
    else:
        coordinates = vector(ZZ, 0)
    left = _sage_matrix(
        homology.smith_left, homology.kernel_rank, homology.kernel_rank,
    )
    smith = left * coordinates
    torsion = []
    for index, diagonal in enumerate(homology.smith_diagonal):
        if diagonal > 1:
            torsion.append((index, int(smith[index] % diagonal), diagonal))
    free = tuple((index, int(smith[index]))
                 for index in range(len(homology.smith_diagonal), len(smith))
                 if smith[index])
    zero = (
        closed and not free
        and all(smith[index] % diagonal == 0
                for index, diagonal in enumerate(homology.smith_diagonal))
    )
    order: int | None
    if not closed or free:
        order = None
    elif zero:
        order = 1
    else:
        order = 1
        for index, diagonal in enumerate(homology.smith_diagonal):
            order = math.lcm(order, diagonal // math.gcd(diagonal, int(smith[index])))
    return _seal(ClassProfile(
        degree, bool(closed), _sparse(coordinates), _sparse(smith),
        tuple(torsion), free, bool(zero), order, "",
    ))


def _signed_section(degree: KernelDegree, degree_map: w144.ForgetfulDegreeMap):
    from sage.all import ZZ, matrix

    forgetting = _sage_matrix(
        degree_map.matrix, degree_map.target_rank, degree_map.source_rank,
    )
    section = matrix(ZZ, degree_map.source_rank, degree_map.target_rank)
    for row, column in enumerate(degree.pivot_columns):
        section[column, row] = forgetting[row, column]
    if forgetting * section != 1:
        raise AssertionError("signed basis section does not split chain group map")
    return section


def _all_source_two_cycles_map_to_zero(
    colored: w144.ColoredChainRecord,
    target: occ.OccurrenceFoldComplex,
    forgetting: w144.ForgetfulDegreeMap,
) -> bool:
    from sage.all import ZZ, matrix, vector

    source_homology = colored.chain_certificate.homology[2]
    source_cycles = _sage_matrix(
        source_homology.kernel_basis_rows, source_homology.kernel_rank,
        colored.chain_ranks[2],
    ).transpose()
    map_matrix = _sage_matrix(
        forgetting.matrix, forgetting.target_rank, forgetting.source_rank,
    )
    for column in range(source_cycles.ncols()):
        image = map_matrix * source_cycles.column(column)
        if not _class_profile(target.chain_certificate, 2, vector(ZZ, image)).zero_class:
            return False
    return True


def _lift_defect(
    identifier: str, colored: w144.ColoredChainRecord,
    target: occ.OccurrenceFoldComplex,
    forgetting: tuple[w144.ForgetfulDegreeMap, ...], kernel: KernelComplex,
) -> LiftDefect:
    from sage.all import ZZ, matrix

    target_boundaries = tuple(matrix(ZZ, value) for value in target.boundaries)
    source_boundaries = tuple(matrix(ZZ, value)
                              for value in colored.chain_certificate.boundaries)
    target_cycle = _dense(target.chain_ranks[2], TARGET_CYCLE_ENTRIES)
    target_filler = _dense(target.chain_ranks[3], TARGET_FILLER_ENTRIES)
    target_profile = _class_profile(target.chain_certificate, 2, target_cycle)
    sections = tuple(_signed_section(row, forgetting[index])
                     for index, row in enumerate(kernel.degrees))
    lift = sections[2] * target_cycle
    lift_boundary = source_boundaries[1] * lift
    forgotten_boundary = _sage_matrix(
        forgetting[1].matrix, forgetting[1].target_rank,
        forgetting[1].source_rank,
    ) * lift_boundary
    defect_coordinates = _kernel_coordinates(kernel.degrees[1], lift_boundary)
    defect_profile = _class_profile(
        kernel.chain_certificate, 1, defect_coordinates,
    )
    lifted_filler = sections[3] * target_filler
    double_filler = 2 * lift - source_boundaries[2] * lifted_filler
    double_coordinates = _kernel_coordinates(kernel.degrees[2], double_filler)
    kernel_d2 = _sage_matrix(
        kernel.boundaries[1], kernel.chain_ranks[1], kernel.chain_ranks[2],
    )
    source_cycles_zero = _all_source_two_cycles_map_to_zero(
        colored, target, forgetting[2],
    )
    return _seal(LiftDefect(
        f"{identifier}/work138-z2-connecting", TARGET_CYCLE_ENTRIES,
        TARGET_FILLER_ENTRIES,
        target_boundaries[1] * target_cycle == 0,
        target_boundaries[2] * target_filler == 2 * target_cycle,
        target_profile.exact_order or 0, _sparse(lift),
        _sage_matrix(forgetting[2].matrix, forgetting[2].target_rank,
                     forgetting[2].source_rank) * lift == target_cycle,
        _sparse(lift_boundary), _sparse(forgotten_boundary),
        _sparse(defect_coordinates), defect_profile, _sparse(lifted_filler),
        _sparse(double_filler), _sparse(double_coordinates),
        kernel_d2 * double_coordinates == 2 * defect_coordinates,
        source_cycles_zero, False,
        defect_profile.exact_order == target_profile.exact_order == 2,
        defect_profile.exact_order == 2
            and kernel.chain_certificate.homology[1].torsion == (2,),
        "neutral Z/2 is detected by the nonzero order-two connecting defect; it does not lift to colored homology",
        "",
    ))


def _build_refinement(
    kind: RefinementKind, target: occ.OccurrenceFoldComplex,
) -> ColoredP4Refinement:
    identifier = f"work148/{kind.value}"
    colored = w144._colored_complex(identifier, 4, _axes(kind))
    forgetting = w144._forgetful_degrees(colored, target)
    chain_map = w144._forgetful_chain_map_checked(colored, target, forgetting)
    kernel = _kernel_complex(identifier, colored, forgetting)
    lift_defect = _lift_defect(
        identifier, colored, target, forgetting, kernel,
    )
    source_homology = tuple(
        (row.free_rank, row.torsion) for row in colored.chain_certificate.homology
    )
    target_homology = tuple(
        (row.free_rank, row.torsion) for row in target.chain_certificate.homology
    )
    return _seal(ColoredP4Refinement(
        identifier, kind, _edge_lineages(kind), colored, forgetting,
        bool(chain_map), all(row.matrix_rank == row.target_rank for row in forgetting),
        all(row.matrix_rank == row.source_rank for row in forgetting),
        kernel, lift_defect, source_homology, target_homology,
        lift_defect.all_source_two_cycles_map_to_zero_homology, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work148ColoredP4Report:
    target = occ.occurrence_fold_complex(4)
    neutral_homology = tuple(
        (row.free_rank, row.torsion) for row in target.chain_certificate.homology
    )
    coarse = _build_refinement(RefinementKind.COARSE, target)
    fine = _build_refinement(RefinementKind.FINE, target)
    comparison = _seal(RefinementComparison(
        coarse.identifier, fine.identifier,
        coarse.colored_complex.states == fine.colored_complex.states,
        len(coarse.edge_lineages) != len(fine.edge_lineages),
        coarse.colored_complex.chain_ranks != fine.colored_complex.chain_ranks,
        coarse.source_homology != fine.source_homology,
        coarse.target_homology == fine.target_homology == neutral_homology,
        2,
        not coarse.lift_defect.defect_profile.zero_class
            and not fine.lift_defect.defect_profile.zero_class,
        coarse.lift_defect.connecting_hits_entire_kernel_torsion
            and fine.lift_defect.connecting_hits_entire_kernel_torsion,
        "both nonisomorphic refinements expose the neutral class as a connecting Z/2 obstruction rather than a colored homology lift",
        False, False, "",
    ))
    return _seal(Work148ColoredP4Report(
        WORK148_IDENTIFIER, SOURCE_PINS, "work138/neutral-occurrence-P4",
        target.digest, target.chain_ranks, target.chain_certificate.boundary_ranks,
        neutral_homology, coarse, fine, comparison,
        (
            "the two named colored P4 sources are nonisomorphic finite integral chain complexes with literal degreewise-surjective forgetting maps to neutral P4",
            "each named short exact chain sequence has kernel H1 containing exactly one Z/2 summand",
            "the Work138 transparent neutral generator maps injectively under the connecting homomorphism onto that kernel torsion summand",
            "every colored two-cycle in each named source maps to zero in neutral H2, so the neutral Z/2 class has no colored homology lift",
        ),
        (
            "the fine-to-coarse map is deferred to Work149",
            "the two refinements do not imply an all-color or all-arity theorem",
            "the duplicate 01 lineage is a finite proof-lineage fixture, not a universal color semantics",
            "a nonzero connecting class is equation-level evidence, not a supplied higher cell",
            "the result does not identify all possible origins of neutral P4 torsion",
        ), "",
    ))


def build_work148_colored_p4_report() -> Work148ColoredP4Report:
    report = _assemble()
    if not verify_work148_colored_p4_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work148 colored P4 report")
    return report


def verify_work148_colored_p4_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work148ColoredP4Report:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK148_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.neutral_chain_ranks != (15, 31, 33, 16):
            return False
        if report.neutral_boundary_ranks != (14, 17, 16):
            return False
        if report.neutral_homology != ((1, ()), (0, ()), (0, (2,)), (0, ())):
            return False
        expected = {
            RefinementKind.COARSE: (
                6, (15, 60, 63, 16), (14, 41, 16),
                ((1, ()), (5, ()), (6, ()), (0, ())),
                (0, 29, 30, 0), (0, 24, 0),
                ((0, ()), (5, (2,)), (6, ()), (0, ())),
            ),
            RefinementKind.FINE: (
                7, (15, 70, 84, 24), (14, 50, 24),
                ((1, ()), (6, ()), (10, ()), (0, ())),
                (0, 39, 51, 8), (0, 33, 8),
                ((0, ()), (6, (2,)), (10, ()), (0, ())),
            ),
        }
        for item in (report.coarse, report.fine):
            (axis_count, chain_ranks, boundary_ranks, source_homology,
             kernel_ranks, kernel_boundary_ranks, kernel_homology) = expected[item.kind]
            if len(item.edge_lineages) != axis_count:
                return False
            if item.colored_complex.chain_ranks != chain_ranks:
                return False
            if item.colored_complex.boundary_ranks != boundary_ranks:
                return False
            if item.source_homology != source_homology:
                return False
            if item.kernel.chain_ranks != kernel_ranks:
                return False
            if item.kernel.boundary_ranks != kernel_boundary_ranks:
                return False
            if item.kernel.homology != kernel_homology:
                return False
            if not (item.forgetting_chain_map_checked and item.degreewise_surjective):
                return False
            if item.degreewise_injective or any(item.kernel.cokernel_chain_ranks):
                return False
            if not (item.kernel.inclusion_chain_squares_checked
                    and all(item.kernel.short_exact_degree_checks)):
                return False
            defect = item.lift_defect
            if not (defect.target_cycle_closed and defect.target_double_is_boundary
                    and defect.target_class_exact_order == 2
                    and defect.lift_maps_to_target_cycle
                    and defect.forgotten_lift_boundary == ()
                    and defect.defect_profile.closed
                    and defect.defect_profile.exact_order == 2
                    and not defect.defect_profile.zero_class
                    and defect.double_defect_equation_checked
                    and defect.all_source_two_cycles_map_to_zero_homology
                    and not defect.neutral_class_has_colored_homology_lift
                    and defect.connecting_injective
                    and defect.connecting_hits_entire_kernel_torsion):
                return False
            if not item.homology_map_in_degree_two_is_zero:
                return False
        if not (
            report.comparison.nonisomorphic_axis_count
            and report.comparison.nonisomorphic_chain_ranks
            and report.comparison.nonisomorphic_homology
            and report.comparison.common_neutral_target
            and report.comparison.common_connecting_order == 2
            and report.comparison.both_connecting_classes_nonzero
            and report.comparison.both_connecting_classes_exhaust_kernel_torsion
            and not report.comparison.fine_to_coarse_map_constructed
            and not report.comparison.global_colored_theorem_claimed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work148ColoredP4Report | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work148_colored_p4_report()
    bad_coarse_lift = _seal(replace(
        report.coarse.lift_defect, neutral_class_has_colored_homology_lift=True,
        digest="",
    ))
    bad_coarse = _seal(replace(report.coarse, lift_defect=bad_coarse_lift, digest=""))
    bad_fine_defect = _seal(replace(
        report.fine.lift_defect,
        defect_profile=_seal(replace(
            report.fine.lift_defect.defect_profile, zero_class=True,
            exact_order=1, digest="",
        )), digest="",
    ))
    bad_fine = _seal(replace(report.fine, lift_defect=bad_fine_defect, digest=""))
    candidates = (
        ("erase coarse connecting obstruction", _seal(replace(
            report, coarse=bad_coarse, digest=""))),
        ("erase fine connecting obstruction", _seal(replace(
            report, fine=bad_fine, digest=""))),
        ("invent fine-to-coarse map", _seal(replace(
            report, comparison=_seal(replace(
                report.comparison, fine_to_coarse_map_constructed=True, digest="",
            )), digest=""))),
        ("promote global colored theorem", _seal(replace(
            report, comparison=_seal(replace(
                report.comparison, global_colored_theorem_claimed=True, digest="",
            )), digest=""))),
        ("make coarse map injective", _seal(replace(
            report, coarse=_seal(replace(
                report.coarse, degreewise_injective=True, digest="",
            )), digest=""))),
        ("invent coarse cokernel", _seal(replace(
            report, coarse=_seal(replace(
                report.coarse,
                kernel=_seal(replace(
                    report.coarse.kernel, cokernel_chain_ranks=(1, 0, 0, 0),
                    digest="",
                )), digest="",
            )), digest=""))),
        ("change neutral torsion order", _seal(replace(
            report, neutral_homology=((1, ()), (0, ()), (0, (3,)), (0, ())),
            digest=""))),
        ("identify nonisomorphic sources", _seal(replace(
            report, comparison=_seal(replace(
                report.comparison, nonisomorphic_chain_ranks=False, digest="",
            )), digest=""))),
        ("drop a short exact degree", _seal(replace(
            report, fine=_seal(replace(
                report.fine,
                kernel=_seal(replace(
                    report.fine.kernel,
                    short_exact_degree_checks=(True, True, False, True),
                    digest="",
                )), digest="",
            )), digest=""))),
        ("claim source cycles hit neutral torsion", _seal(replace(
            report, fine=_seal(replace(
                report.fine, homology_map_in_degree_two_is_zero=False,
                digest="",
            )), digest=""))),
    )
    return tuple((label, not verify_work148_colored_p4_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work148ColoredP4Report:
    report = build_work148_colored_p4_report()
    if not verify_work148_colored_p4_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work148 report verification failed")
    if not all(value for _name, value in focused_attacks(report)):
        raise AssertionError("Work148 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("coarse", built.coarse.colored_complex.chain_ranks,
          built.coarse.kernel.homology)
    print("fine", built.fine.colored_complex.chain_ranks,
          built.fine.kernel.homology)
    print("focused-attacks", len(focused_attacks(built)))

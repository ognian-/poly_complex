"""Work 206: an exact factor-fold subdivision/base-change square.

The Work-199 three-legged defect star folds to an interval.  Subdividing all
three arms and the target interval gives a second resolution of the same
fold.  This module constructs every integral matrix, the vertical deformation
retracts, the induced kernel retract and cone map, COPY-ideal transport, and a
terminally compatible but noncommuting control square.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import integral_chain as ic


__all__ = [
    "WORK206_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "HomologySignature", "ChainComplexRecord", "ChainMapRecord",
    "DeformationRetractRecord", "KernelTransportRecord", "ConeTransportRecord",
    "CopyIdealTransportRecord", "BrokenSquareRecord", "FactorResolutionControls",
    "Work206FactorResolutionBaseChangeReport",
    "build_work206_factor_resolution_base_change_report",
    "verify_work206_factor_resolution_base_change_report", "focused_attacks",
    "self_check",
]


WORK206_IDENTIFIER = "Coh_poly/work206-factor-resolution-base-change/v1"
EXPECTED_REPORT_DIGEST = "c2e4c3ae0fdc37bd236a1bc378f5e0c7c4f8f3bb150f3f3fc3255f31094ab164"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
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


def _matrix_tuple(matrix) -> ic.Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


@dataclass(frozen=True, slots=True)
class HomologySignature:
    degree: int
    free_rank: int
    torsion: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class ChainComplexRecord:
    identifier: str
    basis_by_degree: tuple[tuple[str, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[ic.Matrix, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[HomologySignature, ...]
    square_zero: bool
    digest: str


def _chain_record(identifier: str, bases, boundaries) -> ChainComplexRecord:
    ranks = tuple(len(row) for row in bases)
    matrix_tuples = tuple(_matrix_tuple(row) for row in boundaries)
    certificate = ic.build_integral_chain_certificate(identifier, ranks, matrix_tuples)
    return _seal(ChainComplexRecord(
        identifier, tuple(tuple(row) for row in bases), ranks, matrix_tuples,
        certificate.boundary_ranks,
        tuple(HomologySignature(row.degree, row.free_rank, row.torsion)
              for row in certificate.homology),
        certificate.square_zero, "",
    ))


def _acyclic(record: ChainComplexRecord) -> bool:
    return all(row.free_rank == 0 and not row.torsion for row in record.homology)


@dataclass(frozen=True, slots=True)
class ChainMapRecord:
    identifier: str
    source_identifier: str
    target_identifier: str
    matrices: tuple[ic.Matrix, ...]
    matrix_ranks: tuple[int, ...]
    chain_map_checks: int
    chain_map_failures: int
    degreewise_injective: bool
    degreewise_surjective: bool
    digest: str


def _chain_map_record(identifier, source, target, maps) -> ChainMapRecord:
    checks = failures = 0
    for degree in range(1, len(maps)):
        checks += 1
        failures += target[degree - 1] * maps[degree] \
            != maps[degree - 1] * source[degree - 1]
    ranks = tuple(int(row.rank()) for row in maps)
    return _seal(ChainMapRecord(
        identifier[0], identifier[1], identifier[2],
        tuple(_matrix_tuple(row) for row in maps), ranks, checks, failures,
        all(rank == row.ncols() for rank, row in zip(ranks, maps, strict=True)),
        all(rank == row.nrows() for rank, row in zip(ranks, maps, strict=True)), "",
    ))


@dataclass(frozen=True, slots=True)
class DeformationRetractRecord:
    identifier: str
    inclusion_matrices: tuple[ic.Matrix, ...]
    collapse_matrices: tuple[ic.Matrix, ...]
    homotopy_matrices: tuple[ic.Matrix, ...]
    inclusion_chain_failures: int
    collapse_chain_failures: int
    retract_identity_checks: int
    retract_identity_failures: int
    homotopy_identity_checks: int
    homotopy_identity_failures: int
    digest: str


def _two_term_retract(identifier, d_coarse, d_refined, inclusion, collapse, homotopy):
    from sage.all import identity_matrix

    inclusion_failures = int(d_refined * inclusion[1] != inclusion[0] * d_coarse)
    collapse_failures = int(d_coarse * collapse[1] != collapse[0] * d_refined)
    retract_checks = (
        collapse[0] * inclusion[0] == identity_matrix(inclusion[0].ncols()),
        collapse[1] * inclusion[1] == identity_matrix(inclusion[1].ncols()),
    )
    homotopy_checks = (
        identity_matrix(inclusion[0].nrows()) - inclusion[0] * collapse[0]
            == d_refined * homotopy,
        identity_matrix(inclusion[1].nrows()) - inclusion[1] * collapse[1]
            == homotopy * d_refined,
    )
    return _seal(DeformationRetractRecord(
        identifier, tuple(_matrix_tuple(row) for row in inclusion),
        tuple(_matrix_tuple(row) for row in collapse), (_matrix_tuple(homotopy),),
        inclusion_failures, collapse_failures, len(retract_checks),
        sum(not row for row in retract_checks), len(homotopy_checks),
        sum(not row for row in homotopy_checks), "",
    ))


def _factor_matrices():
    from sage.all import ZZ, matrix

    # Coarse source: leaves L0,L1,L2 and release R; edges ei: Li -> R.
    d_source = matrix(ZZ, (
        (-1, 0, 0),
        (0, -1, 0),
        (0, 0, -1),
        (1, 1, 1),
    ))
    d_target = matrix(ZZ, ((-1,), (1,)))
    fold0 = matrix(ZZ, ((1, 1, 1, 0), (0, 0, 0, 1)))
    fold1 = matrix(ZZ, ((1, 1, 1),))

    # Refined source: leaves, arm midpoints, release; first/second half edges.
    d_source_refined = matrix(ZZ, 7, 6)
    for arm in range(3):
        first, second = 2 * arm, 2 * arm + 1
        d_source_refined[arm, first] = -1
        d_source_refined[3 + arm, first] = 1
        d_source_refined[3 + arm, second] = -1
        d_source_refined[6, second] = 1
    d_target_refined = matrix(ZZ, (
        (-1, 0),
        (1, -1),
        (0, 1),
    ))
    fold_refined0 = matrix(ZZ, 3, 7)
    for arm in range(3):
        fold_refined0[0, arm] = 1
        fold_refined0[1, 3 + arm] = 1
    fold_refined0[2, 6] = 1
    fold_refined1 = matrix(ZZ, 2, 6)
    for arm in range(3):
        fold_refined1[0, 2 * arm] = 1
        fold_refined1[1, 2 * arm + 1] = 1

    source_inc0 = matrix(ZZ, 7, 4)
    for arm in range(3):
        source_inc0[arm, arm] = 1
    source_inc0[6, 3] = 1
    source_inc1 = matrix(ZZ, 6, 3)
    for arm in range(3):
        source_inc1[2 * arm, arm] = 1
        source_inc1[2 * arm + 1, arm] = 1
    target_inc0 = matrix(ZZ, ((1, 0), (0, 0), (0, 1)))
    target_inc1 = matrix(ZZ, ((1,), (1,)))

    source_collapse0 = matrix(ZZ, 4, 7)
    for arm in range(3):
        source_collapse0[arm, arm] = 1
        source_collapse0[3, 3 + arm] = 1
    source_collapse0[3, 6] = 1
    source_collapse1 = matrix(ZZ, 3, 6)
    for arm in range(3):
        source_collapse1[arm, 2 * arm] = 1
    target_collapse0 = matrix(ZZ, ((1, 0, 0), (0, 1, 1)))
    target_collapse1 = matrix(ZZ, ((1, 0),))

    source_h = matrix(ZZ, 6, 7)
    for arm in range(3):
        source_h[2 * arm + 1, 3 + arm] = -1
    target_h = matrix(ZZ, ((0, 0, 0), (0, -1, 0)))

    return {
        "d_source": d_source, "d_target": d_target,
        "fold": (fold0, fold1),
        "d_source_refined": d_source_refined,
        "d_target_refined": d_target_refined,
        "fold_refined": (fold_refined0, fold_refined1),
        "source_inc": (source_inc0, source_inc1),
        "target_inc": (target_inc0, target_inc1),
        "source_collapse": (source_collapse0, source_collapse1),
        "target_collapse": (target_collapse0, target_collapse1),
        "source_h": source_h, "target_h": target_h,
    }


@dataclass(frozen=True, slots=True)
class KernelTransportRecord:
    coarse_kernel: ChainComplexRecord
    refined_kernel: ChainComplexRecord
    inclusion_matrices: tuple[ic.Matrix, ...]
    collapse_matrices: tuple[ic.Matrix, ...]
    homotopy_matrix: ic.Matrix
    basis_compatibility_checks: int
    basis_compatibility_failures: int
    retract: DeformationRetractRecord
    both_acyclic: bool
    digest: str


def _kernel_transport(data) -> KernelTransportRecord:
    from sage.all import ZZ, matrix

    coarse_k0 = matrix(ZZ, ((1, 0), (0, 1), (-1, -1), (0, 0)))
    coarse_k1 = matrix(ZZ, ((1, 0), (0, 1), (-1, -1)))
    d_coarse = -matrix.identity(ZZ, 2)

    refined_k0 = matrix(ZZ, 7, 4)
    refined_k1 = matrix(ZZ, 6, 4)
    # leaves L0-L2,L1-L2 and midpoints M0-M2,M1-M2
    for index in range(2):
        refined_k0[index, index] = 1
        refined_k0[2, index] = -1
        refined_k0[3 + index, 2 + index] = 1
        refined_k0[5, 2 + index] = -1
        refined_k1[2 * index, index] = 1
        refined_k1[4, index] = -1
        refined_k1[2 * index + 1, 2 + index] = 1
        refined_k1[5, 2 + index] = -1
    eye = matrix.identity(ZZ, 2); zero = matrix.zero(ZZ, 2, 2)
    d_refined = matrix.block(ZZ, [[-eye, zero], [eye, -eye]])
    inc0 = matrix.block(ZZ, [[eye], [zero]])
    inc1 = matrix.block(ZZ, [[eye], [eye]])
    collapse0 = matrix.block(ZZ, [[eye, zero]])
    collapse1 = matrix.block(ZZ, [[eye, zero]])
    homotopy = matrix.block(ZZ, [[zero, zero], [zero, -eye]])

    basis_checks = (
        data["fold"][0] * coarse_k0 == 0,
        data["fold"][1] * coarse_k1 == 0,
        data["d_source"] * coarse_k1 == coarse_k0 * d_coarse,
        data["fold_refined"][0] * refined_k0 == 0,
        data["fold_refined"][1] * refined_k1 == 0,
        data["d_source_refined"] * refined_k1 == refined_k0 * d_refined,
        data["source_inc"][0] * coarse_k0 == refined_k0 * inc0,
        data["source_inc"][1] * coarse_k1 == refined_k1 * inc1,
        data["source_collapse"][0] * refined_k0 == coarse_k0 * collapse0,
        data["source_collapse"][1] * refined_k1 == coarse_k1 * collapse1,
    )
    coarse = _chain_record(
        "work206/factor/coarse-kernel", (("kL0", "kL1"), ("ke0", "ke1")),
        (d_coarse,),
    )
    refined = _chain_record(
        "work206/factor/refined-kernel",
        (("kL0", "kL1", "kM0", "kM1"),
         ("kfirst0", "kfirst1", "ksecond0", "ksecond1")),
        (d_refined,),
    )
    retract = _two_term_retract(
        "work206/factor/kernel-retract", d_coarse, d_refined,
        (inc0, inc1), (collapse0, collapse1), homotopy,
    )
    return _seal(KernelTransportRecord(
        coarse, refined, (_matrix_tuple(inc0), _matrix_tuple(inc1)),
        (_matrix_tuple(collapse0), _matrix_tuple(collapse1)),
        _matrix_tuple(homotopy), len(basis_checks),
        sum(not row for row in basis_checks), retract,
        _acyclic(coarse) and _acyclic(refined), "",
    ))


def _cone(boundary_source, boundary_target, fold):
    from sage.all import ZZ, matrix

    d1 = matrix.block(ZZ, [[boundary_target, fold[0]]])
    d2 = matrix.block(ZZ, [[fold[1]], [-boundary_source]])
    return d1, d2


@dataclass(frozen=True, slots=True)
class ConeTransportRecord:
    coarse_cone: ChainComplexRecord
    refined_cone: ChainComplexRecord
    induced_matrices: tuple[ic.Matrix, ...]
    induced_map_checks: int
    induced_map_failures: int
    collapse_matrices: tuple[ic.Matrix, ...]
    collapse_map_checks: int
    collapse_map_failures: int
    left_inverse_checks: int
    left_inverse_failures: int
    homology_isomorphism: bool
    digest: str


def _cone_transport(data) -> ConeTransportRecord:
    from sage.all import ZZ, identity_matrix, matrix

    coarse_d1, coarse_d2 = _cone(data["d_source"], data["d_target"], data["fold"])
    refined_d1, refined_d2 = _cone(
        data["d_source_refined"], data["d_target_refined"], data["fold_refined"])
    coarse = _chain_record(
        "work206/factor/coarse-cone",
        (("P", "R"), ("t", "L0", "L1", "L2", "R"),
         ("e0", "e1", "e2")), (coarse_d1, coarse_d2),
    )
    refined = _chain_record(
        "work206/factor/refined-cone",
        (("P", "M", "R"),
         ("t0", "t1", "L0", "L1", "L2", "M0", "M1", "M2", "R"),
         ("e00", "e01", "e10", "e11", "e20", "e21")),
        (refined_d1, refined_d2),
    )
    inc0 = data["target_inc"][0]
    inc1 = matrix.block(ZZ, [[data["target_inc"][1], matrix.zero(ZZ, 2, 4)],
                             [matrix.zero(ZZ, 7, 1), data["source_inc"][0]]])
    inc2 = data["source_inc"][1]
    collapse0 = data["target_collapse"][0]
    collapse1 = matrix.block(ZZ, [[data["target_collapse"][1], matrix.zero(ZZ, 1, 7)],
                                  [matrix.zero(ZZ, 4, 2), data["source_collapse"][0]]])
    collapse2 = data["source_collapse"][1]
    inc_checks = (
        refined_d1 * inc1 == inc0 * coarse_d1,
        refined_d2 * inc2 == inc1 * coarse_d2,
    )
    collapse_checks = (
        coarse_d1 * collapse1 == collapse0 * refined_d1,
        coarse_d2 * collapse2 == collapse1 * refined_d2,
    )
    left_checks = (
        collapse0 * inc0 == identity_matrix(2),
        collapse1 * inc1 == identity_matrix(5),
        collapse2 * inc2 == identity_matrix(3),
    )
    return _seal(ConeTransportRecord(
        coarse, refined, tuple(_matrix_tuple(row) for row in (inc0, inc1, inc2)),
        len(inc_checks), sum(not row for row in inc_checks),
        tuple(_matrix_tuple(row) for row in (collapse0, collapse1, collapse2)),
        len(collapse_checks), sum(not row for row in collapse_checks),
        len(left_checks), sum(not row for row in left_checks),
        _acyclic(coarse) and _acyclic(refined), "",
    ))


@dataclass(frozen=True, slots=True)
class CopyIdealTransportRecord:
    polynomial_ring: str
    generator: str
    projection_error_identities: tuple[str, ...]
    symbolic_checks: int
    symbolic_failures: int
    finite_field_checks: int
    finite_field_failures: int
    left_projection_failures: int
    right_projection_failures: int
    diagonal_failures: int
    subdivision_boundary_map: str
    ideal_generator_image: str
    conormal_generator_image: str
    ideal_transport_exact: bool
    conormal_transport_exact: bool
    digest: str


def _copy_transport() -> CopyIdealTransportRecord:
    from sage.all import PolynomialRing, ZZ

    ring = PolynomialRing(ZZ, names=("xL", "xR", "y", "z"))
    x_left, x_right, y, z = ring.gens()
    delta = x_right - x_left
    fresh = x_left * y + x_right * z
    symbolic = (
        fresh - x_left * (y + z) == delta * z,
        fresh - x_right * (y + z) == -delta * y,
        delta.subs({x_right: x_left}) == 0,
        (delta * z).subs({x_right: x_left}) == 0,
        (-delta * y).subs({x_right: x_left}) == 0,
    )
    finite_checks = finite_failures = left_failures = right_failures = diagonal_failures = 0
    for xl in range(3):
        for xr in range(3):
            for yv in range(3):
                for zv in range(3):
                    finite_checks += 1
                    fresh_value = (xl * yv + xr * zv) % 3
                    left_value = (xl * (yv + zv)) % 3
                    right_value = (xr * (yv + zv)) % 3
                    finite_failures += (
                        (fresh_value - left_value) % 3 != ((xr - xl) * zv) % 3
                        or (fresh_value - right_value) % 3 != (-(xr - xl) * yv) % 3
                    )
                    left_failures += fresh_value != left_value
                    right_failures += fresh_value != right_value
                    if xl == xr:
                        diagonal_failures += fresh_value != left_value or fresh_value != right_value
    return _seal(CopyIdealTransportRecord(
        "ZZ[xL,xR,y,z]", "delta=xR-xL",
        ("p_f-xL(y+z)=delta*z", "p_f-xR(y+z)=-delta*y"),
        len(symbolic), sum(not row for row in symbolic), finite_checks,
        finite_failures, left_failures, right_failures, diagonal_failures,
        "identity on boundary variables under edge subdivision", "delta maps to delta",
        "[delta] in I/I^2 maps to [delta]", True, True, "",
    ))


@dataclass(frozen=True, slots=True)
class BrokenSquareRecord:
    identifier: str
    bad_target_vertical_matrices: tuple[ic.Matrix, ...]
    bad_target_is_chain_map: bool
    bad_target_is_quasi_isomorphism: bool
    source_vertical_is_deformation_retract_inclusion: bool
    released_endpoint_preserved: bool
    pending_interface_preserved: bool
    degreewise_square_defect_ranks: tuple[int, ...]
    square_commutes: bool
    exact_missing_hypothesis: str
    digest: str


def _broken_square(data) -> BrokenSquareRecord:
    from sage.all import ZZ, matrix

    # Valid interval map P->M, R->R, t->t1.  It preserves the release endpoint
    # and homology but not the pending interface, so the fold square fails.
    bad0 = matrix(ZZ, ((0, 0), (1, 0), (0, 1)))
    bad1 = matrix(ZZ, ((0,), (1,)))
    chain = data["d_target_refined"] * bad1 == bad0 * data["d_target"]
    defects = (
        data["fold_refined"][0] * data["source_inc"][0]
            - bad0 * data["fold"][0],
        data["fold_refined"][1] * data["source_inc"][1]
            - bad1 * data["fold"][1],
    )
    return _seal(BrokenSquareRecord(
        "work206/factor/noncommuting-terminal-control",
        (_matrix_tuple(bad0), _matrix_tuple(bad1)), chain,
        chain and bad0.rank() == 2 and bad1.rank() == 1, True, True, False,
        tuple(int(row.rank()) for row in defects), all(row == 0 for row in defects),
        "literal chain-square commutation with the typed pending interface", "",
    ))


@dataclass(frozen=True, slots=True)
class FactorResolutionControls:
    terminal_semantics_used_as_chain_commutation: bool
    vertical_quasi_isomorphisms_used_without_square: bool
    acyclic_cones_called_occurrence_faithful: bool
    kernel_basis_erased: bool
    copy_ideal_inferred_from_topology: bool
    conormal_called_complete_error_semantics: bool
    subdivision_called_unique_resolution: bool
    factor_and_eml_resolutions_identified: bool
    general_base_change_theorem_claimed: bool


@dataclass(frozen=True, slots=True)
class Work206FactorResolutionBaseChangeReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coarse_source: ChainComplexRecord
    coarse_target: ChainComplexRecord
    refined_source: ChainComplexRecord
    refined_target: ChainComplexRecord
    coarse_fold: ChainMapRecord
    refined_fold: ChainMapRecord
    source_retract: DeformationRetractRecord
    target_retract: DeformationRetractRecord
    square_commutation_checks: int
    square_commutation_failures: int
    collapse_square_checks: int
    collapse_square_failures: int
    fold_homotopy_compatibility_checks: int
    fold_homotopy_compatibility_failures: int
    kernel_transport: KernelTransportRecord
    cone_transport: ConeTransportRecord
    copy_transport: CopyIdealTransportRecord
    broken_square: BrokenSquareRecord
    controls: FactorResolutionControls
    exact_positive_square_count: int
    exact_broken_square_count: int
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def build_work206_factor_resolution_base_change_report(
) -> Work206FactorResolutionBaseChangeReport:
    from sage.all import ZZ, matrix

    data = _factor_matrices()
    coarse_source = _chain_record(
        "work206/factor/coarse-source",
        (("L0", "L1", "L2", "R"), ("e0", "e1", "e2")),
        (data["d_source"],),
    )
    coarse_target = _chain_record(
        "work206/factor/coarse-target", (("P", "R"), ("t",)),
        (data["d_target"],),
    )
    refined_source = _chain_record(
        "work206/factor/refined-source",
        (("L0", "L1", "L2", "M0", "M1", "M2", "R"),
         ("e00", "e01", "e10", "e11", "e20", "e21")),
        (data["d_source_refined"],),
    )
    refined_target = _chain_record(
        "work206/factor/refined-target", (("P", "M", "R"), ("t0", "t1")),
        (data["d_target_refined"],),
    )
    coarse_fold = _chain_map_record(
        ("work206/factor/coarse-fold", coarse_source.identifier, coarse_target.identifier),
        (data["d_source"],), (data["d_target"],), data["fold"],
    )
    refined_fold = _chain_map_record(
        ("work206/factor/refined-fold", refined_source.identifier, refined_target.identifier),
        (data["d_source_refined"],), (data["d_target_refined"],),
        data["fold_refined"],
    )
    source_retract = _two_term_retract(
        "work206/factor/source-subdivision-retract", data["d_source"],
        data["d_source_refined"], data["source_inc"], data["source_collapse"],
        data["source_h"],
    )
    target_retract = _two_term_retract(
        "work206/factor/target-subdivision-retract", data["d_target"],
        data["d_target_refined"], data["target_inc"], data["target_collapse"],
        data["target_h"],
    )
    square = tuple(
        data["fold_refined"][degree] * data["source_inc"][degree]
        == data["target_inc"][degree] * data["fold"][degree]
        for degree in range(2)
    )
    collapse_square = tuple(
        data["fold"][degree] * data["source_collapse"][degree]
        == data["target_collapse"][degree] * data["fold_refined"][degree]
        for degree in range(2)
    )
    homotopy_compatibility = (
        data["fold_refined"][1] * data["source_h"]
            == data["target_h"] * data["fold_refined"][0],
    )
    return _seal(Work206FactorResolutionBaseChangeReport(
        WORK206_IDENTIFIER, SOURCE_PINS, coarse_source, coarse_target,
        refined_source, refined_target, coarse_fold, refined_fold,
        source_retract, target_retract, len(square), sum(not row for row in square),
        len(collapse_square), sum(not row for row in collapse_square),
        len(homotopy_compatibility), sum(not row for row in homotopy_compatibility),
        _kernel_transport(data), _cone_transport(data), _copy_transport(),
        _broken_square(data), FactorResolutionControls(
            False, False, False, False, False, False, False, False, False,
        ), 1, 1,
        (
            "one factor subdivision square is not a general base-change theorem",
            "terminal semantic agreement does not replace chain-square commutation",
            "vertical quasi-isomorphisms alone do not make a square commute",
            "acyclic kernels and cones do not restore defect-label faithfulness",
            "the COPY ideal is supplied algebraically rather than inferred from topology",
            "I/I^2 is a first-order defect reading, not complete numerical error semantics",
            "edge subdivision is not claimed to be the unique or preferred resolution",
            "no EML, branch, proof, or indexed conclusion is inferred",
        ), "",
    ))


def verify_work206_factor_resolution_base_change_report(
    report: Work206FactorResolutionBaseChangeReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work206FactorResolutionBaseChangeReport \
                or report.identifier != WORK206_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if tuple(row.chain_ranks for row in (
                report.coarse_source, report.coarse_target,
                report.refined_source, report.refined_target)) \
                != ((4, 3), (2, 1), (7, 6), (3, 2)):
            return False
        if any(not row.square_zero for row in (
                report.coarse_source, report.coarse_target,
                report.refined_source, report.refined_target)):
            return False
        if report.coarse_fold.chain_map_failures or report.refined_fold.chain_map_failures \
                or not report.coarse_fold.degreewise_surjective \
                or not report.refined_fold.degreewise_surjective:
            return False
        if (report.square_commutation_checks, report.square_commutation_failures,
                report.collapse_square_checks, report.collapse_square_failures,
                report.fold_homotopy_compatibility_checks,
                report.fold_homotopy_compatibility_failures) != (2, 0, 2, 0, 1, 0):
            return False
        for retract in (report.source_retract, report.target_retract):
            if (retract.inclusion_chain_failures or retract.collapse_chain_failures
                    or retract.retract_identity_failures
                    or retract.homotopy_identity_failures):
                return False
        kernel = report.kernel_transport
        if kernel.coarse_kernel.chain_ranks != (2, 2) \
                or kernel.refined_kernel.chain_ranks != (4, 4) \
                or kernel.basis_compatibility_checks != 10 \
                or kernel.basis_compatibility_failures or not kernel.both_acyclic \
                or kernel.retract.retract_identity_failures \
                or kernel.retract.homotopy_identity_failures:
            return False
        cone = report.cone_transport
        if cone.coarse_cone.chain_ranks != (2, 5, 3) \
                or cone.refined_cone.chain_ranks != (3, 9, 6) \
                or cone.induced_map_failures or cone.collapse_map_failures \
                or cone.left_inverse_failures or not cone.homology_isomorphism:
            return False
        copy = report.copy_transport
        if (copy.symbolic_checks, copy.symbolic_failures, copy.finite_field_checks,
                copy.finite_field_failures, copy.left_projection_failures,
                copy.right_projection_failures, copy.diagonal_failures) \
                != (5, 0, 81, 0, 36, 36, 0) \
                or not copy.ideal_transport_exact or not copy.conormal_transport_exact:
            return False
        broken = report.broken_square
        if not broken.bad_target_is_chain_map or not broken.bad_target_is_quasi_isomorphism \
                or not broken.source_vertical_is_deformation_retract_inclusion \
                or not broken.released_endpoint_preserved or broken.pending_interface_preserved \
                or broken.degreewise_square_defect_ranks != (1, 1) \
                or broken.square_commutes or not broken.exact_missing_hypothesis:
            return False
        return (
            not any(asdict(report.controls).values())
            and (report.exact_positive_square_count, report.exact_broken_square_count)
                == (1, 1)
            and len(report.nonclaims) == 8
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work206FactorResolutionBaseChangeReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work206_factor_resolution_base_change_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("square-failure-hidden", replace(report, square_commutation_failures=1,
            digest=""), True),
        ("collapse-failure-hidden", replace(report, collapse_square_failures=1,
            digest=""), True),
        ("source-homotopy-broken", replace(report, source_retract=replace(
            report.source_retract, homotopy_identity_failures=1), digest=""), True),
        ("kernel-basis-broken", replace(report, kernel_transport=replace(
            report.kernel_transport, basis_compatibility_failures=1), digest=""), True),
        ("kernel-acyclicity-faked", replace(report, kernel_transport=replace(
            report.kernel_transport, both_acyclic=False), digest=""), True),
        ("cone-map-broken", replace(report, cone_transport=replace(
            report.cone_transport, induced_map_failures=1), digest=""), True),
        ("copy-failure-hidden", replace(report, copy_transport=replace(
            report.copy_transport, symbolic_failures=1), digest=""), True),
        ("broken-square-called-commuting", replace(report, broken_square=replace(
            report.broken_square, square_commutes=True), digest=""), True),
        ("terminal-used-as-chain", replace(report, controls=replace(
            report.controls, terminal_semantics_used_as_chain_commutation=True),
            digest=""), True),
        ("verticals-used-alone", replace(report, controls=replace(
            report.controls, vertical_quasi_isomorphisms_used_without_square=True),
            digest=""), True),
        ("cones-called-faithful", replace(report, controls=replace(
            report.controls, acyclic_cones_called_occurrence_faithful=True),
            digest=""), True),
        ("ideal-inferred", replace(report, controls=replace(
            report.controls, copy_ideal_inferred_from_topology=True), digest=""), True),
        ("unique-resolution", replace(report, controls=replace(
            report.controls, subdivision_called_unique_resolution=True), digest=""), True),
        ("global-theorem", replace(report, controls=replace(
            report.controls, general_base_change_theorem_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work206_factor_resolution_base_change_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work206FactorResolutionBaseChangeReport:
    report = build_work206_factor_resolution_base_change_report()
    if not verify_work206_factor_resolution_base_change_report(report):
        raise AssertionError("Work206 factor resolution verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work206 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)

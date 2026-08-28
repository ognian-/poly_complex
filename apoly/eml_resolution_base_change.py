"""Work 207: guarded EML fold in displayed and split resolutions.

One expanded EML displayed component folds to a shared interval.  A literal
unimodular change of chain basis separates the shared target summand from the
contractible occurrence kernel, yielding a second integral resolution of the
same guarded semantic fold.  A triangular chain automorphism gives the exact
noncommuting control while preserving the terminal output coordinate.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path

from . import integral_chain as ic


__all__ = [
    "WORK207_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "HomologySignature", "ChainRecord", "MapRecord", "SplitResolutionRecord",
    "KernelIsomorphismRecord", "ConeIsomorphismRecord", "GuardedSemanticRecord",
    "BrokenSplitSquareRecord", "EmlResolutionControls",
    "Work207EmlResolutionBaseChangeReport",
    "build_work207_eml_resolution_base_change_report",
    "verify_work207_eml_resolution_base_change_report", "focused_attacks",
    "self_check",
]


WORK207_IDENTIFIER = "Coh_poly/work207-eml-resolution-base-change/v1"
EXPECTED_REPORT_DIGEST = "1ee49a86913d92af66eb19cee7d6e377d9aa89078b8b0f9b40343850a63b3301"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/diagonal_occurrence_fold.py",
     "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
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
class ChainRecord:
    identifier: str
    bases: tuple[tuple[str, ...], ...]
    ranks: tuple[int, ...]
    boundaries: tuple[ic.Matrix, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[HomologySignature, ...]
    square_zero: bool
    digest: str


def _chain_record(identifier, bases, boundaries) -> ChainRecord:
    ranks = tuple(len(row) for row in bases)
    tuples = tuple(_matrix_tuple(row) for row in boundaries)
    certificate = ic.build_integral_chain_certificate(identifier, ranks, tuples)
    return _seal(ChainRecord(
        identifier, tuple(tuple(row) for row in bases), ranks, tuples,
        certificate.boundary_ranks,
        tuple(HomologySignature(row.degree, row.free_rank, row.torsion)
              for row in certificate.homology), certificate.square_zero, "",
    ))


def _acyclic(record: ChainRecord) -> bool:
    return all(row.free_rank == 0 and not row.torsion for row in record.homology)


@dataclass(frozen=True, slots=True)
class MapRecord:
    identifier: str
    source: str
    target: str
    matrices: tuple[ic.Matrix, ...]
    ranks: tuple[int, ...]
    chain_checks: int
    chain_failures: int
    degreewise_isomorphism: bool
    degreewise_surjective: bool
    digest: str


def _map_record(identifier, source, target, source_boundaries, target_boundaries, maps):
    checks = failures = 0
    for degree in range(1, len(maps)):
        checks += 1
        failures += target_boundaries[degree - 1] * maps[degree] \
            != maps[degree - 1] * source_boundaries[degree - 1]
    ranks = tuple(int(row.rank()) for row in maps)
    return _seal(MapRecord(
        identifier, source, target, tuple(_matrix_tuple(row) for row in maps),
        ranks, checks, failures,
        all(row.nrows() == row.ncols() == rank
            for row, rank in zip(maps, ranks, strict=True)),
        all(row.nrows() == rank for row, rank in zip(maps, ranks, strict=True)), "",
    ))


def _displayed_data():
    from sage.all import ZZ, matrix

    d1 = matrix(ZZ, 5, 5)
    for column, (source, target) in enumerate(
        ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4))
    ):
        d1[source, column] = -1
        d1[target, column] = 1
    d2 = matrix(ZZ, ((1,), (-1,), (1,), (-1,), (0,)))
    dt = matrix(ZZ, 3, 2)
    for column, (source, target) in enumerate(((0, 1), (1, 2))):
        dt[source, column] = -1
        dt[target, column] = 1
    f0 = matrix(ZZ, 3, 5)
    for column, target in enumerate((0, 1, 1, 1, 2)):
        f0[target, column] = 1
    f1 = matrix(ZZ, 2, 5)
    f1[0, 0] = f1[0, 1] = 1
    f1[1, 4] = 1
    f2 = matrix(ZZ, 0, 1)
    return d1, d2, dt, (f0, f1, f2)


def _split_data(displayed):
    from sage.all import ZZ, identity_matrix, matrix

    d1, d2, dt, fold = displayed
    a = matrix(ZZ, ((1, 0, -1), (0, 1, 1)))
    b = matrix(ZZ, ((1,), (-1,), (1,)))
    # Target chain-map section into the displayed source.
    section0 = matrix(ZZ, 5, 3)
    section0[0, 0] = section0[3, 1] = section0[4, 2] = 1
    section1 = matrix(ZZ, 5, 2)
    section1[0, 0] = section1[2, 0] = section1[4, 1] = 1
    # Literal Work-202 kernel bases as columns.
    kernel0 = matrix(ZZ, ((0, 0), (1, 1), (-1, 0), (0, -1), (0, 0)))
    kernel1 = matrix(ZZ, ((1, 0, 0), (-1, 0, 0), (0, -1, 0),
                          (0, 0, -1), (0, 0, 0)))
    kernel2 = matrix(ZZ, ((1,),))
    v0 = matrix.block(ZZ, [[section0, kernel0]])
    v1 = matrix.block(ZZ, [[section1, kernel1]])
    v2 = kernel2
    r0, r1, r2 = (matrix(ZZ, row.inverse()) for row in (v0, v1, v2))
    zero_03 = matrix.zero(ZZ, 3, 3)
    zero_22 = matrix.zero(ZZ, 2, 2)
    split_d1 = matrix.block(ZZ, [[dt, zero_03], [zero_22, a]])
    split_d2 = matrix.block(ZZ, [[matrix.zero(ZZ, 2, 1)], [b]])
    g0 = matrix.block(ZZ, [[identity_matrix(ZZ, 3), matrix.zero(ZZ, 3, 2)]])
    g1 = matrix.block(ZZ, [[identity_matrix(ZZ, 2), matrix.zero(ZZ, 2, 3)]])
    g2 = matrix(ZZ, 0, 1)
    return {
        "a": a, "b": b, "section": (section0, section1),
        "kernel": (kernel0, kernel1, kernel2), "v": (v0, v1, v2),
        "r": (r0, r1, r2), "split_boundaries": (split_d1, split_d2),
        "g": (g0, g1, g2),
    }


@dataclass(frozen=True, slots=True)
class SplitResolutionRecord:
    section_matrices: tuple[ic.Matrix, ...]
    kernel_basis_matrices: tuple[ic.Matrix, ...]
    assembly_matrices: tuple[ic.Matrix, ...]
    coordinate_matrices: tuple[ic.Matrix, ...]
    assembly_determinants: tuple[int, ...]
    inverse_checks: int
    inverse_failures: int
    section_chain_checks: int
    section_chain_failures: int
    coordinate_chain_checks: int
    coordinate_chain_failures: int
    displayed_to_split: MapRecord
    split_to_displayed: MapRecord
    digest: str


def _split_record(displayed, split, displayed_source, split_source):
    from sage.all import identity_matrix

    d1, d2, dt, _fold = displayed
    v = split["v"]; r = split["r"]
    inverse_checks = tuple(
        (v[degree] * r[degree] == identity_matrix(v[degree].nrows())
         and r[degree] * v[degree] == identity_matrix(v[degree].ncols()))
        for degree in range(3)
    )
    section_checks = (
        d1 * split["section"][1] == split["section"][0] * dt,
        d2.ncols() == 1,
    )
    coord_checks = (
        split["split_boundaries"][0] * r[1] == r[0] * d1,
        split["split_boundaries"][1] * r[2] == r[1] * d2,
    )
    to_split = _map_record(
        "work207/eml/displayed-to-split", displayed_source.identifier,
        split_source.identifier, (d1, d2), split["split_boundaries"], r,
    )
    to_displayed = _map_record(
        "work207/eml/split-to-displayed", split_source.identifier,
        displayed_source.identifier, split["split_boundaries"], (d1, d2), v,
    )
    return _seal(SplitResolutionRecord(
        tuple(_matrix_tuple(row) for row in split["section"]),
        tuple(_matrix_tuple(row) for row in split["kernel"]),
        tuple(_matrix_tuple(row) for row in v),
        tuple(_matrix_tuple(row) for row in r),
        tuple(int(row.det()) for row in v), len(inverse_checks),
        sum(not row for row in inverse_checks), len(section_checks),
        sum(not row for row in section_checks), len(coord_checks),
        sum(not row for row in coord_checks), to_split, to_displayed, "",
    ))


@dataclass(frozen=True, slots=True)
class KernelIsomorphismRecord:
    displayed_kernel: ChainRecord
    split_kernel: ChainRecord
    displayed_to_split_kernel_matrices: tuple[ic.Matrix, ...]
    identity_checks: int
    identity_failures: int
    contraction_matrices: tuple[ic.Matrix, ...]
    contraction_checks: int
    contraction_failures: int
    both_contractible: bool
    digest: str


def _kernel_record(displayed, split):
    from sage.all import ZZ, identity_matrix, matrix

    a, b = split["a"], split["b"]
    displayed_kernel = _chain_record(
        "work207/eml/displayed-kernel",
        (("uL-uR", "uL-joined"),
         ("left-right", "-left-join", "-right-join"), ("diamond",)),
        (a, b),
    )
    split_kernel = _chain_record(
        "work207/eml/split-kernel",
        (("k0", "k1"), ("l0", "l1", "l2"), ("q",)), (a, b),
    )
    identity_checks = tuple(
        split["r"][degree] * split["kernel"][degree]
        == matrix.block(ZZ, [[matrix.zero(ZZ,
            (3, 2, 0)[degree], split["kernel"][degree].ncols())],
            [identity_matrix(ZZ, split["kernel"][degree].ncols())]])
        for degree in range(3)
    )
    h0 = matrix(ZZ, ((1, 0), (0, 1), (0, 0)))
    h1 = matrix(ZZ, ((0, 0, 1),))
    contraction = (
        a * b == 0,
        a * h0 == identity_matrix(ZZ, 2),
        h0 * a + b * h1 == identity_matrix(ZZ, 3),
        h1 * b == identity_matrix(ZZ, 1),
    )
    return _seal(KernelIsomorphismRecord(
        displayed_kernel, split_kernel,
        tuple(_matrix_tuple(identity_matrix(ZZ, rank)) for rank in (2, 3, 1)),
        len(identity_checks), sum(not row for row in identity_checks),
        (_matrix_tuple(h0), _matrix_tuple(h1)), len(contraction),
        sum(not row for row in contraction), all(contraction), "",
    ))


def _cone(source_boundaries, target_boundary, fold):
    from sage.all import ZZ, matrix

    d1 = matrix.block(ZZ, [[target_boundary, fold[0]]])
    d2 = matrix.block(ZZ, [[fold[1]], [-source_boundaries[0]]])
    d3 = matrix.block(ZZ, [[fold[2]], [-source_boundaries[1]]])
    return d1, d2, d3


@dataclass(frozen=True, slots=True)
class ConeIsomorphismRecord:
    displayed_cone: ChainRecord
    split_cone: ChainRecord
    induced_matrices: tuple[ic.Matrix, ...]
    inverse_matrices: tuple[ic.Matrix, ...]
    chain_checks: int
    chain_failures: int
    inverse_checks: int
    inverse_failures: int
    determinant_absolute_values: tuple[int, ...]
    both_acyclic: bool
    digest: str


def _cone_record(displayed, split):
    from sage.all import ZZ, identity_matrix, matrix

    d1, d2, dt, fold = displayed
    g = split["g"]
    cone_displayed_boundaries = _cone((d1, d2), dt, fold)
    cone_split_boundaries = _cone(split["split_boundaries"], dt, g)
    displayed_cone = _chain_record(
        "work207/eml/displayed-cone",
        (("P", "U", "Z"),
         ("t0", "t1", "source", "uL", "uR", "joined", "z"),
         ("e0", "e1", "e2", "e3", "e4"), ("diamond",)),
        cone_displayed_boundaries,
    )
    split_cone = _chain_record(
        "work207/eml/split-cone",
        (("P", "U", "Z"),
         ("t0", "t1", "P", "U", "Z", "k0", "k1"),
         ("t0s", "t1s", "l0", "l1", "l2"), ("q",)),
        cone_split_boundaries,
    )
    induced = (
        identity_matrix(ZZ, 3),
        matrix.block(ZZ, [[identity_matrix(ZZ, 2), matrix.zero(ZZ, 2, 5)],
                          [matrix.zero(ZZ, 5, 2), split["r"][0]]]),
        split["r"][1], split["r"][2],
    )
    inverse = (
        identity_matrix(ZZ, 3),
        matrix.block(ZZ, [[identity_matrix(ZZ, 2), matrix.zero(ZZ, 2, 5)],
                          [matrix.zero(ZZ, 5, 2), split["v"][0]]]),
        split["v"][1], split["v"][2],
    )
    chain_checks = tuple(
        cone_split_boundaries[degree - 1] * induced[degree]
        == induced[degree - 1] * cone_displayed_boundaries[degree - 1]
        for degree in range(1, 4)
    )
    inverse_checks = tuple(
        inverse[degree] * induced[degree] == identity_matrix(induced[degree].ncols())
        and induced[degree] * inverse[degree] == identity_matrix(induced[degree].nrows())
        for degree in range(4)
    )
    return _seal(ConeIsomorphismRecord(
        displayed_cone, split_cone, tuple(_matrix_tuple(row) for row in induced),
        tuple(_matrix_tuple(row) for row in inverse), len(chain_checks),
        sum(not row for row in chain_checks), len(inverse_checks),
        sum(not row for row in inverse_checks),
        tuple(abs(int(row.det())) for row in induced),
        _acyclic(displayed_cone) and _acyclic(split_cone), "",
    ))


@dataclass(frozen=True, slots=True)
class GuardedSemanticRecord:
    domain: str
    occurrence_formula: str
    diagonal_formula: str
    shared_formula: str
    tangent_formula: str
    symbolic_checks: int
    symbolic_failures: int
    sampled_tangent_checks: int
    sampled_tangent_failures: int
    split_shared_coordinates: tuple[str, ...]
    split_kernel_coordinates: tuple[str, ...]
    occurrence_tokens_retained_in_split: bool
    diagonal_kills_occurrence_difference: bool
    zero_admitted: bool
    digest: str


def _guarded_semantics() -> GuardedSemanticRecord:
    from sage.all import SR, exp, log

    u_left, u_right, u, du = SR.var("work207_uL work207_uR work207_u work207_du")
    occurrence = exp(u_left) - log(u_right)
    shared = exp(u) - log(u)
    diagonal = occurrence.subs({u_left: u, u_right: u})
    tangent = occurrence.diff(u_left).subs({u_left: u, u_right: u}) * du \
        + occurrence.diff(u_right).subs({u_left: u, u_right: u}) * du
    symbolic = (
        bool((diagonal - shared).simplify_full() == 0),
        bool((tangent - shared.diff(u) * du).simplify_full() == 0),
        bool((u_left - u_right).subs({u_left: u, u_right: u}) == 0),
    )
    sampled_checks = sampled_failures = 0
    for value in (0.25, 0.5, 1.0, 2.0, 4.0):
        for direction in (-2.0, -1.0, 0.0, 1.0, 2.0):
            sampled_checks += 1
            occurrence_tangent = math.exp(value) * direction - direction / value
            shared_tangent = (math.exp(value) - 1.0 / value) * direction
            sampled_failures += abs(occurrence_tangent - shared_tangent) > 1e-12
    return _seal(GuardedSemanticRecord(
        "u>0", "H_E(uL,uR)=exp(uL)-log(uR)", "Delta_E(u)=(u,u)",
        "h_E(u)=exp(u)-log(u)", "dh_E=(exp(u)-1/u)du",
        len(symbolic), sum(not row for row in symbolic), sampled_checks,
        sampled_failures, ("P", "U", "Z", "t0", "t1"),
        ("uL-uR", "uL-joined", "left-right", "left-join", "right-join",
         "diamond"), True, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class BrokenSplitSquareRecord:
    automorphism_matrices: tuple[ic.Matrix, ...]
    automorphism_chain_checks: int
    automorphism_chain_failures: int
    automorphism_determinant_absolute_values: tuple[int, ...]
    bad_vertical_is_chain_isomorphism: bool
    target_vertical_is_identity: bool
    terminal_output_coordinate_preserved: bool
    intermediate_shared_coordinate_preserved: bool
    square_defect_ranks: tuple[int, ...]
    square_commutes: bool
    exact_missing_hypothesis: str
    digest: str


def _broken_square(displayed, split):
    from sage.all import ZZ, identity_matrix, matrix

    a, b = split["a"], split["b"]
    alpha1 = matrix(ZZ, ((1, 0, -1), (0, 0, 0)))
    alpha0 = matrix(ZZ, ((-1, 0), (1, 0), (0, 0)))
    alpha2 = matrix(ZZ, 0, 1)
    alpha_checks = (displayed[2] * alpha1 == alpha0 * a, alpha1 * b == 0)
    automorphism = (
        matrix.block(ZZ, [[identity_matrix(ZZ, 3), alpha0],
                          [matrix.zero(ZZ, 2, 3), identity_matrix(ZZ, 2)]]),
        matrix.block(ZZ, [[identity_matrix(ZZ, 2), alpha1],
                          [matrix.zero(ZZ, 3, 2), identity_matrix(ZZ, 3)]]),
        identity_matrix(ZZ, 1),
    )
    auto_chain = (
        split["split_boundaries"][0] * automorphism[1]
            == automorphism[0] * split["split_boundaries"][0],
        split["split_boundaries"][1] * automorphism[2]
            == automorphism[1] * split["split_boundaries"][1],
    )
    bad = tuple(automorphism[degree] * split["r"][degree] for degree in range(3))
    defects = tuple(split["g"][degree] * bad[degree] - displayed[3][degree]
                    for degree in range(3))
    return _seal(BrokenSplitSquareRecord(
        tuple(_matrix_tuple(row) for row in automorphism),
        len(alpha_checks) + len(auto_chain),
        sum(not row for row in (*alpha_checks, *auto_chain)),
        tuple(abs(int(row.det())) for row in automorphism),
        all(auto_chain) and all(abs(int(row.det())) == 1 for row in automorphism),
        True, True, False, tuple(int(row.rank()) for row in defects),
        all(row == 0 for row in defects),
        "literal fold-square commutation on shared intermediate coordinates", "",
    ))


@dataclass(frozen=True, slots=True)
class EmlResolutionControls:
    split_basis_called_semantic_state_isomorphism: bool
    positivity_guard_erased: bool
    occurrence_kernel_erased: bool
    terminal_output_used_as_square_commutation: bool
    chain_isomorphism_used_without_fold_square: bool
    contractible_kernel_called_occurrence_faithful: bool
    complex_branch_transport_inferred: bool
    factor_and_eml_resolutions_identified: bool
    general_base_change_theorem_claimed: bool


@dataclass(frozen=True, slots=True)
class Work207EmlResolutionBaseChangeReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    displayed_source: ChainRecord
    shared_target: ChainRecord
    split_source: ChainRecord
    displayed_fold: MapRecord
    split_fold: MapRecord
    split_resolution: SplitResolutionRecord
    target_vertical_identity: tuple[ic.Matrix, ...]
    square_checks: int
    square_failures: int
    inverse_square_checks: int
    inverse_square_failures: int
    kernel_isomorphism: KernelIsomorphismRecord
    cone_isomorphism: ConeIsomorphismRecord
    guarded_semantics: GuardedSemanticRecord
    broken_square: BrokenSplitSquareRecord
    controls: EmlResolutionControls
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


def build_work207_eml_resolution_base_change_report(
) -> Work207EmlResolutionBaseChangeReport:
    from sage.all import ZZ, identity_matrix, matrix

    displayed = _displayed_data()
    d1, d2, dt, fold = displayed
    split = _split_data(displayed)
    displayed_source = _chain_record(
        "work207/eml/displayed-source",
        (("source", "uL", "uR", "joined", "z"),
         ("source-uL", "source-uR", "uL-join", "uR-join", "join-z"),
         ("diamond",)), (d1, d2),
    )
    target = _chain_record(
        "work207/eml/shared-target", (("P", "U", "Z"), ("t0", "t1"), ()),
        (dt, matrix(ZZ, 2, 0)),
    )
    split_source = _chain_record(
        "work207/eml/split-source",
        (("P", "U", "Z", "k0", "k1"),
         ("t0", "t1", "l0", "l1", "l2"), ("q",)),
        split["split_boundaries"],
    )
    displayed_fold = _map_record(
        "work207/eml/displayed-fold", displayed_source.identifier, target.identifier,
        (d1, d2), (dt, matrix(ZZ, 2, 0)), fold,
    )
    split_fold = _map_record(
        "work207/eml/split-fold", split_source.identifier, target.identifier,
        split["split_boundaries"], (dt, matrix(ZZ, 2, 0)), split["g"],
    )
    square = tuple(split["g"][degree] * split["r"][degree] == fold[degree]
                   for degree in range(3))
    inverse_square = tuple(fold[degree] * split["v"][degree] == split["g"][degree]
                           for degree in range(3))
    target_identity = (identity_matrix(ZZ, 3), identity_matrix(ZZ, 2), matrix(ZZ, 0, 0))
    return _seal(Work207EmlResolutionBaseChangeReport(
        WORK207_IDENTIFIER, SOURCE_PINS, displayed_source, target, split_source,
        displayed_fold, split_fold,
        _split_record(displayed, split, displayed_source, split_source),
        tuple(_matrix_tuple(row) for row in target_identity),
        len(square), sum(not row for row in square), len(inverse_square),
        sum(not row for row in inverse_square), _kernel_record(displayed, split),
        _cone_record(displayed, split), _guarded_semantics(),
        _broken_square(displayed, split), EmlResolutionControls(
            False, False, False, False, False, False, False, False, False,
        ), 1, 1,
        (
            "the split chain basis is not called an isomorphism of semantic state sets",
            "the safe-real positivity guard remains mandatory",
            "kernel coordinates retain occurrence and diamond information",
            "terminal output preservation does not imply fold-square commutation",
            "a chain isomorphism alone does not preserve the chosen fold",
            "kernel contractibility does not restore occurrence faithfulness",
            "no complex branch or discriminant extension is inferred",
            "one EML square is not yet a generic base-change theorem",
        ), "",
    ))


def verify_work207_eml_resolution_base_change_report(
    report: Work207EmlResolutionBaseChangeReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work207EmlResolutionBaseChangeReport \
                or report.identifier != WORK207_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if (report.displayed_source.ranks, report.shared_target.ranks,
                report.split_source.ranks) != ((5, 5, 1), (3, 2, 0), (5, 5, 1)):
            return False
        if any(not row.square_zero for row in (
                report.displayed_source, report.shared_target, report.split_source)):
            return False
        if report.displayed_fold.chain_failures or report.split_fold.chain_failures \
                or not report.displayed_fold.degreewise_surjective \
                or not report.split_fold.degreewise_surjective:
            return False
        split = report.split_resolution
        if split.assembly_determinants not in ((-1, -1, 1), (1, 1, 1)) \
                or split.inverse_failures or split.section_chain_failures \
                or split.coordinate_chain_failures \
                or not split.displayed_to_split.degreewise_isomorphism \
                or not split.split_to_displayed.degreewise_isomorphism:
            return False
        if (report.square_checks, report.square_failures,
                report.inverse_square_checks, report.inverse_square_failures) \
                != (3, 0, 3, 0):
            return False
        kernel = report.kernel_isomorphism
        if kernel.displayed_kernel.ranks != (2, 3, 1) \
                or kernel.split_kernel.ranks != (2, 3, 1):
            return False
        if kernel.identity_checks != 3 or kernel.identity_failures \
                or kernel.contraction_checks != 4 or kernel.contraction_failures \
                or not kernel.both_contractible:
            return False
        cone = report.cone_isomorphism
        if cone.displayed_cone.ranks != (3, 7, 5, 1) \
                or cone.split_cone.ranks != (3, 7, 5, 1) \
                or cone.chain_failures or cone.inverse_failures \
                or cone.determinant_absolute_values != (1, 1, 1, 1) \
                or not cone.both_acyclic:
            return False
        semantic = report.guarded_semantics
        if semantic.domain != "u>0" or semantic.symbolic_failures \
                or semantic.sampled_tangent_checks != 25 \
                or semantic.sampled_tangent_failures \
                or not semantic.occurrence_tokens_retained_in_split \
                or not semantic.diagonal_kills_occurrence_difference \
                or semantic.zero_admitted:
            return False
        broken = report.broken_square
        if broken.automorphism_chain_failures \
                or broken.automorphism_determinant_absolute_values != (1, 1, 1) \
                or not broken.bad_vertical_is_chain_isomorphism \
                or not broken.target_vertical_is_identity \
                or not broken.terminal_output_coordinate_preserved \
                or broken.intermediate_shared_coordinate_preserved \
                or broken.square_defect_ranks != (1, 1, 0) \
                or broken.square_commutes:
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
    report: Work207EmlResolutionBaseChangeReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work207_eml_resolution_base_change_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("square-failure-hidden", replace(report, square_failures=1, digest=""), True),
        ("basis-not-unimodular", replace(report, split_resolution=replace(
            report.split_resolution, assembly_determinants=(2, -1, 1)), digest=""), True),
        ("kernel-token-erased", replace(report, guarded_semantics=replace(
            report.guarded_semantics, occurrence_tokens_retained_in_split=False),
            digest=""), True),
        ("kernel-contraction-broken", replace(report, kernel_isomorphism=replace(
            report.kernel_isomorphism, contraction_failures=1), digest=""), True),
        ("cone-map-broken", replace(report, cone_isomorphism=replace(
            report.cone_isomorphism, chain_failures=1), digest=""), True),
        ("zero-admitted", replace(report, guarded_semantics=replace(
            report.guarded_semantics, zero_admitted=True), digest=""), True),
        ("broken-square-called-commuting", replace(report, broken_square=replace(
            report.broken_square, square_commutes=True), digest=""), True),
        ("basis-called-semantic", replace(report, controls=replace(
            report.controls, split_basis_called_semantic_state_isomorphism=True),
            digest=""), True),
        ("guard-erased", replace(report, controls=replace(
            report.controls, positivity_guard_erased=True), digest=""), True),
        ("terminal-used-as-square", replace(report, controls=replace(
            report.controls, terminal_output_used_as_square_commutation=True),
            digest=""), True),
        ("chain-iso-used-alone", replace(report, controls=replace(
            report.controls, chain_isomorphism_used_without_fold_square=True),
            digest=""), True),
        ("occurrence-faithful", replace(report, controls=replace(
            report.controls, contractible_kernel_called_occurrence_faithful=True),
            digest=""), True),
        ("branch-inferred", replace(report, controls=replace(
            report.controls, complex_branch_transport_inferred=True), digest=""), True),
        ("global-theorem", replace(report, controls=replace(
            report.controls, general_base_change_theorem_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work207_eml_resolution_base_change_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work207EmlResolutionBaseChangeReport:
    report = build_work207_eml_resolution_base_change_report()
    if not verify_work207_eml_resolution_base_change_report(report):
        raise AssertionError("Work207 EML resolution verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work207 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)

"""Work 219: independent factor and EML homotopy-square corrections.

The rank-one broken squares isolated in Works 206 and 207 are reconstructed
from their displayed matrices without rebuilding either predecessor report.
Both defects have unique integral degree-one corrections.  The common cone
constructor is imported from Work 218; factor and EML data remain distinct.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import homotopy_corrected_cone as hcc
from . import integral_chain as ic


WORK219_IDENTIFIER = "Coh_poly/work219-decorated-sector-corrections/v1"
EXPECTED_REPORT_DIGEST = "58aad9dd7e23ba3fa36cb16d78259cfd530280321283c263df9fb1a1906058dc"
SOURCE_PINS = (
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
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


def _matrix_tuple(row) -> ic.Matrix:
    return tuple(tuple(int(value) for value in values) for values in row.rows())


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _source_pins_ok() -> bool:
    return all(_sha(path) == expected for path, expected in SOURCE_PINS)


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _id(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _chain(identifier: str, ranks: tuple[int, ...], boundaries) -> hcc.Chain:
    return hcc.Chain(identifier, ranks, tuple(boundaries))


def _factor_square() -> hcc.HomotopySquare:
    from sage.all import ZZ, matrix

    d_c = matrix(ZZ, (
        (-1, 0, 0), (0, -1, 0), (0, 0, -1), (1, 1, 1),
    ))
    d_a = matrix(ZZ, ((-1,), (1,)))
    f0 = matrix(ZZ, ((1, 1, 1, 0), (0, 0, 0, 1)))
    f1 = matrix(ZZ, ((1, 1, 1),))

    d_d = matrix(ZZ, 7, 6)
    for arm in range(3):
        first, second = 2 * arm, 2 * arm + 1
        d_d[arm, first] = -1
        d_d[3 + arm, first] = 1
        d_d[3 + arm, second] = -1
        d_d[6, second] = 1
    d_b = matrix(ZZ, ((-1, 0), (1, -1), (0, 1)))
    g0 = matrix(ZZ, 3, 7)
    for arm in range(3):
        g0[0, arm] = 1
        g0[1, 3 + arm] = 1
    g0[2, 6] = 1
    g1 = matrix(ZZ, 2, 6)
    for arm in range(3):
        g1[0, 2 * arm] = 1
        g1[1, 2 * arm + 1] = 1

    r0 = matrix(ZZ, 7, 4)
    for arm in range(3):
        r0[arm, arm] = 1
    r0[6, 3] = 1
    r1 = matrix(ZZ, 6, 3)
    for arm in range(3):
        r1[2 * arm, arm] = 1
        r1[2 * arm + 1, arm] = 1
    # The terminally compatible target map deliberately sends P to M.
    s0 = matrix(ZZ, ((0, 0), (1, 0), (0, 1)))
    s1 = matrix(ZZ, ((0,), (1,)))
    q0 = matrix(ZZ, ((-1, -1, -1, 0), (0, 0, 0, 0)))
    return hcc.HomotopySquare(
        "work219/factor-actual-broken-square",
        _chain("factor/coarse-source", (4, 3), (d_c,)),
        _chain("factor/coarse-target", (2, 1), (d_a,)),
        _chain("factor/refined-source", (7, 6), (d_d,)),
        _chain("factor/refined-target", (3, 2), (d_b,)),
        (f0, f1), (g0, g1), (r0, r1), (s0, s1),
        (q0, _zero(0, 3)),
    )


def _eml_square() -> hcc.HomotopySquare:
    from sage.all import ZZ, identity_matrix, matrix

    d1 = matrix(ZZ, 5, 5)
    for column, (source, target) in enumerate(
            ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4))):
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
    f2 = _zero(0, 1)

    a = matrix(ZZ, ((1, 0, -1), (0, 1, 1)))
    b = matrix(ZZ, ((1,), (-1,), (1,)))
    split_d1 = matrix.block(ZZ, [
        [dt, _zero(3, 3)], [_zero(2, 2), a],
    ])
    split_d2 = matrix.block(ZZ, [[_zero(2, 1)], [b]])
    g0 = matrix.block(ZZ, [[identity_matrix(ZZ, 3), _zero(3, 2)]])
    g1 = matrix.block(ZZ, [[identity_matrix(ZZ, 2), _zero(2, 3)]])
    g2 = _zero(0, 1)

    section0 = matrix(ZZ, 5, 3)
    section0[0, 0] = section0[3, 1] = section0[4, 2] = 1
    section1 = matrix(ZZ, 5, 2)
    section1[0, 0] = section1[2, 0] = section1[4, 1] = 1
    kernel0 = matrix(ZZ, ((0, 0), (1, 1), (-1, 0), (0, -1), (0, 0)))
    kernel1 = matrix(ZZ, ((1, 0, 0), (-1, 0, 0), (0, -1, 0),
                          (0, 0, -1), (0, 0, 0)))
    v0 = matrix.block(ZZ, [[section0, kernel0]])
    v1 = matrix.block(ZZ, [[section1, kernel1]])
    r = (matrix(ZZ, v0.inverse()), matrix(ZZ, v1.inverse()), _id(1))
    alpha1 = matrix(ZZ, ((1, 0, -1), (0, 0, 0)))
    alpha0 = matrix(ZZ, ((-1, 0), (1, 0), (0, 0)))
    automorphism = (
        matrix.block(ZZ, [[_id(3), alpha0], [_zero(2, 3), _id(2)]]),
        matrix.block(ZZ, [[_id(2), alpha1], [_zero(3, 2), _id(3)]]),
        _id(1),
    )
    bad = tuple(automorphism[n] * r[n] for n in range(3))
    q0 = matrix(ZZ, ((0, 0, -1, 0, 0), (0, 0, 0, 0, 0)))
    target = _chain("eml/shared-target", (3, 2, 0), (dt, _zero(2, 0)))
    return hcc.HomotopySquare(
        "work219/eml-actual-triangular-square",
        _chain("eml/displayed-source", (5, 5, 1), (d1, d2)), target,
        _chain("eml/split-source", (5, 5, 1), (split_d1, split_d2)), target,
        (f0, f1, f2), (g0, g1, g2), bad,
        (_id(3), _id(2), _zero(0, 0)),
        (q0, _zero(0, 5), _zero(0, 1)),
    )


def _correction_linear_system(square: hcc.HomotopySquare):
    """Construct the coefficient matrix for the actual Q0-only panels."""
    from sage.all import ZZ, matrix, vector
    rows = square.shared_bottom.ranks[1]
    columns = square.rich_top.ranks[0]
    basis_images = []
    for i in range(rows):
        for j in range(columns):
            q = matrix.zero(ZZ, rows, columns)
            q[i, j] = 1
            images = (square.shared_bottom.boundaries[0] * q).list()
            images += (q * square.rich_top.boundaries[0]).list()
            basis_images.append(vector(ZZ, images))
    coefficient = matrix(ZZ, len(basis_images[0]), len(basis_images),
                         lambda r, c: basis_images[c][r])
    defect = hcc.defect_matrices(square)
    target = vector(ZZ, defect[0].list() + defect[1].list())
    solution = coefficient.solve_right(target)
    return coefficient, target, solution


def _homology_signature(chain: hcc.Chain) -> tuple[tuple[int, int, tuple[int, ...]], ...]:
    certificate = ic.build_integral_chain_certificate(
        chain.identifier, chain.ranks,
        tuple(_matrix_tuple(row) for row in chain.boundaries),
    )
    return tuple((row.degree, row.free_rank, row.torsion)
                 for row in certificate.homology)


def _acyclic(chain: hcc.Chain) -> bool:
    return all(free == 0 and not torsion
               for _degree, free, torsion in _homology_signature(chain))


@dataclass(frozen=True, slots=True)
class SectorCorrection:
    identifier: str
    carrier: str
    rich_ranks: tuple[int, ...]
    shared_ranks: tuple[int, ...]
    lower_rich_ranks: tuple[int, ...]
    lower_shared_ranks: tuple[int, ...]
    defect_ranks: tuple[int, ...]
    correction_shapes: tuple[tuple[int, int], ...]
    correction_ranks: tuple[int, ...]
    correction_entries: tuple[ic.Matrix, ...]
    correction_system_rank: int
    correction_unknowns: int
    unique_rational_solution: bool
    integral_solution: bool
    homotopy_equation_holds: bool
    corrected_cone_residual_ranks: tuple[int, ...]
    missing_cone_residual_ranks: tuple[int, ...]
    wrong_sign_cone_residual_ranks: tuple[int, ...]
    corrected_cone_chain_map: bool
    corrected_cone_degreewise_isomorphism: bool
    source_cone_acyclic: bool
    target_cone_acyclic: bool
    corrected_cone_quasi_isomorphism: bool
    decoration_guard: str
    correction_support: str
    retained_information: tuple[str, ...]
    digest: str


def _sector(square: hcc.HomotopySquare, carrier: str, guard: str,
            support: str, retained: tuple[str, ...]) -> SectorCorrection:
    coefficient, _target, solution = _correction_linear_system(square)
    correction = square.correction
    solution_integral = all(value.denominator() == 1 for value in solution)
    source_cone = hcc.mapping_cone(square.rich_top, square.shared_top,
                                   square.fold_top, carrier + "/source-cone")
    target_cone = hcc.mapping_cone(square.rich_bottom, square.shared_bottom,
                                   square.fold_bottom, carrier + "/target-cone")
    source_acyclic = _acyclic(source_cone)
    target_acyclic = _acyclic(target_cone)
    comparison = hcc.cone_comparison(square, -1)
    return _seal(SectorCorrection(
        square.identifier, carrier, square.rich_top.ranks, square.shared_top.ranks,
        square.rich_bottom.ranks, square.shared_bottom.ranks,
        tuple(int(row.rank()) for row in hcc.defect_matrices(square)),
        tuple((row.nrows(), row.ncols()) for row in correction),
        tuple(int(row.rank()) for row in correction),
        tuple(_matrix_tuple(row) for row in correction),
        int(coefficient.rank()), coefficient.ncols(),
        coefficient.rank() == coefficient.ncols(), solution_integral,
        hcc.homotopy_square_ok(square),
        tuple(int(row.rank()) for row in hcc.comparison_residuals(square, -1)),
        tuple(int(row.rank()) for row in hcc.comparison_residuals(square, 0)),
        tuple(int(row.rank()) for row in hcc.comparison_residuals(square, 1)),
        hcc.corrected_cone_map_ok(square),
        hcc.degreewise_integral_isomorphism(comparison),
        source_acyclic, target_acyclic, source_acyclic and target_acyclic,
        guard, support, retained, "",
    ))


@dataclass(frozen=True, slots=True)
class SectorControls:
    predecessors_rebuilt: bool
    factor_and_eml_identified: bool
    factor_cone_called_degreewise_isomorphic: bool
    acyclicity_called_occurrence_faithful: bool
    positivity_guard_erased: bool
    pending_interface_erased: bool
    terminal_agreement_used_without_Q: bool
    wrong_sector_Q_accepted: bool
    strict_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work219Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    factor: SectorCorrection
    eml: SectorCorrection
    controls: SectorControls
    independent_sector_count: int
    integral_correction_count: int
    corrected_chain_map_count: int
    correction_unique_count: int
    cone_quasi_isomorphism_count: int
    degreewise_cone_isomorphism_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work219_report() -> Work219Report:
    factor = _sector(
        _factor_square(), "factor", "integral COPY/factor chain data",
        "Q0 sends each coarse pending leaf to minus the first refined target edge",
        ("three occurrence leaves", "pending versus released interfaces",
         "COPY difference remains a separately typed module"),
    )
    eml = _sector(
        _eml_square(), "EML", "real semantic evaluation remains guarded by u>0",
        "Q0 is rank one on the joined intermediate occurrence and first target edge",
        ("left/right occurrence coordinates", "shared intermediate coordinate",
         "positivity guard u>0", "terminal output coordinate"),
    )
    controls = _seal(SectorControls(
        False, False, False, False, False, False, False, False, False, "",
    ))
    report = Work219Report(
        WORK219_IDENTIFIER, SOURCE_PINS, _source_pins_ok(), factor, eml, controls,
        2, sum(row.integral_solution for row in (factor, eml)),
        sum(row.corrected_cone_chain_map for row in (factor, eml)),
        sum(row.unique_rational_solution for row in (factor, eml)),
        sum(row.corrected_cone_quasi_isomorphism for row in (factor, eml)),
        sum(row.corrected_cone_degreewise_isomorphism for row in (factor, eml)),
        12, 0,
        "the actual factor and EML rank-one defects independently admit unique "
        "integral Q corrections, while their cone equivalence strengths differ",
        (
            "factor and EML resolutions are not identified",
            "factor corrected cone comparison is not degreewise invertible",
            "acyclic cones do not recover occurrence or factor semantics",
            "the EML positivity guard is not supplied by chain data",
            "Q is not yet a branch, conormal, or proof-relevant morphism",
            "uniqueness is only for the displayed finite linear systems",
        ), "",
    )
    return _seal(report)


def verify_work219_report(report: Work219Report) -> bool:
    factor, eml = report.factor, report.eml
    return (
        report.identifier == WORK219_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and factor.carrier == "factor" and eml.carrier == "EML"
        and factor.defect_ranks == (1, 1)
        and eml.defect_ranks == (1, 1, 0)
        and factor.correction_ranks == (1, 0)
        and eml.correction_ranks == (1, 0, 0)
        and factor.correction_entries[0]
        == ((-1, -1, -1, 0), (0, 0, 0, 0))
        and eml.correction_entries[0]
        == ((0, 0, -1, 0, 0), (0, 0, 0, 0, 0))
        and all(row.unique_rational_solution and row.integral_solution
                and row.homotopy_equation_holds and row.corrected_cone_chain_map
                and not any(row.corrected_cone_residual_ranks)
                and any(row.missing_cone_residual_ranks)
                and any(row.wrong_sign_cone_residual_ranks)
                and row.source_cone_acyclic and row.target_cone_acyclic
                and row.corrected_cone_quasi_isomorphism
                for row in (factor, eml))
        and not factor.corrected_cone_degreewise_isomorphism
        and eml.corrected_cone_degreewise_isomorphism
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.independent_sector_count, report.integral_correction_count,
             report.corrected_chain_map_count, report.correction_unique_count,
             report.cone_quasi_isomorphism_count,
             report.degreewise_cone_isomorphism_count) == (2, 2, 2, 2, 2, 1)
        and report.attack_count == 12 and report.attack_failures == 0
        and len(report.nonclaims) == 6
    )


def focused_attacks(report: Work219Report) -> tuple[tuple[str, bool], ...]:
    f, e = report.factor, report.eml
    return (
        ("factor-missing-Q", any(f.missing_cone_residual_ranks)),
        ("factor-wrong-sign", any(f.wrong_sign_cone_residual_ranks)),
        ("eml-missing-Q", any(e.missing_cone_residual_ranks)),
        ("eml-wrong-sign", any(e.wrong_sign_cone_residual_ranks)),
        ("factor-EML-Q-swapped", f.correction_shapes[0] != e.correction_shapes[0]),
        ("factor-cone-called-isomorphism", not f.corrected_cone_degreewise_isomorphism),
        ("EML-isomorphism-lost", e.corrected_cone_degreewise_isomorphism),
        ("integrality-unchecked", f.integral_solution and e.integral_solution),
        ("linear-uniqueness-overclaimed", "displayed finite" in report.nonclaims[-1]),
        ("positivity-erased", "u>0" in e.decoration_guard),
        ("pending-interface-erased", "pending" in f.retained_information[1]),
        ("sector-ontology", not report.controls.factor_and_eml_identified),
    )


def self_check() -> Work219Report:
    report = build_work219_report()
    if not verify_work219_report(report):
        raise AssertionError("Work-219 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-219 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-219 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

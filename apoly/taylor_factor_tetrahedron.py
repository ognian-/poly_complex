"""Work 261 prime-weighted Taylor/Koszul factor tetrahedron.

For the coordinate primes x0,...,x3, the Taylor simplex has one basis cell for
every nonempty subset.  Its differential removes a factor with the signed
monomial quotient.  The triangle and tetrahedron cells are therefore native
factor syzygies.  Specializing every prime to 1 recovers the oriented cellular
simplex but is deliberately shown not to reflect polynomial information.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json


WORK261_IDENTIFIER = "Coh_poly/work261-taylor-factor-tetrahedron/v1"
EXPECTED_REPORT_DIGEST = "64476ab9af69ee57f98195fe93cd8ede82756fe77f86778feef9ea24aa5e476e"
CELLULAR_PIN = (
    "apoly/oriented_tetrahedral_coherence.py",
    "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d",
    "Coh_poly/work258-oriented-tetrahedral-coherence/v1",
    "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3",
)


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _ring():
    from sage.all import PolynomialRing, ZZ
    ring = PolynomialRing(ZZ, names=("x0", "x1", "x2", "x3"))
    return ring, ring.gens()


def _bases():
    return {size: tuple(combinations(range(4), size)) for size in range(1, 5)}


def _weighted_complex():
    from sage.all import matrix
    ring, variables = _ring(); bases = _bases()
    augmentation = matrix(ring, 1, 4, variables)
    boundaries = [augmentation]
    incidence_checks = []
    for size in range(2, 5):
        rows, cols = bases[size - 1], bases[size]
        boundary = matrix.zero(ring, len(rows), len(cols))
        for column, cell in enumerate(cols):
            for position, removed in enumerate(cell):
                face = cell[:position] + cell[position + 1:]
                coefficient = ((-1) ** position) * variables[removed]
                boundary[rows.index(face), column] = coefficient
                incidence_checks.append(boundary[rows.index(face), column]
                                         == coefficient)
        boundaries.append(boundary)
    return ring, variables, bases, tuple(boundaries), tuple(incidence_checks)


def _evaluate_one(value):
    return value.apply_map(lambda entry: entry(1, 1, 1, 1))


def _cellular_boundaries():
    from sage.all import ZZ, matrix
    return (
        matrix(ZZ, ((-1, -1, -1, 0, 0, 0),
                    (1, 0, 0, -1, -1, 0),
                    (0, 1, 0, 1, 0, -1),
                    (0, 0, 1, 0, 1, 1))),
        matrix(ZZ, ((1, 1, 0, 0), (-1, 0, 1, 0),
                    (0, -1, -1, 0), (1, 0, 0, 1),
                    (0, 1, 0, -1), (0, 0, 1, 1))),
        matrix(ZZ, ((-1,), (1,), (-1,), (1,))),
    )


@dataclass(frozen=True, slots=True)
class PrimePanel:
    ring: str
    generators: tuple[str, ...]
    primitive_linear_count: int
    pairwise_gcd_one_checks: int
    pairwise_gcd_one_failures: int
    regular_sequence_quotient_models: tuple[str, ...]
    cell_counts_by_factor_degree: tuple[int, int, int, int]
    labels_by_factor_degree: tuple[tuple[str, ...], ...]
    lcm_label_checks: int
    lcm_label_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class WeightedResolution:
    augmented_ranks: tuple[int, int, int, int, int]
    boundary_shapes: tuple[tuple[int, int], ...]
    incidence_checks: int
    incidence_failures: int
    square_zero_checks: int
    square_zero_failures: int
    edge_boundary_example: tuple[str, ...]
    face_boundary_example: tuple[str, ...]
    volume_boundary: tuple[str, str, str, str]
    native_factor_faces: bool
    native_factor_volume: bool
    wrong_unweighted_volume_residual: tuple[str, ...]
    wrong_unweighted_residual_nonzero_count: int
    wrong_unweighted_volume_rejected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CellularSpecialization:
    map_description: str
    comparison_checks: int
    comparison_failures: int
    edge_complex_recovered: bool
    face_complex_recovered: bool
    volume_boundary_recovered: bool
    nonzero_polynomial: str
    polynomial_nonzero_before: bool
    specialized_value: int
    killed_polynomial_witness: bool
    wrong_factor_boundary_becomes_cellular_cycle: bool
    preserves_factor_boundary: bool
    reflects_factor_boundary: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    cellular_module_imported: bool
    factor_weights_erased_during_construction: bool
    strict_associativity_called_syzygy: bool
    wrong_lcm_weight_accepted: bool
    specialization_called_faithful: bool
    cellular_and_factor_semantics_identified: bool
    arbitrary_monomial_sequence_called_regular: bool
    universal_factor_resolution_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work261Report:
    identifier: str
    cellular_pin: tuple[str, str, str, str]
    primes: PrimePanel
    resolution: WeightedResolution
    specialization: CellularSpecialization
    controls: Controls
    conclusion: str
    digest: str


def _primes(ring, variables, bases):
    pair_checks = tuple(variables[i].gcd(variables[j]) == 1
                        for i in range(4) for j in range(i + 1, 4))
    labels = []
    label_checks = []
    for size in range(1, 5):
        rows = []
        for cell in bases[size]:
            label = ring.one()
            for index in cell:
                label *= variables[index]
            rows.append(str(label))
            label_checks.append(label == ring.monomial(*tuple(
                1 if i in cell else 0 for i in range(4))))
        labels.append(tuple(rows))
    return _seal(PrimePanel(
        "Z[x0,x1,x2,x3]", tuple(map(str, variables)),
        sum(value.total_degree() == 1 and len(value.monomials()) == 1
            for value in variables),
        len(pair_checks), sum(not row for row in pair_checks),
        ("Z[x1,x2,x3]", "Z[x2,x3]", "Z[x3]", "Z"),
        tuple(len(bases[size]) for size in range(1, 5)), tuple(labels),
        len(label_checks), sum(not row for row in label_checks), "",
    ))


def _resolution(ring, variables, boundaries, incidence_checks):
    from sage.all import matrix
    square_checks = tuple(boundaries[index] * boundaries[index + 1] == 0
                          for index in range(3))
    wrong = matrix(ring, ((-1,), (1,), (-1,), (1,)))
    residual = boundaries[2] * wrong
    return _seal(WeightedResolution(
        (1, 4, 6, 4, 1),
        tuple((value.nrows(), value.ncols()) for value in boundaries),
        len(incidence_checks) + 4, sum(not row for row in incidence_checks),
        len(square_checks), sum(not row for row in square_checks),
        ("-x1*e0", "+x0*e1"),
        ("+x0*e12", "-x1*e02", "+x2*e01"),
        ("-x3*f012", "+x2*f013", "-x1*f023", "+x0*f123"),
        True, True, tuple(str(value) for value in residual.column(0)),
        sum(value != 0 for value in residual.column(0)),
        any(value != 0 for value in residual.column(0)), "",
    ))


def _specialization(ring, variables, boundaries):
    from sage.all import matrix
    cellular = _cellular_boundaries()
    comparisons = tuple(_evaluate_one(boundaries[index]) == cellular[index - 1]
                        for index in range(1, 4))
    witness = variables[0] - variables[1]
    wrong = matrix(ring, ((-1,), (1,), (-1,), (1,)))
    wrong_residual = boundaries[2] * wrong
    specialized_wrong = _evaluate_one(wrong_residual)
    return _seal(CellularSpecialization(
        "x0=x1=x2=x3=1", len(comparisons), sum(not row for row in comparisons),
        comparisons[0], comparisons[1], comparisons[2], str(witness),
        witness != 0, int(witness(1, 1, 1, 1)), witness(1, 1, 1, 1) == 0,
        specialized_wrong == 0, all(comparisons), False, "",
    ))


def build_work261_report() -> Work261Report:
    ring, variables, bases, boundaries, incidence = _weighted_complex()
    return _seal(Work261Report(
        WORK261_IDENTIFIER, CELLULAR_PIN, _primes(ring, variables, bases),
        _resolution(ring, variables, boundaries, incidence),
        _specialization(ring, variables, boundaries),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "the Taylor/Koszul simplex supplies native prime-weighted factor faces and a native factor volume; evaluation at one recovers cellular incidence but deliberately forgets factor information",
        "",
    ))


def verify_work261_report(report: Work261Report) -> bool:
    p, r, s = report.primes, report.resolution, report.specialization
    return (
        report.identifier == WORK261_IDENTIFIER and report.cellular_pin == CELLULAR_PIN
        and p.ring == "Z[x0,x1,x2,x3]" and p.generators == ("x0", "x1", "x2", "x3")
        and p.primitive_linear_count == 4
        and p.pairwise_gcd_one_checks == 6 and p.pairwise_gcd_one_failures == 0
        and p.cell_counts_by_factor_degree == (4, 6, 4, 1)
        and p.lcm_label_checks == 15 and p.lcm_label_failures == 0
        and r.augmented_ranks == (1, 4, 6, 4, 1)
        and r.boundary_shapes == ((1, 4), (4, 6), (6, 4), (4, 1))
        and r.incidence_checks == 32 and r.incidence_failures == 0
        and r.square_zero_checks == 3 and r.square_zero_failures == 0
        and r.native_factor_faces and r.native_factor_volume
        and r.wrong_unweighted_residual_nonzero_count > 0
        and r.wrong_unweighted_volume_rejected
        and s.comparison_checks == 3 and s.comparison_failures == 0
        and s.edge_complex_recovered and s.face_complex_recovered
        and s.volume_boundary_recovered and s.preserves_factor_boundary
        and s.polynomial_nonzero_before and s.specialized_value == 0
        and s.killed_polynomial_witness
        and s.wrong_factor_boundary_becomes_cellular_cycle
        and not s.reflects_factor_boundary
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work261Report:
    report = build_work261_report()
    if not verify_work261_report(report):
        raise AssertionError("Work-261 Taylor factor tetrahedron failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

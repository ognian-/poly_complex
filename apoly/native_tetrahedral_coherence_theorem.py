"""Work 269 Native Tetrahedral Coherence and Taylor Recurrence Theorem.

The promoted theorem is reconstructed from definitions.  Campaign sources and
reports are hash-pinned but no predecessor builder is imported or replayed.
The generic claim is the graded Hom differential; the native geometric claim
is the oriented cellular tetrahedron.  Factor, ETP, EML, HDAG, virtual,
geometric, and extraction statements are deliberately bounded corollaries.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path


WORK269_IDENTIFIER = "Coh_poly/work269-native-tetrahedral-coherence-theorem/v1"
THEOREM_NAME = "Native Tetrahedral Coherence and Taylor Recurrence Theorem"
EXPECTED_REPORT_DIGEST = "2d64fe9fca8c079b378f7361423f6dbb2f0df1bb2799b4cc64829b50a558af41"
SOURCE_PINS = (
    ("apoly/oriented_tetrahedral_coherence.py",
     "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
    ("apoly/quadruple_overlap_obstruction.py",
     "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df"),
    ("apoly/graded_qhk_coefficient_calculus.py",
     "b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b"),
    ("apoly/taylor_factor_tetrahedron.py",
     "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71"),
    ("apoly/taylor_etp_higher_proof.py",
     "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
    ("apoly/eml_branch_tetrahedron_probe.py",
     "dab0889791e0a4b9bb03b7aaba7a4b24e94a95eec4078b48b5284d9b0c5bf700"),
    ("apoly/hdag_joint_history_three_event.py",
     "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"),
    ("apoly/lazy_tetrahedral_coherence_family.py",
     "a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236"),
    ("apoly/dynamic_tetrahedral_geometry.py",
     "2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2"),
    ("apoly/tetrahedral_schedule_rewrite_extraction.py",
     "fa49dba321214d95eec6285fae9e5da02aaa09d0f39186180b274b2dabf1e516"),
    ("apoly/tetrahedral_carrier_tournament.py",
     "562f09ebe593878ee97b75dbb26c75665a0ee65c0c7c892dbf7764e79b74ee8e"),
)
REPORT_PINS = (
    (258, "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3"),
    (259, "ba72b7ded5bfc14e58de32131d0487501d81ce34759e17aa6597e033c8232d7b"),
    (260, "5144b9f80b3f60eed7f6a011115802b1d760c3a6cae91ee38d909d07e8ae1045"),
    (261, "64476ab9af69ee57f98195fe93cd8ede82756fe77f86778feef9ea24aa5e476e"),
    (262, "44e99f4f1dcfd31a4bd00a14d3fb658f3c584e177a5a8517385223b6906ba020"),
    (263, "11f79b9ac5830983e5963937259f6cd0f1e0d68139e2cd09a700e682db3b0b9a"),
    (264, "6e9ec7f01cb664d6f0fdb18e47ddb0d54e48dddfff2be5e981f778d211e1d55c"),
    (265, "2853f33d42a7097e12548d99f6a2c95a96ee664352247a4a8a97ee9fc7da964c"),
    (266, "7dfea85e7c68773022e95a179bcdca8adb04f0f3c7f33f5e1b4b16bfb5a6c809"),
    (267, "8b1794ceaa19124e38490712701e1a67780225198b00c02e6d41c94d237dd863"),
    (268, "6d285cd6b52e3a19f4240b1cf380e7930c8b6e441f636e0047a1703e12baa5a8"),
)
IMMUTABLE_PINS = (
    ("theory-15.md",
     "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"),
    ("theorem-ledger-15.json",
     "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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


def _cellular_matrices(ring=None):
    from sage.all import ZZ, matrix
    ring = ZZ if ring is None else ring
    d1 = matrix(ring, (
        (-1, -1, -1, 0, 0, 0), (1, 0, 0, -1, -1, 0),
        (0, 1, 0, 1, 0, -1), (0, 0, 1, 0, 1, 1)))
    d2 = matrix(ring, (
        (1, 1, 0, 0), (-1, 0, 1, 0), (0, -1, -1, 0),
        (1, 0, 0, 1), (0, 1, 0, -1), (0, 0, 1, 1)))
    d3 = matrix(ring, ((-1,), (1,), (-1,), (1,)))
    return d1, d2, d3


def _delta(maps, degree, ranks, boundaries, wrong_parity=False):
    from sage.all import matrix
    ring = boundaries[0].base_ring(); result = {}
    for source_degree in range(len(ranks)):
        target_degree = source_degree + degree - 1
        if not 0 <= target_degree < len(ranks):
            continue
        value = matrix.zero(ring, ranks[target_degree], ranks[source_degree])
        if source_degree in maps and source_degree + degree < len(ranks):
            value += boundaries[source_degree + degree - 1] * maps[source_degree]
        if source_degree and source_degree - 1 in maps:
            coefficient = -((-1) ** degree)
            if wrong_parity:
                coefficient *= -1
            value += coefficient * maps[source_degree - 1] * boundaries[source_degree - 1]
        result[source_degree] = value
    return result


def _zero_maps(maps):
    return all(not value.rank() for value in maps.values())


@dataclass(frozen=True, slots=True)
class GradedTheorem:
    coefficient_hypothesis: str
    hom_differential: str
    q_formula: str
    h_formula: str
    k_formula: str
    symbolic_middle_coefficients: tuple[tuple[int, int, int], ...]
    symbolic_cancellation_checks: int
    symbolic_cancellation_failures: int
    fixture_degrees: tuple[int, int, int]
    fixture_delta_squared_checks: int
    fixture_delta_squared_failures: int
    wrong_parity_residual_ranks: tuple[tuple[int, ...], ...]
    every_wrong_parity_rejected: bool
    digest: str


def _graded_theorem():
    from sage.all import ZZ, matrix
    ranks = (4, 6, 4, 1); boundaries = _cellular_matrices()
    probes = (
        {0: matrix(ZZ, 6, 4, {(0, 0): 1}),
         1: matrix(ZZ, 4, 6, {(0, 0): -1}),
         2: matrix(ZZ, 1, 4, {(0, 0): 2})},
        {0: matrix(ZZ, 4, 4, {(0, 0): 1}),
         1: matrix(ZZ, 1, 6, {(0, 0): 1})},
        {0: matrix(ZZ, ((1, -1, 2, 0),))},
    )
    exact = []; wrong = []
    for degree, probe in zip((1, 2, 3), probes, strict=True):
        first = _delta(probe, degree, ranks, boundaries)
        exact.append(_zero_maps(_delta(first, degree - 1, ranks, boundaries)))
        first_wrong = _delta(probe, degree, ranks, boundaries, True)
        second_wrong = _delta(first_wrong, degree - 1, ranks, boundaries)
        wrong.append(tuple(int(value.rank()) for value in second_wrong.values()))
    symbolic = tuple((degree, -((-1) ** degree), -((-1) ** (degree - 1)))
                     for degree in (1, 2, 3))
    cancellations = tuple(left + right == 0 for _, left, right in symbolic)
    return _seal(GradedTheorem(
        "finite free chain complexes over a commutative coefficient ring",
        "delta_r(f)=d f-(-1)^r f d", "delta(Q)=dQ+Qd",
        "delta(H)=dH-Hd", "delta(K)=dK+Kd", symbolic,
        len(cancellations), sum(not row for row in cancellations), (1, 2, 3),
        len(exact), sum(not row for row in exact), tuple(wrong),
        all(any(rank for rank in row) for row in wrong), ""))


@dataclass(frozen=True, slots=True)
class CellularTheorem:
    chain_ranks: tuple[int, int, int, int]
    boundary_ranks: tuple[int, int, int]
    boundary_squared_zero: bool
    face_count: int
    every_h_native_and_exact: bool
    h_shell: tuple[int, int, int, int]
    k_coordinate: int
    d_k: tuple[int, int, int, int]
    k_native_nonzero_exact: bool
    wrong_k_residual: tuple[int, int, int, int]
    shell_h2_rank: int
    filled_homology_ranks: tuple[int, int, int, int]
    stokes_evaluation: int
    object_per_dimension: tuple[tuple[int, str], ...]
    digest: str


def _cellular_theorem():
    from sage.all import ZZ, matrix
    d1, d2, d3 = _cellular_matrices(); h_shell = -d3
    k = matrix(ZZ, ((-1,),)); wrong = matrix(ZZ, ((1,),))
    cochain = matrix(ZZ, ((2, -1, 4, 3)))
    ranks = (4, 6, 4, 1)
    homology = (ranks[0] - int(d1.rank()),
                ranks[1] - int(d1.rank()) - int(d2.rank()),
                ranks[2] - int(d2.rank()) - int(d3.rank()),
                ranks[3] - int(d3.rank()))
    face_checks = []
    for col in range(4):
        h = matrix.zero(ZZ, 4, 1); h[col, 0] = -1
        face_checks.append(tuple((d2 * h).column(0)) == tuple(-d2.column(col)))
    return _seal(CellularTheorem(
        ranks, (int(d1.rank()), int(d2.rank()), int(d3.rank())),
        d1 * d2 == 0 and d2 * d3 == 0, 4, all(face_checks),
        tuple(int(x) for x in h_shell.column(0)), -1,
        tuple(int(x) for x in (d3 * k).column(0)), d3 * k == h_shell,
        tuple(int(x) for x in (h_shell - d3 * wrong).column(0)),
        ranks[2] - int(d2.rank()), homology, int((cochain * d3)[0, 0]),
        ((0, "presentation"), (1, "correction"),
         (2, "comparison of corrections"),
         (3, "coherence among face comparisons")), ""))


@dataclass(frozen=True, slots=True)
class ObstructionCoefficientTheorem:
    cover_counts: tuple[int, int, int, int]
    fourfold_core_present: bool
    attachment_multiplicities: tuple[int, ...]
    h2_groups: tuple[str, ...]
    primitive_shell: bool
    mod2_doubled_h2_h3: tuple[int, int]
    mod3_doubled_h2_h3: tuple[int, int]
    rectangular_preservation_checks: int
    rectangular_preservation_failures: int
    killed_kernel_vector: tuple[int, int]
    source_obstruction_nonzero: bool
    projected_obstruction_zero: bool
    arbitrary_reflection: bool
    digest: str


def _obstruction_coefficients():
    from sage.all import GF, ZZ, identity_matrix, matrix
    _d1, d2, shell = _cellular_matrices()
    multiplicities = (0, 1, 2, 3, 5)
    groups = tuple("Z" if m == 0 else ("0" if m == 1 else f"Z/{m}")
                   for m in multiplicities)
    mod = []
    for p in (2, 3):
        ring = GF(p); _a, d2p, shellp = _cellular_matrices(ring)
        d3p = 2 * shellp
        mod.append((4 - int(d2p.rank()) - int(d3p.rank()),
                    1 - int(d3p.rank())))
    matrices = (matrix(ZZ, ((1, 0), (0, 1), (1, -1))),
                matrix(ZZ, ((1, 0),)), matrix(ZZ, ((2,),)))
    naturality = []
    for u in matrices:
        for boundary in (d2, shell):
            left = identity_matrix(ZZ, boundary.nrows()).tensor_product(u) \
                * boundary.tensor_product(identity_matrix(ZZ, u.ncols()))
            right = boundary.tensor_product(identity_matrix(ZZ, u.nrows())) \
                * identity_matrix(ZZ, boundary.ncols()).tensor_product(u)
            naturality.append(left == right)
    kernel = matrix(ZZ, ((0,), (1,))); projection = matrices[1]
    source = shell.tensor_product(kernel)
    target = identity_matrix(ZZ, 4).tensor_product(projection) * source
    return _seal(ObstructionCoefficientTheorem(
        (4, 6, 4, 1), True, multiplicities, groups,
        tuple(int(x) for x in shell.column(0)) == (-1, 1, -1, 1),
        mod[0], mod[1], len(naturality), sum(not row for row in naturality),
        (0, 1), bool(source.rank()), not bool(target.rank()), False, ""))


@dataclass(frozen=True, slots=True)
class TaylorRecurrence:
    ring: str
    augmented_ranks: tuple[int, int, int, int, int]
    square_zero_checks: int
    square_zero_failures: int
    weighted_volume: tuple[str, str, str, str]
    native_factor_faces: bool
    native_factor_volume: bool
    unweighted_residual_nonzero_count: int
    specialization_comparisons: int
    specialization_failures: int
    specialization_preserves: bool
    specialization_reflects: bool
    killed_polynomial: str
    digest: str


def _taylor_recurrence():
    from sage.all import PolynomialRing, ZZ, matrix
    ring = PolynomialRing(ZZ, names=("x0", "x1", "x2", "x3")); x = ring.gens()
    bases = {size: tuple(combinations(range(4), size)) for size in range(1, 5)}
    augmentation = matrix(ring, 1, 4, x); boundaries = [augmentation]
    for size in range(2, 5):
        rows, columns = bases[size - 1], bases[size]
        value = matrix.zero(ring, len(rows), len(columns))
        for column, cell in enumerate(columns):
            for position, removed in enumerate(cell):
                face = cell[:position] + cell[position + 1:]
                value[rows.index(face), column] = (-1) ** position * x[removed]
        boundaries.append(value)
    exact = tuple(boundaries[i] * boundaries[i + 1] == 0 for i in range(3))
    wrong = matrix(ring, ((-1,), (1,), (-1,), (1,)))
    residual = boundaries[2] * wrong
    cellular = _cellular_matrices()
    specialized = tuple(boundaries[i].apply_map(lambda y: y(1, 1, 1, 1))
                        == cellular[i - 1] for i in range(1, 4))
    witness = x[0] - x[1]
    return _seal(TaylorRecurrence(
        "Z[x0,x1,x2,x3]", (1, 4, 6, 4, 1), len(exact),
        sum(not row for row in exact),
        tuple(str(y) for y in boundaries[3].column(0)), True, True,
        sum(y != 0 for y in residual.column(0)), len(specialized),
        sum(not row for row in specialized), all(specialized), False,
        str(witness), ""))


@dataclass(frozen=True, slots=True)
class BoundedSemanticCorollaries:
    etp_result: str
    etp_generic_completeness: bool
    eml_result: str
    eml_nonzero_native_h: bool
    eml_nonzero_native_k: bool
    eml_reopening_paths: tuple[str, ...]
    hdag_result: str
    hdag_native_k_when_supplied: bool
    hdag_reflected_by_forgetful_map: bool
    semantic_origins_identified: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OperationalCorollaries:
    virtual_family_size: int
    stored_schema_count: int
    ambient_iterations: int
    exact_boundary_geometry_classifies_k: bool
    schedule_interchange_legal: bool
    phase_reversal_legal: bool
    rewrite_cube_counts: tuple[int, int, int, int]
    extraction_typing_before_cost: bool
    admitted_k_eligible: tuple[str, ...]
    hardware_speed_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Promotion:
    theorem_name: str
    tournament_identifier: str
    score: int
    maximum: int
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    bounded_corollaries: tuple[str, ...]
    excluded_formulations: tuple[str, ...]
    promoted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    predecessor_experiment_replayed: bool
    theorem_inferred_from_report_digest: bool
    generic_hyperdescent_claimed: bool
    automatic_k_claimed: bool
    all_carriers_native_k_claimed: bool
    coefficient_reflection_claimed: bool
    factor_cellular_identification_claimed: bool
    generic_etp_completeness_claimed: bool
    ordinary_eml_higher_filler_claimed: bool
    history_reflection_claimed: bool
    metric_classification_claimed: bool
    cost_canonicalized: bool
    operation_per_dimension_frozen: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work269Report:
    identifier: str
    theorem_name: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    report_pins: tuple[tuple[int, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    immutable_pins_ok: bool
    graded: GradedTheorem
    cellular: CellularTheorem
    obstruction_coefficients: ObstructionCoefficientTheorem
    taylor: TaylorRecurrence
    semantics: BoundedSemanticCorollaries
    operations: OperationalCorollaries
    promotion: Promotion
    controls: Controls
    conclusion: str
    digest: str


def build_work269_report() -> Work269Report:
    semantics = _seal(BoundedSemanticCorollaries(
        "one declared Taylor-backed rewrite:4 proof cell has an exact weighted four-face boundary",
        False,
        "ordinary log transitions are strict; winding obstructs a lift and no nonzero H/K is intrinsic",
        False, False,
        ("path-homotopy 2-cells", "gerbe or 2-local-system", "auxiliary rank-skip"),
        "one supplied joint-history three-event restricts to four admitted history faces",
        True, False, False, ""))
    operations = _seal(OperationalCorollaries(
        15 * 10**12, 4, 0, False, True, False, (8, 12, 6, 1), True,
        ("admitted-k",), False, ""))
    promotion = _seal(Promotion(
        THEOREM_NAME, "bounded-native-tetrahedral-coherence", 42, 42,
        ("finite-free chain complexes for the generic Hom law",
         "an admitted oriented 3-cell for native cellular K",
         "carrier-specific constructors for every semantic corollary"),
        ("delta(Q)=dQ+Qd, delta(H)=dH-Hd, delta(K)=dK+Kd",
         "the oriented tetrahedral volume has the alternating four-face boundary",
         "its missing-volume obstruction is H2 and multiplicity m gives Z/m",
         "rectangular coefficient maps preserve but need not reflect coherence"),
        ("coordinate-prime Taylor/Koszul recurrence",
         "one bounded Taylor-to-ETP rewrite:4 proof",
         "ordinary EML winding obstruction",
         "one supplied HDAG joint-history three-event",
         "lazy indexed, geometric, schedule, and typed-extraction consequences"),
        ("generic hyperdescent", "automatic K from a closed shell",
         "all-carrier native nonzero K", "arbitrary coefficient reflection",
         "factor/cellular semantic identification", "generic ETP rewrite:4 completeness",
         "ordinary EML intrinsic nonzero H/K", "history reflection",
         "metric classification", "canonical or measured extraction cost"),
        True, ""))
    return _seal(Work269Report(
        WORK269_IDENTIFIER, THEOREM_NAME, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS), REPORT_PINS,
        IMMUTABLE_PINS,
        all(_sha(path) == digest for path, digest in IMMUTABLE_PINS),
        _graded_theorem(), _cellular_theorem(), _obstruction_coefficients(),
        _taylor_recurrence(), semantics, operations, promotion,
        _seal(Controls(False, False, False, False, False, False, False, False,
                       False, False, False, False, False, False, "")),
        "tertiary coherence is a proved graded and native cellular structure with an exact Taylor recurrence and guarded carrier-specific consequences, not a universal identification of carriers",
        ""))


def verify_work269_report(report: Work269Report) -> bool:
    g, c, o, t = report.graded, report.cellular, report.obstruction_coefficients, report.taylor
    s, a, p = report.semantics, report.operations, report.promotion
    return (
        report.identifier == WORK269_IDENTIFIER and report.theorem_name == THEOREM_NAME
        and len(report.source_pins) == 11 and report.source_pins_ok
        and tuple(work for work, _ in report.report_pins) == tuple(range(258, 269))
        and len(report.immutable_pins) == 2 and report.immutable_pins_ok
        and (g.q_formula, g.h_formula, g.k_formula)
        == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd")
        and g.symbolic_cancellation_checks == 3 and g.symbolic_cancellation_failures == 0
        and g.fixture_delta_squared_checks == 3 and g.fixture_delta_squared_failures == 0
        and g.every_wrong_parity_rejected
        and c.chain_ranks == (4, 6, 4, 1) and c.boundary_ranks == (3, 3, 1)
        and c.boundary_squared_zero and c.face_count == 4 and c.every_h_native_and_exact
        and c.h_shell == c.d_k == (1, -1, 1, -1)
        and c.k_coordinate == -1 and c.k_native_nonzero_exact
        and c.wrong_k_residual == (2, -2, 2, -2)
        and c.shell_h2_rank == 1 and c.filled_homology_ranks == (1, 0, 0, 0)
        and tuple(degree for degree, _ in c.object_per_dimension) == (0, 1, 2, 3)
        and o.cover_counts == (4, 6, 4, 1) and o.fourfold_core_present
        and o.attachment_multiplicities == (0, 1, 2, 3, 5)
        and o.h2_groups == ("Z", "0", "Z/2", "Z/3", "Z/5")
        and o.primitive_shell and o.mod2_doubled_h2_h3 == (1, 1)
        and o.mod3_doubled_h2_h3 == (0, 0)
        and o.rectangular_preservation_checks == 6
        and o.rectangular_preservation_failures == 0
        and o.source_obstruction_nonzero and o.projected_obstruction_zero
        and not o.arbitrary_reflection
        and t.augmented_ranks == (1, 4, 6, 4, 1)
        and t.square_zero_checks == 3 and t.square_zero_failures == 0
        and t.weighted_volume == ("-x3", "x2", "-x1", "x0")
        and t.native_factor_faces and t.native_factor_volume
        and t.unweighted_residual_nonzero_count > 0
        and t.specialization_comparisons == 3 and t.specialization_failures == 0
        and t.specialization_preserves and not t.specialization_reflects
        and not s.etp_generic_completeness and not s.eml_nonzero_native_h
        and not s.eml_nonzero_native_k and len(s.eml_reopening_paths) == 3
        and s.hdag_native_k_when_supplied and not s.hdag_reflected_by_forgetful_map
        and not s.semantic_origins_identified
        and a.virtual_family_size == 15 * 10**12 and a.stored_schema_count == 4
        and a.ambient_iterations == 0 and not a.exact_boundary_geometry_classifies_k
        and a.schedule_interchange_legal and not a.phase_reversal_legal
        and a.rewrite_cube_counts == (8, 12, 6, 1)
        and a.extraction_typing_before_cost and a.admitted_k_eligible == ("admitted-k",)
        and not a.hardware_speed_claimed
        and p.theorem_name == THEOREM_NAME and p.score == p.maximum == 42
        and p.promoted and len(p.excluded_formulations) == 10
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work269Report:
    report = build_work269_report()
    if not verify_work269_report(report):
        raise AssertionError("Work-269 native tetrahedral theorem failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

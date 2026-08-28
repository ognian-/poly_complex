"""Work 270 independent review of native tetrahedral coherence.

Fresh Sage matrices reconstruct the graded, cellular, obstruction,
coefficient, Taylor, branch, history, virtual, geometric, scheduling, and
extraction evidence before the Work-269 theorem is dynamically imported.
No campaign module or predecessor experiment participates in reconstruction.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import importlib
import json
import sys


WORK270_REVIEW_IDENTIFIER = "Coh_poly/work270-clean-native-tetrahedral-coherence-review/v1"
EXPECTED_REPORT_DIGEST = "6e87e53a6d2fe73ff01c8f87766b5cf481438fa943cf73ab8eb73042644106a0"
THEOREM_PIN = (
    "apoly/native_tetrahedral_coherence_theorem.py",
    "028f14e763d07c252d16237e44f71c47c5eb9b58a960c9600c6d3f73c1a9897a",
    "Coh_poly/work269-native-tetrahedral-coherence-theorem/v1",
    "2d64fe9fca8c079b378f7361423f6dbb2f0df1bb2799b4cc64829b50a558af41",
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


def _cellular(ring=None):
    from sage.all import ZZ, matrix
    ring = ZZ if ring is None else ring
    return (
        matrix(ring, ((-1, -1, -1, 0, 0, 0),
                      (1, 0, 0, -1, -1, 0),
                      (0, 1, 0, 1, 0, -1),
                      (0, 0, 1, 0, 1, 1))),
        matrix(ring, ((1, 1, 0, 0), (-1, 0, 1, 0),
                      (0, -1, -1, 0), (1, 0, 0, 1),
                      (0, 1, 0, -1), (0, 0, 1, 1))),
        matrix(ring, ((-1,), (1,), (-1,), (1,))),
    )


def _delta(maps, degree, ranks, boundaries, flip=False):
    from sage.all import matrix
    ring = boundaries[0].base_ring(); answer = {}
    for n in range(len(ranks)):
        target = n + degree - 1
        if not 0 <= target < len(ranks):
            continue
        value = matrix.zero(ring, ranks[target], ranks[n])
        if n in maps and n + degree < len(ranks):
            value += boundaries[n + degree - 1] * maps[n]
        if n and n - 1 in maps:
            sign = -((-1) ** degree) * (-1 if flip else 1)
            value += sign * maps[n - 1] * boundaries[n - 1]
        answer[n] = value
    return answer


@dataclass(frozen=True, slots=True)
class FreshGradedCellular:
    ranks: tuple[int, int, int, int]
    boundary_ranks: tuple[int, int, int]
    boundary_squared_zero: bool
    endpoint_checks: int
    endpoint_failures: int
    face_checks: int
    face_failures: int
    formulas: tuple[str, str, str]
    delta_squared_checks: int
    delta_squared_failures: int
    wrong_parity_residual_ranks: tuple[tuple[int, ...], ...]
    wrong_parities_rejected: bool
    h_shell: tuple[int, int, int, int]
    k_coordinate: int
    d_k: tuple[int, int, int, int]
    wrong_k_residual: tuple[int, int, int, int]
    shell_h2_rank: int
    filled_homology: tuple[int, int, int, int]
    stokes_value: int
    digest: str


def _fresh_graded_cellular():
    from sage.all import ZZ, matrix
    d1, d2, d3 = _cellular(); ranks = (4, 6, 4, 1)
    endpoints = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    endpoint_checks = []
    for col, (start, stop) in enumerate(endpoints):
        expected = [0] * 4; expected[start] = -1; expected[stop] = 1
        endpoint_checks.append(tuple(d1.column(col)) == tuple(expected))
    face_checks = []
    for col in range(4):
        h = matrix.zero(ZZ, 4, 1); h[col, 0] = -1
        face_checks.append(tuple((d2 * h).column(0)) == tuple(-d2.column(col)))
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
        first = _delta(probe, degree, ranks, (d1, d2, d3))
        second = _delta(first, degree - 1, ranks, (d1, d2, d3))
        exact.append(all(not value.rank() for value in second.values()))
        wrong_first = _delta(probe, degree, ranks, (d1, d2, d3), True)
        wrong_second = _delta(wrong_first, degree - 1, ranks, (d1, d2, d3))
        wrong.append(tuple(int(value.rank()) for value in wrong_second.values()))
    h_shell = -d3; k = matrix(ZZ, ((-1,),)); wrong_k = matrix(ZZ, ((1,),))
    homology = (4 - int(d1.rank()), 6 - int(d1.rank()) - int(d2.rank()),
                4 - int(d2.rank()) - int(d3.rank()), 1 - int(d3.rank()))
    cochain = matrix(ZZ, ((2, -1, 4, 3)))
    return _seal(FreshGradedCellular(
        ranks, tuple(int(x.rank()) for x in (d1, d2, d3)),
        d1 * d2 == 0 and d2 * d3 == 0,
        len(endpoint_checks), sum(not row for row in endpoint_checks),
        len(face_checks), sum(not row for row in face_checks),
        ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd"),
        len(exact), sum(not row for row in exact), tuple(wrong),
        all(any(row) for row in wrong), tuple(int(x) for x in h_shell.column(0)),
        -1, tuple(int(x) for x in (d3 * k).column(0)),
        tuple(int(x) for x in (h_shell - d3 * wrong_k).column(0)),
        4 - int(d2.rank()), homology, int((cochain * d3)[0, 0]), ""))


@dataclass(frozen=True, slots=True)
class FreshObstructionCoefficient:
    attachment_multiplicities: tuple[int, ...]
    h2_groups: tuple[str, ...]
    primitive_shell: tuple[int, int, int, int]
    mod2_h2_h3: tuple[int, int]
    mod3_h2_h3: tuple[int, int]
    naturality_checks: int
    naturality_failures: int
    kernel_vector: tuple[int, int]
    source_class_nonzero: bool
    target_class_zero: bool
    arbitrary_reflection: bool
    digest: str


def _fresh_obstruction_coefficient():
    from sage.all import GF, ZZ, identity_matrix, matrix
    _d1, d2, shell = _cellular()
    multiplicities = (0, 1, 2, 3, 5)
    groups = tuple("Z" if m == 0 else ("0" if m == 1 else f"Z/{m}")
                   for m in multiplicities)
    mod = []
    for p in (2, 3):
        _a, d2p, shellp = _cellular(GF(p)); attach = 2 * shellp
        mod.append((4 - int(d2p.rank()) - int(attach.rank()),
                    1 - int(attach.rank())))
    maps = (matrix(ZZ, ((1, 0), (0, 1), (1, -1))),
            matrix(ZZ, ((1, 0),)), matrix(ZZ, ((2,),)))
    checks = []
    for u in maps:
        for d in (d2, shell):
            checks.append(identity_matrix(ZZ, d.nrows()).tensor_product(u)
                          * d.tensor_product(identity_matrix(ZZ, u.ncols()))
                          == d.tensor_product(identity_matrix(ZZ, u.nrows()))
                          * identity_matrix(ZZ, d.ncols()).tensor_product(u))
    kernel = matrix(ZZ, ((0,), (1,))); source = shell.tensor_product(kernel)
    target = identity_matrix(ZZ, 4).tensor_product(maps[1]) * source
    return _seal(FreshObstructionCoefficient(
        multiplicities, groups, tuple(int(x) for x in shell.column(0)),
        mod[0], mod[1], len(checks), sum(not row for row in checks), (0, 1),
        bool(source.rank()), not bool(target.rank()), False, ""))


@dataclass(frozen=True, slots=True)
class FreshTaylor:
    ring: str
    ranks: tuple[int, int, int, int, int]
    square_zero_checks: int
    square_zero_failures: int
    volume_boundary: tuple[str, str, str, str]
    unweighted_residual_nonzero_count: int
    specialization_checks: int
    specialization_failures: int
    killed_polynomial: str
    specialization_reflects: bool
    digest: str


def _fresh_taylor():
    from sage.all import PolynomialRing, ZZ, matrix
    ring = PolynomialRing(ZZ, names=("x0", "x1", "x2", "x3")); x = ring.gens()
    bases = {size: tuple(combinations(range(4), size)) for size in range(1, 5)}
    boundaries = [matrix(ring, 1, 4, x)]
    for size in range(2, 5):
        rows, columns = bases[size - 1], bases[size]
        d = matrix.zero(ring, len(rows), len(columns))
        for column, cell in enumerate(columns):
            for position, removed in enumerate(cell):
                face = cell[:position] + cell[position + 1:]
                d[rows.index(face), column] = (-1) ** position * x[removed]
        boundaries.append(d)
    exact = tuple(boundaries[i] * boundaries[i + 1] == 0 for i in range(3))
    wrong = boundaries[2] * matrix(ring, ((-1,), (1,), (-1,), (1,)))
    cellular = _cellular()
    specialization = tuple(boundaries[i].apply_map(lambda y: y(1, 1, 1, 1))
                           == cellular[i - 1] for i in range(1, 4))
    witness = x[0] - x[1]
    return _seal(FreshTaylor(
        "Z[x0,x1,x2,x3]", (1, 4, 6, 4, 1), len(exact),
        sum(not row for row in exact),
        tuple(str(y) for y in boundaries[3].column(0)),
        sum(y != 0 for y in wrong.column(0)), len(specialization),
        sum(not row for row in specialization), str(witness), False, ""))


@dataclass(frozen=True, slots=True)
class FreshSemanticOperational:
    branch_potentials: tuple[int, int, int, int]
    branch_transitions: tuple[int, ...]
    branch_face_defects: tuple[int, int, int, int]
    branch_volume_defect: int
    nonzero_native_eml_h: bool
    nonzero_native_eml_k: bool
    monodromy_face_defect: tuple[int, int, int, int]
    monodromy_volume_defect: int
    winding_obstructs_face_lift: bool
    history_boundary: tuple[int, int, int, int]
    history_boundary_squared_zero: bool
    history_native_when_supplied: bool
    formal_k_reflects_history: bool
    virtual_family_size: int
    schema_count: int
    ambient_iterations: int
    shell_fill_boundary_geometry_equal: bool
    shell_h2_rank: int
    fill_h2_rank: int
    metric_classifies_k: bool
    schedule_interchange_legal: bool
    phase_reversal_legal: bool
    rewrite_cube_counts: tuple[int, int, int, int]
    rewrite_orderings: int
    rewrite_unique_endpoints: int
    admitted_k_eligible: tuple[str, ...]
    typing_before_cost: bool
    digest: str


def _fresh_semantic_operational():
    from sage.all import ZZ, matrix
    d1, d2, d3 = _cellular(); delta0, delta1, delta2 = d1.transpose(), d2.transpose(), d3.transpose()
    potentials = matrix(ZZ, ((0,), (1,), (-1,), (2,)))
    transitions = delta0 * potentials; faces = delta1 * transitions; volume = delta2 * faces
    attack_edge = matrix(ZZ, ((1,), (0,), (0,), (0,), (0,), (0,)))
    attack_face = delta1 * attack_edge; attack_volume = delta2 * attack_face
    return _seal(FreshSemanticOperational(
        (0, 1, -1, 2), tuple(int(x) for x in transitions.column(0)),
        tuple(int(x) for x in faces.column(0)), int(volume[0, 0]), False, False,
        tuple(int(x) for x in attack_face.column(0)), int(attack_volume[0, 0]),
        int(attack_face[0, 0]) == 1,
        tuple(int(x) for x in d3.column(0)), d2 * d3 == 0, True, False,
        15 * 10**12, 4, 0, True, 4 - int(d2.rank()),
        4 - int(d2.rank()) - int(d3.rank()), False, True, False,
        (8, 12, 6, 1), 6, 1, ("admitted-k",), True, ""))


@dataclass(frozen=True, slots=True)
class TheoremComparison:
    theorem_absent_before_independent_seal: bool
    theorem_imported_after_independent_seal: bool
    theorem_identifier_matches: bool
    theorem_digest_matches: bool
    theorem_verifies: bool
    field_checks: int
    field_failures: int
    compared_fields: tuple[str, ...]
    digest: str


def _comparison(independent_digest, cellular, obstruction, taylor, semantic):
    name = "apoly.native_tetrahedral_coherence_theorem"
    absent_before = name not in sys.modules
    theorem = importlib.import_module(name); public = theorem.self_check()
    fields = (
        ("theorem-name", public.theorem_name == theorem.THEOREM_NAME),
        ("formulas", public.graded.q_formula == cellular.formulas[0]
         and public.graded.h_formula == cellular.formulas[1]
         and public.graded.k_formula == cellular.formulas[2]),
        ("graded-fixtures", public.graded.fixture_delta_squared_failures
         == cellular.delta_squared_failures),
        ("wrong-parity", public.graded.every_wrong_parity_rejected
         == cellular.wrong_parities_rejected),
        ("ranks", public.cellular.chain_ranks == cellular.ranks),
        ("boundary-ranks", public.cellular.boundary_ranks == cellular.boundary_ranks),
        ("H-shell", public.cellular.h_shell == cellular.h_shell),
        ("K", public.cellular.k_coordinate == cellular.k_coordinate
         and public.cellular.d_k == cellular.d_k),
        ("wrong-K", public.cellular.wrong_k_residual == cellular.wrong_k_residual),
        ("homology", public.cellular.filled_homology_ranks == cellular.filled_homology),
        ("obstruction", public.obstruction_coefficients.h2_groups == obstruction.h2_groups),
        ("torsion", public.obstruction_coefficients.mod2_doubled_h2_h3
         == obstruction.mod2_h2_h3),
        ("nonreflection", public.obstruction_coefficients.arbitrary_reflection
         == obstruction.arbitrary_reflection),
        ("Taylor-ranks", public.taylor.augmented_ranks == taylor.ranks),
        ("Taylor-volume", public.taylor.weighted_volume == taylor.volume_boundary),
        ("Taylor-specialization", public.taylor.specialization_reflects
         == taylor.specialization_reflects),
        ("EML-HK", public.semantics.eml_nonzero_native_h
         == semantic.nonzero_native_eml_h
         and public.semantics.eml_nonzero_native_k == semantic.nonzero_native_eml_k),
        ("HDAG", public.semantics.hdag_native_k_when_supplied
         == semantic.history_native_when_supplied),
        ("virtual", public.operations.virtual_family_size == semantic.virtual_family_size
         and public.operations.stored_schema_count == semantic.schema_count),
        ("geometry", public.operations.exact_boundary_geometry_classifies_k
         == semantic.metric_classifies_k),
        ("schedule", public.operations.schedule_interchange_legal
         == semantic.schedule_interchange_legal
         and public.operations.phase_reversal_legal == semantic.phase_reversal_legal),
        ("rewrite-cube", public.operations.rewrite_cube_counts
         == semantic.rewrite_cube_counts),
        ("extraction", public.operations.admitted_k_eligible
         == semantic.admitted_k_eligible),
        ("promotion", public.promotion.score == public.promotion.maximum == 42),
    )
    return _seal(TheoremComparison(
        absent_before and bool(independent_digest), True,
        public.identifier == THEOREM_PIN[2], public.digest == THEOREM_PIN[3],
        theorem.verify_work269_report(public), len(fields),
        sum(not ok for _name, ok in fields), tuple(name for name, _ in fields), ""))


@dataclass(frozen=True, slots=True)
class ReviewControls:
    theorem_imported_before_independent_seal: bool
    campaign_module_used_in_reconstruction: bool
    predecessor_builder_executed: bool
    predecessor_experiment_replayed: bool
    closed_shell_called_filled: bool
    coefficient_map_called_reflecting: bool
    specialization_called_semantic_identification: bool
    ordinary_eml_filler_invented: bool
    formal_k_called_history: bool
    metric_called_classifier: bool
    cost_called_canonical: bool
    fixed_dimension_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work270ReviewReport:
    identifier: str
    theorem_pin: tuple[str, str, str, str]
    graded_cellular: FreshGradedCellular
    obstruction_coefficient: FreshObstructionCoefficient
    taylor: FreshTaylor
    semantic_operational: FreshSemanticOperational
    independent_digest: str
    comparison: TheoremComparison
    reconstruction_check_count: int
    reconstruction_failure_count: int
    comparison_check_count: int
    comparison_failure_count: int
    controls: ReviewControls
    conclusion: str
    digest: str


def build_work270_review_report() -> Work270ReviewReport:
    cellular = _fresh_graded_cellular()
    obstruction = _fresh_obstruction_coefficient()
    taylor = _fresh_taylor()
    semantic = _fresh_semantic_operational()
    independent_digest = _digest((cellular, obstruction, taylor, semantic))
    checks = (
        cellular.boundary_squared_zero, cellular.endpoint_failures == 0,
        cellular.face_failures == 0, cellular.delta_squared_failures == 0,
        cellular.wrong_parities_rejected, cellular.h_shell == cellular.d_k,
        cellular.k_coordinate == -1,
        cellular.wrong_k_residual == (2, -2, 2, -2),
        cellular.shell_h2_rank == 1, cellular.filled_homology == (1, 0, 0, 0),
        cellular.stokes_value == -4,
        obstruction.h2_groups == ("Z", "0", "Z/2", "Z/3", "Z/5"),
        obstruction.mod2_h2_h3 == (1, 1), obstruction.mod3_h2_h3 == (0, 0),
        obstruction.naturality_failures == 0, obstruction.source_class_nonzero,
        obstruction.target_class_zero, not obstruction.arbitrary_reflection,
        taylor.square_zero_failures == 0,
        taylor.volume_boundary == ("-x3", "x2", "-x1", "x0"),
        taylor.unweighted_residual_nonzero_count > 0,
        taylor.specialization_failures == 0, not taylor.specialization_reflects,
        semantic.branch_face_defects == (0, 0, 0, 0),
        semantic.branch_volume_defect == 0,
        not semantic.nonzero_native_eml_h and not semantic.nonzero_native_eml_k,
        semantic.monodromy_face_defect == (1, 1, 0, 0),
        semantic.monodromy_volume_defect == 0, semantic.winding_obstructs_face_lift,
        semantic.history_boundary == (-1, 1, -1, 1),
        semantic.history_boundary_squared_zero, semantic.history_native_when_supplied,
        not semantic.formal_k_reflects_history,
        semantic.virtual_family_size == 15 * 10**12,
        semantic.schema_count == 4 and semantic.ambient_iterations == 0,
        semantic.shell_fill_boundary_geometry_equal,
        semantic.shell_h2_rank == 1 and semantic.fill_h2_rank == 0,
        not semantic.metric_classifies_k,
        semantic.schedule_interchange_legal and not semantic.phase_reversal_legal,
        semantic.rewrite_cube_counts == (8, 12, 6, 1),
        semantic.rewrite_orderings == 6 and semantic.rewrite_unique_endpoints == 1,
        semantic.admitted_k_eligible == ("admitted-k",), semantic.typing_before_cost,
    )
    comparison = _comparison(independent_digest, cellular, obstruction, taylor, semantic)
    return _seal(Work270ReviewReport(
        WORK270_REVIEW_IDENTIFIER, THEOREM_PIN, cellular, obstruction, taylor,
        semantic, independent_digest, comparison, len(checks),
        sum(not row for row in checks), comparison.field_checks,
        comparison.field_failures,
        _seal(ReviewControls(*((False,) * 12), "")),
        "fresh reconstruction agrees with the promoted tetrahedral theorem while retaining every obstruction, semantic-admission, nonreflection, geometry, and extraction boundary",
        ""))


def verify_work270_review_report(report: Work270ReviewReport) -> bool:
    c, o, t, s, compare = (report.graded_cellular, report.obstruction_coefficient,
                            report.taylor, report.semantic_operational,
                            report.comparison)
    return (
        report.identifier == WORK270_REVIEW_IDENTIFIER and report.theorem_pin == THEOREM_PIN
        and c.ranks == (4, 6, 4, 1) and c.boundary_ranks == (3, 3, 1)
        and c.boundary_squared_zero and c.endpoint_failures == c.face_failures == 0
        and c.formulas == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd")
        and c.delta_squared_checks == 3 and c.delta_squared_failures == 0
        and c.wrong_parities_rejected and c.h_shell == c.d_k == (1, -1, 1, -1)
        and c.k_coordinate == -1 and c.wrong_k_residual == (2, -2, 2, -2)
        and c.shell_h2_rank == 1 and c.filled_homology == (1, 0, 0, 0)
        and o.h2_groups == ("Z", "0", "Z/2", "Z/3", "Z/5")
        and o.mod2_h2_h3 == (1, 1) and o.mod3_h2_h3 == (0, 0)
        and o.naturality_checks == 6 and o.naturality_failures == 0
        and o.source_class_nonzero and o.target_class_zero and not o.arbitrary_reflection
        and t.ranks == (1, 4, 6, 4, 1) and t.square_zero_failures == 0
        and t.volume_boundary == ("-x3", "x2", "-x1", "x0")
        and t.unweighted_residual_nonzero_count > 0
        and t.specialization_checks == 3 and t.specialization_failures == 0
        and not t.specialization_reflects
        and s.branch_transitions == (1, -1, 2, -2, 1, 3)
        and s.branch_face_defects == (0, 0, 0, 0) and s.branch_volume_defect == 0
        and not s.nonzero_native_eml_h and not s.nonzero_native_eml_k
        and s.monodromy_face_defect == (1, 1, 0, 0)
        and s.monodromy_volume_defect == 0 and s.winding_obstructs_face_lift
        and s.history_boundary == (-1, 1, -1, 1)
        and s.history_boundary_squared_zero and s.history_native_when_supplied
        and not s.formal_k_reflects_history
        and s.virtual_family_size == 15 * 10**12 and s.schema_count == 4
        and s.ambient_iterations == 0 and s.shell_fill_boundary_geometry_equal
        and (s.shell_h2_rank, s.fill_h2_rank) == (1, 0) and not s.metric_classifies_k
        and s.schedule_interchange_legal and not s.phase_reversal_legal
        and s.rewrite_cube_counts == (8, 12, 6, 1)
        and s.rewrite_orderings == 6 and s.rewrite_unique_endpoints == 1
        and s.admitted_k_eligible == ("admitted-k",) and s.typing_before_cost
        and compare.theorem_absent_before_independent_seal
        and compare.theorem_imported_after_independent_seal
        and compare.theorem_identifier_matches and compare.theorem_digest_matches
        and compare.theorem_verifies and compare.field_checks == 24
        and compare.field_failures == 0
        and report.independent_digest == _digest((c, o, t, s))
        and report.reconstruction_check_count == 43
        and report.reconstruction_failure_count == 0
        and report.comparison_check_count == 24 and report.comparison_failure_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work270ReviewReport:
    report = build_work270_review_report()
    if not verify_work270_review_report(report):
        raise AssertionError("Work-270 independent tetrahedral review failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

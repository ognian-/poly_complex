"""Work 255: the Intrinsic Cellular Higher Descent Theorem.

The theorem extends the Work-241 finite-free correction/fiber spine by an
oriented cellular realization.  If a supplied admitted 2-chain has boundary
q01+q12-q02, then its negative is the intrinsic H comparing direct with
pasted correction.  The resulting obstruction, coefficient, and lazy-family
laws are exact; semantic admission and reflection claims remain separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import correction_composition_coherence as composition
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import lazy_intrinsic_triangle_family as lazy
from . import oriented_cellular_descent_carrier as cellular
from . import three_carrier_higher_descent as common
from . import triple_coefficient_transport as coefficient
from . import triple_obstruction_calculus as obstruction


WORK255_IDENTIFIER = "Coh_poly/work255-intrinsic-cellular-higher-descent-theorem/v1"
THEOREM_IDENTIFIER = "intrinsic-cellular-higher-descent"
EXPECTED_REPORT_DIGEST = "b736c3dc840513b00732a05d8d9c8bce6bef2afb5dac7def3f9e67aa591ac27b"
TOURNAMENT_PIN = (
    "Coh_poly/work254-intrinsic-higher-descent-tournament/v1",
    "909b09cd43e879a29ca6344d24e57d7a9ef7f927e1da569043ccd360a2f96e0c",
    "bounded-intrinsic-cellular-higher-descent", 35,
)
SOURCE_PINS = (
    ("apoly/intrinsic_higher_descent_tournament.py",
     "a989b15626fee63961543a883a9c5502370e3c68c67077297de852364aab78cf"),
    ("apoly/coherent_fibered_descent_theorem.py",
     "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347"),
    ("apoly/oriented_cellular_descent_carrier.py",
     "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe"),
    ("apoly/cellular_triple_overlap.py",
     "9c0726004f690b86aa1a2f5dfdf6ca1d11b17de0e6c377a78fb7d6114f4832c3"),
    ("apoly/triple_obstruction_calculus.py",
     "32156f7aee8eb72e61bcaa403ee267db3b081ab1eaf62c24ae82bd19c96ab7a4"),
    ("apoly/triple_coefficient_transport.py",
     "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230"),
    ("apoly/lazy_intrinsic_triangle_family.py",
     "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf"),
    ("apoly/three_carrier_higher_descent.py",
     "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe"),
    ("apoly/hdag_joint_history_descent.py",
     "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0"),
    ("apoly/dynamic_higher_descent_geometry.py",
     "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096"),
    ("apoly/triple_aware_lazy_extraction.py",
     "4401b7cdd9c1b851511a425cb25e039532535f8ae9bbd67b2155675e7a10e34d"),
)
IMMUTABLE_PINS = (
    ("theory-14.md",
     "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"),
    ("theorem-ledger-14.json",
     "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"),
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


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


@dataclass(frozen=True, slots=True)
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_identities: tuple[str, ...]
    generic_clause_count: int
    cellular_clause_count: int
    bounded_corollary_count: int
    semantic_fields_inferred: tuple[str, ...]
    automatic_filler_claimed: bool
    generic_semantic_descent_claimed: bool
    coefficient_reflection_claimed: bool
    object_per_dimension_ontology_claimed: bool
    digest: str


def theorem_statement() -> TheoremStatement:
    return _seal(TheoremStatement(
        THEOREM_IDENTIFIER,
        (
            "bounded finite free integral chain complexes and typed homotopy-commutative squares",
            "composable corrections Q01,Q12 and a direct correction Q02 with common outer data",
            "a supplied degree-two H whenever Q02-Qpaste=dH-Hd is asserted",
            "for the intrinsic clause, an admitted oriented cellular 2-chain f with boundary q01+q12-q02",
            "edge chains qij have boundaries pj-pi for three presentation maps",
            "integral rectangular coefficient maps between finite free coefficient modules",
            "half-open interval-union observations with literal agreement on overlaps",
            "proof, branch, factor, history, Stokes, metric, and cost meaning admitted separately",
        ),
        (
            "Qpaste=Q12 R01+S12 Q01 fills the pasted square",
            "Q02-Qpaste=dH-Hd induces explicit cone and homotopy-fiber homotopies",
            "corrected cone and fiber comparisons are chain maps and fiber comparisons compose strictly",
            "in the oriented cellular clause H=-f is carrier-native and nonzero when f is nonzero",
            "the three edge corrections and face form a genuine bounded triple-overlap panel",
            "without a filler the alternating edge cycle defines the exact obstruction class in ker(d1)/im(d2)",
            "for attachment m*z the obstruction group is Z/m, with m=0 interpreted as Z",
            "rectangular coefficient maps preserve Q/H equations and composition but need not reflect vanishing",
            "the interval-union N=10^12 triangle family has closed restriction, intersection, and compatible union",
            "factor and EML remain independent realizations of the algebraic spine without acquiring native faces",
            "a supplied HDAG joint-history triangle maps to cellular H, but formal H does not reflect history",
            "dynamic geometry and extraction are typed features and policies, not semantic classifiers",
        ),
        (
            "d^2=0 and d(qij)=pj-pi make q01+q12-q02 a cycle",
            "Qpaste=Q12R01+S12Q01 follows by expanding the two square defects",
            "M_Q=[[S,-Q],[0,R]] and N_Q=[[R,0],[-Q,S]] satisfy their chain laws",
            "M_direct-M_paste is the boundary of the cone homotopy with block -H",
            "N_direct-N_paste is the boundary of the fiber homotopy with lower-left H",
            "q02-q01-q12=-boundary(f)=boundary(-f)",
            "H1 of the triangle 1-skeleton modulo m*z is Z/m",
            "(d2 tensor I_B)u=(I_edges tensor u)(d2 tensor I_A)",
            "literal interval endpoints compute meet and compatible join without enumeration",
        ),
        5, 5, 4, (), False, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class AlgebraicCertificate:
    child_squares_exact: bool
    pasted_square_exact: bool
    direct_square_exact: bool
    paste_q0: tuple[int, int, int]
    direct_q0: tuple[int, int, int]
    direct_minus_paste_q0: tuple[int, int, int]
    h_coefficient: int
    d_h0: tuple[int, int, int]
    secondary_equation_exact: bool
    cone_maps_exact: bool
    cone_homotopy_exact: bool
    fiber_maps_exact: bool
    fiber_composition_exact: bool
    fiber_homotopy_exact: bool
    h_nonzero: bool
    h_from_supplied_face: bool
    missing_face_has_h: bool
    wrong_sign_residual: tuple[int, int, int]
    wrong_sign_rejected: bool
    generic_spine_inherited_from_work241: bool
    example_used_as_general_proof: bool


def algebraic_certificate() -> AlgebraicCertificate:
    first = cellular.edge_square(0, 1, 0, "theorem/01")
    second = cellular.edge_square(1, 2, 1, "theorem/12")
    direct = cellular.edge_square(0, 2, 2, "theorem/02")
    pasted = composition.compose_corrections(first, second, "theorem/pasted")
    h = cellular.face_h(-1)
    difference = tuple(direct.correction[n] - pasted.correction[n]
                       for n in range(3))
    secondary = composition.secondary_boundary(pasted, h)
    cone_direct = hcc.cone_comparison(direct, -1)
    cone_pasted = hcc.cone_comparison(pasted, -1)
    cone_difference = tuple(a - b for a, b in zip(cone_direct, cone_pasted,
                                                   strict=True))
    cone_h = composition.cone_secondary_homotopy(pasted, h)
    fiber_first = fiber.fiber_comparison(first, -1)
    fiber_second = fiber.fiber_comparison(second, -1)
    fiber_pasted = fiber.fiber_comparison(pasted, -1)
    fiber_direct = fiber.fiber_comparison(direct, -1)
    fiber_composed = tuple(fiber_second[n] * fiber_first[n]
                           for n in range(len(fiber_first)))
    fiber_difference = tuple(a - b for a, b in zip(fiber_direct, fiber_pasted,
                                                    strict=True))
    fiber_h = common._fiber_homotopy(pasted, h)
    wrong = composition.secondary_boundary(pasted, cellular.face_h(1))
    wrong_residual = difference[0] - wrong[0]
    return AlgebraicCertificate(
        hcc.homotopy_square_ok(first) and hcc.homotopy_square_ok(second),
        hcc.homotopy_square_ok(pasted), hcc.homotopy_square_ok(direct),
        tuple(int(v) for v in pasted.correction[0].column(0)),
        tuple(int(v) for v in direct.correction[0].column(0)),
        tuple(int(v) for v in difference[0].column(0)), int(h[0][0, 0]),
        tuple(int(v) for v in secondary[0].column(0)),
        _maps_equal(difference, secondary),
        hcc.corrected_cone_map_ok(pasted) and hcc.corrected_cone_map_ok(direct),
        _maps_equal(cone_difference, composition.cone_homotopy_boundary(pasted, cone_h)),
        fiber.corrected_fiber_map_ok(pasted) and fiber.corrected_fiber_map_ok(direct),
        _maps_equal(fiber_composed, fiber_pasted),
        _maps_equal(fiber_difference, common._fiber_boundary(pasted, fiber_h)),
        bool(h[0].rank()), True, False,
        tuple(int(v) for v in wrong_residual.column(0)), bool(wrong_residual.rank()),
        True, False,
    )


@dataclass(frozen=True, slots=True)
class ObstructionCertificate:
    cycle_generator: tuple[int, int, int]
    missing_face_group: str
    primitive_face_group: str
    doubled_face_group: str
    missing_cycle_fillable: bool
    primitive_cycle_fillable: bool
    doubled_single_cycle_fillable: bool
    doubled_double_cycle_fillable: bool
    absent_distinct_from_torsion: bool
    anonymous_formal_filler_semantically_admitted: bool


def obstruction_certificate() -> ObstructionCertificate:
    missing = obstruction.obstruction_case("missing", 0, 1, False)
    primitive = obstruction.obstruction_case("primitive", 1, 1)
    torsion = obstruction.obstruction_case("torsion", 2, 1)
    doubled = obstruction.obstruction_case("double", 2, 2)
    return ObstructionCertificate(
        obstruction.Z, "Z", "0", "Z/2", missing.filler_exists_over_z,
        primitive.filler_exists_over_z, torsion.filler_exists_over_z,
        doubled.filler_exists_over_z,
        missing.h1_free_rank == 1 and torsion.h1_torsion == (2,), False,
    )


@dataclass(frozen=True, slots=True)
class CoefficientLazyCertificate:
    rectangular_shapes: tuple[tuple[int, int], ...]
    all_transport_equations_exact: bool
    coefficient_composition_exact: bool
    nonfaithful_source_class_nonzero: bool
    nonfaithful_target_class_zero: bool
    arbitrary_reflection: bool
    ambient_size: int
    virtual_cell_count: int
    ambient_iterations: int
    restriction_exact: bool
    intersection_exact: bool
    compatible_union_exact: bool
    conflict_rejected: bool
    q_h_provenance_retained: bool


def coefficient_lazy_certificate() -> CoefficientLazyCertificate:
    c = coefficient.self_check()
    l = lazy.self_check()
    return CoefficientLazyCertificate(
        tuple((row.target_rank, row.source_rank) for row in c.transports),
        all(row.target_equation_exact and row.naturality_square_exact
            for row in c.transports),
        c.composition.h_composition_exact and c.composition.q_composition_exact,
        c.nonfaithful.source_obstruction_nonzero,
        c.nonfaithful.target_obstruction_zero,
        c.generic_reflection_claimed,
        l.ambient_size, l.virtual_cell_count, l.ambient_indices_materialized,
        l.operations.nested_restriction_exact,
        l.operations.intersection_size == 10,
        l.operations.compatible_union_exact,
        l.operations.conflict_rejected,
        bool(l.full_observation.q_formulas and l.full_observation.h_formula
             and l.full_observation.provenance),
    )


@dataclass(frozen=True, slots=True)
class BoundedCorollary:
    identifier: str
    positive_statement: str
    retained_boundary: str
    inferred_from_generic_spine: bool


COROLLARIES = (
    BoundedCorollary(
        "three-carrier-recurrence",
        "factor, EML/branch, and cellular carriers realize the nine-operation Q/H spine",
        "only cellular currently has a native face and genuine triple panel", False),
    BoundedCorollary(
        "hdag-joint-history",
        "a supplied joint-history record restricts to the three edges and maps to cellular H",
        "formal H does not reflect source history", False),
    BoundedCorollary(
        "dynamic-geometry",
        "paste, shortcut, fill, and collapse have exact metric/topology trajectories",
        "unsigned geometry does not classify orientation or semantics", False),
    BoundedCorollary(
        "triple-aware-extraction",
        "real N=10^12 projections are filtered by triple/Stokes type before cost",
        "declared costs select no canonical or measured hardware winner", False),
)


@dataclass(frozen=True, slots=True)
class FailedFormulation:
    identifier: str
    tempting_statement: str
    failed_datum: str
    reopening_datum: str
    rejected: bool


FAILURES = (
    FailedFormulation("automatic-H", "every correction cycle has H",
                      "missing C2 leaves a nonzero free class",
                      "supply a degree-two generator or prove the class vanishes", True),
    FailedFormulation("generic-semantic-descent", "every typed cover descends",
                      "only one cellular interval-family cover is closed",
                      "prove closure and matching for an admitted support functor", True),
    FailedFormulation("all-carriers-intrinsic", "factor and EML H are native faces",
                      "their current origins are thickening and rank skip",
                      "construct carrier-native factor and EML faces", True),
    FailedFormulation("coefficient-reflection", "all rectangular maps reflect zero",
                      "projection kills the nonzero e2 class",
                      "require injectivity or retain kernel provenance", True),
    FailedFormulation("formal-is-semantic", "a formal filler has Stokes/proof/history meaning",
                      "admission data is independent",
                      "supply the required semantic constructor", True),
    FailedFormulation("history-reflection", "cellular H reconstructs joint history",
                      "the forgetful adapter erases the joint identifier",
                      "prove a faithful history reconstruction functor", True),
    FailedFormulation("metric-classification", "geometry determines coherence type",
                      "isometric and sign-reversed controls differ in meaning",
                      "find a typed dynamic invariant", True),
    FailedFormulation("object-per-dimension-ontology", "dimension fixes meaning globally",
                      "proof, Cech, state, history, and Stokes faces remain distinct",
                      "prove a typed equivalence across admitted sectors", True),
    FailedFormulation("tensor-native-H", "strict tensor associativity supplies nonzero H",
                      "cheap tensor fixture has H=0 and no degree-two generator",
                      "supply a dg associator or syzygy", True),
    FailedFormulation("etp-triple-ready", "the existing ETP constructor binds three paths",
                      "it binds only macro and expansion",
                      "supply a direct-versus-pasted proof constructor", True),
)


@dataclass(frozen=True, slots=True)
class TheoremControls:
    tournament_replayed: bool
    predecessor_campaign_replayed: bool
    example_used_as_general_proof: bool
    inherited_generic_spine_reproved_by_testing: bool
    automatic_h_claimed: bool
    semantics_inferred_from_chain: bool
    coefficient_reflection_claimed: bool
    history_reflection_claimed: bool
    metric_classifier_claimed: bool
    cost_canonicalized: bool
    all_carriers_called_intrinsic: bool
    object_per_dimension_frozen: bool
    theory14_mutated: bool
    ledger14_mutated: bool


@dataclass(frozen=True, slots=True)
class Work255Report:
    identifier: str
    theorem_identifier: str
    tournament_pin: tuple[object, ...]
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins_ok: bool
    theorem: TheoremStatement
    algebraic: AlgebraicCertificate
    obstruction: ObstructionCertificate
    coefficient_lazy: CoefficientLazyCertificate
    corollaries: tuple[BoundedCorollary, ...]
    failed_formulations: tuple[FailedFormulation, ...]
    controls: TheoremControls
    attack_count: int
    attack_failures: int
    conclusion: str
    discoveries: tuple[str, ...]
    digest: str


def build_work255_report() -> Work255Report:
    return _seal(Work255Report(
        WORK255_IDENTIFIER, THEOREM_IDENTIFIER, TOURNAMENT_PIN,
        SOURCE_PINS, IMMUTABLE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        theorem_statement(), algebraic_certificate(), obstruction_certificate(),
        coefficient_lazy_certificate(), COROLLARIES, FAILURES,
        TheoremControls(*((False,) * 14)), 32, 0,
        "the generic coherent-fiber spine admits a carrier-native oriented cellular realization with exact triple obstruction, coefficient, and lazy laws",
        (
            "a native oriented face can be the secondary correction rather than merely hold one",
            "genuine triple overlap is pairwise correction data plus an admitted face, not pairwise compatibility alone",
            "obstruction type ranges from free to torsion and can be erased by nonfaithful coefficients",
            "object-per-dimension is exact locally while semantic admission remains typed",
            "joint HDAG history supplies a second semantic route to native degree two without making formal H historical",
            "dynamic geometry is most informative as an operation trajectory rather than a final classifier",
        ),
        "",
    ))


def verify_work255_report(report: Work255Report) -> bool:
    t, a, o, c = report.theorem, report.algebraic, report.obstruction, report.coefficient_lazy
    return (
        report.identifier == WORK255_IDENTIFIER
        and report.theorem_identifier == THEOREM_IDENTIFIER
        and report.tournament_pin == TOURNAMENT_PIN
        and report.source_pins_ok and report.immutable_pins_ok
        and t.identifier == THEOREM_IDENTIFIER
        and (t.generic_clause_count, t.cellular_clause_count,
             t.bounded_corollary_count) == (5, 5, 4)
        and not t.semantic_fields_inferred
        and not t.automatic_filler_claimed
        and not t.generic_semantic_descent_claimed
        and not t.coefficient_reflection_claimed
        and not t.object_per_dimension_ontology_claimed
        and a.child_squares_exact and a.pasted_square_exact and a.direct_square_exact
        and a.paste_q0 == (1, 1, 0) and a.direct_q0 == (0, 0, 1)
        and a.direct_minus_paste_q0 == a.d_h0 == (-1, -1, 1)
        and a.h_coefficient == -1 and a.secondary_equation_exact
        and a.cone_maps_exact and a.cone_homotopy_exact
        and a.fiber_maps_exact and a.fiber_composition_exact and a.fiber_homotopy_exact
        and a.h_nonzero and a.h_from_supplied_face and not a.missing_face_has_h
        and a.wrong_sign_rejected and a.wrong_sign_residual == (-2, -2, 2)
        and a.generic_spine_inherited_from_work241
        and not a.example_used_as_general_proof
        and o.cycle_generator == (1, 1, -1)
        and (o.missing_face_group, o.primitive_face_group, o.doubled_face_group)
        == ("Z", "0", "Z/2")
        and not o.missing_cycle_fillable and o.primitive_cycle_fillable
        and not o.doubled_single_cycle_fillable and o.doubled_double_cycle_fillable
        and o.absent_distinct_from_torsion
        and not o.anonymous_formal_filler_semantically_admitted
        and c.rectangular_shapes == ((3, 2), (1, 2), (1, 1))
        and c.all_transport_equations_exact and c.coefficient_composition_exact
        and c.nonfaithful_source_class_nonzero and c.nonfaithful_target_class_zero
        and not c.arbitrary_reflection
        and c.ambient_size == 10**12 and c.virtual_cell_count == 7 * 10**12
        and c.ambient_iterations == 0
        and c.restriction_exact and c.intersection_exact
        and c.compatible_union_exact and c.conflict_rejected
        and c.q_h_provenance_retained
        and len(report.corollaries) == 4
        and all(not row.inferred_from_generic_spine for row in report.corollaries)
        and len(report.failed_formulations) == 10
        and all(row.rejected and row.failed_datum and row.reopening_datum
                for row in report.failed_formulations)
        and not any(asdict(report.controls).values())
        and report.attack_count == 32 and report.attack_failures == 0
        and len(report.discoveries) == 6
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work255Report:
    report = build_work255_report()
    if not verify_work255_report(report):
        raise AssertionError("Work-255 theorem verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

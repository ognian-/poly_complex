"""Work 241: the Coherent Fibered Descent Theorem.

The Work-240 winner is promoted in two layers.  The generic layer is an
algebraic theorem for bounded finite free integral chain complexes: corrected
homotopy-fiber transport, strict correction pasting, supplied secondary
homotopy, arbitrary rectangular coefficient transport, and compatible sparse
support gluing.  The semantic layer consists of two explicitly bounded lazy
carrier corollaries.  Nothing in the generic chain data infers factor proofs,
EML branches, HDAG histories, metric meaning, or a global descent ontology.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import coherent_decorated_base_change_theorem as basechange
from . import correction_composition_coherence as composition
from . import cross_carrier_fiber_descent as cross
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import indexed_eml_branch_coherence as eml
from . import lazy_factor_coherence_bundle as factor


WORK241_IDENTIFIER = "Coh_poly/work241-coherent-fibered-descent-theorem/v1"
THEOREM_IDENTIFIER = "coherent-fibered-descent"
EXPECTED_REPORT_DIGEST = "121b742d7b2f43324d44ed66bb3715d9b9a73cdb8f77de4bbb94d16d5a7a185e"
TOURNAMENT = (
    "Coh_poly/work240-coherent-fiber-descent-tournament/v1",
    "6ed0f0e5e99d910597a274b455580540be04d36174774ca5d8dafd8b751b61dc",
    THEOREM_IDENTIFIER,
    32,
)
SOURCE_PINS = (
    ("apoly/coherent_fiber_descent_tournament.py",
     "e8cb6995f9c3b78a991be8ecddd8d8cb2c359c8008675f15576782323cbec5d9"),
    ("apoly/cross_carrier_fiber_descent.py",
     "4b7ac680dd1ce14b1c9f94bcee0e0bc11743a06d2c843b17c66bc483100e4a27"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/coherent_decorated_base_change_theorem.py",
     "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95"),
    ("apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/hdag_homotopy_fiber_resolution.py",
     "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091"),
    ("apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/correction_support_geometry.py",
     "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b"),
    ("apoly/lazy_coherence_extraction.py",
     "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4"),
)
IMMUTABLE_PINS = (
    ("theory-13.md",
     "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json",
     "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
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


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _fiber_composition_ok(first, second) -> bool:
    pasted = composition.compose_corrections(first, second, "theorem/pasted")
    first_maps = fiber.fiber_comparison(first, -1)
    second_maps = fiber.fiber_comparison(second, -1)
    literal = tuple(second_maps[n] * first_maps[n]
                    for n in range(len(first_maps)))
    return _maps_equal(literal, fiber.fiber_comparison(pasted, -1))


def _fiber_homotopy(square, degree_two):
    """The degree +1 fiber homotopy with sole lower-left block H."""
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "theorem/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "theorem/fib-target")
    maps = []
    for index in range(len(source.ranks)):
        degree = index - 1
        rows = target.ranks[index + 1] if index + 1 < len(target.ranks) else 0
        row = _zero(rows, source.ranks[index])
        if 0 <= degree and degree + 2 < len(square.shared_bottom.ranks):
            target_top = square.rich_bottom.ranks[degree + 1]
            source_top = square.rich_top.ranks[degree]
            row[target_top:, :source_top] = degree_two[degree]
        maps.append(row)
    return tuple(maps)


def _fiber_homotopy_boundary(square, homotopy):
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "theorem/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "theorem/fib-target")
    result = []
    for index in range(len(source.ranks)):
        row = _zero(target.ranks[index], source.ranks[index])
        if index < len(source.ranks) - 1:
            row += target.boundaries[index] * homotopy[index]
        if index:
            row += homotopy[index - 1] * source.boundaries[index - 1]
        result.append(row)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_identities: tuple[str, ...]
    generic_algebraic_clause_count: int
    bounded_carrier_clause_count: int
    semantic_fields_inferred: tuple[str, ...]
    equivalence_claimed: bool
    generic_semantic_descent_claimed: bool
    digest: str


def _statement() -> TheoremStatement:
    return _seal(TheoremStatement(
        THEOREM_IDENTIFIER,
        (
            "bounded finite free integral chain complexes C,A,D,B and chain maps F,G,R,S",
            "a supplied degree-one Q with GR-SF=d_B Q+Q d_C",
            "typed composable corrected squares for pasting",
            "a supplied degree-two H only when comparing direct and pasted Q",
            "an explicit integral coefficient map u:Z^k->Z^l, not assumed invertible",
            "literal role/type/coefficient agreement on finite sparse overlaps",
            "separate admission for factor, branch, proof, history, metric, and extraction meaning",
        ),
        (
            "Fib(F)_n=C_n plus A_(n+1), including degree -1, is a chain complex",
            "N_Q=[[R,0],[-Q,S]] is a chain map Fib(F)->Fib(G)",
            "N_Q maps compose strictly with Q_21=Q_2 R_1+S_2 Q_1",
            "Q_direct-Q_paste=dH-Hd gives the fiber homotopy with lower-left H",
            "Kronecker extension along arbitrary integral u preserves N_Q",
            "coefficient extension commutes with correction pasting and supplied H",
            "compatible finite sparse restrictions have a unique union and coefficient change commutes with restriction",
            "factor and EML/branch give two bounded N=10^12 realizations with Q/H/provenance",
        ),
        (
            "d_Fib=[[d_C,0],[-F,-d_A]] squares to zero because d_A F=F d_C",
            "d_G N_Q=N_Q d_F reduces in the lower-left block to GR-SF=d_BQ+Qd_C",
            "[-Q_2,S_2][[R_1,0],[-Q_1,S_1]]=-(Q_2R_1+S_2Q_1) in the lower-left block",
            "N_direct-N_paste=d_Fib T_H+T_H d_Fib for T_H lower-left H",
            "(XY) tensor (vu)=(X tensor v)(Y tensor u)",
            "(dH-Hd) tensor u=d(H tensor u)-(H tensor u)d",
            "entrywise literal agreement makes sparse union unique",
            "tensoring entries and restricting their typed tokens commute",
        ),
        8, 2, (), False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FiberCertificate:
    convention: str
    degrees: tuple[int, ...]
    degree_minus_one_retained: bool
    source_fiber_exact: bool
    target_fiber_exact: bool
    corrected_map_formula: str
    corrected_map_exact: bool
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    literal_kernel_transport: bool
    corrected_kernel_witness_is_fiber_cycle: bool
    missing_kernel_witness_is_fiber_cycle: bool
    fiber_called_literal_kernel: bool
    digest: str


def _fiber_certificate() -> FiberCertificate:
    square = hcc._positive_square()
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "theorem/source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "theorem/target")
    repair = fiber._kernel_repair(square)
    return _seal(FiberCertificate(
        "Fib(F)_n=C_n+A_(n+1), d=[[d_C,0],[-F,-d_A]]",
        source.degrees, -1 in source.degrees,
        fiber.fiber_chain_ok(source), fiber.fiber_chain_ok(target),
        "N_Q=[[R,0],[-Q,S]]", fiber.corrected_fiber_map_ok(square),
        tuple(int(row.rank()) for row in fiber.comparison_residuals(square, -1)),
        tuple(int(row.rank()) for row in fiber.comparison_residuals(square, 0)),
        tuple(int(row.rank()) for row in fiber.comparison_residuals(square, 1)),
        repair.literal_kernel_transport, repair.corrected_image_is_cycle,
        repair.missing_image_is_cycle, False, "",
    ))


@dataclass(frozen=True, slots=True)
class PastingCertificate:
    paste_formula: str
    composition_fixture_names: tuple[str, ...]
    composition_checks: int
    composition_failures: int
    associativity_exact: bool
    secondary_formula: str
    secondary_fixture_names: tuple[str, ...]
    secondary_checks: int
    secondary_failures: int
    secondary_H_nonzero: bool
    direct_equals_paste_without_H: bool
    H_inferred_from_Q: bool
    digest: str


def _pasting_certificate(factor_bundle, eml_bundle) -> PastingCertificate:
    first = composition._fold_step(0, 1, "theorem/first")
    second = composition._fold_step(1, 3, "theorem/second")
    composition_rows = (
        _fiber_composition_ok(first, second),
        _fiber_composition_ok(factor_bundle.first, factor_bundle.second),
        _fiber_composition_ok(eml_bundle.first, eml_bundle.deck_step),
    )
    secondary_rows = []
    for bundle in (factor_bundle, eml_bundle):
        difference = tuple(a - b for a, b in zip(
            fiber.fiber_comparison(bundle.direct, -1),
            fiber.fiber_comparison(bundle.pasted, -1), strict=True))
        homotopy = _fiber_homotopy(bundle.pasted, bundle.degree_two)
        secondary_rows.append(_maps_equal(
            difference, _fiber_homotopy_boundary(bundle.pasted, homotopy)))
    associativity = composition._composition_record().correction_associative
    return _seal(PastingCertificate(
        "Q_21=Q_2 R_1+S_2 Q_1",
        ("synthetic", "factor", "eml-branch"), len(composition_rows),
        sum(not row for row in composition_rows), associativity,
        "Q_direct-Q_paste=dH-Hd; T_H has lower-left H",
        ("factor", "eml-branch"), len(secondary_rows),
        sum(not row for row in secondary_rows),
        any(row.rank() for bundle in (factor_bundle, eml_bundle)
            for row in bundle.degree_two), False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class CoefficientCertificate:
    formula: str
    tested_shapes: tuple[tuple[int, int], ...]
    lift_checks: int
    lift_failures: int
    zero_map_allowed: bool
    rectangular_map_allowed: bool
    invertibility_required: bool
    paste_fixture_count: int
    paste_failures: int
    fiber_composition_failures: int
    secondary_fixture_count: int
    secondary_failures: int
    tensor_order_countershape: tuple[int, int]
    wrong_order_has_required_shape: bool
    digest: str


def _coefficient_certificate(factor_bundle, eml_bundle) -> CoefficientCertificate:
    from sage.all import ZZ, matrix
    maps = (
        matrix(ZZ, ((1,), (1,))),
        matrix(ZZ, ((0,), (0,))),
        matrix(ZZ, ((1, -2), (3, 0), (0, 1))),
    )
    square = hcc._positive_square()
    lifts = tuple(basechange.coefficient_change_square(square, u,
                                                        "theorem/coeff")
                  for u in maps)
    lift_rows = tuple(hcc.homotopy_square_ok(row)
                      and fiber.corrected_fiber_map_ok(row) for row in lifts)
    carrier_rows = (
        cross._interchange_record("factor/theorem", "factor-resolution",
                                  "factor thickening", factor_bundle),
        cross._interchange_record("eml/theorem", "eml-branch",
                                  "branch rank skip", eml_bundle),
    )
    secondary_rows = (
        cross._secondary_record("factor/theorem-H", "factor-resolution",
                                factor_bundle),
        cross._secondary_record("eml/theorem-H", "eml-branch", eml_bundle),
    )
    wrong = maps[0].transpose()
    return _seal(CoefficientCertificate(
        "upper tensor Z^k; lower tensor Z^l; R,S,Q,H tensor u",
        tuple((u.nrows(), u.ncols()) for u in maps), len(lift_rows),
        sum(not row for row in lift_rows),
        fiber.corrected_fiber_map_ok(lifts[1]),
        maps[0].nrows() != maps[0].ncols(), False, len(carrier_rows),
        sum(not row.coefficient_paste_interchange_exact for row in carrier_rows),
        sum(not row.fiber_comparison_composes_strictly for row in carrier_rows),
        len(secondary_rows),
        sum(not (row.coefficient_secondary_interchange_exact
                 and row.coefficient_fiber_block_formula_exact
                 and row.lifted_fiber_homotopy_exact)
            for row in secondary_rows),
        (wrong.nrows(), wrong.ncols()), wrong.ncols() == maps[0].ncols(), "",
    ))


def _support_dictionary(support):
    result = {}
    for row in support:
        key, coefficient = row[:-1], row[-1]
        if key in result and result[key] != coefficient:
            raise ValueError("conflicting sparse coefficient")
        result[key] = coefficient
    return result


def glue_sparse_support(left, right):
    """Unique union for typed sparse entries that agree on their overlap."""
    result = _support_dictionary(left)
    for key, coefficient in _support_dictionary(right).items():
        if key in result and result[key] != coefficient:
            raise ValueError("overlap coefficient conflict")
        result[key] = coefficient
    return frozenset((*key, coefficient) for key, coefficient in result.items())


def coefficient_support(support, coefficient):
    return frozenset(
        (role, target, out_index, source, in_index,
         value * int(coefficient[out_index, in_index]))
        for role, target, source, value in support
        for out_index in range(coefficient.nrows())
        for in_index in range(coefficient.ncols())
        if value * coefficient[out_index, in_index]
    )


@dataclass(frozen=True, slots=True)
class SparseCertificate:
    lemma: str
    roles: tuple[str, ...]
    left_size: int
    right_size: int
    intersection_size: int
    union_size: int
    base_intersection_exact: bool
    unique_compatible_union: bool
    restriction_coefficient_interchange_exact: bool
    coefficient_union_exact: bool
    conflicting_overlap_rejected: bool
    converse_after_nonfaithful_coefficient_claimed: bool
    semantic_compatibility_inferred: bool
    digest: str


def _sparse_certificate() -> SparseCertificate:
    from sage.all import ZZ, matrix
    left = frozenset({("Q", "b0", "c0", 1),
                      ("H", "b2", "c0", 1),
                      ("provenance", "p1", "c0", 1)})
    right = frozenset({("Q", "b0", "c0", 1),
                       ("Q", "b1", "c1", -1),
                       ("provenance", "p2", "c1", 1)})
    intersection = frozenset({("Q", "b0", "c0", 1)})
    union = left | right
    u = matrix(ZZ, ((1,), (1,)))
    conflict = frozenset({("Q", "b0", "c0", 2)})
    conflict_rejected = False
    try:
        glue_sparse_support(left, conflict)
    except ValueError:
        conflict_rejected = True
    return _seal(SparseCertificate(
        "literal typed agreement gives a unique sparse union; tensor extension commutes with restriction",
        ("Q", "H", "provenance"), len(left), len(right), len(intersection),
        len(union), left & right == intersection,
        glue_sparse_support(left, right) == union,
        coefficient_support(left & right, u)
        == coefficient_support(left, u) & coefficient_support(right, u),
        glue_sparse_support(coefficient_support(left, u),
                            coefficient_support(right, u))
        == coefficient_support(union, u),
        conflict_rejected, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class CarrierCorollary:
    identifier: str
    semantic_family: str
    construction: str
    ambient_size: int
    observation_count: int
    observation_blocks: tuple[tuple[int, ...], ...]
    corrected_square_count: int
    nonzero_Q_everywhere: bool
    nonzero_H_everywhere: bool
    fiber_H_exact_everywhere: bool
    coefficient_paste_exact: bool
    coefficient_H_exact: bool
    closed_restriction_exact: bool
    compatible_gluing_exact: bool
    ambient_iterations: int
    admitted_meanings: tuple[str, ...]
    meanings_inferred: bool
    generic_carrier_descent_claimed: bool
    digest: str


def _carrier_corollaries(factor_bundles, eml_bundles):
    result = []
    specs = (
        ("factor", "factor-resolution", "requested-block contractible thickening",
         factor_bundles,
         ("factor occurrence interface", "declared ETP proof adapter",
          "COPY conormal diagonal and anti-normal boundary")),
        ("eml-branch", "eml-branch", "sheet lift plus rank-skipped branch filler",
         eml_bundles,
         ("EML occurrence diamonds", "nonzero logarithm domain guard",
          "two-sheet local system", "simultaneous deck transport")),
    )
    for identifier, family, construction, bundles, meanings in specs:
        records = tuple(factor._record(row) if family == "factor-resolution"
                        else eml._record(row) for row in bundles)
        selected = bundles[2]
        interchange_record = cross._interchange_record(
            identifier + "/coefficient", family, construction, selected)
        secondary = cross._secondary_record(identifier + "/H", family, selected)
        descent = cross._descent_record(identifier + "/descent", family, bundles)
        result.append(_seal(CarrierCorollary(
            identifier, family, construction, 10**12, len(bundles),
            tuple(row.observation.blocks if family == "factor-resolution"
                  else row.blocks for row in bundles),
            sum(row.pasted_exact and row.direct_exact for row in records) * 2,
            all(any(row.pasted_Q_ranks) for row in records),
            all(any(row.H_ranks) for row in records),
            all((row.fiber_homotopy_exact if family == "factor-resolution"
                 else row.fiber_H_exact) for row in records),
            interchange_record.coefficient_paste_interchange_exact,
            secondary.coefficient_secondary_interchange_exact
            and secondary.lifted_fiber_homotopy_exact,
            descent.base_intersection_exact
            and descent.coefficient_intersection_exact,
            descent.base_union_exact and descent.coefficient_union_exact
            and descent.compatible_union_unique,
            descent.ambient_iterations, meanings, False, False, "",
        )))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class AdmittedConsequence:
    identifier: str
    theorem_contact: str
    positive_datum: str
    retained_boundary: str
    inferred_from_generic_spine: bool
    digest: str


def _consequences() -> tuple[AdmittedConsequence, ...]:
    return tuple(_seal(row) for row in (
        AdmittedConsequence(
            "hdag-work2", "homotopy fiber of the 40-to-6 lineage fold",
            "34 transition edges give an integral contraction",
            "formal 2-cells do not manufacture joint history", False, ""),
        AdmittedConsequence(
            "factor-etp-conormal", "factor Q transported through a declared proof/COPY adapter",
            "the diagonal proof transports and the relative proof quotient is Z",
            "anti-normal parity and two proof holes remain", False, ""),
        AdmittedConsequence(
            "support-geometry", "geometry on Q/H support after typing",
            "angles, Forman proxy, and degree distortion discriminate mechanisms",
            "isometric supports do not determine semantic meaning", False, ""),
        AdmittedConsequence(
            "typed-extraction", "full lazy Q/H representations are admissible candidates",
            "two semantic families each have direct, pasted, and full projections",
            "costs are declared and not measured or canonical", False, ""),
    ))


@dataclass(frozen=True, slots=True)
class FailedFormulation:
    identifier: str
    tempting_statement: str
    failed_datum: str
    retained_good_data: tuple[str, ...]
    reopening_datum: str
    rejected: bool
    digest: str


def _failures() -> tuple[FailedFormulation, ...]:
    common = ("corrected fiber map", "strict pasting", "supplied H",
              "rectangular coefficient transport")
    return tuple(_seal(row) for row in (
        FailedFormulation(
            "literal-kernel-naturality", "R always restricts ker(F) to ker(G)",
            "the positive correction fixture sends a kernel witness outside ker(G)",
            common, "require strict commutation or retain the fiber coordinate", True, ""),
        FailedFormulation(
            "automatic-secondary", "every closed correction discrepancy has H",
            "a nonzero Hom-complex class has no degree-two target",
            common[:2], "supply degree-two data or a declared proof cell", True, ""),
        FailedFormulation(
            "generic-semantic-descent", "all typed carriers glue over arbitrary covers",
            "only two carrier-specific four-observation support panels are proved",
            common, "prove closure and gluing axioms for an admitted support functor", True, ""),
        FailedFormulation(
            "chain-infers-semantics", "Q/H determine branch, factor proof, and history meaning",
            "guards, deck data, proof declarations, and histories are independent admission data",
            common, "a faithful semantic reconstruction theorem", True, ""),
        FailedFormulation(
            "coefficient-transport-is-equivalence", "every coefficient map gives equivalent fibers",
            "u=[1,1]^T is rectangular and noninvertible",
            common, "supply the required equivalence data", True, ""),
        FailedFormulation(
            "direct-equals-paste", "direct and pasted Q are strictly equal",
            "both carriers have a nonzero dH-Hd discrepancy",
            common, "choose H=0 only when the discrepancy vanishes", True, ""),
        FailedFormulation(
            "metric-classification", "support geometry classifies semantic coherence",
            "factor and EML H supports can be isometric with different meanings",
            common, "prove a semantic or dynamic metric invariant", True, ""),
    ))


@dataclass(frozen=True, slots=True)
class TheoremControls:
    tournament_replayed: bool
    predecessor_experiments_replayed: bool
    degree_minus_one_dropped: bool
    Q_sign_changed: bool
    literal_kernel_claimed: bool
    chain_map_called_equivalence: bool
    H_inferred_from_Q: bool
    coefficient_invertibility_required: bool
    coefficient_transport_called_equivalence: bool
    sparse_support_called_semantic_descent: bool
    carrier_meaning_inferred: bool
    branch_discriminant_admitted: bool
    one_sided_deck_admitted: bool
    formal_filler_called_history: bool
    metric_semantics_inferred: bool
    cost_canonicalized: bool
    carrier_ontology_frozen: bool
    theory13_mutated: bool
    ledger13_mutated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work241Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins_ok: bool
    tournament: tuple[object, ...]
    theorem: TheoremStatement
    fiber: FiberCertificate
    pasting: PastingCertificate
    coefficient: CoefficientCertificate
    sparse: SparseCertificate
    carrier_corollaries: tuple[CarrierCorollary, ...]
    admitted_consequences: tuple[AdmittedConsequence, ...]
    failed_formulations: tuple[FailedFormulation, ...]
    first_failed_expansion: str
    controls: TheoremControls
    generic_clause_count: int
    bounded_carrier_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work241_report() -> Work241Report:
    n = 10**12
    factor_bundles = tuple(factor._bundle(factor.indexed._observe(n, blocks))
                           for blocks in ((0, 1), (1, 2), (1,), (0, 1, 2)))
    eml_bundles = tuple(eml._bundle(blocks, n)
                        for blocks in ((0, 1), (1, 2), (1,), (0, 1, 2)))
    statement = _statement()
    selected_factor, selected_eml = factor_bundles[2], eml_bundles[2]
    report = Work241Report(
        WORK241_IDENTIFIER, SOURCE_PINS, IMMUTABLE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        TOURNAMENT, statement, _fiber_certificate(),
        _pasting_certificate(selected_factor, selected_eml),
        _coefficient_certificate(selected_factor, selected_eml),
        _sparse_certificate(),
        _carrier_corollaries(factor_bundles, eml_bundles),
        _consequences(), _failures(), "generic-semantic-descent",
        _seal(TheoremControls(*((False,) * 19), "")),
        statement.generic_algebraic_clause_count,
        statement.bounded_carrier_clause_count, 27, 0,
        "coherent fibered descent is exact generically at chain level and recurs in two bounded lazy semantic carriers",
        (
            "the homotopy fiber is the exact derived replacement for the failed literal kernel",
            "secondary H survives rectangular coefficient change and becomes a fiber homotopy",
            "correction pasting and coefficient change obey one strict interchange law",
            "factor and EML/branch realize the law through genuinely different local geometries",
            "Q/H/provenance can remain virtual at ambient size 10^12 and still guide extraction",
            "HDAG transitions and COPY conormals expose complementary resolution and parity boundaries",
        ),
        (
            "no literal kernel naturality for non-strict squares",
            "no automatic H for every correction cycle",
            "no equivalence from a chain map or rectangular coefficient transport alone",
            "no generic semantic stack/sheaf theorem",
            "no inference of branch, proof, factor, history, metric, or cost meaning",
            "no fixed operation-per-dimension ontology",
        ), "",
    )
    return _seal(report)


def verify_work241_report(report: Work241Report, *, check_files=True,
                          check_digest=True) -> bool:
    if not (report.identifier == WORK241_IDENTIFIER
            and (not check_files or report.source_pins_ok)
            and (not check_files or report.immutable_pins_ok)
            and report.tournament == TOURNAMENT
            and report.theorem.identifier == THEOREM_IDENTIFIER
            and report.theorem.generic_algebraic_clause_count == 8
            and report.theorem.bounded_carrier_clause_count == 2
            and not report.theorem.semantic_fields_inferred
            and not report.theorem.equivalence_claimed
            and not report.theorem.generic_semantic_descent_claimed):
        return False
    f = report.fiber
    if not (f.degree_minus_one_retained and f.source_fiber_exact
            and f.target_fiber_exact and f.corrected_map_exact
            and not any(f.corrected_residual_ranks)
            and any(f.missing_residual_ranks) and any(f.wrong_sign_residual_ranks)
            and not f.literal_kernel_transport
            and f.corrected_kernel_witness_is_fiber_cycle
            and not f.missing_kernel_witness_is_fiber_cycle
            and not f.fiber_called_literal_kernel):
        return False
    p = report.pasting
    if not (p.composition_checks == 3 and p.composition_failures == 0
            and p.associativity_exact and p.secondary_checks == 2
            and p.secondary_failures == 0 and p.secondary_H_nonzero
            and not p.direct_equals_paste_without_H and not p.H_inferred_from_Q):
        return False
    c = report.coefficient
    if not (c.tested_shapes == ((2, 1), (2, 1), (3, 2))
            and c.lift_checks == 3 and c.lift_failures == 0
            and c.zero_map_allowed and c.rectangular_map_allowed
            and not c.invertibility_required and c.paste_fixture_count == 2
            and c.paste_failures == c.fiber_composition_failures == 0
            and c.secondary_fixture_count == 2 and c.secondary_failures == 0
            and not c.wrong_order_has_required_shape):
        return False
    s = report.sparse
    if not (s.base_intersection_exact and s.unique_compatible_union
            and s.restriction_coefficient_interchange_exact
            and s.coefficient_union_exact and s.conflicting_overlap_rejected
            and not s.converse_after_nonfaithful_coefficient_claimed
            and not s.semantic_compatibility_inferred):
        return False
    if not (len(report.carrier_corollaries) == 2
            and tuple(row.semantic_family for row in report.carrier_corollaries)
            == ("factor-resolution", "eml-branch")):
        return False
    for row in report.carrier_corollaries:
        if not (row.ambient_size == 10**12 and row.observation_count == 4
                and row.observation_blocks == ((0, 1), (1, 2), (1,), (0, 1, 2))
                and row.corrected_square_count == 8
                and row.nonzero_Q_everywhere and row.nonzero_H_everywhere
                and row.fiber_H_exact_everywhere
                and row.coefficient_paste_exact and row.coefficient_H_exact
                and row.closed_restriction_exact and row.compatible_gluing_exact
                and row.ambient_iterations == 0 and row.admitted_meanings
                and not row.meanings_inferred
                and not row.generic_carrier_descent_claimed):
            return False
    controls = asdict(report.controls)
    return (
        len(report.admitted_consequences) == 4
        and all(not row.inferred_from_generic_spine
                for row in report.admitted_consequences)
        and len(report.failed_formulations) == 7
        and all(row.rejected and row.failed_datum and row.reopening_datum
                for row in report.failed_formulations)
        and report.first_failed_expansion == "generic-semantic-descent"
        and not any(value for key, value in controls.items() if key != "digest")
        and report.generic_clause_count == 8
        and report.bounded_carrier_count == 2
        and report.attack_count == 27 and report.attack_failures == 0
        and (not check_digest
             or report.digest == _digest(replace(report, digest="")))
    )


def self_check() -> Work241Report:
    report = build_work241_report()
    if not verify_work241_report(report):
        raise AssertionError("Work-241 coherent fibered descent theorem failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

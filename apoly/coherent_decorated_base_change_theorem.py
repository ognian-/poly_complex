"""Work 228: coherent decorated base-change theorem selected by Work 227.

The generic core concerns bounded finite free integral chain complexes.  A
supplied homotopy square induces the forced corrected cone map; corrections
paste strictly; a supplied secondary homotopy compares direct and pasted
choices; and arbitrary integral coefficient maps transport all of this by
Kronecker extension.  Sparse compatible restrictions glue as a separate
lemma, applied here only to the frozen interacting indexed schema.

Decoration meaning remains admission data.  The theorem does not infer
branches, ETP cells, factor completeness, HDAG equivalence, or a preferred
extraction representation from a chain homotopy square.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import branch_coefficient_corrections as branch
from . import coherence_aware_extraction as extraction
from . import coherent_base_change_tournament as tournament
from . import copy_conormal_correction_transport as conormal
from . import correction_composition_coherence as composition
from . import decorated_sector_corrections as sectors
from . import etp_correction_cells as etp
from . import hdag_transition_resolution_bridge as hdag
from . import homotopy_corrected_cone as cone
from . import indexed_corrected_descent as indexed


WORK228_IDENTIFIER = "Coh_poly/work228-coherent-decorated-base-change-theorem/v1"
EXPECTED_REPORT_DIGEST = "f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244"
SOURCE_PINS = (
    ("apoly/coherent_base_change_tournament.py",
     "d341214f0b2be732cef59becf947091a7be8e5e0f2e308dfc869be1c2971c1e5"),
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/branch_coefficient_corrections.py",
     "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011"),
    ("apoly/copy_conormal_correction_transport.py",
     "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d"),
    ("apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
    ("apoly/hdag_transition_resolution_bridge.py",
     "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e"),
    ("apoly/indexed_corrected_descent.py",
     "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be"),
    ("apoly/coherence_aware_extraction.py",
     "8c5cc077f32e9b5e93e76f06ff490be7b08d29b047bafc003ca58f5a4254e9f9"),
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


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _chains_equal(left: cone.Chain, right: cone.Chain) -> bool:
    return left.ranks == right.ranks and _maps_equal(left.boundaries,
                                                      right.boundaries)


def _square_equal(left: cone.HomotopySquare,
                  right: cone.HomotopySquare) -> bool:
    return (all(_chains_equal(a, b) for a, b in zip(
        (left.rich_top, left.shared_top, left.rich_bottom, left.shared_bottom),
        (right.rich_top, right.shared_top, right.rich_bottom, right.shared_bottom),
        strict=True))
        and all(_maps_equal(getattr(left, field), getattr(right, field)) for field in
                ("fold_top", "fold_bottom", "rich_vertical", "shared_vertical",
                 "correction")))


def _tensor_chain(chain: cone.Chain, rank: int, identifier: str) -> cone.Chain:
    if rank < 0:
        raise ValueError("coefficient rank must be nonnegative")
    identity = _identity(rank)
    result = cone.Chain(identifier, tuple(rank * row for row in chain.ranks),
                        tuple(row.tensor_product(identity)
                              for row in chain.boundaries))
    if not cone.chain_ok(result):
        raise AssertionError("coefficient extension broke the chain law")
    return result


def coefficient_change_square(square: cone.HomotopySquare, coefficient,
                              identifier: str) -> cone.HomotopySquare:
    """Transport a homotopy square along any integral coefficient matrix.

    If ``u: Z^k -> Z^l``, upper chains are tensored with ``Z^k``, lower
    chains with ``Z^l``, and vertical maps/Q with ``u``.  No invertibility is
    required.
    """
    if not cone.homotopy_square_ok(square):
        raise ValueError("coefficient transport requires a homotopy square")
    k, ell = coefficient.ncols(), coefficient.nrows()
    ik, il = _identity(k), _identity(ell)
    lift = lambda maps, value: tuple(row.tensor_product(value) for row in maps)
    result = cone.HomotopySquare(
        identifier,
        _tensor_chain(square.rich_top, k, identifier + "/C"),
        _tensor_chain(square.shared_top, k, identifier + "/A"),
        _tensor_chain(square.rich_bottom, ell, identifier + "/D"),
        _tensor_chain(square.shared_bottom, ell, identifier + "/B"),
        lift(square.fold_top, ik), lift(square.fold_bottom, il),
        lift(square.rich_vertical, coefficient),
        lift(square.shared_vertical, coefficient),
        lift(square.correction, coefficient),
    )
    if not cone.homotopy_square_ok(result) or not cone.corrected_cone_map_ok(result):
        raise AssertionError("coefficient-change theorem failed")
    return result


def explicit_cone_inverse(square: cone.HomotopySquare):
    """Return the triangular inverse when R and S are unimodular degreewise."""
    from sage.all import ZZ, matrix
    if not cone.homotopy_square_ok(square):
        raise ValueError("inverse requires a homotopy square")
    length = len(square.rich_top.ranks)
    result = []
    for n in range(length + 1):
        s = square.shared_vertical[n] if n < length else _zero(0, 0)
        r = square.rich_vertical[n - 1] if n else _zero(0, 0)
        if s.nrows() != s.ncols() or r.nrows() != r.ncols() \
                or (s.nrows() and abs(int(s.det())) != 1) \
                or (r.nrows() and abs(int(r.det())) != 1):
            raise ValueError("vertical maps are not degreewise integral isomorphisms")
        si = matrix(ZZ, s.inverse()) if s.nrows() else _zero(0, 0)
        ri = matrix(ZZ, r.inverse()) if r.nrows() else _zero(0, 0)
        q = square.correction[n - 1] if n else _zero(s.nrows(), 0)
        upper_right = si * q * ri
        result.append(matrix.block(ZZ, [
            [si, upper_right],
            [_zero(ri.nrows(), si.ncols()), ri],
        ]))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_identities: tuple[str, ...]
    generic_chain_clause_count: int
    bounded_schema_clause_count: int
    semantic_fields_inferred: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ConeCertificate:
    homotopy_square: bool
    corrected_cone_chain_map: bool
    forced_upper_right_block: str
    strict_specialization: bool
    inverse_formula: str
    inverse_checks: int
    inverse_failures: int
    missing_Q_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    weak_comparison_chain_map: bool
    weak_comparison_isomorphism: bool
    literal_kernel_map_exists_on_nonstrict_fixture: bool
    kernel_failure: str
    digest: str


def _cone_certificate() -> ConeCertificate:
    square = cone._positive_square()
    maps = cone.cone_comparison(square, -1)
    inverse = explicit_cone_inverse(square)
    checks = []
    for n, row in enumerate(maps):
        checks.extend((inverse[n] * row == _identity(row.ncols()),
                       row * inverse[n] == _identity(row.nrows())))
    weak = cone._nonequivalence_square()
    # F=0, G=id, R=id on the positive fixture: 1 lies in ker(F_0), while
    # G_0 R_0(1)=1.  Q witnesses a boundary correction but not a literal
    # degreewise kernel restriction.
    from sage.all import ZZ, vector
    witness = vector(ZZ, (1,))
    kernel_maps = (square.fold_top[0] * witness == 0,
                   square.fold_bottom[0] * square.rich_vertical[0] * witness == 0)
    return _seal(ConeCertificate(
        cone.homotopy_square_ok(square), cone.corrected_cone_map_ok(square),
        "-Q", cone.cone_comparison(cone._strict_square(), -1)
        == cone.cone_comparison(cone._strict_square(), 0),
        "[[S^-1,S^-1 Q R^-1],[0,R^-1]]",
        len(checks), sum(not row for row in checks),
        tuple(int(row.rank()) for row in cone.comparison_residuals(square, 0)),
        tuple(int(row.rank()) for row in cone.comparison_residuals(square, 1)),
        cone.corrected_cone_map_ok(weak),
        cone.degreewise_integral_isomorphism(cone.cone_comparison(weak, -1)),
        all(kernel_maps),
        "Q repairs the cone differential but R need not send ker(F) into ker(G)", "",
    ))


@dataclass(frozen=True, slots=True)
class CompositionCertificate:
    formula: str
    composite_square_exact: bool
    cone_composition_exact: bool
    associativity_exact: bool
    direct_minus_paste_formula: str
    secondary_cycle_closed: bool
    cone_homotopy_formula: str
    cone_homotopy_exact: bool
    obstructed_cycle_has_filler: bool
    digest: str


def _composition_certificate() -> CompositionCertificate:
    first = composition._fold_step(0, 1, "theorem/first")
    second = composition._fold_step(1, 3, "theorem/second")
    composite = composition.compose_corrections(first, second,
                                                "theorem/composite")
    record = composition._composition_record()
    secondary = composition._secondary_record()
    obstruction = composition._secondary_obstruction()
    return _seal(CompositionCertificate(
        "Q_21=Q_2 R_1+S_2 Q_1", cone.homotopy_square_ok(composite),
        composition.cone_composition_ok(first, second),
        record.correction_associative and record.cone_composition_associative,
        "Q_direct-Q_paste=dH-Hd", secondary.secondary_cycle_closed,
        "L_H=[[0,-H],[0,0]]", secondary.cone_homotopy_identity,
        obstruction.secondary_filler_exists, "",
    ))


@dataclass(frozen=True, slots=True)
class CoefficientCertificate:
    theorem_formula: str
    arbitrary_integral_map_allowed: bool
    invertibility_required: bool
    rectangular_test_shape: tuple[int, int]
    rectangular_square_exact: bool
    coefficient_composition_exact: bool
    cone_composition_exact: bool
    wrong_order_type_rejected: bool
    branch_lift_is_generic_instance: bool
    conormal_lift_is_generic_instance: bool
    conormal_map: tuple[tuple[int, ...], ...]
    branch_map: tuple[tuple[int, ...], ...]
    digest: str


def _coefficient_certificate() -> CoefficientCertificate:
    from sage.all import ZZ, matrix
    u = matrix(ZZ, ((1,), (1,)))       # Z -> Z^2
    v = matrix(ZZ, ((1, 0),))          # Z^2 -> Z
    first = composition._fold_step(0, 1, "coeff/first")
    second = composition._fold_step(1, 3, "coeff/second")
    lifted_first = coefficient_change_square(first, u, "coeff/first-u")
    lifted_second = coefficient_change_square(second, v, "coeff/second-v")
    lifted_composite = composition.compose_corrections(
        lifted_first, lifted_second, "coeff/pasted")
    base_composite = composition.compose_corrections(first, second,
                                                     "coeff/base-pasted")
    direct = coefficient_change_square(base_composite, v * u,
                                       "coeff/direct-vu")
    branch_generic = coefficient_change_square(
        sectors._eml_square(), _identity(2), "coeff/branch-generic")
    branch_actual = branch._lift_square(sectors._eml_square())
    conormal_generic = coefficient_change_square(
        sectors._factor_square(), u, "coeff/conormal-generic")
    conormal_actual = conormal._refined_factor_square()
    wrong_order_rejected = (u * v).nrows() != (v * u).nrows() \
        or (u * v).ncols() != (v * u).ncols()
    return _seal(CoefficientCertificate(
        "(C,A) tensor Z^k; (D,B) tensor Z^l; (R,S,Q) tensor u",
        True, False, (u.nrows(), u.ncols()),
        cone.homotopy_square_ok(lifted_first),
        _square_equal(lifted_composite, direct),
        _maps_equal(cone.cone_comparison(lifted_composite, -1),
                    cone.cone_comparison(direct, -1)),
        wrong_order_rejected, _square_equal(branch_generic, branch_actual),
        _square_equal(conormal_generic, conormal_actual),
        tuple(tuple(int(value) for value in row) for row in u.rows()),
        ((1, 0), (0, 1)), "",
    ))


def _support_dictionary(support):
    result = {}
    for target, source, coefficient in support:
        key = (target, source)
        if key in result and result[key] != coefficient:
            raise ValueError("one sparse map assigns two coefficients to one entry")
        result[key] = coefficient
    return result


def glue_sparse_support(left, right):
    """Unique union of sparse maps that literally agree on common entries."""
    result = _support_dictionary(left)
    for key, coefficient in _support_dictionary(right).items():
        if key in result and result[key] != coefficient:
            raise ValueError("overlap coefficient conflict")
        result[key] = coefficient
    return frozenset((target, source, coefficient)
                     for (target, source), coefficient in result.items())


@dataclass(frozen=True, slots=True)
class IndexedCertificate:
    ambient_size: int
    left_blocks: tuple[int, ...]
    right_blocks: tuple[int, ...]
    intersection_blocks: tuple[int, ...]
    union_blocks: tuple[int, ...]
    basis_role_checks: int
    basis_role_failures: int
    map_role_checks: int
    map_role_failures: int
    correction_glues_exactly: bool
    unique_sparse_gluing: bool
    conflict_rejected: bool
    corrected_square_count: int
    maximum_materialized_basis_cells: int
    ambient_iterations: int
    generic_descent_claimed: bool
    digest: str


def _indexed_certificate() -> IndexedCertificate:
    n = 10**12
    left = indexed._observe(n, (0, 1))
    right = indexed._observe(n, (1, 2))
    intersection = indexed._observe(n, (1,))
    union = indexed._observe(n, (0, 1, 2))
    lb, rb = indexed._graph_basis(left), indexed._graph_basis(right)
    ib, ub = indexed._graph_basis(intersection), indexed._graph_basis(union)
    lm, rm = indexed._map_support(left), indexed._map_support(right)
    im, um = indexed._map_support(intersection), indexed._map_support(union)
    basis_checks = tuple(lb[name] & rb[name] == ib[name]
                         and lb[name] | rb[name] == ub[name] for name in lb)
    map_checks = tuple(lm[name] & rm[name] == im[name]
                       and glue_sparse_support(lm[name], rm[name]) == um[name]
                       for name in lm)
    overlap = next(iter(im["Q0"]))
    target, source, coefficient = overlap
    conflicting = frozenset((target2, source2,
                              coefficient + 1 if (target2, source2)
                              == (target, source) else value)
                             for target2, source2, value in rm["Q0"])
    conflict_rejected = False
    try:
        glue_sparse_support(lm["Q0"], conflicting)
    except ValueError:
        conflict_rejected = True
    observations = (left, right, intersection, union)
    materialized = tuple(sum(len(row) for row in indexed._graph_basis(obs).values())
                         for obs in observations)
    return _seal(IndexedCertificate(
        n, left.blocks, right.blocks, intersection.blocks, union.blocks,
        len(basis_checks), sum(not row for row in basis_checks),
        len(map_checks), sum(not row for row in map_checks),
        glue_sparse_support(lm["Q0"], rm["Q0"]) == um["Q0"],
        all(map_checks), conflict_rejected,
        sum(cone.homotopy_square_ok(obs.square)
            and cone.corrected_cone_map_ok(obs.square) for obs in observations),
        max(materialized), 0, False, "",
    ))


@dataclass(frozen=True, slots=True)
class DecorationAdmission:
    identifier: str
    chain_clause: str
    admitted_extra_meaning: tuple[str, ...]
    extra_meaning_inferred: bool
    positive: bool
    exact_boundary: str
    digest: str


def _admissions(coefficient: CoefficientCertificate,
                indexed_result: IndexedCertificate) -> tuple[DecorationAdmission, ...]:
    proof = etp._pasting_record()
    secondary = etp._secondary_panel()
    lineage = hdag._lineage_record()
    extraction_report = extraction.build_work226_report()
    return tuple(_seal(row) for row in (
        DecorationAdmission(
            "factor", "nonzero corrected square; coefficient map [1,1]^T",
            ("occurrence interface", "COPY conormal diagonal"), False,
            coefficient.conormal_lift_is_generic_instance,
            "factor Q has no ETP adapter and residue observers collide", ""),
        DecorationAdmission(
            "guarded-eml", "nonzero corrected square and degreewise cone isomorphism",
            ("positivity guard", "left/right occurrence interface"), False,
            cone.corrected_cone_map_ok(sectors._eml_square()),
            "the chain theorem does not manufacture the analytic guard", ""),
        DecorationAdmission(
            "branch", "rank-two coefficient extension and strict deck composite",
            ("sheet", "affine pi*i constant", "value and first jet"), False,
            coefficient.branch_lift_is_generic_instance,
            "one-sided deck action fails and the discriminant is excluded", ""),
        DecorationAdmission(
            "etp", "declared rewrite:2, paste, and rewrite:3 cells",
            ("path", "trace", "orientation", "signature", "declaration"), False,
            proof.composite_Q_formula_exact and secondary.cell.induced_cone_homotopy_exact,
            "parallel routes or Q alone do not create a proof cell", ""),
        DecorationAdmission(
            "hdag-work2", "strict Q=0 comparison into transition resolution",
            ("lineage state", "same-fiber transition", "history relation"), False,
            lineage.transition_cone_homology_free_ranks == (0, 0, 0),
            "the induced cone map is not a quasi-isomorphism", ""),
        DecorationAdmission(
            "indexed", "four nonzero corrected restrictions glue sparsely",
            ("index", "shared incidence", "one-step halo"), False,
            indexed_result.correction_glues_exactly,
            "one cyclic schema is not generic descent", ""),
        DecorationAdmission(
            "extraction", "typed queries retain selected theorem interfaces",
            ("required interface", "declared cost algebra"), False,
            extraction.verify_work226_report(extraction_report),
            "the lazy indexed correction query is infeasible", ""),
    ))


@dataclass(frozen=True, slots=True)
class FailedFormulation:
    identifier: str
    tempting_statement: str
    retained_good_data: tuple[str, ...]
    failed_data: tuple[str, ...]
    first_failed_datum: str
    rejected: bool
    reopening_data: tuple[str, ...]
    digest: str


def _failed_formulation() -> FailedFormulation:
    return _seal(FailedFormulation(
        "universal-all-decoration-base-change",
        "the corrected chain square automatically supplies every decoration, generic descent, equivalent HDAG resolutions, and a canonical extracted realization",
        ("forced corrected cone map", "strict correction composition",
         "secondary comparison when H is supplied", "integral coefficient transport"),
        ("no lazy-indexed extraction candidate", "factor Q has no ETP adapter",
         "no swap-invariant integral conormal retraction",
         "branch logarithm is undefined at the discriminant",
         "HDAG strict cone comparison is not a quasi-isomorphism"),
        tournament.build_work227_report().first_rejected_expansion, True,
        ("construct an indexed coherence-aware candidate",
         "supply carrier-specific proof adapters",
         "change coefficients or provide an asymmetric collapse",
         "provide singular branch charts",
         "supply a resolution equivalence rather than endpoint equality"), "",
    ))


@dataclass(frozen=True, slots=True)
class TheoremControls:
    Q_inferred_from_defect: bool
    wrong_Q_sign_allowed: bool
    cone_comparison_called_equivalence_without_vertical_data: bool
    kernel_transport_inferred_from_homotopy_square: bool
    secondary_filler_inferred_from_cycle: bool
    coefficient_map_inferred_from_rank: bool
    coefficient_map_required_invertible: bool
    branch_meaning_inferred: bool
    proof_cell_inferred: bool
    hdag_equivalence_inferred: bool
    factor_completeness_inferred: bool
    generic_descent_claimed: bool
    cost_canonicalized: bool
    indexed_extraction_gap_patched: bool
    dimension_ontology: bool
    theory12_mutated: bool
    ledger12_mutated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work228Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    tournament_selection: str
    theorem: TheoremStatement
    cone: ConeCertificate
    composition: CompositionCertificate
    coefficient: CoefficientCertificate
    indexed: IndexedCertificate
    admissions: tuple[DecorationAdmission, ...]
    failed_formulation: FailedFormulation
    controls: TheoremControls
    generic_clause_count: int
    independent_positive_sector_count: int
    admitted_decoration_count: int
    indexed_schema_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work228_report() -> Work228Report:
    theorem = _seal(TheoremStatement(
        "coherent-decorated-base-change",
        (
            "four bounded finite free integral chain complexes and chain maps F,G,R,S",
            "a supplied degree-one Q with GR-SF=dQ+Qd",
            "degreewise unimodular R,S only for the cone-isomorphism conclusion",
            "typed composable squares for Q21=Q2 R1+S2 Q1",
            "a supplied degree-two H only for direct-versus-pasted coherence",
            "an explicit integral coefficient map u:Z^k->Z^l for coefficient change",
            "literal overlap agreement and incidence closure for sparse gluing",
        ),
        (
            "M_Q=[[S,-Q],[0,R]] is a chain map of mapping cones",
            "unimodular R,S give inverse [[S^-1,S^-1 Q R^-1],[0,R^-1]]",
            "corrected cone maps compose strictly with Q21",
            "Qdirect-Qpaste=dH-Hd gives cone homotopy [[0,-H],[0,0]]",
            "Kronecker extension along arbitrary integral u preserves correction and composition",
            "compatible sparse restrictions have a unique union",
            "factor, EML, branch, conormal, ETP, HDAG, and indexed meanings require separate admission",
        ),
        (
            "dCone=[[d,F],[0,-d]] forces the upper-right block -Q",
            "block multiplication forces Q21=Q2 R1+S2 Q1",
            "the shifted cone block forces -H",
            "(XY) tensor (vu)=(X tensor v)(Y tensor u)",
            "literal sparse agreement makes union unique entry by entry",
        ), 6, 1, (), "",
    ))
    cone_result = _cone_certificate()
    composition_result = _composition_certificate()
    coefficient_result = _coefficient_certificate()
    indexed_result = _indexed_certificate()
    admissions = _admissions(coefficient_result, indexed_result)
    report = Work228Report(
        WORK228_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        tournament.build_work227_report().selected_theorem,
        theorem, cone_result, composition_result, coefficient_result,
        indexed_result, admissions, _failed_formulation(),
        _seal(TheoremControls(*((False,) * 17), "")),
        theorem.generic_chain_clause_count,
        sum(cone.corrected_cone_map_ok(square)
            for square in (sectors._factor_square(), sectors._eml_square())),
        len(admissions), 1, 18, 0,
        "the selected coherent base-change spine is exact and composable, admits arbitrary integral coefficient change, and supports a bounded indexed gluing corollary while decoration meanings remain independent",
        (
            "branch and conormal transport are instances of one rectangular coefficient-change law",
            "coefficient change composes with correction pasting even when the coefficient map is not invertible",
            "homotopy commutation repairs cone naturality but not literal kernel naturality",
            "proof cells and analytic branch data sit over the same chain spine without being inferred by it",
            "object-per-dimension duties appear as chain, correction, and coherence degrees rather than fixed operations",
        ),
        (
            "not every square defect admits Q",
            "a corrected cone map is not automatically an equivalence",
            "nonstrict homotopy squares do not automatically map literal kernels",
            "a closed correction cycle need not admit H",
            "coefficient transport does not infer coefficient semantics",
            "branch transport is not extended through the discriminant",
            "ETP constructors require explicit adapters and declarations",
            "HDAG endpoint equality does not imply resolution equivalence",
            "one indexed schema is not a generic descent theorem",
            "no extraction winner or cost algebra is canonical",
            "no bicategory, stack, sheaf, compiler IR, or dimension ontology is claimed",
        ), "",
    )
    return _seal(report)


def verify_work228_report(report: Work228Report, *, check_files=True,
                          check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work228Report or report.identifier != WORK228_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not report.source_pins_ok):
            return False
        if report.tournament_selection != "coherent-decorated-base-change":
            return False
        if report.theorem.identifier != report.tournament_selection \
                or report.theorem.semantic_fields_inferred:
            return False
        c = report.cone
        if not (c.homotopy_square and c.corrected_cone_chain_map
                and c.forced_upper_right_block == "-Q" and c.strict_specialization
                and c.inverse_failures == 0 and c.inverse_checks > 0
                and any(c.missing_Q_residual_ranks) and any(c.wrong_sign_residual_ranks)
                and c.weak_comparison_chain_map and not c.weak_comparison_isomorphism
                and not c.literal_kernel_map_exists_on_nonstrict_fixture):
            return False
        p = report.composition
        if not (p.composite_square_exact and p.cone_composition_exact
                and p.associativity_exact and p.secondary_cycle_closed
                and p.cone_homotopy_exact and not p.obstructed_cycle_has_filler):
            return False
        k = report.coefficient
        if not (k.arbitrary_integral_map_allowed and not k.invertibility_required
                and k.rectangular_test_shape == (2, 1)
                and k.rectangular_square_exact and k.coefficient_composition_exact
                and k.cone_composition_exact and k.wrong_order_type_rejected
                and k.branch_lift_is_generic_instance
                and k.conormal_lift_is_generic_instance):
            return False
        i = report.indexed
        if not (i.ambient_size == 10**12 and i.basis_role_failures == 0
                and i.map_role_failures == 0 and i.correction_glues_exactly
                and i.unique_sparse_gluing and i.conflict_rejected
                and i.corrected_square_count == 4
                and i.maximum_materialized_basis_cells <= 80
                and i.ambient_iterations == 0 and not i.generic_descent_claimed):
            return False
        if len(report.admissions) != 7 or not all(row.positive for row in report.admissions) \
                or any(row.extra_meaning_inferred for row in report.admissions):
            return False
        if not report.failed_formulation.rejected \
                or report.failed_formulation.first_failed_datum \
                != "the lazy-indexed-correction extraction query has no admissible candidate":
            return False
        if any(value for key, value in asdict(report.controls).items() if key != "digest"):
            return False
        return (
            (report.generic_clause_count, report.independent_positive_sector_count,
             report.admitted_decoration_count, report.indexed_schema_count)
            == (6, 2, 7, 1)
            and report.attack_count == 18 and report.attack_failures == 0
            and len(report.discoveries) == 5 and len(report.nonclaims) == 11
        )
    except (AttributeError, IndexError, KeyError, OSError, StopIteration,
            TypeError, ValueError):
        return False


def focused_attacks(report: Work228Report) -> tuple[tuple[str, bool], ...]:
    admissions = {row.identifier: row for row in report.admissions}
    return (
        ("missing-Q", any(report.cone.missing_Q_residual_ranks)),
        ("wrong-Q-sign", any(report.cone.wrong_sign_residual_ranks)),
        ("comparison-implies-equivalence", not report.cone.weak_comparison_isomorphism),
        ("kernel-transport-inferred", not report.cone.literal_kernel_map_exists_on_nonstrict_fixture),
        ("composition-not-literal", report.composition.cone_composition_exact),
        ("secondary-sign", report.composition.cone_homotopy_exact),
        ("cycle-implies-H", not report.composition.obstructed_cycle_has_filler),
        ("coefficient-invertibility", not report.coefficient.invertibility_required),
        ("coefficient-order", report.coefficient.wrong_order_type_rejected),
        ("branch-not-generic-instance", report.coefficient.branch_lift_is_generic_instance),
        ("conormal-not-generic-instance", report.coefficient.conormal_lift_is_generic_instance),
        ("branch-meaning-inferred", not admissions["branch"].extra_meaning_inferred),
        ("proof-cell-inferred", not admissions["etp"].extra_meaning_inferred),
        ("hdag-equivalence", "not a quasi-isomorphism" in admissions["hdag-work2"].exact_boundary),
        ("overlap-conflict", report.indexed.conflict_rejected),
        ("generic-descent", not report.indexed.generic_descent_claimed),
        ("indexed-gap-patched", report.failed_formulation.rejected),
        ("ontology", not report.controls.dimension_ontology),
    )


def self_check() -> Work228Report:
    report = build_work228_report()
    if not verify_work228_report(report):
        raise AssertionError("Work-228 theorem verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-228 focused attack failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

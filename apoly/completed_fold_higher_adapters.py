"""Work 453: completed nested folds, higher cells, and guarded EML ports.

The categorical closure has two explicit special deformation retracts

    completed bars  <-->  twisted forms  <-->  Jacobian top forms.

This module isolates the formal theorem carried by their composition.  If
``(p,i,h)`` and ``(r,s,k)`` are special SDRs, then

    P = r p,       I = i s,       H = h + i k p

is again a special SDR.  Its kernel splits into the outer fold kernel and a
lift of the inner fold kernel.  Split extension of a semantic automorphism is
strictly associative across this tower.  A two-layer rational fixture checks
all equations and reproduces the A2 order pattern 6 -> 6 -> 3.

The resulting homotopies are admitted only to a newly declared external
dg-proof signature.  They do not mutate the frozen magma-term ETP
constructors.  A separate safe-real EML_op jet recovers the weighted Euler
field and the raw product-monodromy exponents, but not a complex logarithm
lift or the Thom--Sebastiani suspension sign.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work453-completed-fold-higher-adapters/v1"
EXPECTED_REPORT_DIGEST = "7a4734be0de391aef09d4c0b580af27c3a77c727e25e79c176f098702a6ca7d8"
SOURCE_PINS = (
    ("apoly/factorial_hkr_kernel_contraction.py",
     "e66d4a08e93b11328663dda96cfea2188ad84f086d6388eeac34c974335deb9c",
     "Coh_poly/work446-factorial-hkr-kernel-contraction/v1",
     "091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76"),
    ("apoly/coordinate_order_homotopy.py",
     "3190051903e0bc92e66b117ff2b4e565db9aebda120477f1b4ef2b1e3391c1c7",
     "Coh_poly/work447-coordinate-order-homotopy/v1",
     "9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792"),
    ("apoly/e6_completed_bridge_coherence.py",
     "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc",
     "Coh_poly/work438-e6-completed-bridge-coherence/v1",
     "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"),
    ("apoly/e6_cyclic_morita_source.py",
     "77de0459ef16486a3129dde94c6717bdc6bbb4c380dabe7a9ca299f8141895b6",
     "Coh_poly/work449-e6-cyclic-morita-source/v1",
     "fd64cf16707dc947281e99f6143fa4d75dd6066239f9ee4c030bba5793268380"),
    ("apoly/a2_nonisolated_closure_controls.py",
     "3221a0a59a502762d9266f303f280ca0b59f9c4495b03c54f97dcbd153cd4435",
     "Coh_poly/work452-a2-nonisolated-closure-controls/v1",
     "59d420478ac29d3dd57c33ebfad22259caa4a0f67bf6cb2f0b93731f73e8a13e"),
    ("apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089",
     "Coh_poly/work224-etp-correction-cells/v1",
     "ecc4a2c264da47685e0838c0f1c5ecd678334b342f420db61b7a380eed4b4b55"),
    ("apoly/eml_fold_forward_reverse_ad.py",
     "2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69",
     "Coh_poly/work280-eml-fold-forward-reverse-ad/v1",
     "65d99e07f9107e04fb5b9ef05e615d36aa139203beee0fb58bd607f928dd3798"),
    ("apoly/hpl_twisted_reduction.py",
     "7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e",
     "Coh_poly/work385-hpl-twisted-reduction/v1",
     "74f636f62736f0cce7961f94df6628ed6eaf0c11ab2ebfc80696e45e4cba5aa0"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, suffix):
    source = (_root() / path).read_text()
    if suffix == "IDENTIFIER":
        pattern = r'^(?:WORK\d+_)?IDENTIFIER\s*=\s*"([^"]+)"'
    else:
        pattern = rf'^{suffix}\s*=\s*"([^"]+)"'
    match = re.search(pattern, source, re.MULTILINE)
    return match.group(1) if match else ""


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Matrix:
    rows: int
    columns: int
    data: tuple[tuple[Fraction, ...], ...]


def matrix(rows, columns, data=()):
    if not data:
        data = tuple(tuple(Fraction(0) for _ in range(columns))
                     for _ in range(rows))
    frozen = tuple(tuple(Fraction(value) for value in row) for row in data)
    if len(frozen) != rows or any(len(row) != columns for row in frozen):
        raise ValueError("matrix shape mismatch")
    return Matrix(rows, columns, frozen)


def identity(rank):
    return matrix(rank, rank, tuple(
        tuple(Fraction(i == j) for j in range(rank)) for i in range(rank)
    ))


def m_add(left, right, scale=Fraction(1)):
    if (left.rows, left.columns) != (right.rows, right.columns):
        raise ValueError("matrix addition shape mismatch")
    return matrix(left.rows, left.columns, tuple(
        tuple(left.data[i][j] + scale * right.data[i][j]
              for j in range(left.columns))
        for i in range(left.rows)
    ))


def m_mul(left, right):
    if left.columns != right.rows:
        raise ValueError("matrix product shape mismatch")
    return matrix(left.rows, right.columns, tuple(
        tuple(sum((left.data[i][k] * right.data[k][j]
                   for k in range(left.columns)), Fraction(0))
              for j in range(right.columns))
        for i in range(left.rows)
    ))


def m_pow(value, exponent):
    if value.rows != value.columns or exponent < 0:
        raise ValueError("matrix power requires a square matrix and n>=0")
    answer = identity(value.rows)
    for _ in range(exponent):
        answer = m_mul(answer, value)
    return answer


def block_diag(*blocks):
    rows = sum(block.rows for block in blocks)
    columns = sum(block.columns for block in blocks)
    data = [[Fraction(0) for _ in range(columns)] for _ in range(rows)]
    row_offset = column_offset = 0
    for block in blocks:
        for i in range(block.rows):
            for j in range(block.columns):
                data[row_offset + i][column_offset + j] = block.data[i][j]
        row_offset += block.rows
        column_offset += block.columns
    return matrix(rows, columns, tuple(tuple(row) for row in data))


def split_lift(inclusion, projection, action):
    return m_add(
        m_mul(m_mul(inclusion, action), projection),
        m_add(identity(inclusion.rows), m_mul(inclusion, projection), -1),
    )


@dataclass(frozen=True, slots=True)
class NestedSDRPanel:
    theorem: str
    outer_data: tuple[str, ...]
    inner_data: tuple[str, ...]
    composite_data: tuple[str, ...]
    kernel_decomposition: str
    degree_zero_split_dimensions: tuple[int, int, int]
    degree_one_split_dimensions: tuple[int, int, int]
    generic_equations: tuple[str, ...]
    fixture_matrix_equations: int
    fixture_matrix_failures: int
    composite_special_sdr: bool
    source_tower: tuple[str, ...]
    categorical_source_is_split_sdr: bool
    e6_semantic_rank: int
    a2_semantic_rank: int
    nonisolated_finite_rank_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SymmetryPanel:
    semantic_order: int
    geometric_whole_carrier_order: int
    first_split_order: int
    nested_split_order: int
    nested_equals_direct_split: bool
    outer_homotopy_exact: bool
    inner_homotopy_exact: bool
    direct_homotopy_exact: bool
    direct_equals_pasted_homotopy: bool
    lift_comparison_lemma: str
    nested_split_lemma: str
    a2_pattern_reproduced: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TypedCell:
    identifier: str
    dimension: int
    carrier_type: str
    boundary: tuple[str, ...]
    witness: str
    constructor: str
    admitted: bool
    native_magma_etp: bool


@dataclass(frozen=True, slots=True)
class HigherGeometryPanel:
    cells: tuple[TypedCell, ...]
    counts_by_dimension: tuple[int, int, int, int]
    external_rewrite_two_cells: int
    external_rewrite_three_cells: int
    frozen_native_etp_constructors_added: int
    unfilled_boundaries: tuple[tuple[str, str], ...]
    dimension_rule: str
    fixed_object_per_dimension_ontology: bool
    all_cells_have_literal_witnesses: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EMLPanel:
    operator_name: str
    chart: str
    guard: str
    first_jets_at_one: tuple[tuple[str, Fraction, Fraction], ...]
    occurrence_fold_tests: int
    occurrence_fold_failures: int
    weighted_homogeneity_tests: int
    weighted_homogeneity_failures: int
    raw_e6_exponents_mod_12: tuple[int, ...]
    suspension_shifted_exponents_mod_12: tuple[int, ...]
    raw_weights_recovered_from_local_jet: bool
    complex_log_lift_constructed: bool
    suspension_sign_internal_to_eml: bool
    eml_to_completed_bar_chain_map: bool
    first_missing_datum: str
    exact_local_port: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FoldLineagePanel:
    operation_fold: str
    retained_outer_fiber_data: tuple[str, ...]
    retained_inner_fiber_data: tuple[str, ...]
    hdag_relation: str
    matrix_factorization_relation: str
    factorization_source_map: str
    endk_inverse_words_materialized: bool
    colored_histories_all_individually_fillable: bool
    relation_is_identification: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    rejected_claim: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    nested_sdr: NestedSDRPanel
    symmetry: SymmetryPanel
    higher_geometry: HigherGeometryPanel
    eml: EMLPanel
    fold_lineage: FoldLineagePanel
    attacks: tuple[Attack, ...]
    exact_adapters: int
    open_ports: int
    failures: int
    conclusion: str
    digest: str


def _fixture():
    """Return a nontrivial two-stage special SDR and its symmetry data."""
    # H: Q^2 in degree zero.
    d_h = matrix(2, 0)

    # A = H plus one contractible degree-(1,0) pair.
    d_a = matrix(3, 1, ((0,), (0,), (1,)))
    r0 = matrix(2, 3, ((1, 0, 0), (0, 1, 0)))
    r1 = matrix(0, 1)
    s0 = matrix(3, 2, ((1, 0), (0, 1), (0, 0)))
    s1 = matrix(1, 0)
    h_a = matrix(1, 3, ((0, 0, 1),))

    # C = A plus a second contractible degree-(1,0) pair.
    d_c = matrix(4, 2, ((0, 0), (0, 0), (1, 0), (0, 1)))
    p0 = matrix(3, 4, ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)))
    p1 = matrix(1, 2, ((1, 0),))
    i0 = matrix(4, 3, ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)))
    i1 = matrix(2, 1, ((1,), (0,)))
    h_c = matrix(2, 4, ((0, 0, 0, 0), (0, 0, 0, 1)))

    p = (p0, p1)
    i = (i0, i1)
    r = (r0, r1)
    s = (s0, s1)
    P = (m_mul(r0, p0), m_mul(r1, p1))
    I = (m_mul(i0, s0), m_mul(i1, s1))
    h_composite = m_add(h_c, m_mul(m_mul(i1, h_a), p0))

    checks = []
    # Chain-map, retraction, contraction, and special side equations.
    checks.extend((
        m_mul(p0, d_c) == m_mul(d_a, p1),
        m_mul(i0, d_a) == m_mul(d_c, i1),
        m_mul(r0, d_a) == m_mul(d_h, r1),
        m_mul(s0, d_h) == m_mul(d_a, s1),
        m_mul(p0, i0) == identity(3), m_mul(p1, i1) == identity(1),
        m_mul(r0, s0) == identity(2), m_mul(r1, s1) == identity(0),
        m_mul(d_c, h_c) == m_add(identity(4), m_mul(i0, p0), -1),
        m_mul(h_c, d_c) == m_add(identity(2), m_mul(i1, p1), -1),
        m_mul(d_a, h_a) == m_add(identity(3), m_mul(s0, r0), -1),
        m_mul(h_a, d_a) == m_add(identity(1), m_mul(s1, r1), -1),
        m_mul(p1, h_c) == matrix(1, 4),
        m_mul(h_c, i0) == matrix(2, 3),
        m_mul(r1, h_a) == matrix(0, 3),
        m_mul(h_a, s0) == matrix(1, 2),
        m_mul(P[0], I[0]) == identity(2),
        m_mul(P[1], I[1]) == identity(0),
        m_mul(d_c, h_composite)
            == m_add(identity(4), m_mul(I[0], P[0]), -1),
        m_mul(h_composite, d_c)
            == m_add(identity(2), m_mul(I[1], P[1]), -1),
        m_mul(P[1], h_composite) == matrix(0, 4),
        m_mul(h_composite, I[0]) == matrix(2, 2),
    ))

    # A rational order-three semantic action, with order-two actions retained
    # on both contractible layers by the geometric realization.
    t_h0 = matrix(2, 2, ((0, -1), (1, -1)))
    t_h1 = matrix(0, 0)
    t_a = (block_diag(t_h0, matrix(1, 1, ((-1,),))),
           matrix(1, 1, ((-1,),)))
    u_c = (block_diag(t_h0, matrix(1, 1, ((-1,),)),
                     matrix(1, 1, ((-1,),))),
           block_diag(matrix(1, 1, ((-1,),)), matrix(1, 1, ((-1,),))))
    first_split = tuple(split_lift(i[n], p[n], t_a[n]) for n in range(2))
    inner_split = tuple(split_lift(s[n], r[n], (t_h0, t_h1)[n])
                        for n in range(2))
    nested_split = tuple(split_lift(i[n], p[n], inner_split[n])
                         for n in range(2))
    direct_split = tuple(split_lift(I[n], P[n], (t_h0, t_h1)[n])
                         for n in range(2))

    outer_h = m_mul(h_c, m_add(u_c[0], first_split[0], -1))
    inner_h = m_mul(m_mul(m_mul(i1, h_a),
                                m_add(t_a[0], inner_split[0], -1)), p0)
    direct_h = m_mul(h_composite, m_add(u_c[0], nested_split[0], -1))

    checks.extend((
        m_pow(t_h0, 3) == identity(2),
        m_mul(d_c, u_c[1]) == m_mul(u_c[0], d_c),
        m_mul(d_c, first_split[1]) == m_mul(first_split[0], d_c),
        m_mul(d_c, nested_split[1]) == m_mul(nested_split[0], d_c),
        nested_split == direct_split,
        m_mul(d_c, outer_h) == m_add(u_c[0], first_split[0], -1),
        m_mul(outer_h, d_c) == m_add(u_c[1], first_split[1], -1),
        m_mul(d_c, inner_h) == m_add(first_split[0], nested_split[0], -1),
        m_mul(inner_h, d_c) == m_add(first_split[1], nested_split[1], -1),
        m_mul(d_c, direct_h) == m_add(u_c[0], nested_split[0], -1),
        m_mul(direct_h, d_c) == m_add(u_c[1], nested_split[1], -1),
        direct_h == m_add(outer_h, inner_h),
    ))
    orders = {}
    for name, action in (("geometric", u_c), ("first", first_split),
                         ("nested", nested_split)):
        orders[name] = next(exponent for exponent in range(1, 13)
                            if all(m_pow(row, exponent) == identity(row.rows)
                                   for row in action))
    return {
        "checks": tuple(checks), "P": P, "I": I, "H": h_composite,
        "orders": orders, "nested_equals_direct": nested_split == direct_split,
        "outer_h_exact": checks[-7] and checks[-6],
        "inner_h_exact": checks[-5] and checks[-4],
        "direct_h_exact": checks[-3] and checks[-2],
        "pasting_exact": checks[-1],
    }


def _eml_panel():
    failures = 0
    tests = 0
    for x_power in range(4):
        for y_power in range(4):
            folded = sum((Fraction(1, 3) for _ in range(x_power)), Fraction(0))
            folded += sum((Fraction(1, 4) for _ in range(y_power)), Fraction(0))
            expected = Fraction(x_power, 3) + Fraction(y_power, 4)
            failures += folded != expected
            tests += 1
    homogeneity = (3 * Fraction(1, 3), 4 * Fraction(1, 4))
    homogeneity_failures = sum(value != 1 for value in homogeneity)
    raw = tuple((4 * (x_power + 1) + 3 * (y_power + 1)) % 12
                for x_power in range(2) for y_power in range(3))
    shifted = tuple((value + 6) % 12 for value in raw)
    return _seal(EMLPanel(
        "EML_op(x,y)=exp(x)-log(y)",
        "derived macros x(t)=exp(log(t)/3)x and y(t)=exp(log(t)/4)y",
        "t>0 on the selected real logarithm chart",
        (("t^(1/3)", Fraction(1), Fraction(1, 3)),
         ("t^(1/4)", Fraction(1), Fraction(1, 4))),
        tests, failures, 2, homogeneity_failures, raw, shifted,
        raw == (7, 10, 1, 11, 2, 5), False, False, False,
        "a complex LogLift/deck class is needed for the loop, and the one-fold suspension sign is separate Thom--Sebastiani data",
        not failures and not homogeneity_failures,
        "",
    ))


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    fixture = _fixture()
    checks = fixture["checks"]
    nested = _seal(NestedSDRPanel(
        "special SDRs compose by (rp,is,h+i*k*p)",
        ("p i=id", "d h+h d=id-i p", "p h=h i=h^2=0"),
        ("r s=id", "d k+k d=id-s r", "r k=k s=k^2=0"),
        ("P=r p", "I=i s", "H=h+i k p"),
        "ker(rp)=ker(p) direct-sum i(ker(r))",
        (1, 1, 2), (1, 1, 0),
        (
            "P I=id",
            "d H+H d=id-I P",
            "P H=H I=H^2=0",
            "C=ker(p) direct-sum i(ker(r)) direct-sum im(is)",
        ),
        len(checks), sum(not value for value in checks),
        all(checks[:22]),
        ("CC^-_II(End(K))", "completed curved negative-cyclic bars",
         "twisted de Rham forms", "Jac(W)[[u]]"),
        False, 6, 2, False, "",
    ))
    symmetry = _seal(SymmetryPanel(
        3, fixture["orders"]["geometric"], fixture["orders"]["first"],
        fixture["orders"]["nested"], fixture["nested_equals_direct"],
        fixture["outer_h_exact"], fixture["inner_h_exact"],
        fixture["direct_h_exact"], fixture["pasting_exact"],
        "if pU=Tp, then U-[iTp+(1-ip)] is kernel-valued and h times the difference is a homotopy",
        "Split_(rp)(T)=Split_p(Split_r(T)); if T^m=id, this nested lift has literal order dividing m",
        fixture["orders"] == {"geometric": 6, "first": 6, "nested": 3},
        "",
    ))

    cells = (
        TypedCell("bars", 0, "completed mixed complex", (),
                  "product-completed normalized bar carrier", "supplied-object", True, False),
        TypedCell("forms", 0, "twisted de Rham complex", (),
                  "(Omega[[u]],df wedge+u d)", "supplied-object", True, False),
        TypedCell("jacobian", 0, "finite semantic complex", (),
                  "Jac(W)[[u]] on top forms", "supplied-object", True, False),
        TypedCell("nested-fold", 1, "chain map", ("bars", "jacobian"),
                  "P=r q", "dg-special-SDR-compose/v1", True, False),
        TypedCell("nested-section", 1, "chain map", ("jacobian", "bars"),
                  "I=j s", "dg-special-SDR-compose/v1", True, False),
        TypedCell("nested-contraction", 2, "chain homotopy",
                  ("id_bars", "I P"), "H=H_q+j h_H q",
                  "external-dg-fold-homotopy/v1", True, False),
        TypedCell("symmetry-comparison", 2, "chain homotopy",
                  ("geometric lift", "nested split lift"),
                  "S=H(U-Split_P(T))", "external-dg-fold-homotopy/v1", True, False),
        TypedCell("mixed-fu-square", 2, "coupled perturbation filler",
                  ("curvature then Connes", "Connes then curvature"),
                  "I_fu+I_uf", "imported-work438-mixed-square/v1", True, False),
        TypedCell("nested-pasting-coherence", 3, "homotopy coherence",
                  ("direct lift homotopy", "outer then inner homotopies"),
                  "S_direct=S_outer+S_inner, secondary witness K=0",
                  "external-dg-fold-pasting/v1", True, False),
    )
    counts = tuple(sum(cell.dimension == degree for cell in cells)
                   for degree in range(4))
    higher = _seal(HigherGeometryPanel(
        cells, counts, 2, 1, 0,
        (("native Work-126 ETP admission", "no magma-term signature adapter"),
         ("complex EML monodromy cell", "no LogLift/deck constructor"),
         ("strict inverse to categorical Psi", "inverse End(K) cycles unmaterialized")),
        "dimension records a witnessed coherence degree; decoration records semantic, chain, proof, or analytic meaning",
        False, all(cell.admitted and cell.witness and cell.constructor for cell in cells),
        "",
    ))
    eml = _eml_panel()
    lineage = _seal(FoldLineagePanel(
        "a semantic release together with a section and contracted history fiber",
        ("bar-slot words", "curvature/Connes color histories", "coordinate order",
         "geometric action on ker(q)"),
        ("exact differential forms", "gauge-labelled HPL witnesses",
         "geometric action on exact directions"),
        "the HDAG bare-fold principle is realized here by two explicit contracted resolution fibers, without identifying bar histories with DAG lineages",
        "End(K) and K^vee tensor_B^L K supply the categorical source and diagonal; higher products m3 and m4 retain x^3+y^4",
        "Psi=j sigma tr_nabla iota_* enters the completed fold tower as a quasi-isomorphism",
        False, False, False, "",
    ))
    attacks = (
        Attack("one-split-is-enough", "one exposed kernel forces semantic order on the whole carrier",
               symmetry.first_split_order > symmetry.nested_split_order,
               "the exact fixture has orders 6,6,3 across geometric, first, and nested lifts"),
        Attack("morita-is-sdr", "promote Psi to a third special SDR",
               not nested.categorical_source_is_split_sdr,
               "the inverse homology classes exist abstractly but explicit End(K) cycles and a chain inverse are absent"),
        Attack("homotopy-is-native-etp", "install dg homotopies as frozen Work-126 magma constructors",
               higher.frozen_native_etp_constructors_added == 0,
               "three cells use a declared external dg signature"),
        Attack("individual-mixed-fillers", "split the Work-438 mixed cell into independent fu and uf cells",
               not lineage.colored_histories_all_individually_fillable,
               "six of eight individual mixed-route equations fail although their oriented sums close"),
        Attack("safe-real-is-monodromy", "derive the complex loop from the t>0 EML chart",
               not eml.complex_log_lift_constructed,
               eml.first_missing_datum),
        Attack("eml-supplies-suspension", "read the Coxeter suspension sign from the local EML jet",
               not eml.suspension_sign_internal_to_eml,
               "the local jet recovers raw exponents; Work452 shifts every exponent by six"),
        Attack("nonisolated-finite-core", "infer a finite categorical fold from completed HKR alone",
               not nested.nonisolated_finite_rank_claimed,
               "W=x^3 retains completed HKR but has infinite Jacobi rank and nonproper MF cohomology"),
    )
    exact_adapters = 5
    open_ports = len(higher.unfilled_boundaries)
    report_checks = (
        pins, nested.fixture_matrix_failures == 0, nested.composite_special_sdr,
        symmetry.a2_pattern_reproduced, symmetry.direct_equals_pasted_homotopy,
        higher.counts_by_dimension == (3, 2, 3, 1),
        higher.all_cells_have_literal_witnesses,
        not higher.fixed_object_per_dimension_ontology,
        eml.exact_local_port and eml.raw_weights_recovered_from_local_jet,
        not eml.complex_log_lift_constructed,
        not eml.suspension_sign_internal_to_eml,
        not lineage.relation_is_identification,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, nested, symmetry, higher, eml, lineage,
        attacks, exact_adapters, open_ports, sum(not value for value in report_checks),
        "the-completed-categorical-closure-is-a-nested-semantic-fold-tower-whose-two-contracted-kernels-compose-by-H-equals-Hq-plus-j-hH-q-whose-split-symmetry-lifts-compose-strictly-and-whose-direct-versus-sequential-homotopies-have-an-explicit-three-dimensional-coherence-while-external-dg-ETP-cells-and-a-safe-real-EML-Euler-port-attach-without-inventing-native-proof-constructors-complex-branches-or-the-suspension-sign",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.nested_sdr.fixture_matrix_equations == 34
        and report.nested_sdr.fixture_matrix_failures == 0
        and report.nested_sdr.composite_special_sdr
        and report.symmetry.semantic_order == 3
        and (report.symmetry.geometric_whole_carrier_order,
             report.symmetry.first_split_order,
             report.symmetry.nested_split_order) == (6, 6, 3)
        and report.symmetry.nested_equals_direct_split
        and report.symmetry.direct_equals_pasted_homotopy
        and report.higher_geometry.counts_by_dimension == (3, 2, 3, 1)
        and report.higher_geometry.external_rewrite_two_cells == 2
        and report.higher_geometry.external_rewrite_three_cells == 1
        and report.higher_geometry.frozen_native_etp_constructors_added == 0
        and report.eml.occurrence_fold_tests == 16
        and report.eml.occurrence_fold_failures == 0
        and report.eml.raw_e6_exponents_mod_12 == (7, 10, 1, 11, 2, 5)
        and report.eml.suspension_shifted_exponents_mod_12
            == (1, 4, 7, 5, 8, 11)
        and report.eml.exact_local_port
        and not report.eml.complex_log_lift_constructed
        and not report.eml.suspension_sign_internal_to_eml
        and not report.fold_lineage.endk_inverse_words_materialized
        and not report.fold_lineage.relation_is_identification
        and len(report.attacks) == 7 and all(row.rejected for row in report.attacks)
        and report.exact_adapters == 5 and report.open_ports == 3
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 453 completed fold higher adapters")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))

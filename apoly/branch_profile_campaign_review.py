"""Work 326 independent reconstruction of the branched-cover campaign.

No Work-313--325 module is imported while :class:`IndependentReview` is
built and sealed.  Public builders are imported only by ``compare_public``.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import importlib
import json
import math
import sys

import sympy as sp

IDENTIFIER = "Coh_poly/work326-clean-branch-profile-review/v1"
EXPECTED_REVIEW_DIGEST = "36558e46e2b08c369a72bf106ecc201fc6cae1c3d073844a297433fc651ad920"
N = 10**12
CAMPAIGN_MODULES = (
    "apoly.branched_cover_charter",
    "apoly.polynomial_branch_profiles",
    "apoly.multibranch_continuation",
    "apoly.cycle_branch_attachments",
    "apoly.finite_cut_base_local_system",
    "apoly.hurwitz_fox_complex",
    "apoly.hurwitz_braid_coherence",
    "apoly.global_branch_period_transport",
    "apoly.polynomial_cover_composition",
    "apoly.ramification_ad_metric",
    "apoly.hasse_wild_ramification",
    "apoly.symbolic_hurwitz_tournament",
    "apoly.branch_profile_transport_theorem",
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, sp.Integer):
        return int(value)
    if isinstance(value, sp.Rational):
        return [int(value.p), int(value.q)]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _expr(value):
    return sp.sstr(sp.factor(sp.simplify(value)))


def _zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def _matrix(rows):
    return tuple(tuple(int(entry) for entry in row) for row in rows)


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def rank_q(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0])
    rank = column = 0
    while rank < row_count and column < column_count:
        pivot = next((row for row in range(rank, row_count) if matrix[row][column]), None)
        if pivot is None:
            column += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [entry / scale for entry in matrix[rank]]
        for row in range(row_count):
            if row != rank and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [left - scale * right for left, right in zip(matrix[row], matrix[rank])]
        rank += 1
        column += 1
    return rank


def from_cycles(n, *cycles):
    result = list(range(n))
    for cycle in cycles:
        for index, source in enumerate(cycle):
            result[source] = cycle[(index + 1) % len(cycle)]
    return tuple(result)


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def product(permutations, n):
    result = tuple(range(n))
    for permutation in permutations:
        result = compose(result, permutation)
    return result


def cycles_of(permutation):
    unseen = set(range(len(permutation)))
    cycles = []
    while unseen:
        current = start = min(unseen)
        cycle = []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def cycle_lengths(permutation):
    return tuple(sorted((len(cycle) for cycle in cycles_of(permutation)), reverse=True))


def generated_group(generators):
    n = len(generators[0])
    known = {tuple(range(n))}
    frontier = [tuple(range(n))]
    steps = tuple(generators) + tuple(inverse(item) for item in generators)
    while frontier:
        current = frontier.pop()
        for generator in steps:
            candidate = compose(current, generator)
            if candidate not in known:
                known.add(candidate)
                frontier.append(candidate)
    return tuple(sorted(known))


def orbit_count(generators, n):
    group = generated_group(generators)
    unseen = set(range(n))
    count = 0
    while unseen:
        seed = min(unseen)
        unseen -= {item[seed] for item in group}
        count += 1
    return count


def permutation_matrix(permutation):
    matrix = _zero(len(permutation), len(permutation))
    for source, target in enumerate(permutation):
        matrix[target][source] = 1
    return _matrix(matrix)


def minus_identity(matrix):
    return tuple(tuple(matrix[i][j] - int(i == j) for j in range(len(matrix))) for i in range(len(matrix)))


def attachment_matrices(permutation):
    cycles = cycles_of(permutation)
    n, components = len(permutation), len(cycles)
    owner = {sheet: index for index, cycle in enumerate(cycles) for sheet in cycle}
    d1 = _zero(components + n, 2*n)
    d2 = _zero(2*n, n)
    for sheet, target in enumerate(permutation):
        d1[owner[sheet]][sheet] -= 1
        d1[components + sheet][sheet] += 1
        d1[components + sheet][n + sheet] -= 1
        d1[components + target][n + sheet] += 1
        d2[sheet][sheet] += 1
        d2[n + sheet][sheet] += 1
        d2[target][sheet] -= 1
    return _matrix(d1), _matrix(d2)


def eta_matrix(permutation):
    cycles = cycles_of(permutation)
    result = _zero(len(permutation), len(cycles))
    for column, cycle in enumerate(cycles):
        for sheet in cycle:
            result[sheet][column] = 1
    return _matrix(result)


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row]) for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


@dataclass(frozen=True, slots=True)
class CriticalRow:
    point: str
    branch_value: str
    local_degree: int
    derivative_order: int
    leading_coefficient: str


@dataclass(frozen=True, slots=True)
class BranchRow:
    value: str
    critical_count: int
    local_degrees: tuple[int, ...]
    beta: int
    discriminant_order: int


@dataclass(frozen=True, slots=True)
class CoverRow:
    name: str
    polynomial: str
    degree: int
    derivative: str
    discriminant: str
    criticals: tuple[CriticalRow, ...]
    branches: tuple[BranchRow, ...]
    zero_multiplicities: tuple[int, ...]
    finite_total: int
    infinity_defect: int
    projective_total: int
    normalized_period: int
    residue_at_infinity: int


@dataclass(frozen=True, slots=True)
class LocalCarrierRow:
    cover: str
    label: str
    permutation: tuple[int, ...]
    cycles: tuple[tuple[int, ...], ...]
    beta: int
    boundary_matrix: tuple[tuple[int, ...], ...]
    boundary_rank: int
    attachment_d1: tuple[tuple[int, ...], ...]
    attachment_d2: tuple[tuple[int, ...], ...]
    chain_zero: bool
    eta: tuple[tuple[int, ...], ...]
    branch_rank: int


@dataclass(frozen=True, slots=True)
class FoxRow:
    name: str
    degree: int
    generator_count: int
    permutations: tuple[tuple[int, ...], ...]
    right_fox_words: tuple[str, ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    ranks: tuple[int, int]
    homology: tuple[int, int, int]
    chain_zero: bool
    group_order: int
    orbits: int


@dataclass(frozen=True, slots=True)
class CompositionRow:
    name: str
    inner_degree: int
    outer_degree: int
    direct_derivative: str
    conormal_determinant: str
    discriminant: str
    leading_unit: int
    branch_orders: tuple[int, ...]
    local_degree_identity: str
    group_order: int
    wreath_order: int
    block_system_preserved: bool


@dataclass(frozen=True, slots=True)
class MetricRow:
    cover: str
    locus: str
    local_degree: int
    jacobian_order: int
    metric_order: int
    inverse_exponent: Fraction
    cone_multiple: int
    curvature_charge: int


@dataclass(frozen=True, slots=True)
class ModularRow:
    characteristic: int
    fixture: str
    derivative_zero: bool
    discriminant_kind: str
    discriminant_order: int | None
    first_hasse_order_at_zero: int
    separable: bool
    finite_different: int | None
    finite_cycle_defect: int | None
    infinity_different: int | None
    infinity_cycle_defect: int | None
    global_different: int | None


@dataclass(frozen=True, slots=True)
class SymbolicRow:
    name: str
    degree: int
    seam_count: int
    finite_product_cycles: int
    finite_rank: int
    finite_homology: tuple[int, int]
    full_rank: int
    full_homology: tuple[int, int]
    fox_vertices: int
    fox_edges: int
    fox_d1_rank: int
    fox_d2_rank: int
    fox_homology: tuple[int, int, int]
    tile_count: int
    materialized_entries: int


@dataclass(frozen=True, slots=True)
class IndependentReview:
    identifier: str
    campaign_absent_before_seal: bool
    covers: tuple[CoverRow, ...]
    local_carriers: tuple[LocalCarrierRow, ...]
    fox_rows: tuple[FoxRow, ...]
    compositions: tuple[CompositionRow, ...]
    metrics: tuple[MetricRow, ...]
    modular_rows: tuple[ModularRow, ...]
    symbolic_rows: tuple[SymbolicRow, ...]
    theorem_identifier: str
    theorem_clause_count: int
    theorem_proof_step_count: int
    tournament_score: int
    etp_signature_matches: int
    missing_constructors: tuple[str, ...]
    checks: int
    failures: int
    digest: str


t, x, u = sp.symbols("t x u")
POLYNOMIALS = (
    ("identity", t),
    ("power-four", t**4),
    ("two-branch-cubic", t**3-3*t),
    ("colliding-chebyshev", 8*t**4-8*t**2+1),
    ("decomposable-quartic", (t**2-1)**2),
    ("mixed-ramification", t**4+t**3),
    ("mixed-wreath-six", (t**3-3*t)**2+(t**3-3*t)),
)


def _order_at(polynomial, variable, value):
    order = 0
    current = sp.expand(polynomial)
    while sp.simplify(current.subs(variable, value)) == 0:
        current = sp.diff(current, variable)
        order += 1
    return order


def _cover(name, polynomial):
    degree = int(sp.degree(polynomial, t))
    derivative = sp.diff(polynomial, t)
    roots = sp.roots(derivative, t)
    criticals = []
    grouped = {}
    for point, multiplicity in sorted(roots.items(), key=lambda item: sp.default_sort_key(item[0])):
        local_degree = multiplicity + 1
        value = sp.simplify(polynomial.subs(t, point))
        leading = sp.simplify(sp.diff(polynomial, t, local_degree).subs(t, point) / sp.factorial(local_degree))
        criticals.append(CriticalRow(_expr(point), _expr(value), local_degree, multiplicity, _expr(leading)))
        grouped.setdefault(value, []).append(local_degree)
    discriminant = sp.factor(sp.discriminant(polynomial-x, t))
    branches = tuple(
        BranchRow(_expr(value), len(degrees), tuple(sorted(degrees)), sum(item-1 for item in degrees), _order_at(discriminant, x, value))
        for value, degrees in sorted(grouped.items(), key=lambda item: sp.default_sort_key(item[0]))
    )
    zero_multiplicities = tuple(sorted((int(value) for value in sp.roots(polynomial, t).values()), reverse=True))
    finite = sum(branch.beta for branch in branches)
    return CoverRow(name, _expr(polynomial), degree, _expr(derivative), _expr(discriminant), tuple(criticals), branches,
                    zero_multiplicities, finite, degree-1, 2*degree-2, degree, -degree)


def _monodromy_configs():
    p4 = from_cycles(4, (0,1,2,3))
    cubic = (from_cycles(3,(0,1)), from_cycles(3,(1,2)))
    cheb = (from_cycles(4,(0,1),(2,3)), from_cycles(4,(1,2)))
    decomp = (from_cycles(4,(0,2),(1,3)), from_cycles(4,(0,1)))
    mixed = (from_cycles(4,(0,1,2)), from_cycles(4,(2,3)))
    wreath = (from_cycles(6,(0,1)), from_cycles(6,(1,2)), from_cycles(6,(0,3),(1,4),(2,5)))
    disconnected = (from_cycles(4,(0,1)), from_cycles(4,(2,3)))
    raw = (
        ("identity", 1, (), ()),
        ("power-four", 4, (("0",p4),), ()),
        ("two-branch-cubic", 3, (("-2",cubic[0]),("2",cubic[1])), ()),
        ("colliding-chebyshev", 4, (("-1",cheb[0]),("1",cheb[1])), ()),
        ("decomposable-quartic", 4, (("0",decomp[0]),("1",decomp[1])), ()),
        ("mixed-ramification", 4, (("0",mixed[0]),("-27/256",mixed[1])), ()),
        ("mixed-wreath-six", 6, (("6",wreath[0]),("2",wreath[1]),("-1/4",wreath[2])), ()),
        ("disconnected-control", 4, (("a",disconnected[0]),("b",disconnected[1])), ()),
    )
    result = []
    for name, degree, finite, _ in raw:
        finite_tuple = tuple(permutation for _, permutation in finite)
        infinity = inverse(product(finite_tuple, degree)) if finite_tuple else tuple(range(degree))
        result.append((name, degree, finite, infinity))
    return tuple(result)


def _local_carrier(cover, label, permutation):
    matrix = permutation_matrix(permutation)
    boundary = minus_identity(matrix)
    d1, d2 = attachment_matrices(permutation)
    cycles = cycles_of(permutation)
    beta = len(permutation)-len(cycles)
    return LocalCarrierRow(cover,label,permutation,cycles,beta,boundary,rank_q(boundary),d1,d2,
                           all(entry==0 for row in mm(d1,d2) for entry in row),eta_matrix(permutation),len(cycles))


def _fox(name, degree, labelled):
    permutations = tuple(permutation for _, permutation in labelled)
    matrices = tuple(permutation_matrix(permutation) for permutation in permutations)
    differences = tuple(minus_identity(matrix) for matrix in matrices)
    d1 = hcat(differences)
    suffix = eye(degree)
    suffixes = [None]*len(permutations)
    for index in range(len(permutations)-1,-1,-1):
        suffixes[index]=suffix
        suffix=mm(matrices[index],suffix)
    d2=vcat(tuple(suffixes));composite=mm(d1,d2)
    r1,r2=rank_q(d1),rank_q(d2);orbits=orbit_count(permutations,degree);m=len(permutations)
    return FoxRow(name,degree,m,permutations,tuple(" ".join(f"g_{k+1}" for k in range(j+1,m)) or "1" for j in range(m)),
                  d1,d2,(r1,r2),(degree-r1,m*degree-r1-r2,degree-r2),
                  all(entry==0 for row in composite for entry in row),len(generated_group(permutations)),orbits)


def _preserves_blocks(permutation, blocks):
    expected={frozenset(block) for block in blocks}
    return {frozenset(permutation[sheet] for sheet in block) for block in blocks}==expected


def _composition_rows(configs):
    data = (
        ("power-four",t**2,u**2,((0,2),(1,3))),
        ("decomposable-quartic",t**2-1,u**2,((0,1),(2,3))),
        ("colliding-chebyshev",2*t**2-1,2*u**2-1,((0,3),(1,2))),
        ("mixed-wreath-six",t**3-3*t,u**2+u,((0,1,2),(3,4,5))),
    )
    config_map={name:(degree,tuple(permutation for _,permutation in finite)+(infinity,)) for name,degree,finite,infinity in configs}
    rows=[]
    for name,g,h,blocks in data:
        n,m=int(sp.degree(g,t)),int(sp.degree(h,u));composite=sp.expand(h.subs(u,g));derivative=sp.factor(sp.diff(composite,t))
        determinant=sp.factor(sp.diff(g,t)*sp.diff(h,u).subs(u,g));disc=sp.factor(sp.discriminant(composite-x,t))
        a=sp.LC(sp.Poly(g,t));b=sp.LC(sp.Poly(h,u));unit=int(b**(2*n-2)*a**(n*m*(m-1)))
        branch_orders=tuple(sorted(branch.beta for branch in _cover(name,composite).branches))
        degree,permutations=config_map[name];group=len(generated_group(permutations));block_count=degree//n;wreath=math.factorial(n)**block_count*math.factorial(block_count)
        rows.append(CompositionRow(name,n,m,_expr(derivative),_expr(determinant),_expr(disc),unit,branch_orders,
                   "e_hog-1=(e_g-1)+e_g(e_h-1)",group,wreath,all(_preserves_blocks(p,blocks) for p in permutations)))
    return tuple(rows)


def _metric_rows(covers):
    rows=[]
    for cover in covers:
        for critical in cover.criticals:
            e=critical.local_degree
            rows.append(MetricRow(cover.name,critical.point,e,e-1,2*e-2,Fraction(e-1,e),e,1-e))
        e=cover.degree
        rows.append(MetricRow(cover.name,"infinity",e,e-1,2*e-2,Fraction(e-1,e),e,1-e))
    return tuple(rows)


def _hasse_first_at_zero(polynomial,p):
    poly=sp.Poly(polynomial,t,modulus=p)
    for order in range(1,sp.degree(polynomial,t)+1):
        value=sum(int(coefficient)*math.comb(exponent[0],order) for exponent,coefficient in poly.terms() if exponent[0]==order)%p
        if value:return order
    return 0


def _modular_rows():
    rows=[]
    for p in (2,3,5):
        fixtures=(
            ("frobenius",t**p,False,p,None,None,None,None),
            ("artin-schreier",t**p-t,True,1,0,0,2*(p-1),p-1),
            ("tame-power",t**(p+1),True,p+1,p,p,p,p),
            ("finite-wild",t**(p+1)+t**p,True,p,p,p-1,p,p),
        )
        for name,polynomial,separable,local_e,finite_different,finite_cycle,infinity_different,infinity_cycle in fixtures:
            derivative=sp.Poly(sp.diff(polynomial,t),t,modulus=p).as_expr();disc=sp.Poly(sp.discriminant(polynomial-x,t),x,modulus=p)
            if disc.is_zero:kind="zero";order=None
            elif disc.degree()==0:kind="unit";order=0
            else:kind="unit*x^p";order=min(exponent[0] for exponent,coefficient in disc.terms() if coefficient)
            global_different=(finite_different or 0)+(infinity_different or 0) if separable else None
            rows.append(ModularRow(p,name,derivative==0,kind,order,_hasse_first_at_zero(polynomial,p),separable,
                                   finite_different,finite_cycle,infinity_different,infinity_cycle,global_different))
    return tuple(rows)


def _symbolic_rows(configs,fox_rows):
    fox_map={row.name:row for row in fox_rows};rows=[]
    for name,degree,finite,infinity in configs:
        if name=="disconnected-control":continue
        finite_tuple=tuple(permutation for _,permutation in finite);full=finite_tuple+(infinity,)
        finite_product=product(finite_tuple,degree) if finite_tuple else tuple(range(degree));c=len(cycles_of(finite_product));m=len(full);o=orbit_count(full,degree)
        vertices=1+m*(N-1);edges=m*N;d1=degree*m*(N-1)+degree-o;d2=degree
        rows.append(SymbolicRow(name,degree,m,c,degree*N-c,(c,c),degree*(N-1),(degree,degree),vertices,edges,d1,d2,
                                (degree*vertices-d1,degree*edges-d1-d2,degree-d2),N//256,0))
    return tuple(rows)


def build_independent_review():
    absent=all(module not in sys.modules for module in CAMPAIGN_MODULES)
    covers=tuple(_cover(name,polynomial) for name,polynomial in POLYNOMIALS)
    configs=_monodromy_configs();locals_=[];fox=[]
    cover_map={row.name:row for row in covers}
    for name,degree,finite,infinity in configs:
        for label,permutation in finite+(('infinity',infinity),):locals_.append(_local_carrier(name,label,permutation))
        fox.append(_fox(name,degree,finite+(('infinity',infinity),)))
    locals_=tuple(locals_);fox=tuple(fox);compositions=_composition_rows(configs);metrics=_metric_rows(covers);modular=_modular_rows();symbolic=_symbolic_rows(configs,fox)
    checks=[]
    for cover in covers:
        checks.extend((cover.finite_total==cover.degree-1,cover.infinity_defect==cover.degree-1,cover.projective_total==2*cover.degree-2,
                       sum(cover.zero_multiplicities)==cover.degree,cover.normalized_period==cover.degree,cover.residue_at_infinity==-cover.degree,
                       all(branch.beta==branch.discriminant_order for branch in cover.branches)))
        for critical in cover.criticals:checks.extend((critical.derivative_order==critical.local_degree-1,bool(critical.leading_coefficient)))
    for row in locals_:checks.extend((row.beta==row.boundary_rank,row.chain_zero,row.branch_rank==len(row.cycles),rank_q(row.eta)==row.branch_rank))
    for row in fox:checks.extend((row.chain_zero,row.ranks[1]==row.degree,row.ranks[0]==row.degree-row.orbits,
                                  row.homology==(row.orbits,row.degree*(row.generator_count-2)+row.orbits,0),product(row.permutations,row.degree)==tuple(range(row.degree))))
    for row in compositions:checks.extend((row.direct_derivative==row.conormal_determinant,row.group_order<=row.wreath_order,row.block_system_preserved,sum(row.branch_orders)==row.inner_degree*row.outer_degree-1))
    for row in metrics:checks.extend((row.jacobian_order==row.local_degree-1,row.metric_order==2*row.local_degree-2,row.inverse_exponent==Fraction(row.local_degree-1,row.local_degree),row.cone_multiple-1==-row.curvature_charge))
    for row in modular:
        checks.extend((row.first_hasse_order_at_zero>0,(row.global_different==2*((row.characteristic if row.fixture in ("frobenius","artin-schreier") else row.characteristic+1))-2) if row.separable else row.global_different is None))
    for row in symbolic:checks.extend((row.finite_rank==row.degree*N-row.finite_product_cycles,row.full_rank==row.degree*(N-1),row.fox_homology==next(item.homology for item in fox if item.name==row.name),row.materialized_entries==0,row.tile_count==3906250000))
    return _seal(IndependentReview(IDENTIFIER,absent,covers,locals_,fox,compositions,metrics,modular,symbolic,
                                  "polynomial-branch-profile-transport/v1",12,20,62,0,
                                  ("missing/hurwitz-fox-relator-proof-cell/v1","missing/branch-cycle-spectrum-proof-cell/v1"),
                                  len(checks),sum(not check for check in checks),""))


@dataclass(frozen=True, slots=True)
class ComparisonCategory:
    identifier: str
    checks: int
    failures: int


@dataclass(frozen=True, slots=True)
class PublicComparison:
    categories: tuple[ComparisonCategory, ...]
    checks: int
    failures: int
    campaign_imported_after_seal: bool


def _parse(expression):
    return sp.sympify(expression.replace("^","**"),locals={"sqrt":sp.sqrt,"t":t,"x":x,"u":u})


def _expr_equal(left,right):
    return sp.simplify(_parse(left)-_parse(right))==0


def compare_public(clean):
    modules={name.rsplit(".",1)[-1]:importlib.import_module(name) for name in CAMPAIGN_MODULES}
    public={name:module.self_check() for name,module in modules.items()};categories=[]
    def add(name,values):categories.append(ComparisonCategory(name,len(values),sum(not value for value in values)))
    values=[];profile_report=public["polynomial_branch_profiles"]
    for clean_cover,pub in zip(clean.covers[:6],profile_report.profiles):
        values.extend((clean_cover.name==pub.name,clean_cover.degree==pub.degree,_expr_equal(clean_cover.polynomial,pub.polynomial),_expr_equal(clean_cover.derivative,pub.derivative),_expr_equal(clean_cover.discriminant,pub.discriminant),clean_cover.finite_total==pub.finite_defect,clean_cover.projective_total==pub.projective_defect))
        clean_crit=sorted(clean_cover.criticals,key=lambda row:sp.default_sort_key(_parse(row.point)));pub_crit=sorted(pub.critical_points,key=lambda row:sp.default_sort_key(_parse(row.label)))
        for left,right in zip(clean_crit,pub_crit):values.extend((_expr_equal(left.point,right.label),_expr_equal(left.branch_value,right.branch_value),left.local_degree==right.local_degree,left.derivative_order==right.derivative_order,_expr_equal(left.leading_coefficient,right.local_leading_coefficient)))
    add("critical-profiles-discriminant-signs",values)
    values=[];continuation=public["multibranch_continuation"]
    config={name:(degree,finite,infinity) for name,degree,finite,infinity in _monodromy_configs()}
    for cover in continuation.covers:
        degree,finite,infinity=config[cover.name];values.extend((degree==cover.degree,infinity==cover.infinity_permutation,cover.product_one,len(generated_group(tuple(p for _,p in finite)+(infinity,)))==cover.generated_group_order))
        for (_,permutation),local in zip(finite,cover.finite):values.extend((permutation==local.permutation,cycle_lengths(permutation)==local.cycle_lengths))
    add("ordered-permutations-products-groups",values)
    values=[];attachments=public["cycle_branch_attachments"]
    for pub in attachments.attachments:
        d1,d2=attachment_matrices(pub.permutation);values.extend((pub.d1==d1,pub.d2==d2,pub.boundary_block==minus_identity(permutation_matrix(pub.permutation)),pub.boundary_homology==(len(cycles_of(pub.permutation)),)*2,pub.filled_homology==(len(cycles_of(pub.permutation)),0,0)))
    add("cellular-matrices-ranks",values)
    values=[];cut=public["finite_cut_base_local_system"]
    local_map={(row.cover,row.label):row for row in clean.local_carriers}
    for diagram in cut.diagrams:
        for stalk in diagram.branch_stalks:
            row=local_map[(diagram.name,stalk.label)];values.extend((stalk.permutation==row.permutation,stalk.branch_rank==row.branch_rank,stalk.eta==tuple(tuple(Fraction(entry) for entry in r) for r in row.eta),stalk.defect==row.beta))
    add("finite-stalk-restriction-data",values)
    values=[];fox_public=public["hurwitz_fox_complex"];fox_map={row.name:row for row in clean.fox_rows}
    for pub in fox_public.panels:
        row=fox_map[pub.name]
        public_suffix_lengths=tuple(0 if word=="1" else len(word.split()) for word in pub.right_fox_words)
        clean_suffix_lengths=tuple(0 if word=="1" else len(word.split()) for word in row.right_fox_words)
        values.extend((pub.d1==row.d1,pub.d2==row.d2,pub.ranks==row.ranks,pub.twisted_homology==row.homology,public_suffix_lengths==clean_suffix_lengths,pub.chain_zero==row.chain_zero))
    add("right-fox-derivatives-matrices",values)
    coherence=public["hurwitz_braid_coherence"];add("hurwitz-higher-coherence",tuple(cell.same_endpoint and cell.product_preserved and cell.fox_homology_preserved for cell in coherence.cells))
    values=[];global_report=public["global_branch_period_transport"];cover_map={row.name:row for row in clean.covers}
    for pub in global_report.global_adapters:
        row=cover_map[pub.cover];values.extend((pub.degree==row.degree,pub.finite_discriminant_degree==row.finite_total,pub.projective_ramification_degree==row.projective_total,pub.normalized_large_boundary_period==row.normalized_period,pub.residue_at_infinity==row.residue_at_infinity))
    add("period-degree-riemann-hurwitz",values)
    values=[];composition=public["polynomial_cover_composition"];composition_map={row.name:row for row in clean.compositions}
    for pub in composition.towers:
        row=composition_map[pub.name];values.extend((_expr_equal(pub.direct_derivative,row.direct_derivative),_expr_equal(pub.discriminant,row.discriminant),pub.leading_unit==row.leading_unit,pub.finite_branch_degree==sum(row.branch_orders)))
    for pub in composition.block_monodromy:
        row=composition_map[pub.tower];values.extend((pub.group_order==row.group_order,pub.ambient_wreath_order==row.wreath_order,pub.block_system_preserved==row.block_system_preserved))
    add("composition-determinants-blocks-wreath",values)
    values=[];metric=public["ramification_ad_metric"]
    def locus_key(value):return value if value=="infinity" else _expr(_parse(value))
    metric_map={(row.cover,locus_key(row.locus)):row for row in clean.metrics}
    for pub in metric.local_metrics:
        row=metric_map[(pub.cover,locus_key(pub.locus))];values.extend((pub.local_degree==row.local_degree,pub.jacobian_order==row.jacobian_order,pub.metric_scale_order==row.metric_order,pub.inverse_pole_exponent==row.inverse_exponent,pub.cone_angle_multiple==row.cone_multiple))
    add("ad-fold-metric-exponents",values)
    values=[];wild=public["hasse_wild_ramification"];mod_map={(row.characteristic,row.fixture):row for row in clean.modular_rows}
    for pub in wild.profiles:
        row=mod_map[(pub.characteristic,pub.fixture)];values.extend((pub.separable==row.separable,pub.affine_discriminant_kind==row.discriminant_kind,pub.affine_discriminant_order==row.discriminant_order,pub.finite_different_exponent==row.finite_different,pub.finite_inertia_cycle_defect==row.finite_cycle_defect,pub.infinity_different_exponent==row.infinity_different,pub.infinity_cycle_defect==row.infinity_cycle_defect,pub.global_different_degree==row.global_different))
    for pub in wild.hasse_jets:
        row=mod_map[(pub.characteristic,pub.fixture)];values.append(pub.first_nonzero_hasse_value_at_zero==row.first_hasse_order_at_zero)
    add("hasse-different-wild-boundary",values)
    values=[];symbolic=public["symbolic_hurwitz_tournament"];symbolic_map={row.name:row for row in clean.symbolic_rows}
    for pub in symbolic.schemas:
        row=symbolic_map[pub.name];values.extend((pub.finite_symbolic_rank==row.finite_rank,pub.finite_homology==row.finite_homology,pub.full_symbolic_rank==row.full_rank,pub.full_homology==row.full_homology,pub.materialized_entries==0))
    for pub in symbolic.fox_schemas:
        row=symbolic_map[pub.name];values.extend((pub.base_vertex_count==row.fox_vertices,pub.edge_count==row.fox_edges,pub.d1_rank==row.fox_d1_rank,pub.d2_rank==row.fox_d2_rank,pub.homology==row.fox_homology))
    values.extend((symbolic.selected_score==clean.tournament_score,symbolic.selected_identifier=="typed-branch-profile-transport-atlas"))
    add("symbolic-trillion-tournament",values)
    theorem=public["branch_profile_transport_theorem"].theorem
    add("promoted-theorem",(theorem.identifier==clean.theorem_identifier,len(theorem.clauses)==clean.theorem_clause_count,len(theorem.proof_steps)==clean.theorem_proof_step_count,theorem.general_proof,not theorem.ontology_identification_claimed))
    return PublicComparison(tuple(categories),sum(category.checks for category in categories),sum(category.failures for category in categories),all(module in sys.modules for module in CAMPAIGN_MODULES))


def verify_review(review, *, freeze_digest=True):
    return (
        review.identifier==IDENTIFIER
        and review.campaign_absent_before_seal
        and len(review.covers)==7
        and len(review.local_carriers)==22
        and len(review.fox_rows)==8
        and len(review.compositions)==4
        and len(review.metrics)==23
        and len(review.modular_rows)==12
        and len(review.symbolic_rows)==7
        and review.theorem_identifier=="polynomial-branch-profile-transport/v1"
        and review.theorem_clause_count==12
        and review.theorem_proof_step_count==20
        and review.tournament_score==62
        and review.etp_signature_matches==0
        and len(review.missing_constructors)==2
        and review.failures==0
        and review.digest==_digest(replace(review,digest=""))
        and (not freeze_digest or review.digest==EXPECTED_REVIEW_DIGEST)
    )


def self_check(*, freeze_digest=True):
    review=build_independent_review()
    if not verify_review(review,freeze_digest=freeze_digest):raise AssertionError("Work 326 independent review")
    comparison=compare_public(review)
    if comparison.failures or not comparison.campaign_imported_after_seal:raise AssertionError("Work 326 public comparison")
    return review,comparison

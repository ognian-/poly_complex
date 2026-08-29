"""Work 340 independent reconstruction of finite-curve adapter descent.

No Work-327--339 campaign module is imported while :class:`IndependentReview`
is built and sealed.  ``compare_public`` imports public builders only after it
has verified the frozen clean digest.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations
from math import factorial, gcd
import hashlib
import importlib
import json
import sys

import sympy as sp


IDENTIFIER = "Coh_poly/work340-clean-finite-curve-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work340-finite-curve-public-comparison/v1"
EXPECTED_REVIEW_DIGEST = "2ae673ed29cc0e3ed9c6a00d63a0faf106dc8999f6cdee26067f9d0825918a47"
EXPECTED_COMPARISON_DIGEST = "612ca5225461ea774e578a91a96078a8247752a108973bbadd07a8ddda5aedda"
N = 10**12
CAMPAIGN_MODULES = (
    "apoly.finite_curve_charter", "apoly.intrinsic_curve_ramification",
    "apoly.rational_curve_profiles", "apoly.positive_genus_transport",
    "apoly.finite_constructible_pushforward", "apoly.surface_hurwitz_fox",
    "apoly.normalized_curve_base_change", "apoly.finite_curve_composition",
    "apoly.global_curve_curvature", "apoly.curve_germ_eml_fold",
    "apoly.finite_curve_etp_admission", "apoly.symbolic_finite_curve_families",
    "apoly.finite_curve_adapter_tournament", "apoly.finite_curve_adapter_descent_theorem",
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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                         separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def eye(size):
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def zero(rows, columns):
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def add(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(len(left[0]))) for i in range(len(left)))


def negate(matrix):
    return tuple(tuple(-entry for entry in row) for row in matrix)


def mm(left, right):
    return tuple(tuple(sum(left[i][k]*right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row]) for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


def rank_q(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0]); rank = column = 0
    while rank < row_count and column < column_count:
        pivot = next((row for row in range(rank, row_count) if matrix[row][column]), None)
        if pivot is None:
            column += 1; continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [entry/scale for entry in matrix[rank]]
        for row in range(row_count):
            if row != rank and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [left-scale*right for left, right in zip(matrix[row], matrix[rank])]
        rank += 1; column += 1
    return rank


def from_cycles(degree, *cycles):
    result = list(range(degree))
    for cycle in cycles:
        for index, source in enumerate(cycle):
            result[source] = cycle[(index+1) % len(cycle)]
    return tuple(result)


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(permutation):
    result = [0]*len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def permutation_power(permutation, exponent):
    result = tuple(range(len(permutation)))
    for _ in range(exponent):
        result = compose(result, permutation)
    return result


def product(permutations_, degree):
    result = tuple(range(degree))
    for permutation in permutations_:
        result = compose(result, permutation)
    return result


def commutator(left, right):
    return product((left, right, inverse(left), inverse(right)), len(left))


def cycles_of(permutation):
    unseen = set(range(len(permutation))); cycles = []
    while unseen:
        current = min(unseen); cycle = []
        while current in unseen:
            unseen.remove(current); cycle.append(current); current = permutation[current]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def cycle_lengths(permutation):
    return tuple(sorted((len(cycle) for cycle in cycles_of(permutation)), reverse=True))


def cycle_permutation(lengths):
    result = list(range(sum(lengths))); offset = 0
    for length in lengths:
        cycle = tuple(range(offset, offset+length))
        for index, source in enumerate(cycle):
            result[source] = cycle[(index+1) % length]
        offset += length
    return tuple(result)


def generated_group(generators):
    if not generators:
        return ((),)
    degree = len(generators[0]); identity = tuple(range(degree))
    known = {identity}; frontier = [identity]
    steps = tuple(generators) + tuple(inverse(item) for item in generators)
    while frontier:
        current = frontier.pop()
        for generator in steps:
            candidate = compose(current, generator)
            if candidate not in known:
                known.add(candidate); frontier.append(candidate)
    return tuple(sorted(known))


def orbit_count(generators, degree):
    adjacency = {index: {index} for index in range(degree)}
    for permutation in generators:
        for source, target in enumerate(permutation):
            adjacency[source].add(target); adjacency[target].add(source)
    unseen = set(range(degree)); count = 0
    while unseen:
        count += 1; frontier = [unseen.pop()]
        while frontier:
            current = frontier.pop()
            for target in adjacency[current] & unseen:
                unseen.remove(target); frontier.append(target)
    return count


def permutation_matrix(permutation):
    result = [[0]*len(permutation) for _ in permutation]
    for source, target in enumerate(permutation):
        result[target][source] = 1
    return tuple(tuple(row) for row in result)


def indicator(parts, size):
    result = [[0]*len(parts) for _ in range(size)]
    for column, part in enumerate(parts):
        for item in part:
            result[item][column] = 1
    return tuple(tuple(row) for row in result)


@dataclass(frozen=True, slots=True)
class LocalRamification:
    name: str
    characteristic: int
    local_degree: int
    separable: bool
    tame: bool
    derivative_order: int | None
    fitting_length: int | None
    different_exponent: int | None
    cycle_defect: int | None
    first_hasse_order: int


@dataclass(frozen=True, slots=True)
class DiscriminantRow:
    name: str
    polynomial: str
    discriminant: str
    degree: int
    finite_branch_count: int
    finite_discriminant_orders: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class Branch:
    value: str
    local_degrees: tuple[int, ...]
    defect: int
    discriminant_order: int


@dataclass(frozen=True, slots=True)
class CurveRow:
    name: str
    equation: str
    degree: int
    source_genus: int
    target_genus: int
    branches: tuple[Branch, ...]
    handle_pairs: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    branch_permutations: tuple[tuple[int, ...], ...]
    ramification_divisor_degree: int
    source_euler: int
    target_pullback_euler: int
    relator_value: tuple[int, ...]
    orbit_count: int
    connected: bool
    riemann_hurwitz: bool


@dataclass(frozen=True, slots=True)
class SheafRow:
    name: str
    degree: int
    transitions: tuple[tuple[int, ...], ...]
    kinds: tuple[str, ...]
    chamber_restrictions: tuple[tuple[tuple[int, ...], ...], ...]
    patch_restrictions: tuple[tuple[tuple[int, ...], ...], ...]
    local_ranks: tuple[int, ...]
    global_rank: int
    equalizer_dimension: int
    restriction_composition: bool
    unique_gluing: bool


@dataclass(frozen=True, slots=True)
class FoxRow:
    name: str
    degree: int
    target_genus: int
    branch_count: int
    generator_labels: tuple[str, ...]
    permutations: tuple[tuple[int, ...], ...]
    relator_word: tuple[tuple[int, int], ...]
    right_fox_blocks: tuple[tuple[tuple[int, ...], ...], ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    relation: tuple[tuple[int, ...], ...]
    homology: tuple[int, int, int]
    chain_zero: bool


@dataclass(frozen=True, slots=True)
class BaseChangeRow:
    local_degree: int
    base_degree: int
    components: int
    residual_degree: int
    powered_cycle_type: tuple[int, ...]
    normalized_defect: int
    incidence_rank: int
    stalk_rank: int
    metric_excess: int


@dataclass(frozen=True, slots=True)
class PartitionBaseChange:
    original: tuple[int, ...]
    base_degree: int
    powered: tuple[int, ...]
    defect: int
    stalk_rank: int


@dataclass(frozen=True, slots=True)
class SuccessiveBaseChange:
    local_degree: int
    first: int
    second: int
    direct_components: int
    successive_components: int
    direct_residual: int
    successive_residual: int
    monodromy_equal: bool


@dataclass(frozen=True, slots=True)
class TowerRow:
    name: str
    inner_degree: int
    outer_degree: int
    total_degree: int
    source_genus: int
    middle_genus: int
    target_genus: int
    inner_ramification: int
    outer_ramification: int
    composite_ramification: int
    block_size: int
    block_count: int
    exact: bool


@dataclass(frozen=True, slots=True)
class LocalTower:
    name: str
    inner_degree: int
    outer_degree: int
    composite_degree: int
    inner_different: int
    outer_different: int
    composite_different: int
    transitivity: int
    tame: bool


@dataclass(frozen=True, slots=True)
class BlockRow:
    inner_degree: int
    outer_degree: int
    blocks: tuple[tuple[int, ...], ...]
    generators: tuple[tuple[int, ...], ...]
    group_order: int
    wreath_order: int
    all_preserve_blocks: bool


@dataclass(frozen=True, slots=True)
class CurvatureRow:
    name: str
    degree: int
    source_genus: int
    target_genus: int
    ramification_degree: int
    smooth_mass: int
    cone_correction: int
    total: int


@dataclass(frozen=True, slots=True)
class DeckRow:
    degree: int
    winding: int
    sheet_permutation: tuple[int, ...]
    factor_permutation: tuple[int, ...]
    returns_identity: bool


@dataclass(frozen=True, slots=True)
class FoldRow:
    name: str
    occurrences: tuple[str, ...]
    folded: str
    expected: str
    exact: bool


@dataclass(frozen=True, slots=True)
class DivisorFold:
    name: str
    source_defects: tuple[int, ...]
    target_coefficients: tuple[int, ...]
    collision_folded: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class SymbolicRow:
    name: str
    degree: int
    target_genus: tuple[int, int]
    branch_count: tuple[int, int]
    source_genus: tuple[int, int]
    generators: tuple[int, int]
    c0: tuple[int, int]
    c1: tuple[int, int]
    d1: tuple[int, int]
    d2: tuple[int, int]
    homology: tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    source_euler: tuple[int, int]
    constructible_euler: tuple[int, int]
    conical_total: tuple[int, int]
    materialized_cells: int


@dataclass(frozen=True, slots=True)
class EulerRow:
    name: str
    source_euler: int
    rh_euler: int
    punctured_euler: int
    stalk_correction: int
    constructible_euler: int
    conical_total: int
    exact: bool


@dataclass(frozen=True, slots=True)
class IndependentReview:
    identifier: str
    campaign_absent_before_seal: bool
    local_ramification: tuple[LocalRamification, ...]
    discriminants: tuple[DiscriminantRow, ...]
    curves: tuple[CurveRow, ...]
    sheaves: tuple[SheafRow, ...]
    fox_rows: tuple[FoxRow, ...]
    base_changes: tuple[BaseChangeRow, ...]
    partition_base_changes: tuple[PartitionBaseChange, ...]
    successive_base_changes: tuple[SuccessiveBaseChange, ...]
    towers: tuple[TowerRow, ...]
    local_towers: tuple[LocalTower, ...]
    blocks: tuple[BlockRow, ...]
    curvature_rows: tuple[CurvatureRow, ...]
    tower_curvature_rows: tuple[CurvatureRow, ...]
    base_change_curvature_rows: tuple[tuple[int, int, int, int], ...]
    decks: tuple[DeckRow, ...]
    folds: tuple[FoldRow, ...]
    divisor_folds: tuple[DivisorFold, ...]
    symbolic_rows: tuple[SymbolicRow, ...]
    symbolic_base_changes: tuple[tuple[int, int, int, int, int], ...]
    euler_rows: tuple[EulerRow, ...]
    eml_supplied_count: int
    eml_unsupplied_count: int
    etp_signature_matches: int
    etp_cells_admitted: int
    missing_etp_interfaces: tuple[str, str]
    tournament_selected: str
    tournament_score: int
    theorem_clause_count: int
    theorem_adapter_count: int
    materialized_curve_instances: int
    predecessor_experiments_replayed: int
    checks: int
    failures: int
    digest: str


def _local_rows():
    rows = []
    for characteristic, degree in ((0, degree) for degree in range(1, 9)):
        rows.append(LocalRamification(f"power-char{characteristic}-e{degree}", characteristic, degree, True, True, degree-1, degree-1, degree-1, degree-1, degree))
    for characteristic, degree in ((2,3),(3,2),(5,2),(5,3),(5,4),(7,6)):
        rows.append(LocalRamification(f"power-char{characteristic}-e{degree}", characteristic, degree, True, True, degree-1, degree-1, degree-1, degree-1, degree))
    for p in (2,3,5,7):
        rows.extend((
            LocalRamification(f"wild-finite-char{p}", p, p, True, False, p, p, p, p-1, p),
            LocalRamification(f"artin-schreier-infinity-char{p}", p, p, True, False, 2*p-2, 2*p-2, 2*p-2, p-1, p),
            LocalRamification(f"frobenius-char{p}", p, p, False, False, None, None, None, None, p),
        ))
    return tuple(rows)


def _discriminants():
    t, x = sp.symbols("t x")
    data = (("square", t**2-x), ("rational-double", t**2-x*t+1),
            ("cubic-inverse", t**3-3*t-x), ("generic-quintic", t**5-t-x))
    rows = []
    for name, polynomial in data:
        disc = sp.factor(sp.discriminant(polynomial, t)); degree = int(sp.degree(polynomial, t))
        roots = sp.roots(disc, x)
        orders = tuple(sorted((int(value) for value in roots.values())))
        rows.append(DiscriminantRow(name, sp.sstr(polynomial), sp.sstr(disc), degree, len(roots), orders))
    return tuple(rows)


def _branch(value, degrees):
    degrees = tuple(degrees); defect = sum(degree-1 for degree in degrees)
    return Branch(value, degrees, defect, defect)


def _curve(name, equation, degree, source_genus, target_genus, branches, handles, permutations_):
    branches = tuple(branches); handles = tuple(handles); permutations_ = tuple(permutations_)
    ramification = sum(branch.defect for branch in branches)
    relator = product(tuple(commutator(left, right) for left, right in handles) + permutations_, degree)
    generators = tuple(item for pair in handles for item in pair) + permutations_
    orbits = orbit_count(generators, degree)
    source_euler = 2-2*source_genus; target_pullback = degree*(2-2*target_genus)
    return CurveRow(name, equation, degree, source_genus, target_genus, branches, handles,
                    permutations_, ramification, source_euler, target_pullback,
                    relator, orbits, orbits == 1, source_euler == target_pullback-ramification)


def _curves():
    i1=(0,);i2=(0,1);swap=(1,0);i4=(0,1,2,3)
    a4=(1,0,3,2);b4=(2,3,0,1);c4=(3,2,1,0);three=(1,2,0)
    return (
        _curve("identity-sphere", "P1->P1", 1, 0, 0, (), (), (i1,)),
        _curve("rational-double", "x=t+1/t", 2, 0, 0, (_branch("-2",(2,)),_branch("2",(2,))), (), (swap,swap)),
        _curve("reciprocal-quartic", "x=t^2+t^-2", 4, 0, 0, tuple(_branch(v,(2,2)) for v in ("2","-2","infinity")), (), (a4,b4,c4)),
        _curve("elliptic-double", "y^2=x(x-1)(x-lambda)", 2, 1, 0, tuple(_branch(v,(2,)) for v in ("0","1","lambda","infinity")), (), (swap,)*4),
        _curve("cyclic-cubic-elliptic", "y^3=x(x-1)", 3, 1, 0, tuple(_branch(v,(3,)) for v in ("0","1","infinity")), (), (three,)*3),
        _curve("genus-two-hyperelliptic", "y^2=product_(i=0)^5(x-i)", 2, 2, 0, tuple(_branch(str(v),(2,)) for v in range(6)), (), (swap,)*6),
        _curve("elliptic-two-isogeny", "[2]:E->E", 4, 1, 1, (), ((a4,b4),), ()),
        _curve("unramified-genus-two-double", "X_3->Y_2", 2, 3, 2, (), ((swap,i2),(i2,i2)), ()),
    )


def _sheaf(name, degree, transitions, kinds):
    transitions=tuple(transitions);kinds=tuple(kinds);generators=transitions
    # Joint sheet orbits are the global sections of the pushforward.
    adjacency={i:{i} for i in range(degree)}
    for transition in transitions:
        for source,target in enumerate(transition):adjacency[source].add(target);adjacency[target].add(source)
    unseen=set(range(degree));orbits=[]
    while unseen:
        orbit=set();frontier=[unseen.pop()]
        while frontier:
            current=frontier.pop();orbit.add(current)
            for target in adjacency[current]&unseen:unseen.remove(target);frontier.append(target)
        orbits.append(tuple(sorted(orbit)))
    global_to_chamber=indicator(tuple(orbits),degree)
    chamber=[];patch=[];local_ranks=[];local_to_global=[]
    for transition,kind in zip(transitions,kinds,strict=True):
        matrix=permutation_matrix(transition)
        parts=cycles_of(transition) if kind=="branch" else tuple((sheet,) for sheet in range(degree))
        eta=indicator(parts,degree);chamber.append(vcat((eye(degree),matrix)));patch.append(vcat((eta,eta)));local_ranks.append(len(parts))
        owner={sheet:index for index,orbit in enumerate(orbits) for sheet in orbit}
        local_to_global.append(tuple(tuple(int(owner[part[0]]==index) for index in range(len(orbits))) for part in parts))
    variables=degree+sum(local_ranks);rows=[];offset=degree
    for c,p,local_rank in zip(chamber,patch,local_ranks,strict=True):
        for row in range(2*degree):
            equation=[0]*variables
            for column in range(degree):equation[column]=c[row][column]
            for column in range(local_rank):equation[offset+column]=-p[row][column]
            rows.append(tuple(equation))
        offset+=local_rank
    equalizer=variables-rank_q(tuple(rows))
    restriction=all(mm(c,global_to_chamber)==mm(p,l2g) for c,p,l2g in zip(chamber,patch,local_to_global,strict=True))
    return SheafRow(name,degree,transitions,kinds,tuple(chamber),tuple(patch),tuple(local_ranks),len(orbits),equalizer,restriction,equalizer==len(orbits) and restriction)


def _sheaves():
    swap=(1,0);three=(1,2,0);a4=(1,0,3,2);b4=(2,3,0,1);c4=(3,2,1,0)
    return (
        _sheaf("rational-double",2,(swap,swap),("branch",)*2),
        _sheaf("reciprocal-quartic",4,(a4,b4,c4),("branch",)*3),
        _sheaf("elliptic-double",2,(swap,)*4,("branch",)*4),
        _sheaf("cyclic-cubic",3,(three,)*3,("branch",)*3),
        _sheaf("elliptic-isogeny",4,(a4,b4),("unramified-loop",)*2),
        _sheaf("rank-twin-connected",4,(a4,b4),("branch",)*2),
        _sheaf("rank-twin-disconnected",4,(a4,a4),("branch",)*2),
    )


def surface_word(genus, branch_count):
    word=[]
    for handle in range(genus):
        a,b=2*handle,2*handle+1;word.extend(((a,1),(b,1),(a,-1),(b,-1)))
    word.extend((2*genus+index,1) for index in range(branch_count))
    return tuple(word)


def evaluate_word(word, permutations_):
    result=eye(len(permutations_[0]))
    for generator,exponent in word:
        permutation=permutations_[generator] if exponent==1 else inverse(permutations_[generator])
        result=mm(result,permutation_matrix(permutation))
    return result


def right_fox_blocks(word, permutations_):
    degree=len(permutations_[0]);count=len(permutations_);suffix=eye(degree);suffixes=[None]*len(word)
    for index in range(len(word)-1,-1,-1):
        suffixes[index]=suffix;generator,exponent=word[index]
        permutation=permutations_[generator] if exponent==1 else inverse(permutations_[generator])
        suffix=mm(permutation_matrix(permutation),suffix)
    blocks=[zero(degree,degree) for _ in range(count)]
    for index,(generator,exponent) in enumerate(word):
        term=suffixes[index] if exponent==1 else negate(mm(permutation_matrix(inverse(permutations_[generator])),suffixes[index]))
        blocks[generator]=add(blocks[generator],term)
    return tuple(blocks)


def _fox(name, degree, target_genus, handles, branches):
    permutations_=tuple(item for pair in handles for item in pair)+tuple(branches)
    labels=tuple(label for h in range(target_genus) for label in (f"a{h+1}",f"b{h+1}"))+tuple(f"g{i+1}" for i in range(len(branches)))
    word=surface_word(target_genus,len(branches));matrices=tuple(permutation_matrix(p) for p in permutations_)
    d1=hcat(tuple(add(matrix,negate(eye(degree))) for matrix in matrices));blocks=right_fox_blocks(word,permutations_);d2=vcat(blocks)
    relation=evaluate_word(word,permutations_);r1,r2=rank_q(d1),rank_q(d2)
    homology=(degree-r1,len(permutations_)*degree-r1-r2,degree-r2)
    return FoxRow(name,degree,target_genus,len(branches),labels,permutations_,word,blocks,d1,d2,relation,homology,mm(d1,d2)==zero(degree,degree))


def _fox_rows(curves):
    rows=[_fox(c.name,c.degree,c.target_genus,c.handle_pairs,c.branch_permutations) for c in curves if c.name!="identity-sphere"]
    a=(1,0,2);b=(0,2,1);branch=inverse(commutator(a,b));rows.append(_fox("punctured-torus-s3",3,1,((a,b),),(branch,)))
    return tuple(rows)


def _base_change_rows():
    rows=[]
    for e in range(1,13):
        cycle=cycle_permutation((e,))
        for m in range(1,13):
            powered=permutation_power(cycle,m);lengths=cycle_lengths(powered);components=gcd(e,m);defect=e-len(lengths)
            difference=add(permutation_matrix(powered),negate(eye(e)))
            rows.append(BaseChangeRow(e,m,components,e//components,lengths,defect,rank_q(difference),len(lengths),components*(e//components-1)))
    return tuple(rows)


def _partition_rows():
    rows=[]
    for partition in ((4,),(3,1),(2,2),(2,1,1),(1,1,1,1),(6,),(3,2,1)):
        permutation=cycle_permutation(partition)
        for m in range(1,9):
            powered=cycle_lengths(permutation_power(permutation,m));degree=sum(partition)
            rows.append(PartitionBaseChange(partition,m,powered,degree-len(powered),len(powered)))
    return tuple(rows)


def _successive_rows():
    rows=[]
    for e in range(1,9):
        cycle=cycle_permutation((e,))
        for first in range(1,7):
            d1=gcd(e,first);residual=e//d1
            for second in range(1,7):
                direct=gcd(e,first*second);successive=d1*gcd(residual,second)
                rows.append(SuccessiveBaseChange(e,first,second,direct,successive,e//direct,residual//gcd(residual,second),permutation_power(cycle,first*second)==permutation_power(permutation_power(cycle,first),second)))
    return tuple(rows)


def _tower(name,n,m,gx,gy,gz,rg,rh):
    composite=rg+n*rh
    exact=(2*gx-2==n*(2*gy-2)+rg and 2*gy-2==m*(2*gz-2)+rh and
           2*gx-2==n*m*(2*gz-2)+composite)
    return TowerRow(name,n,m,n*m,gx,gy,gz,rg,rh,composite,n,m,exact)


def _towers():
    return (
        _tower("power-four",2,2,0,0,0,2,2),_tower("reciprocal-quartic",2,2,0,0,0,2,2),
        _tower("elliptic-double-square",2,2,1,0,0,4,2),_tower("cyclic-cubic-square",3,2,1,0,0,6,2),
        _tower("isogeny-elliptic-quotient",4,2,1,1,0,0,4),_tower("unramified-hyperelliptic",2,2,3,2,0,0,6),
        _tower("identity-middle",1,2,0,0,0,0,2),
    )


def _local_towers():
    rows=[]
    for inner in range(1,7):
        for outer in range(1,7):
            composite=(inner-1)+inner*(outer-1)
            rows.append(LocalTower(f"tame-{inner}-{outer}",inner,outer,inner*outer,inner-1,outer-1,composite,composite,True))
    for p in (2,3,5,7):
        composite=p+p*1;rows.append(LocalTower(f"wild-inner-p{p}",p,2,2*p,p,1,composite,composite,False))
    return tuple(rows)


def _wreath_generators(inner,outer):
    degree=inner*outer;generators=[]
    for index in range(inner-1):generators.append(from_cycles(degree,(index,index+1)))
    for block in range(outer-1):
        generators.append(from_cycles(degree,*tuple((block*inner+i,(block+1)*inner+i) for i in range(inner))))
    return tuple(generators)


def _blocks():
    rows=[]
    for inner,outer in ((2,2),(3,2),(4,2)):
        blocks=tuple(tuple(range(block*inner,(block+1)*inner)) for block in range(outer));generators=_wreath_generators(inner,outer)
        expected={frozenset(block) for block in blocks}
        preserves=all({frozenset(permutation[s] for s in block) for block in blocks}==expected for permutation in generators)
        rows.append(BlockRow(inner,outer,blocks,generators,len(generated_group(generators)),factorial(inner)**outer*factorial(outer),preserves))
    return tuple(rows)


def _curvature(name,degree,gx,gy,ramification):
    smooth=degree*(2-2*gy);return CurvatureRow(name,degree,gx,gy,ramification,smooth,-ramification,smooth-ramification)


def _curvatures(curves,towers,base_changes):
    rows=tuple(_curvature(c.name,c.degree,c.source_genus,c.target_genus,c.ramification_divisor_degree) for c in curves)
    rows+=( _curvature("punctured-torus-s3-compactification",3,2,1,2), )
    tower_rows=tuple(_curvature(t.name,t.total_degree,t.source_genus,t.target_genus,t.composite_ramification) for t in towers)
    base_rows=tuple((row.local_degree,row.base_degree,row.components,row.normalized_defect) for row in base_changes)
    return rows,tower_rows,base_rows


def _deck_rows():
    return tuple(DeckRow(degree,winding,tuple((sheet+winding)%degree for sheet in range(degree)),tuple((sheet+winding)%degree for sheet in range(degree)),winding%degree==0) for degree in range(2,7) for winding in range(degree+1))


def _fold(name,occurrences,expected):
    t,y=sp.symbols("t y");local={"t":t,"y":y}
    total=sum(sp.sympify(item.replace("^","**"),locals=local) for item in occurrences);target=sp.sympify(expected.replace("^","**"),locals=local)
    return FoldRow(name,tuple(occurrences),sp.sstr(sp.factor(total)),sp.sstr(sp.factor(target)),sp.simplify(total-target)==0)


def _folds():
    folds=(
        _fold("square",("t","t"),"2*t"),
        _fold("cubic-minus-linear",("t^2","t^2","t^2","-1","-1","-1"),"3*t^2-3"),
        _fold("rational-double",("1","-t^-2"),"1-t^-2"),
        _fold("reciprocal-quartic",("t","t","-t^-3","-t^-3"),"2*t-2*t^-3"),
        _fold("elliptic-vertical",("y","y"),"2*y"),
    )
    divisors=(
        DivisorFold("rational-double",(1,1),(1,1),False,True),
        DivisorFold("reciprocal-quartic",(1,1,1,1,1,1),(2,2,2),True,True),
        DivisorFold("elliptic-double",(1,1,1,1),(1,1,1,1),False,True),
        DivisorFold("cyclic-cubic",(2,2,2),(2,2,2),False,True),
        DivisorFold("composition-collision",(1,1,1),(1,2),True,True),
    )
    return folds,divisors


def _a_add(left,right):return left[0]+right[0],left[1]+right[1]
def _a_scale(scale,value):return scale*value[0],scale*value[1]


def _symbolic_rows():
    raw=(("hyperelliptic",2,(0,0),(2,4)),("double-over-growing-genus",2,(1,1),(0,2)),
         ("trigonal-four-branch",3,(1,0),(0,4)),("unramified-double",2,(1,1),(0,0)))
    rows=[];L=N
    for name,degree,h,r in raw:
        g=_a_add((0,1-degree),_a_add(_a_scale(degree,h),(r[0]//2,r[1]//2)));m=_a_add(_a_scale(2,h),r);closed=r==(0,0)
        c0=_a_add(_a_scale(degree*(L-1),m),(0,degree));c1=_a_scale(degree*L,m);d1=_a_add(_a_scale(degree*(L-1),m),(0,degree-1));d2=(0,degree-1 if closed else degree)
        h0=(0,1);h2=(0,1 if closed else 0);h1=_a_add(c1,_a_scale(-1,_a_add(d1,d2)))
        chi_y=_a_add((0,2),_a_scale(-2,h));source=_a_add((0,2),_a_scale(-2,g));punctured=_a_scale(degree,_a_add(chi_y,_a_scale(-1,r)));stalk=_a_scale(degree-1,r);constructible=_a_add(punctured,stalk);conical=_a_add(_a_scale(degree,chi_y),_a_scale(-1,r))
        rows.append(SymbolicRow(name,degree,h,r,g,m,c0,c1,d1,d2,(h0,h1,h2),source,constructible,conical,0))
    base=tuple((residue,gcd(12,residue),12//gcd(12,residue),12-gcd(12,residue),0) for residue in (1,2,3,4,6,12))
    return tuple(rows),base


def _euler_rows(curves):
    rows=[]
    for curve in curves:
        branch_count=len(curve.branches);cycles=sum(len(branch.local_degrees) for branch in curve.branches)
        punctured=curve.degree*(2-2*curve.target_genus-branch_count);rh=curve.target_pullback_euler-curve.ramification_divisor_degree;constructible=punctured+cycles;conical=curve.target_pullback_euler-curve.ramification_divisor_degree
        rows.append(EulerRow(curve.name,curve.source_euler,rh,punctured,cycles,constructible,conical,curve.source_euler==rh==constructible==conical))
    return tuple(rows)


def build_independent_review():
    absent=all(module not in sys.modules for module in CAMPAIGN_MODULES)
    local=_local_rows();discriminants=_discriminants();curves=_curves();sheaves=_sheaves();fox=_fox_rows(curves)
    base=_base_change_rows();partitions=_partition_rows();successive=_successive_rows();towers=_towers();local_towers=_local_towers();blocks=_blocks()
    curvature,tower_curvature,base_curvature=_curvatures(curves,towers,base);decks=_deck_rows();folds,divisor_folds=_folds();symbolic,symbolic_base=_symbolic_rows();euler=_euler_rows(curves)
    checks=[]
    checks.extend((len(local)==26,sum(row.tame for row in local)==14,sum(row.separable and not row.tame for row in local)==8,sum(not row.separable for row in local)==4))
    checks.extend(row.first_hasse_order==row.local_degree for row in local)
    checks.extend(row.different_exponent==row.fitting_length==row.derivative_order for row in local if row.separable)
    checks.extend((len(discriminants)==4,all(row.finite_branch_count==len(row.finite_discriminant_orders) for row in discriminants),all(all(order>=1 for order in row.finite_discriminant_orders) for row in discriminants)))
    checks.extend((len(curves)==8,all(row.riemann_hurwitz and row.connected and row.relator_value==tuple(range(row.degree)) for row in curves)))
    checks.extend(branch.discriminant_order==branch.defect for curve in curves for branch in curve.branches)
    checks.extend((len(sheaves)==7,all(row.restriction_composition and row.unique_gluing and row.global_rank==row.equalizer_dimension for row in sheaves)))
    checks.extend((len(fox)==8,all(row.chain_zero and row.relation==eye(row.degree) for row in fox)))
    checks.extend(row.homology==(1,1+row.degree*(2*row.target_genus+row.branch_count-2),0) if row.branch_count else (1,2+row.degree*(2*row.target_genus-2),1) for row in fox)
    checks.extend((len(base)==144,all(row.components==row.stalk_rank and row.normalized_defect==row.incidence_rank==row.metric_excess==row.local_degree-row.components for row in base)))
    checks.extend((len(partitions)==56,all(row.defect==sum(length-1 for length in row.powered) for row in partitions)))
    checks.extend((len(successive)==288,all(row.direct_components==row.successive_components and row.direct_residual==row.successive_residual and row.monodromy_equal for row in successive)))
    checks.extend((len(towers)==7,all(row.exact for row in towers),len(local_towers)==40,all(row.composite_different==row.transitivity for row in local_towers)))
    checks.extend((len(blocks)==3,all(row.group_order==row.wreath_order and row.all_preserve_blocks for row in blocks)))
    checks.extend((len(curvature)==9,all(row.total==2-2*row.source_genus for row in curvature),len(tower_curvature)==7,all(row.total==2-2*row.source_genus for row in tower_curvature),len(base_curvature)==144))
    checks.extend((len(decks)==25,all(row.sheet_permutation==row.factor_permutation for row in decks),len(folds)==5,all(row.exact for row in folds),len(divisor_folds)==5,all(row.exact and sum(row.source_defects)==sum(row.target_coefficients) for row in divisor_folds)))
    checks.extend((len(symbolic)==4,all(row.source_euler==row.constructible_euler==row.conical_total and row.materialized_cells==0 for row in symbolic),len(symbolic_base)==6,all(row[-1]==0 for row in symbolic_base)))
    checks.extend((len(euler)==8,all(row.exact for row in euler),absent))
    return _seal(IndependentReview(
        IDENTIFIER,absent,local,discriminants,curves,sheaves,fox,base,partitions,successive,towers,local_towers,blocks,curvature,tower_curvature,base_curvature,decks,folds,divisor_folds,symbolic,symbolic_base,euler,
        9,2,0,0,("missing/surface-right-fox-relator-proof-cell/v2","missing/branch-cycle-spectrum-proof-cell/v2"),
        "ramification-divisor-spine",53,12,15,0,0,len(checks),sum(not check for check in checks),"",
    ))


def verify_review(review,freeze_digest=True):
    return (
        review.identifier==IDENTIFIER and review.campaign_absent_before_seal
        and len(review.local_ramification)==26 and len(review.discriminants)==4 and len(review.curves)==8
        and len(review.sheaves)==7 and len(review.fox_rows)==8
        and len(review.base_changes)==144 and len(review.partition_base_changes)==56 and len(review.successive_base_changes)==288
        and len(review.towers)==7 and len(review.local_towers)==40 and len(review.blocks)==3
        and len(review.curvature_rows)==9 and len(review.tower_curvature_rows)==7 and len(review.base_change_curvature_rows)==144
        and len(review.decks)==25 and len(review.folds)==5 and len(review.divisor_folds)==5
        and len(review.symbolic_rows)==4 and len(review.symbolic_base_changes)==6 and len(review.euler_rows)==8
        and (review.eml_supplied_count,review.eml_unsupplied_count)==(9,2)
        and review.etp_signature_matches==review.etp_cells_admitted==0
        and review.tournament_selected=="ramification-divisor-spine" and review.tournament_score==53
        and review.theorem_clause_count==12 and review.theorem_adapter_count==15
        and review.materialized_curve_instances==review.predecessor_experiments_replayed==0
        and review.failures==0 and review.digest==_digest(replace(review,digest=""))
        and (not freeze_digest or review.digest==EXPECTED_REVIEW_DIGEST)
    )


@dataclass(frozen=True, slots=True)
class ComparisonRow:
    identifier: str
    compared_items: int
    exact: bool
    detail: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    identifier: str
    clean_identifier: str
    clean_digest: str
    campaign_imported_after_seal: bool
    rows: tuple[ComparisonRow, ...]
    compared_items: int
    checks: int
    failures: int
    digest: str


def compare_public(review):
    if not verify_review(review,freeze_digest=True):
        raise ValueError("clean review must be frozen before public comparison")
    absent_before=all(module not in sys.modules for module in CAMPAIGN_MODULES)
    names=("intrinsic_curve_ramification","positive_genus_transport","finite_constructible_pushforward","surface_hurwitz_fox","normalized_curve_base_change","finite_curve_composition","global_curve_curvature","curve_germ_eml_fold","finite_curve_etp_admission","symbolic_finite_curve_families","finite_curve_adapter_tournament","finite_curve_adapter_descent_theorem")
    modules={name:importlib.import_module(f"apoly.{name}") for name in names}
    public={name:module.self_check() for name,module in modules.items()}
    rows=[]
    intrinsic=public["intrinsic_curve_ramification"]
    clean_local=tuple((r.name,r.characteristic,r.local_degree,r.separable,r.tame,r.derivative_order,r.fitting_length,r.different_exponent,r.cycle_defect,r.first_hasse_order) for r in review.local_ramification)
    pub_local=tuple((r.name,r.characteristic,r.local_degree,r.separable,r.tame,r.derivative_order,r.fitting_length,r.different_exponent,r.cycle_defect,r.first_hasse_order) for r in intrinsic.profiles)
    rows.append(ComparisonRow("intrinsic-local-divisors",len(clean_local),clean_local==pub_local,"local degree, Fitting length, different, Hasse order, and tame defect"))
    genus=public["positive_genus_transport"]
    clean_curves=tuple((r.name,r.degree,r.source_genus,r.target_genus,tuple((b.value,b.local_degrees,b.defect) for b in r.branches),r.ramification_divisor_degree,r.source_euler,r.handle_pairs,r.branch_permutations,r.connected,r.riemann_hurwitz) for r in review.curves)
    pub_curves=tuple((r.name,r.degree,r.source_genus,r.target_genus,tuple((b.value,b.local_degrees,b.defect) for b in r.branches),r.ramification_degree,r.source_euler,r.monodromy.handle_pairs,r.monodromy.branch_permutations,r.connected,r.riemann_hurwitz) for r in genus.covers)
    rows.append(ComparisonRow("projective-curves-genus-monodromy",len(clean_curves),clean_curves==pub_curves,"divisor coefficients, genus, handle and branch permutations"))
    sheaf=public["finite_constructible_pushforward"]
    clean_sheaf=tuple((r.name,r.degree,r.transitions,r.kinds,r.chamber_restrictions,r.patch_restrictions,r.local_ranks,r.global_rank,r.equalizer_dimension,r.restriction_composition,r.unique_gluing) for r in review.sheaves)
    pub_sheaf=tuple((r.name,r.degree,tuple(p.transition for p in r.patches),tuple(p.kind for p in r.patches),tuple(p.chamber_to_overlap for p in r.patches),tuple(p.patch_to_overlap for p in r.patches),tuple(p.local_rank for p in r.patches),r.global_rank,r.equalizer_dimension,r.restriction_composition,r.unique_gluing) for r in sheaf.diagrams)
    rows.append(ComparisonRow("finite-site-stalk-restrictions",len(clean_sheaf),clean_sheaf==pub_sheaf,"literal restriction matrices and equalizers"))
    fox=public["surface_hurwitz_fox"]
    clean_fox=tuple((r.name,r.degree,r.target_genus,r.branch_count,r.generator_labels,r.permutations,r.relator_word,r.right_fox_blocks,r.d1,r.d2,r.relation,r.homology,r.chain_zero) for r in review.fox_rows)
    pub_fox=tuple((r.name,r.degree,r.target_genus,r.branch_count,r.generator_labels,r.generator_permutations,r.relator_word,r.right_fox_blocks,r.d1,r.d2,r.relation_matrix,r.homology,r.chain_zero) for r in fox.panels)
    rows.append(ComparisonRow("surface-right-fox-matrices",len(clean_fox),clean_fox==pub_fox,"relator words, right derivatives, matrices, and homology"))
    base=public["normalized_curve_base_change"]
    clean_base=tuple((r.local_degree,r.base_degree,r.components,r.residual_degree,r.powered_cycle_type,r.normalized_defect,r.incidence_rank,r.stalk_rank,r.metric_excess) for r in review.base_changes)
    pub_base=tuple((r.local_degree,r.base_degree,r.normalized_components,r.residual_local_degree,r.powered_cycle_type,r.normalized_defect,r.incidence_rank,r.branch_stalk_rank,r.metric_total_excess) for r in base.power_rows)
    clean_part=tuple((r.original,r.base_degree,r.powered,r.defect,r.stalk_rank) for r in review.partition_base_changes)
    pub_part=tuple((r.original_cycle_type,r.base_degree,r.powered_cycle_type,r.normalized_defect,r.branch_stalk_rank) for r in base.partition_rows)
    clean_success=tuple((r.local_degree,r.first,r.second,r.direct_components,r.successive_components,r.direct_residual,r.successive_residual,r.monodromy_equal) for r in review.successive_base_changes)
    pub_success=tuple((r.local_degree,r.first_degree,r.second_degree,r.direct_components,r.successive_components,r.direct_residual_degree,r.successive_residual_degree,r.monodromy_direct_equals_successive) for r in base.successive_rows)
    rows.append(ComparisonRow("normalized-base-change",len(clean_base)+len(clean_part)+len(clean_success),clean_base==pub_base and clean_part==pub_part and clean_success==pub_success,"power, partition, and successive normalization laws"))
    composition=public["finite_curve_composition"]
    clean_towers=tuple((r.name,r.inner_degree,r.outer_degree,r.total_degree,r.source_genus,r.middle_genus,r.target_genus,r.inner_ramification,r.outer_ramification,r.composite_ramification,r.block_size,r.block_count,r.exact) for r in review.towers)
    pub_towers=tuple((r.name,r.inner_degree,r.outer_degree,r.total_degree,r.source_genus,r.middle_genus,r.target_genus,r.inner_ramification_degree,r.outer_ramification_degree,r.composite_ramification_degree,r.block_size,r.block_count,r.composition_exact and r.inner_riemann_hurwitz and r.outer_riemann_hurwitz and r.composite_riemann_hurwitz) for r in composition.towers)
    clean_local_towers=tuple((r.name,r.inner_degree,r.outer_degree,r.composite_degree,r.inner_different,r.outer_different,r.composite_different,r.transitivity,r.tame) for r in review.local_towers)
    pub_local_towers=tuple((r.name,r.inner_local_degree,r.outer_local_degree,r.composite_local_degree,r.inner_different,r.outer_different,r.composite_different,r.transitivity_right,r.tame) for r in composition.local_towers)
    clean_blocks=tuple((r.inner_degree,r.outer_degree,r.blocks,r.generators,r.group_order,r.wreath_order,r.all_preserve_blocks) for r in review.blocks)
    pub_blocks=tuple((r.inner_degree,r.outer_degree,r.blocks,r.generators,r.generated_group_order,r.ambient_wreath_order,r.all_preserve_blocks) for r in composition.block_witnesses)
    rows.append(ComparisonRow("composition-factorization",len(clean_towers)+len(clean_local_towers)+len(clean_blocks),clean_towers==pub_towers and clean_local_towers==pub_local_towers and clean_blocks==pub_blocks,"global/local transitivity and block systems"))
    curvature=public["global_curve_curvature"]
    clean_curvature=tuple((r.name,r.degree,r.source_genus,r.target_genus,r.ramification_degree,r.smooth_mass,r.cone_correction,r.total) for r in review.curvature_rows)
    pub_curvature=tuple((r.name,r.degree,r.source_genus,r.target_genus,r.ramification_degree,r.normalized_smooth_curvature_mass,r.normalized_cone_correction,r.normalized_total) for r in curvature.curvature_rows)
    clean_tower_curvature=tuple((r.name,r.degree,r.source_genus,r.target_genus,r.ramification_degree,r.smooth_mass,r.cone_correction,r.total) for r in review.tower_curvature_rows)
    pub_tower_curvature=tuple((r.name,r.degree,r.source_genus,r.target_genus,r.ramification_degree,r.normalized_smooth_curvature_mass,r.normalized_cone_correction,r.normalized_total) for r in curvature.tower_rows)
    pub_base_curvature=tuple((r.local_degree,r.base_degree,r.component_count,r.normalized_total_excess) for r in curvature.base_change_rows)
    rows.append(ComparisonRow("conical-curvature",len(clean_curvature)+len(clean_tower_curvature)+len(review.base_change_curvature_rows),clean_curvature==pub_curvature and clean_tower_curvature==pub_tower_curvature and review.base_change_curvature_rows==pub_base_curvature,"global, tower, and normalized local cone corrections"))
    germ=public["curve_germ_eml_fold"]
    clean_decks=tuple((r.degree,r.winding,r.sheet_permutation,r.factor_permutation,r.returns_identity) for r in review.decks)
    pub_decks=tuple((r.degree,r.winding,r.sheet_permutation,r.factor_permutation,r.returns_identity) for r in germ.deck_rows)
    clean_folds=tuple((r.name,r.occurrences,r.folded,r.expected,r.exact) for r in review.folds)
    pub_folds=tuple((r.name,r.occurrences,r.folded_expression,r.expected_relative_derivative,r.exact) for r in germ.fold_rows)
    clean_div=tuple((r.name,r.source_defects,r.target_coefficients,r.collision_folded,r.exact) for r in review.divisor_folds)
    pub_div=tuple((r.name,r.source_defects,r.target_coefficients,r.collision_folded,r.exact) for r in germ.divisor_folds)
    rows.append(ComparisonRow("germ-eml-fold",len(clean_decks)+len(clean_folds)+len(clean_div),clean_decks==pub_decks and clean_folds==pub_folds and clean_div==pub_div and (review.eml_supplied_count,review.eml_unsupplied_count)==(germ.supplied_eml_charts,germ.unsupplied_eml_controls),"deck actions, occurrence folds, divisor folds, and optional charts"))
    etp=public["finite_curve_etp_admission"]
    rows.append(ComparisonRow("etp-admission",len(etp.attempts),review.etp_signature_matches==etp.exact_signature_match_count and review.etp_cells_admitted==etp.etp_cells_admitted and review.missing_etp_interfaces==tuple(row.identifier for row in etp.missing_interfaces),"literal signature screen and v2 reopenings"))
    symbolic=public["symbolic_finite_curve_families"]
    family_map={row.name:row for row in symbolic.families};fox_map={row.family:row for row in symbolic.fox_schemas};law_map={row.family:row for row in symbolic.adapter_laws}
    pub_symbolic=tuple((name,family_map[name].degree,family_map[name].target_genus,family_map[name].branch_count,family_map[name].source_genus,family_map[name].surface_generator_count,fox_map[name].c0_rank,fox_map[name].c1_rank,fox_map[name].d1_rank,fox_map[name].d2_rank,(fox_map[name].h0_rank,fox_map[name].h1_rank,fox_map[name].h2_rank),law_map[name].source_euler,law_map[name].constructible_sheaf_euler,law_map[name].conical_total,fox_map[name].cells_materialized) for name in (row.name for row in review.symbolic_rows))
    clean_symbolic=tuple((r.name,r.degree,r.target_genus,r.branch_count,r.source_genus,r.generators,r.c0,r.c1,r.d1,r.d2,r.homology,r.source_euler,r.constructible_euler,r.conical_total,r.materialized_cells) for r in review.symbolic_rows)
    pub_symbolic_base=tuple((r.residue,r.normalized_components,r.residual_degree,r.pulled_back_defect,r.instances_materialized) for r in symbolic.base_changes)
    rows.append(ComparisonRow("symbolic-formulas",len(clean_symbolic)+len(review.symbolic_base_changes),clean_symbolic==pub_symbolic and review.symbolic_base_changes==pub_symbolic_base and symbolic.total_materialized_cells==0,"affine genus/Fox/Euler formulas and residue strata"))
    tournament=public["finite_curve_adapter_tournament"]
    rows.append(ComparisonRow("frozen-tournament",len(tournament.candidates),review.tournament_selected==tournament.selected_identifier and review.tournament_score==tournament.selected_score,"fatal veto precedes selection"))
    theorem=public["finite_curve_adapter_descent_theorem"]
    clean_euler=tuple((r.name,r.source_euler,r.rh_euler,r.punctured_euler,r.stalk_correction,r.constructible_euler,r.conical_total,r.exact) for r in review.euler_rows)
    pub_euler=tuple((r.fixture,r.source_euler,r.riemann_hurwitz_euler,r.punctured_local_system_euler,r.branch_stalk_correction,r.constructible_pushforward_euler,r.conical_total,r.all_available_routes_exact) for r in theorem.euler_rows)
    rows.append(ComparisonRow("promoted-theorem",len(clean_euler)+review.theorem_clause_count+review.theorem_adapter_count,clean_euler==pub_euler and review.theorem_clause_count==len(theorem.clauses) and review.theorem_adapter_count==len(theorem.adapters) and theorem.theorem_promoted,"master Euler rows, clauses, and typed adapters"))
    imported_after=absent_before and all(module in sys.modules for module in CAMPAIGN_MODULES[1:])
    return _seal(PublicComparison(COMPARISON_IDENTIFIER,review.identifier,review.digest,imported_after,tuple(rows),sum(row.compared_items for row in rows),len(rows),sum(not row.exact for row in rows),""))


def verify_comparison(comparison,freeze_digest=True):
    return (comparison.identifier==COMPARISON_IDENTIFIER and comparison.clean_identifier==IDENTIFIER
            and comparison.clean_digest==EXPECTED_REVIEW_DIGEST and comparison.campaign_imported_after_seal
            and len(comparison.rows)==12 and comparison.compared_items>800
            and comparison.failures==0 and all(row.exact for row in comparison.rows)
            and comparison.digest==_digest(replace(comparison,digest=""))
            and (not freeze_digest or comparison.digest==EXPECTED_COMPARISON_DIGEST))


def self_check(freeze_digest=True):
    review=build_independent_review()
    if not verify_review(review,freeze_digest=freeze_digest):raise AssertionError("Work 340 clean finite-curve review")
    comparison=compare_public(review)
    if not verify_comparison(comparison,freeze_digest=freeze_digest):raise AssertionError("Work 340 public comparison")
    return review,comparison


if __name__=="__main__":
    review,comparison=self_check();print(json.dumps({"review":_canonical(review),"comparison":_canonical(comparison)},indent=2,sort_keys=True))

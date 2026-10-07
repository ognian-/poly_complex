"""Actual polynomial pairings and coefficient choices on the two carriers.

The source monomial algebra binds to odd seam cups ONLY in characteristic2.
All outputs are receiver-local companions, not source-to-atlas promotions.
"""
from fractions import Fraction as F
from itertools import combinations, product
from hashlib import sha256
from pathlib import Path
import json

import theory348_integral as geom
import theory345_normalization as ring

ROOT = Path(__file__).resolve().parents[1]
INPUT_SORT = SCHEMA = 'Theory348PolynomialAndChoiceInput-v1'
OUTPUT_SORT = 'NativePolynomialPairingAndChoiceTransport'
MODES = ('polynomial-pairing', 'coefficient-choice', 'Lefschetz-field-adapter')


def rows(chain): return [[a, str(v)] for a, v in sorted(chain.items())]


def polynomial_pairing(cube=0):
    """A marked polynomial becomes nonclosed when actual4cells are attached."""
    if type(cube) is not int or not 0 <= cube < 81:
        raise ValueError('literal completed cube0..80')
    axes = (1, 2, 3)
    closed, nonclosed = {}, {}
    for a in range(geom.CELL_COUNTS[3]):
        v, directions = geom.decode_cell(3, a, geom.COMPLETED)
        if directions == axes:
            c = 1
            for i in axes: c *= v[i] * (v[i]-1) // 2
            if c: closed[a] = c
            if v[0]: nonclosed[a] = v[0]
    cycle = geom.boundary(4, {cube: 1}, geom.COMPLETED)
    dc = geom.delta(3, closed, geom.COMPLETED)
    dn = geom.delta(3, nonclosed, geom.COMPLETED)
    expected = {a: ((v[0]+1) % 3)-v[0] for a, v in enumerate(geom.VERTICES)}
    assert not dc and dn == expected
    assert not geom.boundary(3, cycle, geom.RETAINED)
    coordinates = geom.top_coordinates(cycle)
    assert coordinates and not geom.delta(3, nonclosed, geom.RETAINED)
    native_periods = {','.join(map(str, I)): geom.evaluate(closed,
        geom.coordinate_inclusion(3, {I: 1})) for I in geom.AXIS_SETS[3]}
    assert native_periods['1,2,3'] == 1 and sum(native_periods.values()) == 1
    defect = geom.evaluate(nonclosed, cycle)
    assert defect == dn[cube] and geom.evaluate(closed, cycle) == 0
    return dict(cube=cube, actual_boundary_cycle=rows(cycle),
        retained_period_coordinates=[[str(k), v] for k, v in coordinates.items()],
        closed_polynomial='product_{i=1,2,3} v_i(v_i-1)/2 on123cells',
        nonclosed_polynomial='v_0 on123cells',
        closed_cochain=rows(closed), nonclosed_cochain=rows(nonclosed),
        completed_coboundary=rows(dn), native_periods=native_periods,
        pairing_closed=0, pairing_defect=defect,
        exact_Stokes_defect='f(partial4 q)=delta3 f(q)',
        retained_top_cocycle=True, extends_as_completed_cocycle=False,
        source_class_nonzero=True, completion_class_zero=True,
        polynomial_extension='marked finite cell values; no continuous periodic polynomial claim')


def incidence_choice_fibre(receiver, choice=(0, 0)):
    """The ENTIRE diagonal cellwise section family, not arbitrary chain sections."""
    if receiver not in (geom.RETAINED, geom.COMPLETED):
        raise ValueError('actual retained/completed coefficient receiver')
    k = ring.dual(list(choice))
    maximum = 3 if receiver == geom.RETAINED else 4
    counts = geom.CELL_COUNTS[:maximum+1]
    offsets, total = [], 0
    for n in counts: offsets.append(total); total += n
    parent = list(range(total))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    forest, incidences = [], 0
    for d in range(1, maximum+1):
        for cell, column in enumerate(geom.boundary_columns(d, receiver)):
            for face, coefficient in column.items():
                assert coefficient in (-1, 1)
                incidences += 1
                a, b = offsets[d]+cell, offsets[d-1]+face
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[rb] = ra; forest.append([d, cell, face, coefficient])
    components = len({find(a) for a in range(total)})
    assert components == 1 and len(forest) == total-1
    # A section j_c=(1,k_c)^T of q=(1,0) commutes with every nonzero
    # incidence iff k_cell=k_face. Every coefficient is a unit, even inF2.
    fibres = list(ring.RING_ELEMENTS)
    for value in fibres:
        assert ring.rmul(ring.ONE, value) == value
    control_cell = counts[maximum]-1
    control_boundary = geom.boundary(maximum, {control_cell: 1}, receiver)
    changed_choice_residuals = [[maximum, control_cell, face, [0, 1]]
                              for face in control_boundary]
    # q*j=1, j*q is chosen complementary projector on each coefficient cell.
    q = [ring.ONE, ring.ZERO]
    j = [ring.ONE, k]
    projector = [[ring.ONE, ring.ZERO], [k, ring.ZERO]]
    parallel = ring.parallel_section_control()
    assert not parallel['simultaneous_choice_fibre']
    return dict(receiver=receiver, coefficient='F2[epsilon]/epsilon²',
        cell_counts=list(counts), cells=total, nonzero_incidence_occurrences=incidences,
        incidence_components=components, connecting_forest=forest,
        section_family='diagonal cellwise j_c=(1,k_c); no unrestricted section census',
        objectwise_choices=f'4^{total}', global_natural_choice_fibre=fibres,
        global_natural_choice_count=4, selected=k, q=q, j=j,
        chosen_projector=projector, qj=ring.ONE,
        changed_single_cell_residuals=changed_choice_residuals,
        parallel_control=parallel,
        tensor_map_law='every actual integer chain map F satisfies (F tensor I2)j_k=j_kF and q(F tensor I2)=Fq',
        actual_map_families=['retained inclusion into completion','integral fold','integral transfer'],
        integral_fold_data_retained_separately=[1,3,9,27,81],
        coefficient_reduction_does_not_replace_integral_indices=True,
        canonical_choice=False, rational_DG_Ext2_identification_supplied=False)


def seam_word(word):
    """Actual cellular AW product, preserving all odd-generator signs."""
    p = {a: 1 for a in range(geom.CELL_COUNTS[0])}
    d = 0
    for axis in word:
        out = {}
        q = {a: 1 for a in range(geom.CELL_COUNTS[1])
             if geom.decode_cell(1, a, geom.COMPLETED)[1] == (axis,)
             and geom.decode_cell(1, a, geom.COMPLETED)[0][axis] == 2}
        for address in range(geom.CELL_COUNTS[d+1]):
            v, axes = geom.decode_cell(d+1, address, geom.COMPLETED)
            result = 0
            for left in combinations(axes, d):
                right = tuple(a for a in axes if a not in left)
                shift = tuple((v[a]+int(a in left)) % 3 for a in range(4))
                sign = (-1)**sum(j<i for j in right for i in left)
                la = geom.cell_address(v, left, geom.COMPLETED)
                ra = geom.cell_address(shift, right, geom.COMPLETED)
                result += sign * p.get(la,0) * q.get(ra,0)
            if result: out[address] = result
        p = out; d += 1
    return p


def rank(a, prime=0):
    a = [[F(v) if not prime else v % prime for v in row] for row in a]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r,len(a)) if a[i][j]), None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        inv = 1/a[r][j] if not prime else pow(a[r][j],-1,prime)
        a[r] = [v*inv if not prime else v*inv % prime for v in a[r]]
        for i in range(len(a)):
            if i != r:
                c = a[i][j]
                a[i] = [v-c*w if not prime else (v-c*w)%prime for v,w in zip(a[i],a[r])]
        r += 1
        if r == len(a):break
    return r


def lefschetz_adapter(prime=2):
    if type(prime) is not int or prime not in (0,2,3):
        raise ValueError('declared Q,F2,F3 branches only')
    pairs = ((0,1),(0,2),(1,2))
    commutative = [[int(j in I) for j in range(3)] for I in pairs]
    exterior = []
    actual_columns = [seam_word((j,)) for j in range(3)]
    checks = 0
    for I in pairs:
        torus = geom.coordinate_inclusion(2,{I:1})
        row=[]
        for j in range(3):
            product_sum = {}
            for i in range(3):
                value = seam_word((i,j))
                for a,c in value.items():product_sum[a]=product_sum.get(a,0)+c
            product_sum={a:c for a,c in product_sum.items() if c}
            row.append(geom.evaluate(product_sum,torus));checks+=1
        exterior.append(row)
    square_checks = []
    commutation_residuals = []
    for i in range(3):
        square = seam_word((i,i));assert not square
        square_checks.append(i)
        for j in range(i+1,3):
            left,right=seam_word((i,j)),seam_word((j,i))
            comm = {a:left.get(a,0)-right.get(a,0) for a in set(left)|set(right)}
            comm={a:c for a,c in comm.items() if c}
            assert set(comm.values())=={2}
            commutation_residuals.append({'axes':[i,j],'actual_commutator':rows(comm),
                'period':geom.evaluate(comm,geom.coordinate_inclusion(2,{(i,j):1}))})
    native_ranks = {str(p):rank(exterior,p) for p in (0,2,3)}
    source_ranks = {str(p):rank(commutative,p) for p in (0,2,3)}
    # The adapter needs the full eight-word subalgebra, not merely equal
    # middle ranks. Actual primitive periods bind every square-free word.
    word_basis = []
    for degree in range(4):
        for word in combinations(range(3), degree):
            cochain = seam_word(word)
            assert not geom.delta(degree, cochain, geom.COMPLETED)
            pairings = []
            for target in geom.AXIS_SETS[degree]:
                period = geom.evaluate(cochain, geom.coordinate_inclusion(degree, {target: 1}))
                assert period == int(word == target)
                pairings.append([list(target), period])
            word_basis.append(dict(word=list(word), cochain=rows(cochain), primitive_periods=pairings))
    assert native_ranks=={'0':2,'2':2,'3':2}
    assert source_ranks=={'0':3,'2':2,'3':3}
    assert prime!=2 or all(int(c)%2==0 for item in commutation_residuals for _,c in item['actual_commutator'])
    return dict(variable_count=3, source_exponents=[2,2,2],
        source_algebra='k[T0,T1,T2]/(T0²,T1²,T2²)', source_weight_slice=[1,1,1],
        family_carrier='H³_(y)(k[x0,x1,x2,y0,y1,y2]); specified shifted weight slice',
        source_slice_binding='cyclic k[T]-module generated by 1/(y0²y1²y2²), identified with quotient algebra A as module',
        native_local_cohomology_multiplication_supplied=False,
        carrier_realization='finite monomial slice and actual seam-cup algebra; not global incidence-cohomology reconstruction',
        polynomial_grading_profile=[1,3,3,1], declared_prime=prime,
        commutative_middle_multiplication=commutative,
        actual_odd_seam_middle_multiplication=exterior,
        commutative_determinant=-2, source_ranks=source_ranks, native_ranks=native_ranks,
        signed_period_pairings_checked=checks, square_zero_axes=square_checks,
        commutation_residuals=commutation_residuals,
        source_to_native_algebra_adapter='valid in characteristic2' if prime==2 else 'rejected: source commutativity conflicts with odd seam products',
        actual_native_columns=[rows(c) for c in actual_columns],
        actual_eight_word_basis=word_basis,
        same_Hilbert_profile_does_not_identify_multiplication=True,
        variable_chain_homological_degrees_separate=True,
        source_global_Lefschetz_or_incidence_theorem_promoted=False)


def fixture(mode='polynomial-pairing'):
    if mode not in MODES:raise ValueError('native semantics mode')
    return dict(schema=SCHEMA,mode=mode,receiver='actual marked retained and completed cubical carriers',
        coefficient={'polynomial-pairing':'Q','coefficient-choice':'F2[epsilon]/epsilon²','Lefschetz-field-adapter':'declared Q/F2/F3'}[mode],
        orientation='increasing axes with periodic cubical boundary signs',
        cube=0, choice=[0,0], prime=2, automatic_promotions=0)


def receive_packet(p):
    if type(p) is not dict or type(p.get('mode')) is not str or p['mode'] not in MODES:
        raise ValueError('explicit native polynomial/choice packet')
    expected=fixture(p['mode'])
    if set(p)!=set(expected):raise ValueError('exact supplied packet fields')
    for k in ('schema','mode','receiver','coefficient','orientation','automatic_promotions'):
        if type(p[k]) is not type(expected[k]) or p[k]!=expected[k]:raise ValueError('native coefficient/receiver/orientation authority guard')
    if type(p['cube']) is not int or not 0<=p['cube']<81:raise ValueError('literal cube')
    if type(p['prime']) is not int or p['prime'] not in (0,2,3):raise ValueError('declared coefficient prime')
    k=ring.dual(p['choice'])
    if p['mode']=='polynomial-pairing':result=polynomial_pairing(p['cube'])
    elif p['mode']=='coefficient-choice':result={r:incidence_choice_fibre(r,tuple(k)) for r in (geom.RETAINED,geom.COMPLETED)}
    else:result=lefschetz_adapter(p['prime'])
    out=dict(output_sort=OUTPUT_SORT,mode=p['mode'],result=result,
        authority='receiver-local exact construction with separately written proof',automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=p,result=out),automatic_promotions=0)


def certificate():
    return {'schema':'Theory348SemanticsEvidence-v1','automatic_promotions':0,
        'modes':{m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},
        'hostile_coefficient_branches':{str(p):lefschetz_adapter(p) for p in (0,3)}}


if __name__=='__main__':
    (ROOT/'theory348-semantics-evidence-v2.json').write_text(json.dumps(certificate(),indent=2,sort_keys=True)+'\n')

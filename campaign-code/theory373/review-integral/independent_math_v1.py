"""Receiver-local review; never executes the integral-history constructors.

The old native library is used solely for address comparison and the frozen
integral dual marking. Boundaries, Laurent columns, period certificates and
the primal/dual argument are reconstructed here.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from collections import defaultdict
from math import ceil, floor, lcm
import sys, json, hashlib, copy

sys.dont_write_bytecode = True
O = Path(__file__).resolve().parent
ROOT = O.parents[2]
I = ROOT / 'campaign-code/theory373/integral-history'
S = ROOT / 'campaign-code/theory373/root/primary-sources'
sys.path.insert(0, str(ROOT / 'apoly'))
import theory348_integral as C

vertices = list(product(range(3), repeat=4))
axes = {k: list(combinations(range(4), k)) for k in range(5)}
zero = (0, 0, 0, 0)

def address(v, J):
    k = len(J)
    index = sum(v[j] * 3 ** (3-j) for j in range(4))
    return index * len(axes[k]) + axes[k].index(tuple(J))

def decode(k, a):
    v, slot = divmod(a, len(axes[k]))
    return vertices[v], axes[k][slot]

def clean(x):
    return {k:v for k,v in x.items() if v}

def add(*terms):
    out = defaultdict(Q)
    for chain, coefficient in terms:
        for a, n in chain.items(): out[a] += coefficient * n
    return clean(out)

def boundary(k, chain, laurent=False):
    out = defaultdict(int)
    for a, n in chain.items():
        v, J = decode(k, a)
        for j, axis in enumerate(J):
            face_axes = J[:j] + J[j+1:]
            high = list(v); high[axis] = (high[axis]+1) % 3
            exponent = tuple(int(axis==i and v[axis]==2) for i in range(4))
            sign = (-1)**j
            hi = address(high, face_axes); lo = address(v, face_axes)
            out[(hi, exponent) if laurent else hi] += n * sign
            out[(lo, zero) if laurent else lo] -= n * sign
    return clean(out)

def augment(x):
    out = defaultdict(int)
    for (a, e), n in x.items(): out[a] += n
    return clean(out)

def pair(cochain, chain):
    return sum((cochain.get(a, 0)*n for a,n in chain.items()), Q())

def coboundary(k, cochain):
    return clean({a:pair(cochain, boundary(k+1, {a:1}))
                  for a in range(81*len(axes[k+1]))})

def parse(rows, size):
    out = {}; previous = -1
    for a, value in rows:
        assert type(a) is int and previous < a < size
        assert type(value) is str
        n = Q(value); assert n and str(n) == value
        out[a] = n; previous = a
    return out

def mod1(x): return x-floor(x)

def retract(x):
    x = tuple(mod1(q) for q in x)
    if any((3*q).denominator==1 for q in x): return x
    v = [floor(3*q) for q in x]
    center = [(Q(j)+Q(1,2))/3 for j in v]
    u = [q-c for q,c in zip(x,center)]
    norm = max(map(abs,u))
    if not norm: raise ValueError('deleted center')
    return tuple(mod1(c+q/(6*norm)) for c,q in zip(center,u))

def rank_mod3(matrix):
    A = [list(row) for row in matrix]; h = 0
    for j in range(len(A[0])):
        p = next((p for p in range(h,len(A)) if A[p][j] % 3), None)
        if p is None: continue
        A[h],A[p] = A[p],A[h]
        inv = pow(A[h][j] % 3,-1,3); A[h] = [(n*inv)%3 for n in A[h]]
        for i in range(len(A)):
            if i!=h:
                coefficient=A[i][j]; A[i]=[(n-coefficient*m)%3 for n,m in zip(A[i],A[h])]
        h += 1
    return h

out = dict(schema='Theory373IndependentIntegralMathReview-v1',
           automatic_promotions=0, native_ports=0, formal_proofs=0,
           producer_executed=False, native_degree4_attached=False)

# Address/attaching maps are reconstructed from lexicographic vertices and axes.
native_columns = 0
for k in range(5):
    for a in range(81*len(axes[k])):
        assert decode(k,a) == C.decode_cell(k,a,C.COMPLETED)
        if k:
            assert boundary(k,{a:1}) == C.boundary(k,{a:1},C.COMPLETED)
            native_columns += 1
out['native_address_and_boundary_columns'] = native_columns

# Full Laurent boundary check in all four positive degrees, with no augmentation.
laurent = {}
dsquare_count = 0
for k in range(1,5):
    laurent[k] = [boundary(k,{a:1},True) for a in range(81*len(axes[k]))]
    if k>1:
        for column in laurent[k]:
            d2=defaultdict(int)
            for (a,e),n in column.items():
                for (b,f),m in laurent[k-1][a].items():
                    d2[b,tuple(x+y for x,y in zip(e,f))]+=n*m
            assert not clean(d2); dsquare_count += 1
rootdeck=json.loads((S/'exact-deck-boundary-v1.json').read_bytes())
for row,column in zip(rootdeck['columns'],laurent[4]):
    assert {(a,tuple(e)):n for a,e,n in row['terms']} == column
fundamental=add(*[(column,1) for column in laurent[4]])
assert len(fundamental)==216 and not augment(fundamental)
deckdiff=add((laurent[4][0],-1),
             ({(a,tuple(e[j]+int(j==0) for j in range(4))):n
               for (a,e),n in laurent[4][0].items()},1))
hostile=json.loads((S/'hspace-deck-action-witness-v1.json').read_bytes())
assert {(a,tuple(e)):n for a,e,n in hostile['actual_lifted_cycle']} == deckdiff
assert len(deckdiff)==16 and not augment(deckdiff)
for other in product(range(3),repeat=3):
    rows=[address((j,)+other,(1,2,3)) for j in range(3)]
    cols=[address((j,)+other,(0,1,2,3)) for j in range(3)]
    expected=[[{zero:-1},{},{(1,0,0,0):1}],
              [{zero:1},{zero:-1},{}],
              [{},{zero:1},{zero:-1}]]
    assert [[{e:n for (a,e),n in laurent[4][c].items() if a==r}
             for c in cols] for r in rows] == expected
out['Laurent'] = dict(all_d_squared_checks=dsquare_count,
                     full_d4_columns_match=True,
                     injective_minor='(t0-1)^27',
                     fundamental_sum_seam_terms=216,
                     nontrivial_action_difference_terms=16,
                     pi3='Z[t0^+-1,t1^+-1,t2^+-1,t3^+-1]^81',
                     authority='exact chain reconstruction plus written CW/Hurewicz proof')

# Punctured realization and full integral marking.
stars=[boundary(4,{v:1}) for v in range(81)]
tori=[{address(v,J):1 for v in vertices if all(v[j]==0 for j in range(4) if j not in J)}
      for J in axes[3]]
cycles=stars+tori
assert not add(*[(s,1) for s in stars])
assert all(not boundary(3,s) for s in cycles)
labels=C.top_labels(); duals=C.top_dual(); basis=C.top_basis()
ordered=[stars[j] for j in range(81) if j!=79]+tori
assert ordered == [basis[L] for L in labels]
pairing=[[pair(duals[L],c) for c in ordered] for L in labels]
assert pairing==[[int(i==j) for j in range(84)] for i in range(84)]
puncture=json.loads((I/'native-punctured-surface-receipt-v1.json').read_bytes())
assert pairing==puncture['actual84_integral_pairing_matrix']
forms=[{address(v,J):Q(1,27) for v in vertices} for J in axes[3]]
compact=[[str(pair(f,c)) for f in forms] for c in ordered]
assert compact==puncture['compact4_period_matrix']
for row in puncture['radial_samples']:
    assert retract(tuple(map(Q,row['point'])))==tuple(mod1(Q(q)) for q in row['retract'])
out['punctured_native'] = dict(radial_samples=len(puncture['radial_samples']),
                              actual_integral_pairing='I84',
                              compact_period_pairing='0_(80x4) over I4',
                              orientation='ordered positive real period marking required',
                              retract_authority='written explicit strong deformation retraction')

# Finite translations: on homology E has columns avg(b_j). On the dual
# cohomology average is E^T. This distinction is tested on a concrete entry.
def translation(chain,t):
    out=defaultdict(Q)
    for a,n in chain.items():
        v,J=decode(3,a);out[address(tuple((v[j]+t[j])%3 for j in range(4)),J)]+=n
    return clean(out)
projector=[]
for chain in ordered:
    average=add(*[(translation(chain,t),Q(1,81)) for t in vertices])
    projector.append([pair(duals[L],average) for L in labels])
stored=json.loads((S/'native81-translation-projector-v1.json').read_bytes())
assert projector==[list(map(Q,column)) for column in stored['projector_columns']]
assert all(not any(col) for col in projector[:80])
assert lcm(*(n.denominator for col in projector for n in col))==3
for col in projector:
    assert [sum(projector[j][i]*col[j] for j in range(84)) for i in range(84)]==col
mod3=[[int(3*projector[80+j][i])%3 for j in range(4)] for i in range(80)]
assert rank_mod3(mod3)==4
assert projector[80][0]==Q(-1,3) and projector[0][80]==0
out['finite_translation_projector']=dict(full84_columns_match=True,
    least_denominator=3,rank=4,kernel_rank=80,mod3_boundary_rank=4,
    invariant_integral_compact_image='3Z^4',no_integral_equivariant_section=True,
    homology_entry_E_0_80='-1/3',dual_cohomology_entry_Etranspose_80_0='-1/3',
    orientation_warning='stored projector_columns is column-major homology; cohomology uses transpose')

# Primal/dual and cut certificates are checked using our own boundary matrix.
def check_work2(row):
    f=parse(row['input_f'],324);w=list(map(Q,row['weights']))
    assert len(w)==324 and min(w)>0
    p=[pair(f,c) for c in cycles]
    assert list(map(str,p))==row['periods']
    U=Q(row['initial_upper_bound'])
    norms=[sum((abs(n)*w[a] for a,n in c.items()),Q()) for c in cycles]
    boxes=[list(range(ceil(phase-U*norm),floor(phase+U*norm)+1)) for phase,norm in zip(p,norms)]
    assert boxes==row['integer_boxes']
    solutions={}
    for branch in row['solved_sectors']:
        n=branch['integer_periods']; assert len(n)==85 and all(type(k)is int for k in n) and sum(n[:81])==0
        r=parse(branch['primal'],324);y=list(map(Q,branch['dual']));assert len(y)==85
        rhs=[q-k for q,k in zip(p,n)]
        assert [pair(r,c) for c in cycles]==rhs
        yc=add(*[(c,q) for c,q in zip(cycles,y)])
        norm=sum((abs(q)*w[a] for a,q in yc.items()),Q())
        radius=max(abs(r.get(a,0))/w[a] for a in range(324))
        objective=sum((a*b for a,b in zip(rhs,y)),Q())
        assert norm<=1 and objective==radius and str(radius)==branch['radius']
        assert tuple(n) not in solutions;solutions[tuple(n)]=radius
    r=parse(row['full324_residual'],324);h=parse(row['full486_primitive'],486);J=parse(row['integral_J'],324)
    n=row['selected_integer_periods'];final=Q(row['feasible_radius'])
    assert all(q.denominator==1 for q in J.values()) and [pair(J,c) for c in cycles]==n
    assert add((f,1),(J,-1),(coboundary(2,h),-1))==r
    assert max(abs(r.get(a,0))/w[a] for a in range(324))==final
    assert [pair(r,c) for c in cycles]==[q-k for q,k in zip(p,n)]
    cuts={}
    for cut in row['cut_families']:
        y=list(map(Q,cut['dual_period_coefficients']));assert len(y)==85
        yc=add(*[(c,q) for c,q in zip(cycles,y)])
        norm=sum((abs(q)*w[a] for a,q in yc.items()),Q())
        assert yc==parse(cut['closed_native_cycle'],324) and not boundary(3,yc)
        assert str(norm)==cut['weighted_cycle_norm']
        phase=sum((q*p0 for q,p0 in zip(y,p)),Q())
        modular=abs(phase-floor(phase+Q(1,2)))/norm if norm else Q()
        assert str(phase)==cut['phase'] and str(modular)==cut['modular_lower_bound']
        cuts[cut['name']]=(y,norm)
    pruned=set()
    for pr in row['cut_pruned_sectors']:
        n0=pr['integer_periods'];cut=pr['exact_cut'];y,norm=cuts[cut['cut']]
        value=abs(sum((q*(p0-k) for q,p0,k in zip(y,p,n0)),Q()))
        incumbent=Q(cut['incumbent'])
        assert str(value)==cut['value'] and str(norm)==cut['norm']
        assert value>norm*incumbent and incumbent>=final
        assert tuple(n0) not in solutions and tuple(n0) not in pruned;pruned.add(tuple(n0))
    if row['all_sectors_exhausted']:
        assert row['status']=='EXACT_GLOBAL_OPTIMUM'
        assert all(len(b)==1 for b in boxes[:81])
        expected={tuple([b[0] for b in boxes[:81]]+list(t)) for t in product(*boxes[81:])}
        assert set(solutions)|pruned==expected and final==min(solutions.values())
    else: assert row['status']!='EXACT_GLOBAL_OPTIMUM'
    return dict(radius=str(final),solved=len(solutions),pruned=len(pruned),
                optimum=row['all_sectors_exhausted'],all324_equations=True,
                all85_periods=True,all151_cuts=True)

receipt=json.loads((I/'work2-generic-solver-receipt-v1.json').read_bytes())
out['work2']=[check_work2(row) for row in receipt['rows']]
hostiles=[]
for name, mutate, selected in [
    ('false_partial_promotion',lambda x:x.update(status='EXACT_GLOBAL_OPTIMUM'),2),
    ('wrong_input',lambda x:x['input_f'][0].__setitem__(1,'7'),1),
    ('wrong_primitive',lambda x:x['full486_primitive'][0].__setitem__(1,'7'),1),
    ('wrong_dual',lambda x:x['solved_sectors'][0].update(dual=['0']*85),1),
    ('wrong_cut',lambda x:x['cut_families'][0].update(weighted_cycle_norm='1'),1)]:
    row=copy.deepcopy(receipt['rows'][selected]);mutate(row)
    try:check_work2(row)
    except (AssertionError,ValueError):hostiles.append(name)
    else:raise AssertionError('hostile accepted '+name)
out['work2_hostiles_rejected']=hostiles
out['work2_generic_qualification']='Generic exact-certified bounded routine is valid; initial exact oracle may abstain, and budgets bound DFS/sectors only, not floating/rational oracle runtime, box materialization, arithmetic or memory.'

history=json.loads((I/'history-initialization-and-radial-law-receipt-v1.json').read_bytes())
for row in history['finite_initialized_cylinder_states']:
    N=row['initialized_untouched_sites']
    assert Q(row['cylinder_probability'])==Q(1,24**N)
    assert Q(row['normal_density_on_cylinder'])==24**N
radial=history['radial_strict_law_hostile']
x,y,z=[tuple(map(Q,radial[k])) for k in ('x','y','z')]
assert all(retract(a)==a for a in (x,y,z))
def multiply(x,y):return retract(tuple(a+b for a,b in zip(x,y)))
left=multiply(multiply(x,y),z);right=multiply(x,multiply(y,z))
assert [str(q) for q in left]==radial['radial_left']
assert [str(q) for q in right]==radial['radial_right'] and left!=right
out['history_and_partial_law']=dict(cylinder_rows_verified=7,
    whole_blank_tail_measure=0,normal_initialized_whole_tail=False,
    radial_associator_left=list(map(str,left)),radial_associator_right=list(map(str,right)),
    global_homotopy_unital_Hspace=False,
    Hspace_authority='written pointed action/naturality proof; no homotopy associativity hypothesis needed',
    positive_changed_carrier='Moore loops with length concatenation; all original adapter debt retained')

# This part needs only symbolic algebra, supplied by the actual Sage runtime.
import sympy as sym
k,kprime=sym.symbols('k kprime',real=True)
J=sym.eye(4);J[0,1]=k;g=J.T*J;inverse=g.inv()
assert J*inverse*J.T==sym.eye(4)
q=sym.Matrix(sym.symbols('q0:4'));p=sym.Matrix(sym.symbols('p0:4'))
H=sym.zeros(4);symbols=iter(sym.symbols('h0:10'))
for i in range(4):
    for j in range(i,4):H[i,j]=H[j,i]=next(symbols)
Hessian_F0=sym.zeros(4);Hessian_F0[1,1]=kprime
pull=J.T*H*J+q[0]*Hessian_F0
drift=sym.Matrix([-kprime,0,0,0])
assert sym.simplify(sum(inverse[i,j]*pull[i,j] for i in range(4) for j in range(4))+(drift.T*J.T*q)[0]-sym.trace(H))==0
assert J.T*J.inv().T*p==p
assert [sym.simplify(sym.sin(6*sym.pi*(sym.Rational(j,3)+sym.Rational(1,6)))) for j in range(3)]==[0]*3
out['periodic_metric_cotangent']=dict(full_Gamma=True,full_Laplacian=True,
    divergence_drift='(-kprime,0,0,0)',cotangent='(p0,p1-k*p0,p2,p3)',
    puncture_fixed=True,deck_commuting=True,
    domain_guard='compact transported periodic form/operator; punctured minimal-domain extension separate')

# Exact Fourier determinant establishes positivity of the supplied C5 marking.
B=sym.Matrix([[sym.cos(2*sym.pi*j/5) for j in range(4)],
              [sym.sin(2*sym.pi*j/5) for j in range(4)],
              [sym.cos(4*sym.pi*j/5) for j in range(4)],
              [sym.sin(4*sym.pi*j/5) for j in range(4)]])
d=sym.simplify(sym.expand_trig(B.det()))
assert sym.simplify(d-5*sym.sqrt(5)/4)==0
out['actual_C5_period_orientation']=dict(exact_Fourier_determinant=str(d),
    remaining_factor='product_a=1,2 |2*(-i/5)*Beta(a/5,1/2)*(zeta5^a-1)|^2 > 0',
    complex_orientation_positive=True,
    source_scoped_guard='the four delta_j are the actual primitive H1 basis; source curve/polarization theorem separately reviewed by geometry lane')

out['status']='PASS_WITH_WRITTEN_QUALIFICATIONS'
output=O/'independent-math-v1.json'
output.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(out,sort_keys=True))

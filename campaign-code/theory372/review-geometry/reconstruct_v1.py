"""Independent bounded reconstruction; never writes constructor or authority files."""
import itertools, json, pathlib, hashlib, math
from sage.all import ZZ, QQ, matrix

R = pathlib.Path(__file__).parent
P = R.parent / 'geometry'
def read(name): return json.loads((P / name).read_text())
def pin(p):
    p = pathlib.Path(p); b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def diag(M): return [abs(int(x)) for x in M.smith_form(transformation=False).diagonal() if x]
checks = []
def record(name, **kw):
    checks.append(dict(name=name, status='PASS', **kw)); print(name, 'PASS', flush=True)

j = read('CM15-full-integral-H4-and-divisor-products-v1.json')
N, H, D, Ds = [matrix(ZZ,j[k]) for k in ['NS_saturated_basis','whole_saturated_H4_basis','all28_divisor_products','divisor_saturated_basis']]
M = matrix(ZZ,j['joint_divisor_exceptional_raw_basis'])
assert N.rank()==7 and diag(N)==[1]*7
assert D.rank()==21 and diag(D)==[1]*21
assert Ds.rank()==21 and diag(Ds)==[1]*21
assert H.rank()==33 and diag(H)==[1]*33
T = matrix(ZZ,j['joint_to_whole']); back=matrix(QQ,j['whole_to_joint'])
assert T*H==M and back*M==H and T*back==matrix.identity(QQ,33)
assert diag(T)==[1]*32+[5]
E=M.matrix_from_rows(range(21,33)); assert E.rank()==12 and diag(E)==[1]*12
record('CM15 ambient primitivity and joint quotient', NS=7, divisors=21, exceptional=12, full=33, quotient='Z/5')

# Generic ordered wedge expansion, independent of the constructor's six-term formula.
pairs=list(itertools.combinations(range(14),2)); fours=list(itertools.combinations(range(14),4))
assert pairs==list(map(tuple,j['H2_coordinates'])) and fours==list(map(tuple,j['H4_coordinates']))
four_index={c:i for i,c in enumerate(fours)}
def wedge(a,b):
    z=[0]*1001
    for p,x in zip(pairs,a):
        if not x: continue
        for q,y in zip(pairs,b):
            if not y or set(p)&set(q): continue
            ordered=p+q; sign=(-1)**sum(ordered[i]>ordered[k] for i in range(4) for k in range(i+1,4))
            z[four_index[tuple(sorted(ordered))]]+=sign*x*y
    return z
for label,row in zip(j['divisor_product_labels'],D):
    a,b=label; assert wedge(N.row(a),N.row(b))==list(row)
d=read('CM15-explicit-divisor-endomorphism-maps-v1.json'); c=read('CM15-explicit-integer-divisor-cycle-recipes-v1.json')
X=matrix(ZZ,[x['NS_coordinates'] for x in d['explicit_actual_divisors']])
ns_rec=matrix(ZZ,c['explicit_NS_divisor_integer_recipes']); prod_rec=matrix(ZZ,c['all21_saturated_divisor_cycle_integer_recipes'])
assert ns_rec*X==matrix.identity(ZZ,7) and prod_rec*D==Ds
J=matrix(ZZ,json.loads(pathlib.Path('campaign-code/theory371/geometry/CM15-restricted-polarizations-v1.json').read_text())['full_principal_polarization_Gram'])
S=matrix(ZZ,j['H1_rotation']); I=matrix.identity(ZZ,14)
for k,x in enumerate(d['explicit_actual_divisors']):
    Q=J if k==0 else (I+S**k).transpose()*J*(I+S**k)-2*J
    assert matrix(ZZ,x['alternating_form'])==Q
    assert matrix(ZZ,1,7,x['NS_coordinates'])*N==matrix(ZZ,1,91,[Q[i,k] for i,k in pairs])
theta=[J[i,k] for i,k in pairs]; theta_squared=matrix(ZZ,1,1001,wedge(theta,theta))
assert matrix(ZZ,1,28,c['theta_square_half_actual_integer_cycle_recipe'])*D==theta_squared/2
for row, recipe in zip(j['divided_square_rows'],c['all_seven_NS_divided_square_actual_cycle_recipes']):
    assert matrix(ZZ,1,28,recipe)*D==matrix(ZZ,1,1001,row)
record('CM15 generic wedge and actual integral cycle-class recipes', products=28, saturated_cycle_class_recipes=21, Chow_division=False)

# Independent eight Galois-sign tests. Rotation-only invariants are deliberately hostile.
units=[u for u in range(1,15) if math.gcd(u,15)==1]
def hodge(s): return all(sum(1 if (u*a)%15<=7 else -1 for a in s)==0 for u in units)
h2=[s for s in itertools.combinations(range(1,15),2) if hodge(s)]
h4=[s for s in itertools.combinations(range(1,15),4) if hodge(s)]
rotation=[s for s in itertools.combinations(range(1,15),4) if sum(s)%15==0]
paired=[s for s in h4 if all(15-a in s for a in s)]
assert len(h2)==7 and len(h4)==33 and len(paired)==21 and len(rotation)==67
assert len(set(rotation)-set(h4))==34
record('CM15 full Hodge-sign dimension and rotation-only hostile', H2=7, H4=33, paired=21, exceptional=12, rotation_fixed=67, rotation_false_positives=34, inherited_Hg_and_marking_are_dependencies=True)

iso=read('CM15-full-H4-isogeny-pushpull-v1.json')
pull,push=[matrix(ZZ,iso[k]) for k in ['full_H4_pullback_matrix','full_H4_pushforward_matrix']]
assert pull*push==2025*matrix.identity(ZZ,33) and push*pull==2025*matrix.identity(ZZ,33)
assert diag(pull)==iso['pullback_smith'] and diag(push)==iso['pushforward_smith']
G=matrix(ZZ,iso['homology_source_to_target']).transpose(); assert abs(G.det())==2025
HB=matrix(ZZ,iso['factor_product_saturated_H4_basis']); assert diag(HB)==[1]*33
V=matrix(ZZ,iso['pullback_H4_rows_on_factor_product']); assert pull*HB==V
# Reconstruct selected full columns through determinant minors, not incremental wedge code.
selected=[0,1,15,247,352,649,899,1000]
for k in selected:
    ck=matrix(ZZ,1001,1,[G.matrix_from_rows_and_columns(fours[k],s).det() for s in fours])
    assert list((H*ck).column(0))==list(V.column(k))
gi=G.inverse()
for k in selected:
    tk=matrix(QQ,1001,1,[2025*gi.matrix_from_rows_and_columns(fours[k],s).det() for s in fours])
    assert all(x.denominator()==1 for x in tk.list()) and list((HB*tk).column(0))==list((push*H).column(k))
glue=iso['explicit_cross_piece_Z5_generator']; g=matrix(ZZ,1,1001,glue['actual_integral_1001_coordinates'])
assert 5*g==matrix(ZZ,1,33,glue['five_times_generator_in_divisor_plus_exceptional_basis'])*M
assert math.lcm(*[QQ(x).denominator() for x in glue['whole_to_joint_coefficients']])==5
record('CM15 full-H4 isogeny and independently sampled exterior transfer', degree=2025, new_minors=16016, full_33_square_identities=True, exceptional_cycles=False)

q=read('CM15-actual-curve-quotients-positive-Fermat-bridge-v1.json')
for x in q['actual_quotients']:
    dd=x['d']; Q=matrix(ZZ,x['H1_curve_pushforward']); Tr=matrix(ZZ,x['H1_integral_transfer']); r=dd-1
    Jd=matrix(ZZ,r,r,lambda i,k: 1 if k==i+1 else -1 if i==k+1 else 0)
    assert Q*Tr==(15//dd)*matrix.identity(ZZ,r) and Tr.transpose()*J*Tr==(15//dd)*Jd
    assert diag(Tr.transpose())==[1]*r
    assert Tr==J.inverse()*Q.transpose()*Jd
    for a in range(1,dd):
        # beta arguments and differential prefactors for actual q_d radial periods.
        assert QQ(a)/dd==QQ((15//dd)*a)/15 and QQ(15//dd)/15==QQ(1)/dd
record('Actual lower-curve quotient integral transfer and polarization', degrees=[5,3], primitive_transfer=True, odd_Fermat_codimension=8, arithmetic_descent=False)

cm11=read('CM11-full-ambient-NS-graph-saturation-v1.json'); gr=matrix(ZZ,cm11['graph_mixed_coefficients']); full=matrix(ZZ,cm11['full_NS_cycle_basis'])
assert gr.rank()==10 and diag(gr)==[1]*10 and full.rank()==12 and diag(full)==[1]*12
S11=matrix(ZZ,10,10)
for i in range(9): S11[i+1,i]=1
for i in range(10): S11[i,9]=-1
J11=matrix(ZZ,10,10,lambda i,k: 1 if k==i+1 else -1 if i==k+1 else 0)
for k,row in enumerate(gr): assert matrix(ZZ,10,10,list(row))==-J11*S11**(-k)
for row in cm11['integral_commutant_basis']:
    A=matrix(ZZ,10,10,row); assert A*S11==S11*A
    assert sum((A[i,0]*S11**i for i in range(10)),matrix(ZZ,10,10))==A
assert matrix(ZZ,cm11['full_NS_Gram']).det()==-11**9
record('CM11 actual ambient primitive graph NS inclusion', mixed_rank=10, full_rank=12, ambient_index=1, full_discriminant=-11**9, full_Hg_dependency=True, Gram_determinant_alone_insufficient=True)

out=dict(schema='Theory372FreshGeometrySkepticalReconstruction-v1', status='PASS-BOUNDED', checks=checks,
    inputs=[pin(P/n) for n in ['seal-v1.json','proofs-v1.md','CM15-full-integral-H4-and-divisor-products-v1.json','CM15-explicit-integer-divisor-cycle-recipes-v1.json','CM15-full-H4-isogeny-pushpull-v1.json','CM11-full-ambient-NS-graph-saturation-v1.json']],
    automatic_promotions=0, native_ports=0, broad_parent_closures=0, independent_checks_not_formal_proofs=True)
(R/'exact-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')

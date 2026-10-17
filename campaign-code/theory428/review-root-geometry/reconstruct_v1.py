"""Independent bounded reconstruction, using earlier geometric inputs.

The author's new executables are not imported. Numerical receipts do not prove
the theta theorem, Gysin comparison, resolution theorem, or Hodge algebraicity.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from itertools import product, combinations
import json
import time

D=Path(__file__).resolve().parent
R=D.parents[2]
t0=time.monotonic()
pins={}
def read(path):
    b=(R/path).read_bytes()
    pins[path]=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
    return json.loads(b)
def factors(m):
    return [abs(int(v)) for v in m.smith_form(transformation=False).diagonal() if v]
def saturation(m):
    den=lcm(x.denominator() for x in m.list())
    return matrix(ZZ,den*m).row_module().saturation().basis_matrix()
def serial(m):return [[str(v)for v in row]for row in m.rows()]

old=read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')
obs=read('campaign-code/theory427/root/expanded-prym-lattice-output-v1.json')
ext=read('campaign-code/theory427/root/polarized-closure-output-v1.json')
loops=read('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json')
claimed=read('campaign-code/theory428/root/c49-projector-envelope-output-v1.json')
claimedF=read('campaign-code/theory428/root/c49-elliptic-transfer-output-v1.json')
J=matrix(ZZ,old['basis_intersection']);S=matrix(ZZ,obs['saturated_basis'])
T=matrix(ZZ,ext['extended_geometric98']);C=matrix(ZZ,loops['coordinates'])
h,s,p=[matrix(QQ,r['matrix'])for r in old['deck_generators']]
I=identity_matrix(QQ,98)
assert J.is_alternating() and J.det()==1
assert h*h==I and s**3==I and p**3==I
assert all(a*b==b*a for a,b in combinations([h,s,p],2))
assert all(a*J*a.T==J for a in [h,s,p])
group={(a,b,c):h**a*s**b*p**c for a,b,c in product(range(2),range(3),range(3))}
assert len({tuple(m.list())for m in group.values()})==18
def avg(words):return sum((group[w]for w in words),zero_matrix(QQ,98))/len(words)
G=avg(list(group))
A=avg([(a,b,0)for a in range(2)for b in range(3)])
B=avg([(a,b,(2*b)%3)for a in range(2)for b in range(3)])
P=A+B-G
assert A*B==G and (A.rank(),B.rank(),G.rank(),P.rank())==(14,18,2,30)
assert P==matrix(QQ,claimed['projector_matrix']) and P*P==P
assert S*P==S and P*J==J*P.T
L=saturation(P);K=saturation(I-P)
assert L.nrows()==30 and K.nrows()==68 and L*J*K.T==0
lf=factors(L*J*L.T);kf=factors(K*J*K.T)
gl=factors(L.stack(K));gl=[v for v in gl if v!=1]
assert lf[::2]==claimed['envelope_polarization_type']
assert kf[::2]==claimed['complement_polarization_type']
assert gl==claimed['integral_gluing_factors']
assert matrix(ZZ,T*J*T.T).det()==1
orth=(T*J).right_kernel().basis_matrix()
assert orth.nrows()==84 and abs(T.stack(orth).det())==1
# Independently recover transfer from actual 6-turn old-loop push data,
# then recover push by its adjoint, without solving the author's e0 coordinates.
transfer=3*matrix(QQ,[C[0]*G,C[3]*G])
J0=transfer*J*transfer.T/18
assert J0==matrix(QQ,[[0,-1],[1,0]])
F=(J0.inverse()*transfer*J).T
assert F==matrix(QQ,claimedF['push_geometric98_to_E0'])
assert transfer==matrix(QQ,claimedF['transfer_E0_to_geometric98'])
assert all(v in ZZ for v in F.list()+transfer.list())
assert transfer*F==18*identity_matrix(QQ,2) and F*transfer==18*G
assert factors(matrix(ZZ,F))==[1,2] and factors(matrix(ZZ,transfer))==[1,2]
assert C*F==matrix(QQ,[[6,0]]*3+[[0,6]]*3)
duals=matrix(QQ,ext['integral_duals_geometric98'])
assert duals*F==matrix(QQ,claimedF['six_dual_cycle_elliptic_period_coefficients'])
# Changed integral geometric marking, and independently changed elliptic basis.
U=identity_matrix(QQ,98)
for i,j,c in [(0,97,3),(4,32,-2),(73,11,1)]:U[i,j]+=c
V=matrix(QQ,[[2,1],[1,1]])
Ju=U*J*U.T;Pu=U*P*U.inverse();Fu=U*F*V.inverse()
Tu=V*transfer*U.inverse();Jv=V*J0*V.T
assert Tu*Ju==Jv*Fu.T and Tu*Fu==18*identity_matrix(QQ,2)
assert factors(matrix(ZZ,Fu))==[1,2]
Lu=saturation(Pu)
assert factors(matrix(ZZ,Lu*Ju*Lu.T))[::2]==lf[::2]
changed=vector(QQ,[QQ(((i*i+3*i+5)%19)-9)/(7+(i%3))for i in range(98)])
assert changed*P*F==changed*F
assert (changed*U.inverse())*Fu==(changed*F)*V.inverse()
assert changed*P*P==changed*P
# Hostiles: deleting each selected summand loses observed data; wrong sign
# on only one symplectic form invalidates the actual transfer adjunction.
components=[G,A-G,B-G]
assert all(S*(P-q)!=S for q in components)
assert transfer*(-J)!=J0*F.T
assert (P!=matrix(QQ,1/18*identity_matrix(QQ,98)))
c49=dict(projector_ranks=[14,18,2,30],polarization=lf[::2],
    orthogonal_polarization=kf[::2],gluing_factors=gl,
    gluing_index=str(prod(gl)),theta_input_rank=14,theta_orthogonal_rank=84,
    push_smith=[1,2],transfer_smith=[1,2],six_dual_coefficients=serial(duals*F),
    changed_integral_and_elliptic_markings=True,changed_rational_cycle=True,
    wrong_single_orientation_rejected=True,each_summand_necessary=True,
    canonical_theta_theorem_requires_written_proof=True)
print('C49 independent average, saturation, adjoint and changed-marking checks passed',flush=True)

# Degree-three Kummer cover places: change denominator power, recompute each
# divisor degree and Riemann-Hurwitz count; genus follows only after normalization.
P1=PolynomialRing(QQ,'v');v=P1.gen();Q=v**4+6*v**2-3
assert (v*v+1)**3*(v*v+9)-64*v*v==Q*Q
assert Q.is_squarefree() and gcd(Q,v*(v*v+1)*(v*v+9))==1
place_divisors=[(4,2,0),(2,0,3),(2,0,1),(2,-1,-1),(2,-3,-3)]
quotients=[]
for k in range(5):
    vals=[(count,b-k*a)for count,a,b in place_divisors]
    assert sum(c*m for c,m in vals)==0
    r=sum(c for c,m in vals if m%3)
    quotients.append(dict(t_denominator_power=k,ramified_places=r,genus=1+r))
assert [r['genus']for r in quotients]==[5,7,9,5,7]

# Cohomological cyclic modules in a different integral presentation:
# Z[C_d]/Z*(1+...+g^(d-1)) is the augmentation dual. Tensor its literal
# quotient-action matrix, rather than inverse-transposing the author's matrix.
norms=[]
for d,r in [(3,1),(3,2),(4,2),(5,3),(5,4),(8,1),(8,2)]:
    q=zero_matrix(ZZ,d-1)
    for i in range(d-2):q[i,i+1]=1
    q[d-2,:]=matrix(ZZ,1,d-1,[-1]*(d-1))
    g=identity_matrix(ZZ,1)
    for _ in range(r):g=g.tensor_product(q)
    ident=identity_matrix(ZZ,g.nrows())
    assert g**d==ident
    norm=sum((g**j for j in range(d)),zero_matrix(ZZ,g.nrows()))
    inv=(g-ident).left_kernel().basis_matrix()
    image=norm.row_module()
    if inv.nrows():
        cs=matrix(ZZ,[inv.row_space().coordinate_vector(row)for row in image.basis()])
        fs=factors(cs)
    else:fs=[]
    tors=[x for x in fs if x!=1]
    assert tors==([d]if r%2==0 else [])
    norms.append(dict(degree=d,arity=r,invariant_rank=int(inv.nrows()),defect=tors))
assert ((7**6+7)//8)==14707
print('Changed-degree/parity norm controls and Kummer quotient counts passed',flush=True)

# Actual rational central class space. Compute the flat constant sector by
# complete deformation-character orbits, without Taylor expansion or Pochhammer.
raw=read('campaign-code/theory427/root/octic-projected-ideals-output-v1.json')
rp=PolynomialRing(QQ,'a');K0=NumberField(rp.gen()**4+2,'a');aa=K0.gen()
rp=PolynomialRing(K0,'z');E=K0.extension(rp.gen()**2-aa*aa*rp.gen()-1,'z')
polys=[{tuple(ex):E(c)for ex,c in row['full_primitive_polynomial']}for row in raw['cycle_equations']]
mons=sorted(set().union(*(set(p)for p in polys)))
M=matrix(E,[[p.get(ex,0)for p in polys]for ex in mons])
def rat(rows):
    ret=[]
    for row in rows:
        col=[]
        for c in row:
            cc=(list(E(c))+[K0(0)]*2)[:2]
            col.append(sum([(list(K0(a))+[QQ(0)]*4)[:4]for a in cc],[]))
        ret.extend([[col[j][a]for j in range(len(row))]for a in range(8)])
    return matrix(QQ,ret)
bad=[];good=[];orbits=[]
for n,ex in enumerate(mons):
    al=tuple(t+1 for t in ex)
    # All nonzero characters reached by the two perturbations on the dual
    # residue character. Sum 8 or 16 means an F3 test detects the component.
    orb={tuple((8-al[j]+(4*i if j in [0,1]else 4*k if j in [3,4]else 0))%8
               for j in range(6))for i,k in product(range(2),repeat=2)}
    detectable=any(0 not in a and sum(a)in [8,16] for a in orb)
    (bad if detectable else good).append(n)
    orbits.append(dict(alpha=al,detectable=detectable))
Qall=rat(M.rows());Qbad=rat([M[n]for n in bad]);B0=Qbad.right_kernel().basis_matrix()
constant=M*B0.T
assert Qall.rank()==M.rank()==36 and Qbad.rank()==26 and constant.rank()==10
support=[tuple(v+1 for v in mons[i])for i in range(len(mons))if constant[i]]
gc=read('campaign-code/theory428/geometry/octic-constant-geometry-output-v1.json')
assert set(support)=={tuple(r['alpha'])for r in gc['constant_characters']}
assert len(support)==10
for u in [1,3,5,7]:assert {tuple(u*a%8 for a in al)for al in support}==set(support)
beta=lambda a:((a[0]+a[1])%8,(a[3]+a[4])%8,a[2],a[5])
exc=[a for a in support if 0 in beta(a)];cm=[a for a in support if 0 not in beta(a)]
assert len(exc)==6 and len(cm)==4
# Enumerate the -1 eigenspace of the actual curve automorphism
# (x,y,z)->(i*x,y,zeta8*z). Exactly the claimed four H1 characters.
curvechars={a for a in product(range(1,8),repeat=3)if sum(a)%8==0}
rank4={a for a in curvechars if (2*a[0]+a[2])%8==4}
assert rank4=={(1,5,2),(5,1,2),(3,7,6),(7,3,6)}
for al in cm:
    assert (al[0],al[1],(-al[0]-al[1])%8)in rank4
    assert (al[3],al[4],(-al[3]-al[4])%8)in rank4
    assert beta(al)in [(2,2,2,2),(6,6,6,6)]
surfacechars={a for a in product(range(1,8),repeat=4)if sum(a)%8==0}
assert all(beta(a)not in surfacechars and beta(a)!=(0,0,0,0) for a in exc)
decomps=[]
for item in raw['tangent_checks']:
    if item['k']in ['1','2','-1','1/2']:
        W=matrix(QQ,[list(map(QQ,item[f'v{i}_weights']))for i in [0,1]])
        assert B0.stack(W).rank()==40
        decomps.append(dict(k=item['k'],constant_plus_Vk_rank=12))
# Finite jet claims are compared to the independently computed constant
# kernel, without importing the author's executor or assuming all-order truth.
jets=[]
for path in ['campaign-code/theory428/geometry/octic-higher-jets-output-v1.json',
             'campaign-code/theory428/geometry/octic-higher-jets-k2-output-v1.json',
             'campaign-code/theory428/root/geometry-review/cubic-negative-one-output-v1.json']:
    j=read(path)
    Kjet=matrix(QQ,[[QQ(c)for c in row]for row in j['final_kernel']])
    assert B0.row_space().is_subspace(Kjet.row_space())
    assert Kjet.rank()==40
    jets.append(dict(k=j['k'],order=j['order'],coefficient_kernel_rank=int(Kjet.rank())))
octic=dict(full_rational_and_E_rank=36,coefficient_relation_dimension=28,
    forbidden_rank=26,full_base_constant_rank=10,support=support,
    exceptional_rank=6,CM_i_rank=4,actual_curve_minus_one_eigenspace=sorted(rank4),
    Galois_stable=True,constant_plus_Vk=decomps,stored_finite_jet_comparison=jets,
    all_order_authority='Written character-orbit/residue argument; finite jets are only upper bounds',
    algebraicity_requires_written_maps_and_exceptional_divisor_argument=True)
print('Actual rational constant10 and six-plus-four geometry independently reconstructed',flush=True)

# Full elliptic-map normalization, checked in the generic curve function field.
# Use direct derivatives of defining equations and changed s specializations.
PP=PolynomialRing(QQ,names=('x','z','s'));x,z,ss=PP.gens();FF=PP.fraction_field()
eq=z**8-x**8-ss*x**4-1
def reduce_num(f):return PP.ideal(eq).reduce(FF(f).numerator())
W=FF(z*z/x);Vp=FF(x*x+x**(-2));Vm=FF(x*x-x**(-2))
dz=FF((2*x**7+ss*x**3)/(2*z**7))
dw=W.derivative(x)+W.derivative(z)*dz
assert reduce_num(Vp**2-W**4-2+ss)==0 and reduce_num(Vm**2-W**4+2+ss)==0
assert reduce_num(dw/Vp-FF((x**4-1)/z**6))==0
assert reduce_num(dw/Vm-FF((x**4+1)/z**6))==0
assert reduce_num(dw/Vp-FF((x**4+1)/z**6))!=0
P2=PolynomialRing(QQ,'W');ww=P2.gen();ell=[]
for sp in [QQ(-3),QQ(-1),QQ(0),QQ(1)/2,QQ(3),QQ(2),QQ(-2)]:
    pplus=ww**4+2-sp;pminus=ww**4-2-sp
    smooth=[gcd(f,f.derivative()).degree()==0 for f in [pplus,pminus]]
    assert all(smooth)==(sp not in [2,-2])
    ell.append(dict(s=str(sp),smooth_quotients=smooth))
out=dict(schema='Theory428IndependentRootGeometryReconstruction-v1',status='PASS',
    c49=c49,quotient_changed_powers=quotients,cyclic_changed_inputs=norms,
    octic=octic,elliptic_changed_parameters=ell,inputs=list(pins.values()),
    elapsed_seconds=float(round(time.monotonic()-t0,3)),automatic_promotions=0,
    no_author_executable_imported=True,no_formal_theorem_certification=True)
(D/'reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'independent-push-matrices-v1.json').write_text(json.dumps(dict(push=serial(F),transfer=serial(transfer),projector=serial(P)))+'\n')
print(json.dumps(dict(status='PASS',elapsed_seconds=out['elapsed_seconds'],inputs=len(pins))),flush=True)

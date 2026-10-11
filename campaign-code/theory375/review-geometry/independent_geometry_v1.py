"""Fresh independent exact reconstruction, advisory; never writes author files."""
from sage.all import *
from pathlib import Path
from fractions import Fraction
import itertools, json, hashlib, datetime, gzip

P=Path(__file__).resolve().parent
A=P.parent/'geometry'
def pin(p):
    p=Path(p); b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(p):
    p=Path(p); b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)

E=CyclotomicField(19,'z'); z=E.gen()
labels=[pow(2,j,19)for j in range(18)]
phi={1,2,4,5,7,8,9,13,16}
sign=[1 if a in phi else -1 for a in labels]
cosets=[tuple(range(j,18,6))for j in range(6)]
T=[sum(sign[i]for i in s)for s in cosets]
assert T==[1,-1,1,-1,1,-1]
triples=list(itertools.combinations(range(18),3))
all_balanced={k:[] for k in [2,4,6]}
for k in all_balanced:
    for inds in itertools.combinations(range(18),k):
        if all(sum(sign[(i+h)%18]for i in inds)==0 for h in range(18)):
            all_balanced[k].append(inds)
ordinary={k:[s for s in ss if set(s)=={(a+9)%18 for a in s}]
          for k,ss in all_balanced.items()}
assert [len(all_balanced[k])for k in [2,4,6]]==[9,36,90]
assert [len(ordinary[k])for k in [2,4,6]]==[9,36,84]
pairs=[]
def parity(seq):
    return (-1)**sum(seq[i]>seq[j] for i in range(len(seq))for j in range(i+1,len(seq)))
for i,j in itertools.combinations(range(6),2):
    seq=cosets[i]+cosets[j]
    support=tuple(sorted(seq))
    typ=((6+T[i]+T[j])//2,(6-T[i]-T[j])//2)
    pairs.append({'pair':[i,j],'support':list(support),'type':list(typ),'sign':parity(seq)})
bal=[r for r in pairs if r['type']==[3,3]]
exception=[r for r in bal if tuple(r['support'])not in ordinary[6]]
assert len(bal)==9 and len(exception)==6
assert {tuple(r['support'])for r in exception}==set(all_balanced[6])-set(ordinary[6])
for r in pairs:
    i,j=r['pair']; image=[(a+1)%18 for a in r['support']]
    p2=sorted([(i+1)%6,(j+1)%6]);rr=next(x for x in pairs if x['pair']==p2)
    assert sorted(image)==rr['support']
    assert r['sign']*parity(image)==(1 if (i+1)%6<(j+1)%6 else -1)*rr['sign']

# Eigenlines by polynomial quotient, rather than the author's Fourier sum.
R=PolynomialRing(E,'x'); x=R.gen(); cycl=sum(x**i for i in range(19))
eigen=[]
M=matrix(QQ,18,18,lambda i,j:(z**(j+1)).list()[i])
for a in labels:
    lam=z**a; quo,rem=cycl.quo_rem(x-lam); assert rem==0
    v=vector(E,quo.list())*((lam**2-lam)/19)
    assert M.change_ring(E)*v==lam*v
    eigen.append(v)
vectors=[]
for c in cosets:
    vectors.append(vector(E,[matrix(E,[[eigen[j][i]for j in c]for i in tr]).det()for tr in triples]))
eta=z+z**7+z**11
desc=[]
for l in range(6):
    row=vector(E,[0]*816)
    for j in range(6):
        eta_j=E.hom([z**pow(2,j,19)],E)(eta)
        row+=eta_j**l*vectors[j]
    assert all(a in QQ for a in row)
    desc.append(vector(QQ,row))
D=matrix(QQ,desc); assert D.rank()==6
author=load(A/'CM19-determinant-elliptic-reduction-v1.json')
assert D==matrix(QQ,author['rational_determinant_descent']['matrix'])
assert [r['support']for r in exception]==[r['support_indices']for r in author['ordered_pairs']if r['Hodge_type']==[3,3]and not r['opposite_pair_ordinary']]

s=sum(kronecker(a,19)*z**a for a in range(1,19)); assert s**2==-19
assert E.hom([z**2],E)(s)==-s
K=NumberField(eta.minpoly(),'e'); iota=K.hom([eta],E); sk=iota.preimage(s)
Qbasis=matrix(QQ,[(K.gen()**i*f).list()for i in range(3)for f in [K(1),sk]])
assert Qbasis.rank()==6
C=EllipticCurve(QQ,[0,0,0,-152,722])
assert C.j_invariant()==-884736 and C.discriminant()==-64*19**3
assert hilbert_class_polynomial(-19)(C.j_invariant())==0
L=QuadraticField(-19,'s'); tau=(1+L.gen())/2;assert tau**2-tau+5==0
Herm=[]
for i in range(3):
    H=matrix(L,3); H[i,i]=1; Herm.append(H)
for i,j in itertools.combinations(range(3),2):
    for a in [L(1),tau]:
        H=matrix(L,3); H[i,i]=1;H[j,j]=a*a.conjugate();H[i,j]=-a;H[j,i]=-a.conjugate()
        Herm.append(H)
coords=matrix(QQ,[[QQ(H[i,i])for i in range(3)]+sum(([QQ(H[i,j][0]),QQ(H[i,j][1])]for i,j in itertools.combinations(range(3),2)),[])for H in Herm])
assert coords.rank()==9
cross=[];cross_div=[]
for e in [0,1]:
    for tr in triples:
        if all((-1)**(e+h)+sum(sign[(i+h)%18]for i in tr)==0 for h in range(18)):
            cross.append((e,tr))
    for i in range(18):
        if all((-1)**(e+h)+sign[(i+h)%18]==0 for h in range(18)):
            cross_div.append((e,i))
assert len(cross)==6 and cross_div==[]
assert all(tr in cosets for e,tr in cross)
assert all(sign[h]+sign[(h+6)%18]==(-1)**h-sign[(h+12)%18]for h in range(18))

# Exact puncture supports, fine-square identities and hostile centered parity.
F=Fraction;old=set(itertools.product([F(1,6)+F(j,3)for j in range(3)],repeat=4))
power=[]
for n in [1,2,3,4,5,6,7,8,9]:
    pts=[F(2*j+1,6*n)for j in range(3*n)]
    one_image=[(n*a)%1 for a in pts]
    assert set(one_image)=={F(1,6)+F(j,3)for j in range(3)}
    assert all(one_image.count(a)==n for a in set(one_image))
    intersect=len(set(pts)&{F(1,6)+F(j,3)for j in range(3)})**4
    assert intersect==(81 if n%2 else 0)
    grid={F(j,3)for j in range(3)}
    centered=all((F(1,6)+n*(a-F(1,6)))%1 in grid for a in grid)
    assert centered==(n%2==1)
    for u in itertools.product([-3,-2,-1,1,2,3],repeat=4):
        uv=[F(a,40*n)for a in u];norm=max(abs(a)for a in uv)
        fine=[a/(6*n*norm)for a in uv]
        scaled=[n*a for a in uv];norm2=max(abs(a)for a in scaled)
        coarse=[a/(6*norm2)for a in scaled]
        assert [n*a for a in fine]==coarse
    power.append({'n':n,'preimages':(3*n)**4,'old_intersection':intersect,'centered_grid':centered,'fine_radial_controls':1296})

# Bind the inherited physical period basis and check its real invertibility.
import mpmath as mp
mp.mp.dps=80; zz=mp.exp(2*mp.pi*1j/5)
Om=mp.matrix([[2*(zz**((j+1)*a)-zz**(j*a))*(-1j/mp.mpf(5))*mp.beta(mp.mpf(a)/5,mp.mpf(1)/2)for j in range(4)]for a in [1,2]])
Q=mp.matrix([[0,1,0,0],[-1,0,1,0],[0,-1,0,1],[0,0,-1,0]])
bil=mp.norm(Om*Q**-1*Om.T)
realmat=mp.matrix([[Om[a,j].real if a<2 else Om[a-2,j].imag for j in range(4)]for a in range(4)])
real_det=mp.det(realmat); assert abs(real_det)>1
assert bil<mp.mpf('1e-65')
H=-1j*Om*Q**-1*Om.conjugate().T
assert H[0,0].real>0 and H[1,1].real>0 and mp.det(H).real>0

# Congruence denominators are independent arithmetic, not a unitary phase claim.
level=load(A/'CM15-numerical-matrix-level-and-phase-guard-v1.json')
CC=matrix(QQ,level['reference_chart']['matrix']); CCI=CC.inverse()
dc=lcm(a.denominator()for a in CC.list());di=lcm(a.denominator()for a in CCI.list())
assert (dc,di)==(2,9300)
oldcm=load(Path('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'))
Js=block_matrix(QQ,[[zero_matrix(QQ,24),identity_matrix(QQ,24)],[-identity_matrix(QQ,24),zero_matrix(QQ,24)]])
ds=[]
for row in oldcm['switches']:
    S=matrix(QQ,row['transport_matrix']);assert S.T*Js*S==Js
    ds.append(lcm(a.denominator()for a in S.list()))
    assert lcm(a.denominator()for a in S.inverse().list())==ds[-1]
ambient=8*lcm(d*d for d in ds);native=ambient*dc*di
assert (ambient,native)==(691920000,12869712000000)
assert not level['actual_Weil_level_constructed']

# Reconstruct all ten homogeneous cubic restrictions; do not rerun Groebner.
chart=load(A/'cubic329-char0-chart-question-v1.json')
Qq=PolynomialRing(QQ,names=['a'+str(i)for i in range(9)],order='degrevlex');aa=Qq.gens()
Rt=PolynomialRing(Qq,names=['u','v','w']);uu=Rt.gens();piv=[0,1,3]
RR=matrix(Qq,3,6);pos=[(i,j)for i in range(3)for j in range(6)if j not in piv]
for i,j in enumerate(piv):RR[i,j]=1
for k,(i,j)in enumerate(pos):RR[i,j]=aa[k]
xx=[sum(RR[i,j]*uu[i]for i in range(3))for j in range(6)]
fstr=load(Path('theory329-scroll-receiver.json'))['integral_cubic']
ff=eval(fstr.replace('^','**'),{'__builtins__':{}},{'x'+str(i):xx[i]for i in range(6)})
restriction=[Qq(ff.monomial_coefficient(uu[0]**i*uu[1]**j*uu[2]**(3-i-j)))for i in range(4)for j in range(4-i)]
assert restriction==[Qq(s)for s in chart['polynomial_equations']]
stop=load(A/'cubic329-char0-chart-budget-stop-v1.json');assert not stop['unit_ideal_proved'] and not stop['plane_exists_proved']

out={'schema':'Theory375FreshIndependentGeometryChecks-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS',
 'author_proof':pin(A/'proofs-v1.md'),'independent_method':'Polynomial-quotient eigenlines; all ambient support/conjugate enumeration; exact restriction reconstruction; no author constructor replay.',
 'full_Hodge_dimensions':{str(k):{'total':len(all_balanced[k]),'ordinary':len(ordinary[k])}for k in [2,4,6]},
 'determinant_rank':int(D.rank()),'physical_816_coordinate_equality':True,'quadratic_L_basis_rank':int(Qbasis.rank()),
 'ordered_pairs':pairs,'balanced_pairs':9,'exceptional_pairs':6,'elliptic_j':str(C.j_invariant()),'elliptic_discriminant':str(C.discriminant()),
 'elliptic_NS_divisor_rank':int(coords.rank()),'cross_H4':[[e,list(tr)]for e,tr in cross],'cross_divisors':cross_div,'NS_CxB':10,'divisor_H4_CxB':45,'total_Hodge_H4_CxB':51,
 'CH2_transfer_produced':False,'CH3_B_produced':False,'fourfactor_complete_sign_guard':True,'same_surface_maps_produced':False,
 'native_fine_power_controls':power,'all_n_formula':'n*(q+u/(6n||u||inf))=nq+u/(6||u||inf), matching correct source fine cube; original X3 fixed by fine radial.',
 'physical_period_check':{'authority':'Numerical hostile check only; integral basis authority is geometric cycles/unimodular Gram and inherited analytic Jacobian theorem.', 'precision_decimal':80,'bilinear_residual':str(bil),'real_determinant':str(real_det),'Riemann_Hermitian_positive':True,'inherited_input':pin(Path('campaign-code/theory373/geometry/C5-actual-Jacobian-Symn-Abel-Jacobi-v1.json'))},
 'CM15_matrix_depth':int(native),'CM15_actual_Weil_level':False,'CM15_denominators':[int(dc),int(di)],'cubic_full_ten_equations_reconstructed':True,'cubic_ideal_result':None,
 'automatic_promotions':0,'nativeports':0,'root_adjudication_required':True}
(P/'independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','D_rank':6,'cross_H4':6,'native_n_controls':9,'CM15_matrix_only':True,'cubic_full_ten_equations':True}))

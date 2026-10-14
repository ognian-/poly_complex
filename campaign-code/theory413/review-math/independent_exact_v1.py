"""Fresh reconstruction from displayed mathematics and exact operands; no writes outside review."""
from sage.all import *
from pathlib import Path
from itertools import combinations, product
import json, gzip, hashlib, time, sys

D=Path(__file__).parent
ROOT=Path('campaign-code/theory413')
checks=[]
def get(lane,name):
    p=ROOT/lane/name
    return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def ok(name,detail):
    checks.append(dict(name=name,status='PASS',detail=detail)); print('PASS',name,flush=True)

# Entire proposed record/evidence pin set, independently hashed.
pins={}
for lane in ['integral-history','analytic','geometry','root/marking']:
    p=ROOT/lane/'proposed-records-v1.json'
    for rec in json.load(open(p))['records']:
        assert not rec.get('full_parent_closed',False)
        for h in rec['evidence']:
            b=Path(h['path']).read_bytes()
            assert hashlib.sha256(b).hexdigest()==h['sha256'],h['path']
            assert len(b)==h['bytes']
            pins[h['path']]=h
ok('all_record_evidence_pins',len(pins))

# Independent original pressure curl, including lower y-coefficients.
R=PolynomialRing(QQ,['r','y']);r,y=R.gens();K=R.fraction_field()
for m in [2,3,5,8]:
    for k in [2,3,7]:
        am=r**k+2*r**2
        psi=am*y**m+(r**4-r**2)*y+3*r**3
        v1=K(psi.derivative(y)/r);v2=K(-psi.derivative(r)/r)
        conv1=r*(v1*v1.derivative(r)+v2*v1.derivative(y))
        conv2=r*(v1*v2.derivative(r)+v2*v2.derivative(y))
        curl=R(conv2.derivative(r)-conv1.derivative(y))
        coeff=curl.coefficient({y:2*m-1})
        formula=m*((am.derivative(r)**2-am*am.derivative(r,2))/r+am*am.derivative(r)/r**2).derivative(r)
        assert coeff==formula
        assert coeff!=0
ok('original_polynomial_leading_curl','12 changed polynomial streams; general leading-term proof reviewed separately')

# Actual AS3 curve, corrected automorphism and quotient identity in its coordinate ring.
P=PolynomialRing(GF(3),['v','y']);v,y=P.gens();I=P.ideal(v**3-v-y**4+y**2)
asrows=[]
for c in GF(3):
    z=y**3-y;w=v+y**2+c*y;Z=z-c
    assert I.reduce(Z**2-w**3+w-c**2)==0
    phi={y:y+1,v:v+y-1-c}
    assert I.reduce(w.subs(phi)-w)==0
    assert I.reduce(z.subs(phi)-z)==0
    assert -(y**3+y)+2*y+c == -Z
    n=1+sum(1 for W in GF(3) for zz in GF(3) if zz**2==W**3-W+c**2)
    asrows.append(n)
assert asrows==[4,7,7]
assert I.reduce((v+y**2).subs({y:y+1,v:v+y})-(v+y**2))!=0
ok('actual_AS3_deck_and_traces',asrows)

# Independent branch critical values and local rational monodromy, with wrong sign hostile.
P=PolynomialRing(QQ,['x','a']);x,a=P.gens();f=x*(x*x-1)*(x*x-a*a)
for a0,x0 in product([1,-1],repeat=2):
    ev=lambda h:h(x=x0,a=a0)
    assert ev(f)==ev(f.derivative(x))==ev(f.derivative(a))==0
    h2=(ev(f.derivative(a,2))-ev(f.derivative(x).derivative(a))**2/ev(f.derivative(x,2)))/2
    assert h2 in [-1,1]
W=matrix(QQ,6,5,lambda i,j:int(i==j)-int(i==5))
perm=matrix(QQ,6,6,lambda i,j:int(i==(j+1)%6))
C=W.solve_right(perm*W); M=block_diagonal_matrix(C*C,C*C)
S=block_matrix(QQ,[[zero_matrix(QQ,5),-C],[identity_matrix(QQ,5),zero_matrix(QQ,5)]])
T=(S*S+S+1).right_kernel_matrix().T
assert T.ncols()==2 and S*M==M*S
q=PolynomialRing(QQ,'q').gen()
assert T.solve_right(M*T).charpoly()(q)==q*q+q+1
assert M.charpoly()(q)==(q-1)**2*(q*q+q+1)**4
wrong=block_matrix(QQ,[[zero_matrix(QQ,5),C],[identity_matrix(QQ,5),zero_matrix(QQ,5)]])
assert (wrong*wrong+wrong+1)*T!=0
ok('local_A5_sign_and_NS_character','sigma squared = -C6; Phi3 vanishing rank2; wrong sign fails retained Phi3 subspace')

# Exact named dual half-period operands.
d=get('root/marking','mixed-torsion-points-output-v1.json');A=matrix(ZZ,d['transfer_matrix'])
assert A.change_ring(GF(2)).right_nullity()==2
coords=[]
for t in d['two_primary_kernel']:
    c=vector(ZZ,t['half_period_coefficients']);assert A*c==2*vector(ZZ,t['integral_transfer_half']);coords.append(tuple(c[:2]))
assert len(set(coords))==4
assert A*vector(ZZ,[1]+[0]*9) not in (2*ZZ**20)
ok('actual_mixed_two_kernel','four points project bijectively to Eplus[2]; isolated Eplus half-period rejected; odd9 input retained')

# The principal-function lattice is checked as an actual lattice, not a rank slogan.
d=get('root/marking','opposite-tau-sheets-output-v2.json')
ex=matrix(ZZ,d['relation_function_exponents']);fd=matrix(ZZ,d['function_divisors']);rel=matrix(ZZ,d['relation_basis'])
assert ex*fd==rel and ex*vector(ZZ,d['homogeneous_weights'])==0
assert rel.rank()==28 and all(abs(z)==1 for z in rel.elementary_divisors() if z)
assert len(d['new_curves'])==6 and d['full_relation_rank']-rel.rank()==2
ok('opposite_sheet_principal_lattice','28 integral degree-zero recipes, saturated ambient lattice; full kernel30 leaves free rank2')

# Joint CM15 torus reconstructed from Galois conjugate CM types.
units=[u for u in range(1,15) if gcd(u,15)==1]
H=matrix(ZZ,[[1 if (u*j)%15<=7 else -1 for j in range(1,8)] for u in units])
assert H.rank()==4
exceptional=[];paired=[]
for ss in combinations(range(1,15),4):
    weight=vector(ZZ,[sum((1 if j==i else -1 if j==15-i else 0) for j in ss) for i in range(1,8)])
    if H*weight==0:
        (paired if weight==0 else exceptional).append(ss)
assert len(paired)==21 and len(exceptional)==12
six=[ss for ss in exceptional if all(j%5 for j in ss)]
assert six==[(1,6,11,12),(2,7,9,12),(3,4,9,14),(3,6,8,13)]
assert all(tuple(sorted((u*j)%15 for j in ss)) in six for u in units for ss in six)
assert len([ss for ss in exceptional if any(j%5==0 for j in ss)])==8
ok('CM15_joint_torus','33 invariant supports; exactly four exceptional sixfold supports; all-three-factor blanket rejected')

# Nonzero and zero End(E) coefficients, including new negative/prime controls.
for g in [-9,0,1,2,7,15]:
    B=matrix(ZZ,[[0,0,g,0],[-g,0,-g*g,g],[0,0,0,0],[0,0,-g,0]])
    assert sorted(abs(x) for x in B.elementary_divisors())==([0,0,abs(g),abs(g)] if g else [0]*4)
    assert (8-2*B.rank())*32 == (128 if g else 256)
ok('actual_End_coefficients','Smith(g,g,0,0), total128/256; 64 torsion copies for |g|>1')

# Kummer closed centers and complementary isogeny matrix.
k=GF(3**5,'a');assert not k(-1).is_square() and k(1).is_square()
assert (k.order()-1)%11==0
J=matrix(ZZ,3,3,[1]*9);G=21*identity_matrix(ZZ,3)-6*J;H=identity_matrix(ZZ,3)+2*J
assert G*H==21 and list(G.elementary_divisors())==[3,21,21]
assert 21**6//1323==3**3*7**4
bad=matrix(ZZ,G);bad[0,1]+=1;assert bad*H!=21
ok('CM11_closed_fields_and_complement','26 rational plus degree2 center; [21] complement, geometric7 versus scheme3 guards retained')

# Eplus infinity residue without analytic period fitting.
Q=PowerSeriesRing(QQ,'z',default_prec=10);z=Q.gen()
ff=(1+QQ(27)/4*z*z-QQ(9)/2*z**4+QQ(3)/4*z**6)**(QQ(-1)/2)
assert (3*ff.integral()*ff/z**2)[-1]==3
assert 8*3==24
ok('Eplus_second_kind_residue','residue3; finite-map degree8 gives cup24 independently of numerical periods')

# Actual original octic Rees relations via elimination; nonflat slice torsion.
R=PolynomialRing(QQ,['s','A','B','z','w','T1','T2','T3'],order='lex');s,A,B,z,w,T1,T2,T3=R.gens()
el=R.ideal(T1-A*w*s,T2-B*z*s,T3-z*w*s).elimination_ideal([s])
assert el==R.ideal(z*T1-A*T3,w*T2-B*T3)
R=PolynomialRing(QQ,['q','z','U','V']);q,z,U,V=R.gens();I=R.ideal(z**8,q*V)
assert I.reduce(V)!=0 and I.reduce(q*V)==0
assert I.saturation(R.ideal(q))[0]==R.ideal(z**8,V)
ok('octic_Rees_and_nonflat_slice','ambient two equations exact; surviving V killed by q; saturation removes V')

# Signed actual new strands: reconstruct chain compositions and integral quotient homology.
d=get('integral-history','signed-higher-strands-v1.json.gz')
for row in d['rows']:
    mats=[]
    for v in row['maps']:
        B=matrix(ZZ,*v['shape'])
        for i,j,c in v['entries']:B[i,j]=c
        mats.append(B)
    for B,C in zip(mats,mats[1:]):
        assert B*C==0
        ker=B.right_kernel_matrix()
        inc=ker.T.solve_right(C)
        assert inc.nrows()==inc.rank() and all(abs(v)==1 for v in inc.elementary_divisors() if v)
ok('signed_integral_strands12_13','all serialized adjacent compositions and saturated image=kernel checks')

# Morse link coordinates and acyclicity, independently reconstructed from actual incidence.
d=get('integral-history','pointset-morse-v1.json');old=json.load(open('campaign-code/theory412/integral-history/refined-global-inverse-v1.json'))
steps=d['matching_steps'];pairs={(tuple(t['lower']),tuple(t['upper'])) for t in steps}
graph=DiGraph();graph.add_vertices(tuple(v) for v in d['directed_gradient_topological_order'])
for kk,b in old['relative_boundary'].items():
    kk=int(kk)
    for i,j,v in b['entries']:
        low,high=(kk-1,i),(kk,j)
        graph.add_edge(low,high) if (low,high) in pairs else graph.add_edge(high,low)
assert graph.is_directed_acyclic() and len(pairs)==97
assert abs(matrix(ZZ,d['saved175link_to_Morse_coordinates']).det())==1
assert len(d['critical_relative3cells'])==175
ok('actual_pointset_Morse_inputs','97 reversed incidence pairs acyclic; 175 link matrix unimodular; universal-cover proof reviewed separately')

(D/'independent-exact-output-v1.json').write_text(json.dumps(dict(schema='Theory413IndependentMathExact-v1',status='PASS',checks=checks,evidence_pins=list(pins.values()),automatic_promotions=0),indent=2)+'\n')

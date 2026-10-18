"""Bounded final-campaign aggregate checks; no author module imports."""
from pathlib import Path
import hashlib,json,itertools
from sage.all import QQ, ZZ, PolynomialRing, CyclotomicField, matrix, diagonal_matrix, identity_matrix, block_matrix, zero_matrix, vector

D=Path(__file__).resolve().parent;ROOT=D.parents[1];checks=[]
def add(name,**kw):checks.append(dict(name=name,status='PASS',**kw))

# Independently inspect the dimension/field consequence of the admitted
# character table, without presenting that arithmetic as a new group proof.
fp=ROOT/'campaign-code/theory433/root/cover-rational-factors-output-v1.json'
fac=json.loads(fp.read_text())['factors'];active=[f for f in fac if f['H1_multiplicity']]
for f in active:
    d=f['complex_dimension'];a=f['field_degree'];m=f['H1_multiplicity']
    assert QQ(a*m)/2==f['minimal_factor_dimension']
    assert QQ(d*a*m)/2==f['isotypic_abelian_dimension']
    assert f['Schur_index']==1
assert len(active)==12 and sum(f['isotypic_abelian_dimension']for f in active)==49
four=[f for f in active if f['minimal_factor_dimension']==4]
assert len(four)==2 and all(f['character_field']=='Q(zeta12)'for f in four)
assert all(f['minimal_factor_dimension']<=4 for f in active)
G=[1,2,4,7,8,11,13,14];typ={1,2,4,7}
assert [g for g in G if {g*t%15 for t in typ}==typ]==[1]
K=CyclotomicField(15);P=PolynomialRing(K,'x');x=P.gen()
assert not (x*x+1).roots()
add('Whole C49 to primitive CM15 H1 obstruction',active_factors=12,total_abelian_dimension=49,
    dimension4_corners=[f['id']for f in four],CMtype_stabilizer=[1],i_in_Qzeta15=False,
    dependence='Actual character/projector and Schur-index proofs are inherited433inputs. Simplicity, corner-field faithfulness and dimension then prove Hom0 vanishing; no higher-correspondence exclusion.')

# Reconstruct the theta lattice via its declared elliptic period matrices,
# then solve the invariant quadratic-refinement problem independently.
E=matrix(ZZ,[[0,3,-2,1],[-3,0,1,-2],[2,-1,0,3],[-1,2,-3,0]])
T=matrix(ZZ,[[1,-1,0,0],[1,0,0,0],[0,0,1,-1],[0,0,1,0]])
S=matrix(ZZ,[[1,2,0,-3],[0,1,0,0],[0,0,0,1],[0,-3,1,2]])
DD=diagonal_matrix(ZZ,[1,6])
assert S.det()==-1 and (T-identity_matrix(ZZ,4)).det()==1
assert T.transpose()*E*T==E
assert S.transpose()*E*S==block_matrix([[zero_matrix(ZZ,2),DD],[-DD,zero_matrix(ZZ,2)]])
vv=[vector(ZZ,v)for v in itertools.product(range(2),repeat=4)]
def q(v,l):return (sum(E[i,j]*v[i]*v[j]for i in range(4)for j in range(i+1,4))+sum(l[i]*v[i]for i in range(4)))%2
ls=[l for l in itertools.product(range(2),repeat=4)if all(q(T*v,l)==q(v,l)for v in vv)]
assert ls==[(1,1,1,1)]
assert [q(S.column(i),ls[0])for i in range(4)]==[1,0,1,0]
L=CyclotomicField(6);tau=L.gen()
A=matrix(L,[[tau,2*tau-1],[0,3]])
B=matrix(L,[[0,-3*tau],[-1,tau-2]])
Om=A.inverse()*B;KM=Om*DD.inverse()
assert Om==matrix(L,[[(1+tau)/3,-2],[-QQ(1)/3,(tau-2)/3]])
assert (DD*Om).is_symmetric() and KM.is_symmetric()
assert KM[0,0].list()[1]==QQ(1)/3 and KM[1,1].list()[1]==QQ(1)/18
add('Actual DGR six-section lattice',type=[1,6],symplectic_change_determinant=-1,
    Pic0_fixed_kernel_trivial=True,unique_invariant_linear_refinement=list(ls[0]),
    characteristics=['1/2,0','1/2,0'],ImK_diagonal=['sqrt(3)/6','sqrt(3)/36'],
    dependence='Actual432boundary equivariance identifies the bundle; Fourier support/recurrence supplies the analytic basis. No numerical-only bundle identification or central-theta transfer.')

# Check the local discriminant after eliminating the curve parameter.
R=PolynomialRing(QQ,names=('p','a','b','x'));p,a,b,x=R.gens()
quart=x**4-p*a**4*x*x+1
disc=quart.discriminant(x)
I=R.ideal(p*p-2,a**8-b**8-1)
assert I.reduce(disc-64*(b**8-1)**2)==0
assert 2*((8-1)*(8-2)//2)==42
add('Octic excess generic branch discriminator',slope_discriminant='64(b^8-1)^2',
    reduced_support_curves=2,curve_genus=21,reduced_curve_degree=16,
    dependence='Universal orbit ideal and Hilbert polynomial112t+592 remain author/independent-campaign computation; generic4branches exclude special points and do not compute a Segre correction.')

pins=[]
for rel in ['campaign-code/theory433/root/cover-rational-factors-output-v1.json',
 'campaign-code/theory433/root/cover-hodge-factor-derivation-v1.md',
 'campaign-code/theory433/root/octic-excess-derivation-v1.md',
 'campaign-code/theory433/analytic/derivations-v1.md',
 'campaign-code/theory433/root/receiver-qualifications-v1.json']:
    data=(ROOT/rel).read_bytes();pins.append(dict(path=rel,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
out=dict(schema='Theory433AggregateSelectiveChecks-v1',status='PASS-BOUNDED-MATHEMATICS',
 checks=checks,inputs=pins,automatic_promotions=0,producer_modules_imported=False,
 final_publication_and_closure_not_certified=True,batch_complete=False)
(D/'theory433-selective-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'groups':len(checks)}))

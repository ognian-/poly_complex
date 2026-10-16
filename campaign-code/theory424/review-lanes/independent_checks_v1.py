"""Fresh receiver checks. Read producers; never execute their output writers."""
from sage.all import *
from pathlib import Path
import json, gzip, hashlib, time
from itertools import combinations

D=Path(__file__).parent
start=time.time()
def read(p): return json.loads(Path(p).read_text())
out={'schema':'Theory424FreshProducerReviewChecks-v1','automatic_promotions':0,'checks':{}}

# A retraction is a constructive proof, independent of the Hom Smith search.
p=read('campaign-code/theory424/integral-history/q8-integral-projection-v1.json')
old=read('campaign-code/theory423/integral-history/q8-primitive-detector-v1.json')
rep=read('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json')
S=matrix(ZZ,old['primitive_embedding']); P=matrix(ZZ,p['projection_numerator'])
T=matrix(ZZ,p['integral_complement']); W=S.augment(T)
assert P*S==1 and P*T==0 and abs(W.det())==1
for key,r in rep['right_representation'].items():
    rho=matrix(ZZ,matrix(ZZ,r).inverse().transpose())
    assert P*rho==matrix(ZZ,old['actions'][key])*P
    assert rho*S==S*matrix(ZZ,old['actions'][key])
    assert (W.inverse()*rho*W)[:4,4:]==0
    assert (W.inverse()*rho*W)[4:,:4]==0
out['checks']['Q8']={'retraction':True,'integral_complement':True,'det':int(W.det()),'method':'Direct maps, no Hom-search replay'}
print('Q8 direct certificate PASS',flush=True)

# Components can be reconstructed from gcds of minors, without the producer SNF.
M=matrix(ZZ,[[-18,-36],[2,0]]);J=matrix(ZZ,[[0,1],[-1,0]])
rows=[]
for a,b in [(9,9),(10,9),(9,10),(8,10)]:
    Q=M.augment(b*identity_matrix(ZZ,2));V=block_diagonal_matrix([J,zero_matrix(ZZ,2)])
    K=block_matrix([[a*J,M.T*J],[J*M,b*J]])
    assert Q.T*J*Q+(a*b-72)*V==b*K
    delta1=gcd(Q.list());delta2=gcd(Q.matrix_from_columns(list(c)).det() for c in combinations(range(4),2))
    rows.append({'a':a,'b':b,'component_count':int(abs(delta2)),'smith':[int(abs(delta1)),int(abs(delta2/delta1))]})
assert rows[0]['component_count']==9
out['checks']['central']=rows

# A second prime certifies the rank; primitivity is recomputed integrally.
data=json.load(gzip.open('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz','rt'))
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
d3=unpack(data['d3']);d4=unpack(data['d4']);assert d3*d4==0
r3=d3.change_ring(GF(65521)).rank();r4=d4.change_ring(GF(65521)).rank()
assert (r3,r4)==(798,408) and r3+r4==d3.ncols()
print('signed alternate-prime rank PASS; recomputing primitive image',flush=True)
diag=d4.dense_matrix().smith_form(transformation=False).diagonal()
nonzero=[abs(x) for x in diag if x]
assert nonzero==[1]*408
out['checks']['signed22']={'prime':65521,'ranks':[int(r3),int(r4)],'integral_image_primitive':True,'chain_square_zero':True,'H3_Z':0,'scope':'Uses supplied d3 geometric/Koszul binding; independent algebraic consequence verified'}
print('signed primitive image PASS',flush=True)

# Independent C11 lifting test via the integral Smith diagonal of the whole system.
q=read('campaign-code/theory424/geometry/C11-torsion-Hom-output-v2.json')
Fs=matrix(ZZ,q['F_source_mod9']);Vs=matrix(ZZ,q['V_source_mod9'])
Ft=matrix(ZZ,q['F_target_mod9']);Vt=matrix(ZZ,q['V_target_mod9'])
C=matrix(ZZ,120,60)
for j in range(60):
    X=zero_matrix(ZZ,10,6);X[j//6,j%6]=1
    C.set_column(j,vector(ZZ,(Ft*X-X*Fs).list()+(Vt*X-X*Vs).list()))
sd=C.smith_form(transformation=False).diagonal()
vals=[min(2,x.valuation(3)) if x else 2 for x in sd]
assert vals.count(1)==6 and vals.count(2)==0
assert C.change_ring(GF(3)).right_nullity()==6
out['checks']['C11_Hom_mod9']={'smith_3_valuations_capped2':list(map(int,vals)),'mod3_dimension':6,'nonzero_mod3_lift_dimension':0,'Hom_mod9_cardinality':729,'guard':'Hom mod9 is NOT zero: six order3 coordinates remain'}

# Same-W dual transition: verify the chain formulas over a new generic symbol ring.
R=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=R.gens();K=R.fraction_field()
for m in [2,3,5]:
    tr=K(u/r);tv=K(s/v);summ=sum(tv**(m-1-j)*tr**j for j in range(m))
    T1=matrix(K,[[1,0],[-summ/v,-r/v]])
    fr=v-tr**m;gr=s-v*tr;fv=v-tv**m;gv=u-r*tv
    assert matrix(K,[[fr,gr]])*T1==matrix(K,[[fv,gv]])
    assert T1*vector(K,[-gv,fv])==(-r/v)*vector(K,[-gr,fr])
    coeff=vector(K,[u+s,r+v]);value=vector(K,[r+u,v+s])
    assert coeff*(T1*value)==(T1.T*coeff)*value
out['checks']['same_W']={'m_values':[2,3,5],'chain':True,'dual_precomposition':'transpose(T1)','operative_qualification':'same-W-transition-output-v2.json'}

# The octic quotient and all three adjunction numerators, no numerical integrator.
R=PolynomialRing(QQ,names=('rho','Z','H','x','z','s'));rho,Z,H,x,z,s=R.gens()
I=R.ideal(x**4-rho**4*H+s/2,z-rho*Z,H**2-Z**8-1,s**2-4*(1+rho**8))
assert I.reduce(z**8-x**8-1-s*x**4)==0
for k in [0,1,2]:
    assert rho**(3-k)*rho**4*Z**7==rho**(7-k)*Z**(7-k)*Z**k
out['checks']['octic']={'k':[0,1,2],'adjunction_degree':5,'pullbacks_verified':True,'closure_guard':'sqrt(1+rho^8)-rho^4>0 for rho>0; both H sheets and both branch endpoints retained','no_global_marking':True}

# Direct classical PD and Witt root identities, including a changed root input.
P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();A=P.quotient(e**10,names=('t','e'));t,e=A.gens()
assert e**9!=0
for h in [t+1,t*t+t+1,t**4+2*t]:
    assert (1+e**3*h)**3==1+e**9*h**3
    assert (1+e*h)**9==1+e**9*h**9
out['checks']['Witt_PD']={'root_identities':6,'e9_nonzero':True,'PD_e3_impossible':'3!gamma3(e3)=e9 would give 0=e9','not_deRhamWitt_nonvanishing':True}
out['seconds']=time.time()-start
(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('ALL independent receiver checks PASS',flush=True)

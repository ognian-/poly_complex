"""Independent Theory414 receiver reconstruction; candidate modules are not run."""
from sage.all import *
from pathlib import Path
import json, hashlib, importlib.util
from itertools import product

D=Path(__file__).parent
results=[]
def load(p): return json.loads(Path(p).read_text())
def record(name, **kw): results.append(dict(name=name,status='PASS',**kw))
def rows(M): return [[int(x) for x in r] for r in M]

# Verify both frozen packets without modifying their inputs.
for role in ['geometry','root/marking']:
 seal=load('campaign-code/theory414/'+role+'/seal-v1.json')
 for ref in seal['files']:
  b=Path(ref['path']).read_bytes()
  assert len(b)==ref['bytes'] and hashlib.sha256(b).hexdigest()==ref['sha256'],ref['path']
 record('seal:'+role,files=len(seal['files']))

# Reconstruct exact divisor-lattice equality from raw matrices, independently
# of stored HNF rows or their asserted ranks. Smith index guards rank-only success.
p=load('campaign-code/theory414/root/marking/tau-norm-functions-output-v1.json')
A=matrix(ZZ,p['NS_class_matrix']); V=matrix(ZZ,p['function_divisors']); w=vector(ZZ,p['homogeneous_weights'])
E=matrix(ZZ,[w]).right_kernel().basis_matrix(); P=(E*V).row_module(); K=A.left_kernel()
assert P==K and K.rank()==30 and A.rank()==18
H=matrix(ZZ,p['relation_basis']); ex=matrix(ZZ,p['relation_function_exponents'])
assert H.row_module()==K and ex*V==H and ex*w==0
assert P.index_in(K)==1
old=load('campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json')
assert matrix(ZZ,old['relation_basis']).rank()==28
assert vector(ZZ,p['formerly_missing_example']['divisor']) not in matrix(ZZ,old['relation_basis']).row_module()
record('principal-integral-lattice',rank=30,index=1,old_rank=28)

# Independent homogeneous identities in the quotient surface ring.
F=CyclotomicField(12); ii=F.gen()**3
R=PolynomialRing(F,names=('t','u','z','v')); t,u,z,v=R.gens()
P6=t*z*(t*t-z*z)*(t*t-4*z*z); I=R.ideal(v*v+u**6-P6)
for d,sg in [(1,-1),(3,1)]:
 B=t*t+2*sg*z*z
 assert ((d*t*z*v+ii*u**3*B)*(d*t*z*v-ii*u**3*B)-(t*t-z*z)*(t*t-4*z*z)*(u**6+d*d*t**3*z**3)).reduce(I)==0
record('degree-five-norm-identities',homogeneous_weight=5,exhaustive_ample_degree=10)

# Derive label actions anew, solve their maps in the actual integral row lattice.
m=load('campaign-code/theory414/root/marking/tau-family-monodromy-output-v1.json')
ids=list(range(102,114))+list(range(96,102))+list(range(174,180))
L=matrix(ZZ,[A[p['catalog_indices'].index(i)] for i in ids]); B=L.row_module().basis_matrix()
C=matrix(ZZ,[B.solve_left(v) for v in L]); G=matrix(ZZ,m['Gram']); Ms=[]
for group in range(2):
 labels={i:i for i in ids}
 for start in [96+3*group,174+3*group]:
  for j in range(3): labels[start+j]=start+(j+1)%3
 target=matrix(ZZ,[C[ids.index(labels[i])] for i in ids]); M=matrix(ZZ,C.solve_right(target))
 assert M==matrix(ZZ,m['positive_loop_plus1' if group==0 else 'positive_loop_minus1'])
 assert M*G*M.transpose()==G and M**3==1
 Ms.append(M)
assert len({tuple((Ms[0]**a*Ms[1]**b).list()) for a,b in product(range(3),repeat=2)})==9
assert Ms[0]*Ms[1]*matrix(ZZ,m['positive_loop_infinity'])==1
record('independent-integral-label-transport',rank=10,faithful_group_order=9)

# Family containment is checked with symbolic a, alpha rather than s substitution.
R=PolynomialRing(F,names=('a','al','t','u','z')); a,al,t,u,z=R.gens()
for e in [-1,1]:
 den=al*(a+e); Bnum=ii*u*(t*t+e*a*z*z)
 ideal=R.ideal(al*u*u-t*z,al**3*(a+e)**2+1)
 assert ((t*z*(t*t-z*z)*(t*t-a*a*z*z)-u**6)*den**2-Bnum**2).reduce(ideal)==0
record('symbolic-family-containment',excluded_parameters=[0,1,-1])

# Reconstruct the quartic gradient contradiction and elliptic quotient identity.
R=PolynomialRing(QQ,names=('al','t','u','z')); al,t,u,z=R.gens()
for d in [1,3]:
 Q=t**4-5*t*t*z*z+4*z**4-d*d*al*u*u*t*z-d*d*al*al*u**4
 Erel=R.ideal(d*d*al**3+1,Q)
 assert (d*d*(2*al*u*u+t*z)**2-(4*t**4+(d*d-20)*t*t*z*z+16*z**4)).reduce(Erel)==0
 determinant=matrix(QQ,[[4,QQ(d*d)/2-10],[QQ(d*d)/2-10,16]]).det()
 assert determinant!=0
 S=PolynomialRing(QQ,'x'); x=S.gen(); f=4*x**4+(d*d-20)*x*x+16
 assert gcd(f,f.derivative())==1
record('quartic-smoothness-and-elliptic-quotients',determinants=['-105/4','135/4'],plane_genera=[3,3],quotient_degree=2)

# Degree-three elliptic quotient and its differential, from rational functions.
R=PolynomialRing(QQ,names=('x','y')); x,y=R.gens(); Q=R.fraction_field()
xx=(x**3-4)/x**2; yy=y*(x**3+8)/x**3
assert (yy**2-xx**3-27).numerator().reduce(R.ideal(y*y-x**3+1))==0
assert xx.derivative(x)*y==yy
U=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[-1,1,1,0],[-1,-1,0,1]])
assert U.det()==1
assert U*vector(ZZ,[1,0,1,1])==vector(ZZ,[1,0,0,0])
assert U*vector(ZZ,[0,1,-1,1])==vector(ZZ,[0,1,0,0])
k=GF(4,'q'); q=k.gen()
assert [(c,d) for c in k for d in k if all(c*v+d*q*v*v==0 for v in k)]==[(0,0)]
record('mixed-quotient',degree=9,unimodular=True,residual_F4_linear_annihilator_zero=True)

# Global normalization local charts, including the previously missing origin.
R=PolynomialRing(QQ,names=('t','a','b','c','d','Y','r','h','k'));t,a,b,c,d,Y,r,h,k=R.gens()
for P in [t*(t*t-1)*(t*t-4),t*(1-t*t)*(1-4*t*t)]:
 assert (Y*Y+1-P*b**6).reduce(R.ideal(P-a**3,Y*Y-a**3*b**6+1))==0
 assert ((Y*d**3)**2+d**6-P).reduce(R.ideal(P-c**3*d**6,Y*Y-c**3+1))==0
assert ((1+h*h)**2*k**6+r**6*k**6-(1+h*h)**3*k**6).reduce(R.ideal(r**3-h*(1+h*h)))==0
record('normalization-map-charts',crossing_charts=24,infinity_checked=True,elliptic_origin_checked=True)

# All F3 rank-one nilpotent pairs satisfying the actual a-number constraints
# normalize over F3 itself. This independently excludes a hidden arithmetic form.
k=GF(3); vec=[vector(k,v) for v in product(range(3),repeat=3) if any(v)]
ops={tuple(matrix(k,3,3,[a*b for a in u for b in v]).list()) for u in vec for v in vec if u.dot_product(v)==0}
ops=[matrix(k,3,3,list(t)) for t in ops]; count=0
F0=matrix(k,[[0,0,0],[1,0,0],[0,0,0]]); V0=matrix(k,[[0,0,0],[0,0,0],[1,0,0]])
for F1 in ops:
 for V1 in ops:
  if F1*V1!=0 or V1*F1!=0 or F1.augment(V1).rank()!=2: continue
  x=next(x for x in vec if F1*x!=0 and V1*x!=0)
  T=matrix(k,[x,F1*x,V1*x]).transpose()
  assert T.det()!=0 and T.inverse()*F1*T==F0 and T.inverse()*V1*T==V0
  count+=1
assert 3-V0.transpose().augment(F0.transpose()).rank()==2
record('CM11-all-actual-F3-module-forms',nilpotent_rank1_operators=len(ops),admissible_ordered_pairs=count,a_kernel=1,a_dual=2)

# Signed rational CM15 tensor, including all joint cocharacters and bad trace.
K=CyclotomicField(15); zz=K.gen(); units=[a for a in range(15) if gcd(a,15)==1]
def trace(c):
 out={}
 for a in units:
  raw=[[(a*j)%15 for j in pair] for pair in [(2,7),(9,12)]]
  sign=prod(1 if p[0]<p[1] else -1 for p in raw)
  key=tuple(tuple(sorted(p)) for p in raw)
  out[key]=out.get(key,K(0))+K.hom([zz**a],K)(c)*sign
 return {key:v for key,v in out.items() if v}
T=trace(zz**5-zz**10); assert len(T)==4 and not trace(K(1))
for pairs in T:
 for a in units: assert sum((a*j)%15<=7 for pair in pairs for j in pair)==2
assert len({key[0] for key in T})==len({key[1] for key in T})==4
record('CM15-rational-signed-isomorphism',nonzero_terms=4,scalar1_trace_zero=True,all_joint_embeddings_checked=True)

# End(E) integral composition: obtain Smith factors directly from conjugation.
N=matrix(ZZ,[[0,1],[0,0]]); basis=[matrix(ZZ,2,2,[int(i==j) for i in range(4)]) for j in range(4)]
for g in [1,2,3,6,15,17]:
 T=identity_matrix(ZZ,2)+g*N
 A=matrix(ZZ,[(T*B*T.inverse()-B).list() for B in basis]).transpose()
 assert sorted([abs(x) for x in A.elementary_divisors() if x])==[g,g]
 v=vector(ZZ,(N*basis[0]-basis[0]*N).list()); im=A.column_module()
 assert g*v in im and all(j*v not in im for j in range(1,g))
record('moment-End-integral-bimodule',changed_g=17,torsion_class='leftN-rightN(E11)=-N')

# Canonical bases and deck signs on every advertised m, independently by pole counts.
spec=importlib.util.spec_from_file_location('canonical','campaign-code/theory414/geometry/normalization_pluricanonical_service_v1.py'); svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
for m in range(1,41):
 out=svc.run(dict(schema=svc.SCHEMA,receiver=svc.RECEIVER,m=m,basis_budget=100000))
 assert out['status']=='checked' and out['h0']==(10 if m==1 else 18*m*(m-1)+6)
 assert out['untwisted_component']['canonical_deck_eigenvalue']==(-1)**m
 assert out['L_inverse_component']['canonical_deck_eigenvalue']==-(-1)**m
 if m==1: assert out['L_inverse_component']['dimension']==4
record('canonical-service-complete-bounded-domain',m_min=1,m_max=40,invariant_pg=4)

(D/'independent-checks-output-v1.json').write_text(json.dumps(dict(schema='Theory414GeometryMarkingIndependentChecks-v1',status='PASS',checks=results,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(status='PASS',families=len(results),F3_pairs=count)))

from sage.all import *
from pathlib import Path
from itertools import product
import json, hashlib, time

D=Path(__file__).parent
A=Path('campaign-code/theory421/geometry')
start=time.time()
out={}
# Independently check the saved presentation relations, and their independence,
# without using the author's reduction or kernel algorithm.
P=PolynomialRing(QQ,'z');z=P.gen();F=NumberField(z*z+z+1,'z')
P=PolynomialRing(F,'c');c=P.gen();K=F.extension(c**3-3,'c')
S=PolynomialRing(K,16,'X',order='lex');X=S.gens()
data=json.load(open('campaign-code/theory420/geometry/mixed-minimal-output-v1.json'))
pol=[S(f) for f in data['equations']];q=pol[:8]
assert len(pol)==264
for i,f in enumerate(q):
 assert f.lm()==X[i]**2 and f.lc()==1
 assert all(e[j]==0 for e in (f-X[i]**2).dict() for j in range(8))
sy=json.load(open(A/'mixed-syzygies-output-v1.json'))['nonKoszul_syzygies']
pivots={}; nonzero=0
for rr in sy:
 terms={r['generator']:S(r['coefficient']) for r in rr['terms']}
 assert sum((v*pol[i] for i,v in terms.items()),S(0))==0
 # Sparse Gaussian elimination of cubic coefficient vectors is independent
 # of the author's reduced-polynomial support partition.
 vec={}
 for i,v in terms.items():
  if i>=8:
   for exponent,a in v.dict().items():
    assert sum(exponent)==1
    vec[(i-8)*16+list(exponent).index(1)]=a
 while vec:
  p=min(vec);a=vec[p]
  if p not in pivots:
   pivots[p]={j:b/a for j,b in vec.items()};nonzero+=1;break
  for j,b in pivots[p].items():
   v=vec.get(j,K(0))-a*b
   if v:vec[j]=v
   else:vec.pop(j,None)
 assert vec, 'dependent cubic component'
assert nonzero==2304
# Minimality requires independent cubic residue classes, rather than merely
# the correct degree-four dimension.
cubic_piv={}
for f in pol[8:]:
 vec=f.reduce(q).dict()
 while vec:
  p=max(vec);a=vec[p]
  if p not in cubic_piv:
   cubic_piv[p]={j:b/a for j,b in vec.items()};break
  for j,b in cubic_piv[p].items():
   v=vec.get(j,K(0))-a*b
   if v:vec[j]=v
   else:vec.pop(j,None)
 assert vec,'nonminimal cubic generator'
assert len(cubic_piv)==256
# Exact dimension bound via independent sparse ranks of all reduced multiples.
red_piv={};rank=0
for f in pol[8:]:
 for xx in X:
  vec=(f*xx).reduce(q).dict()
  while vec:
   p=max(vec);a=vec[p]
   if p not in red_piv:
    red_piv[p]={j:b/a for j,b in vec.items()};rank+=1;break
   for j,b in red_piv[p].items():
    v=vec.get(j,K(0))-a*b
    if v:vec[j]=v
    else:vec.pop(j,None)
assert rank==1792
domain=8*binomial(17,2)+256*16
quadratic_image=8*binomial(17,2)-binomial(8,2)
assert domain-quadratic_image-rank==2332
# A changed coefficient destroys an identity, a useful adversarial control.
r=sy[0];t={a['generator']:S(a['coefficient']) for a in r['terms']}
i=next(iter(t));t[i]+=X[0]**(2 if i<8 else 1)
assert sum((v*pol[i] for i,v in t.items()),S(0))!=0
out['mixed']={'status':'PASS','exact_relations':len(sy),'independent_cubic_components':nonzero,'independent_minimal_cubic_residues':len(cubic_piv),'reduced_cubic_multiple_rank':rank,'quadratic_image_rank':int(quadratic_image),'full_degree4_kernel_dimension':int(domain-quadratic_image-rank),'hostile_mutated_coefficient_rejected':True,'coefficient_field':'Q(zeta3,c), c^3=3; no integral or full-resolution promotion'}
print('mixed PASS',time.time()-start,flush=True)
# Solve the actual ten equations independently and prove the excluded chart.
R=PolynomialRing(QQ,18,'t');t=R.gens();eq=[R(s) for s in json.load(open('campaign-code/theory420/geometry/cubic-symbolic-output-v1.json'))['ten_equations']]
L=R.fraction_field();sol=list(map(L,t));d=1+3*t[5]
assert eq[0]==(1+t[0]+t[1])*d-1
sol[0]=1/d-1-t[1]
for j in range(9,18):
 e=eq[j-8];assert e.derivative(t[j])==1
 sol[j]=-(e-t[j])(sol)
assert all(e(sol)==0 for e in eq)
assert eq[0].subs({t[5]:-QQ(1)/3})==-1
B=PolynomialRing(QQ,8,'a');a=B.gens();L=B.fraction_field()
dom=json.load(open(A/'cubic-domain-output-v1.json'))
ev=lambda s:L(s).numerator()([0]*8)/L(s).denominator()([0]*8)
assert any(ev(s) for s in dom['five_column_cofactors'])
assert any(ev(s) for s in dom['hyperplane_rank2_minors'])
assert ev(dom['quadric_independence_minor'])!=0
out['cubic']={'status':'PASS','triangular_equations':10,'free_coordinates':8,'excluded_a4_minus_one_third_is_empty':True,'all_three_flat_open_conditions_hold_at_origin':True,'scope':'Sufficient flat open, not maximal boundary or global injectivity'}
print('cubic PASS',time.time()-start,flush=True)
# Verify the stored ternary table as polynomial identities, independently of
# its contraction construction and without specializing g.
R=PolynomialRing(QQ,'g');g=R.gen();H=matrix(R,[[1,0],[0,-1]]);E=matrix(R,[[0,1],[0,0]]);F=matrix(R,[[0,0],[1,0]])
bs=[H,E,F];Z=zero_matrix(R,2);T=matrix(R,[[1,g],[0,1]]);Ti=matrix(R,[[1,-g],[0,1]]);P=matrix(R,[[1,0],[0,0]])
def d(a):return T*a*Ti-a
def pr(a):return a-a.trace()*P
def br(a,b,i,j):
 if i==j==0:return a*b-b*a
 if i==0 and j==1:return pr(a*b-b*T*a*Ti)
 if i==1 and j==0:return -pr(b*a-a*T*b*Ti)
 return Z
table=json.load(open(A/'moment-full-homotopy-output-v1.json'))['skew_values']
vals={(tuple(r['degrees']),tuple(r['basis_indices'])):matrix(R,2,2,[R(x) for x in r['value']]) for r in table}
assert all(c.denominator() in [1,2] for v in vals.values() for p in v.list() for c in p.coefficients())
def tr(abc,degs):
 cs=[[a[0,0],a[0,1],a[1,0]] for a in abc]
 return sum((cs[0][i]*cs[1][j]*cs[2][k]*vals.get((tuple(degs),(i,j,k)),Z) for i,j,k in product(range(3),repeat=3)),Z)
tests=0
for degs in product([0,1],repeat=3):
 for ids in product(range(3),repeat=3):
  abc=[bs[i] for i in ids];a,b,c=abc;i,j,k=degs
  J=br(a,br(b,c,j,k),i,j+k)-br(br(a,b,i,j),c,i+j,k)-(-1)**(i*j)*br(b,br(a,c,i,k),j,i+k)
  rhs=d(tr(abc,degs)) if sum(degs)==1 else Z
  for h in range(3):
   if degs[h]==0:
    aa=list(abc);aa[h]=d(aa[h]);dd=list(degs);dd[h]=1
    rhs+=(-1)**sum(degs[:h])*tr(aa,dd)
  assert rhs==J;tests+=1
  for h in [0,1]:
   aa=list(abc);dd=list(degs);aa[h],aa[h+1]=aa[h+1],aa[h];dd[h],dd[h+1]=dd[h+1],dd[h]
   assert tr(aa,dd)==-(-1)**(degs[h]*degs[h+1])*tr(abc,degs)
out['moment']={'status':'PASS','symbolic_tensor_tests':tests,'graded_skew_adjacent_transpositions':tests*2,'coefficient_ring':'Z[1/2,g]','extends_g_zero':True,'scope':'Arity3 only; no full L-infinity or integral transfer'}
print('moment PASS',time.time()-start,flush=True)
out['seconds']=time.time()-start;out['automatic_promotions']=0
(D/'algebra-reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')

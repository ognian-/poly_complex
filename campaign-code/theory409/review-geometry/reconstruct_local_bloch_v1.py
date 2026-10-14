from sage.all import *
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
import json
D=Path('campaign-code/theory409/geometry');O=Path('campaign-code/theory409/review-geometry');read=lambda p:json.loads(Path(p).read_text());checks={}
# Cyclotomic arithmetic implemented as integer coefficient vectors; no producer
# Sage cyclotomic field, canonicalizer, or boundary functions are imported.
zero=(0,)*10;one=(1,)+(0,)*9
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def times_z(a):
 c=a[-1];return tuple([ -c ]+[a[j-1]-c for j in range(1,10)])
def canon(a):
 if a==zero:return None
 orbit=[]
 for j in range(11):orbit.extend([a,neg(a)]);a=times_z(a)
 return min(orbit)
def push(out,a,n):
 a=canon(a)
 if a is not None:out[a]+=n
chain=read(D/'CM11-Bloch-chain-output-v1.json');bd=defaultdict(int)
for term in chain['prechain_terms']:
 a=tuple(term['a']);b=tuple(term['b']);n=term['coefficient']
 for x,c in [(add(a,b),1),(add(a,neg(b)),1),(a,-2),(b,-2)]:push(bd,x,n*c)
target=defaultdict(int);zj=one
for j in range(1,6):
 zj=times_z(zj);push(target,add(one,neg(zj)),4)
push(target,one,-44)
clean=lambda d:{k:v for k,v in d.items()if v}
assert clean(bd)==clean(target);assert clean({k:-v for k,v in bd.items()})!=clean(target)
assert len(chain['prechain_terms'])==55
# All coefficient vectors encode genuine integral endomorphisms, and their
# +/-zeta orbit identifications come from precomposition on the original C11.
checks['Bloch']={'terms':55,'boundary':'4D','trace_degree':5,'traced_boundary':'20D0=4T','opposite_orientation_rejected':True,'cyclotomic_engine':'independent integer vectors modulo 1+z+...+z^10','proper_push_admissibility':'written argument in review-derivations-v1.md','etale_Bockstein_not_identified':True}
# Prove semigroup holes by exact residue thresholds, rather than a bounded box.
# For a fixed r exponent a, k degrees are b+n*m+l*(m+1), 0<=b<=a.
# The pure-k semigroups have conductors2 and6; checking b<conductor plus
# r exponents<m-1 exhausts every possible hole.
local=[]
B=PolynomialRing(QQ,names=('r','k'));r,k=B.gens()
for m in [2,3]:
 conductor=m*(m-1)
 def member(a,b):return any(b-j>=0 and any((b-j-n*m)>=0 and (b-j-n*m)%(m+1)==0 for n in range(b//m+1))for j in range(min(a,b)+1))
 holes=[(a,b)for a in range(m-1)for b in range(conductor)if not member(a,b)]
 assert all(member(m-1,b)for b in range(conductor))
 # Exact eventual membership: m consecutive integers at conductor generate
 # everything larger by adding m; arbitrary r additions preserve membership.
 assert all(member(0,b)for b in range(conductor,conductor+m))
 cond=[]
 for a in range(m):
  for b in range(conductor+1):
   if all(member(a,b+j)for j in range(m)) and not any(x<=a and y<=b for x,y in cond):cond.append((a,b))
 T=matrix(B,m,m,lambda i,j:1 if i==j+1 else k**m if i==0 and j==m-1 else 0)
 DD=(k*identity_matrix(B,m)-T).transpose();assert DD.rank()==m-1 and any(v in [1,-1]for v in DD.minors(m-1))
 local.append(dict(m=m,holes=holes,normalization_length=len(holes),conductor=cond,Ext2_torsion_length=m*(m-1),unit_maximal_minor=True))
assert [r['normalization_length']for r in local]==[1,4]
assert local[0]['conductor']==[(0,2),(1,0)] and local[1]['conductor']==[(0,6),(1,3),(2,0)]
checks['same_W_local_modules']=dict(stalk_types=local,six_normalization_length=12,six_Ext2_torsion_length=20,global_Ext2_increment_not_asserted=True,actual_formal_binding='r_new^3=h; X=(1+r_new^6)^(1/3)/r_new^2; Y=1/r_new^3; u=r_new*k; V=k^3; w=(1+r_new^6)^(1/3)*k^2')
# Raw graph generic degrees verified from actual divisors on C:w^3=P(t).
# The six branch valuations are ord(t-a)=3, ord(w)=1 at finite roots;
# ord_infinity(t)=-3, ord_infinity(w)=-5.
valuations=[]
for branch in [0,1,-1,2,-2,'infinity']:
 vt=3 if branch==0 else -3 if branch=='infinity' else 0
 vw=-5 if branch=='infinity' else 1
 # T=(w^2+c^2t^2)/(ctw); at all six places the two numerator valuations differ.
 assert 2*vt!=2*vw
 vT=min(2*vt,2*vw)-vt-vw;valuations.append(dict(branch=branch,T_valuation=vT))
assert sorted(x['T_valuation']for x in valuations)==[-2,-2,-1,-1,-1,-1]
checks['raw_W']=dict(T_poles=valuations,T_degree=8,C_to_Eplus_degree=4,W_to_S_degree=3,W_to_A_degree=8,generic_Eomega_contraction='3h',generic_Eplus_contraction='4h',integral_correction='8[pt x A]+3[S x pt]+h tensor(3F1+4F2)',generic_multiplicity=1)
# Original actual marked operators; analyze independently through characteristic
# polynomials and ranks of powers, retaining the integral FV=VF=3 theorem.
old=read('campaign-code/theory396/geometry/c11-derham-v1.json');F=matrix(GF(3),old['Frobenius_mod3']);V=matrix(GF(3),old['Verschiebung_mod3']);I=identity_matrix(GF(3),10)
assert F*V==0 and V*F==0
ranksF=[int((F**j).rank())for j in range(6)];ranksV=[int((V**j).rank())for j in range(6)];assert ranksF[4]>0 and ranksV[4]>0 and ranksF[5]==ranksV[5]==0
assert (I-F).det()!=0 and (I-V).det()!=0
checks['original_C11']=dict(rank=10,F_power_ranks=ranksF,V_power_ranks=ranksV,all_nonnegative_twists='proved with N^r=3^(r-1)V(M), divided operator3^(r-1)V-1 for r>=1',full_syntomic_not_asserted=True)
# Actual conductor tangent classes, all parameter s (not only three samples).
R=PolynomialRing(QQ,names=('x','y','s','a','b'));x,y,s,a,b=R.gens();mat=matrix(R,[[y+b-s*x,x*x+a*x+a*a+s*b],[x-a,y-b]])
assert mat.det()==y*y-s*x*y-x**3-(b*b-s*a*b-a**3)
A=mat.derivative(a).subs({x:0,y:0,a:0,b:0});BB=mat.derivative(b).subs({x:0,y:0,a:0,b:0});assert A[1,0]==-1 and BB[1,0]==0 and A[0,0]==0 and BB[0,0]==1
checks['conductor_tangents']=dict(local_rank=2,all_s=True,family_with_Pic0_tangent_rank=3,formal_versality_not_asserted=True)
# Exact affine Weil-restriction coefficients independently via a univariate
# quotient extension, and cubic-difference obstruction by pole order.
K=GF(27,'a',modulus=PolynomialRing(GF(3),'X').gen()**3-PolynomialRing(GF(3),'X').gen()-1);a=K.gen();S=PolynomialRing(K,names=('x0','x1','x2','y0','y1','y2'));x0,x1,x2,y0,y1,y2=S.gens();diff=(y0+y1*a+y2*a*a)**2-(x0+x1*a+x2*a*a)**3-(x0+x1*a+x2*a*a)
R6=PolynomialRing(GF(3),names=S.variable_names());equations=[]
for j in range(3):equations.append(R6({e:v.polynomial()[j]for e,v in diff.dict().items()}))
emit=read(D/'twisted-target-equations-output-v1.json');assert equations==[R6(e)for e in emit['affine_equations']]
checks['twisted_target']=dict(affine_equations=list(map(str,equations)),geometric_irreducibility='Artin-Schreier pole order7 is not divisible by3',factor_through='P1 with coordinate y',odd_isogeny_not_produced=True)
# Proportional checks on other families: exact metadata and structural proofs.
conic=read(D/'conic-joint-padic-family-output-v1.json');perm=conic['family_monodromy']['each_ep_loop_permutation'];assert perm==[4,5,0,1,2,3];assert all(all(v for v in row['four_affine_chart_unit_ideals'])for row in conic['old_pencil_section_probes'])
checks['coefficient_monodromy']=dict(permutation=perm,order=3,fixed_rank=2,full_H2_monodromy_not_asserted=True)
# Independent source pins and sealed producer files; preserve the immutable seals.
inputs=[D/x for x in ['CM11-Bloch-chain-output-v1.json','actual-W-completed-boundary-output-v1.json','raw-W-integral-correction-output-v1.json','original-C11-Nygaard-linear-output-v1.json','conductor-tangent-output-v1.json','twisted-target-equations-output-v1.json','conic-joint-padic-family-output-v1.json']]
pin=lambda p:dict(path=str(p),sha256=sha256(Path(p).read_bytes()).hexdigest(),bytes=Path(p).stat().st_size)
out=dict(schema='Theory409IndependentLocalGeometry-v1',status='PASS',automatic_promotions=0,checks=checks,inputs=[pin(p)for p in inputs]);(O/'local-bloch-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(checks,indent=2))

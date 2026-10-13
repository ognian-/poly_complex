from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,gzip
from sage.all import *
D=Path(__file__).parent;I=D.parent/'integral-history';R=D.parent/'root';out={}
def put(k,v):
 out[k]=v;(D/'auxiliary-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',k,flush=True)
F=GF(5);G=[matrix(F,[[a,b],[c,d]]) for a in F for b in F for c in F for d in F if a*d-b*c==1]
x=json.load(open(R/'signed-picard-output-v1.json'));P=[matrix(ZZ,a)for a in x['signed_matrices']];T=matrix(F,x['covectors']);ix={tuple(g.list()):i for i,g in enumerate(G)}
basis=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
for g,A in zip(G,P):
 ad=matrix(F,3,3,lambda i,j:[(g*basis[j]*g.inverse())[0,0],(g*basis[j]*g.inverse())[0,1],(g*basis[j]*g.inverse())[1,0]][i])
 assert A.change_ring(F)*T==T*ad and A*A.transpose()==1
for i,g in enumerate(G):
 for j,h in enumerate(G):assert P[i]*P[j]==P[ix[tuple((g*h).list())]]
K=GF(9,'i');ii=K.gen();Poly=PolynomialRing(K,'x');xx=Poly.gen();J=HyperellipticCurve(xx**11-1).jacobian()(K)
delta=11792*J([xx-2*ii,Poly(ii)])
assert delta!=0 and 5*delta==0 and J([delta[0],-delta[1]])==-delta
assert J([Poly([c**3 for c in p.list()])for p in delta])==-delta
assert T.rank()==3
put('signed_Picard',{'all14400_signed_compositions':True,'rank':3,'actual_divisor_order':5,'inverse_pullback_required':True,'ordinary_pullback_matrix':'P_g transpose','rational_cycle_class':0})
# Changed arbitrary section pairs outside the four saved right generators.
src=(I/'outer_composition_v1.py').read_text();ns={'__file__':str(I/'outer_composition_v1.py')};exec(src[:src.index('pairs=[]')],ns)
acts=ns['acts'];by=ns['by'];mul,ev,inv,red,wi,subst=[ns[k]for k in ['mul','ev','inv','red','wi','subst']]
origG=ns['G'];rels=ns['rels'];ident=ns['I']
def addto(c,key,n):
 c[key]+=n
 if c[key]==0:del c[key]
def directfox(word):
 p=ident;ans=[Counter()for _ in origG]
 for a in word:
  if a>0:addto(ans[a-1],p,1);p=mul(p,origG[a-1])
  else:p=mul(p,inv(origG[-a-1]));addto(ans[-a-1],p,-1)
 return p,ans
df=[directfox(w)[1]for w in rels]
pair_indices=[(7,13),(29,31),(41,73),(83,101),(107,17),(19,97),(61,67),(113,53)]
checks=0;maximum_steps=0
for ai,bi in pair_indices:
 a,b=acts[ai],acts[bi];sm=tuple(map(Q,a['section_lift']));tm=tuple(map(Q,b['section_lift']))
 c=by[ns['mod5'](mul(sm,tm))];cm=tuple(map(Q,c['section_lift']));defect=mul(mul(sm,tm),inv(cm));cw=ns['freeword'](ns['factor'](defect))
 for j in range(22):
  lhs=subst(b['outer22words'][j],a['outer22words']);rhs=red(cw+c['outer22words'][j]+wi(cw));word=red(lhs+wi(rhs));steps,C=ns['reduce_disk'](word)
  endpoint,Fx=directfox(word);assert endpoint==ident;maximum_steps=max(maximum_steps,len(steps))
  for i in range(22):
   val=Counter()
   for k in range(31):
    for g,z in C[k].items():
     for h,v in df[k][i].items():addto(val,mul(g,h),z*v)
   assert val==Fx[i];checks+=1
put('changed_arithmetic_pairs',{'pairs':pair_indices,'generator_disks':176,'independently_accumulated_Fox_equations':checks,'maximum_reductions':maximum_steps,'all14400_claimed':False})
# Congruence object action and genuinely nontrivial coefficient maps.
b=json.load(open(I/'building-orbit-closure-v1.json'));Vs=[matrix(ZZ,v) for v in b['lattice_vertices']]
g=identity_matrix(ZZ,3);g[0,1]=16
assert all((v.inverse()*g*v)in MatrixSpace(ZZ,3) for v in Vs)
assert all((v.inverse()*g*v).det()==1 for v in Vs)
assert all(v.column_module()==(g*v).column_module()for v in Vs)
assert any(v.inverse()*g*v!=1 for v in Vs)
put('building_congruence_hostile',{'vertices':len(Vs),'all_objects_fixed':True,'coefficient_vectors_moved':True,'finite_object_action_not_finite_coefficient_action':True})
# The whole inverse CDF is not an affine raw branch, including negative/zero slopes.
Qp=PolynomialRing(QQ,['u','a','b']);u,a,b=Qp.gens();z=a*u+b
ff=10*z**3-15*z**4+6*z**5-u
assert ff.coefficient({u:5})==6*a**5
assert ff(a=0).degree(u)==1
put('inverse_branch_hostile',{'nonzero_slope_degree':5,'zero_slope_degree':1,'maximum_exact_quintic_matches_per_affine_branch':5,'encoded_or_limit_outputs_not_excluded':True})

from sage.all import *
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
import json,os,time
os.chdir(Path(__file__).resolve().parents[3]);D=Path(__file__).resolve().parent;start=time.time();R=PolynomialRing(QQ,'g');g=R.gen();K=R.fraction_field();basis=list(product(range(2),range(3)));zero=zero_vector(K,3);H=matrix(K,[[1,0],[0,-1]]);E=matrix(K,[[0,1],[0,0]]);F=matrix(K,[[0,0],[1,0]]);ms=[H,E,F];T=matrix(K,[[1,g],[0,1]]);P=matrix(K,[[1,0],[0,0]])
vec=lambda A:vector(K,[A[0,0],A[0,1],A[1,0]])
ad=lambda A:T*A*T.inverse()
pr=lambda A:A-A.trace()*P
diff=matrix(K,[vec(ad(A)-A) for A in ms]).T
l2={}
for x,y in product(basis,repeat=2):
 a,b=ms[x[1]],ms[y[1]]
 if x[0]==y[0]==0:v=a*b-b*a
 elif (x[0],y[0])==(0,1):v=pr(a*b-b*ad(a))
 elif (x[0],y[0])==(1,0):v=-pr(b*a-a*ad(b))
 else:v=zero_matrix(K,2)
 l2[x,y]=vec(v)
def canonical(xx):
 if any(xx.count((0,i))>1 for i in range(3)):return None,0
 sg=1
 for i in range(len(xx)):
  for j in range(i+1,len(xx)):
   if xx[i]>xx[j]:sg*=(-1)**(1+xx[i][0]*xx[j][0])
 return tuple(sorted(xx)),sg
ops={2:l2};canonical_ops={}
paths={3:('421','moment-full-homotopy-output-v1.json','skew_values'),4:('422','moment-arity4-output-v2.json','arity4_nonzero_values'),5:('423','moment-arity5-output-v1.json','arity5_nonzero_values'),6:('424','moment-arity6-output-v2.json','arity6_canonical_values'),7:('425','moment-arity7-output-v1.json','arity7_canonical_values')}
for n,(t,file,key)in paths.items():
 a=json.load(open('campaign-code/theory'+t+'/geometry/'+file));tab={}
 for row in a[key]:
  xx=tuple(zip(row['degrees'],row['basis_indices']));val=vector(K,list(map(K,row['value'][:3])));cc,sg=canonical(xx)
  if cc is not None:
   if cc in tab:assert tab[cc]==sg*val
   tab[cc]=sg*val
 canonical_ops[n]=tab

def op(n,xx):
 if any(deg not in [0,1] for deg,_ in xx):return zero
 if n==1:return diff.column(xx[0][1]) if xx[0][0]==0 else zero
 if n==2:return ops[2].get(tuple(xx),zero)
 cc,sg=canonical(tuple(xx));return sg*canonical_ops[n].get(cc,zero)if cc is not None else zero

def compose(xx,n):
 N=len(xx);m=N+1-n;ans=zero
 for inds in combinations(range(N),n):
  rest=[i for i in range(N)if i not in inds];perm=list(inds)+rest;sg=(-1)**(n*(m-1))
  for i in range(N):
   for j in range(i+1,N):
    if perm[i]>perm[j]:sg*=(-1)**(1+xx[perm[i]][0]*xx[perm[j]][0])
  inner=op(n,[xx[i]for i in inds]);ideg=sum(xx[i][0]for i in inds)+2-n
  for j,c in enumerate(inner):
   if c:ans+=sg*c*op(m,[(ideg,j)]+[xx[i]for i in rest])
 return ans
keys=[xx for xx in combinations_with_replacement(basis,7)if canonical(xx)[0]is not None];assert len(keys)==198
nonzero=0;changed=[]
for ix,xx in enumerate(keys):
 lower=sum((compose(xx,i)for i in range(2,7)),zero);top=compose(xx,1)+compose(xx,7);assert lower+top==0
 if lower:
  nonzero+=1
  if len(changed)<5:changed.append({'input':xx,'zero_l7_fails':list(map(str,lower))})
assert nonzero==56
# Retain explicit noncanonical ordered hostile examples and changed g specialization.
checks=[]
for xx in [tuple(reversed(keys[i]))for i in [4,38,79,137,180]]:
 assert sum((compose(xx,i)for i in range(1,8)),zero)==0;checks.append(xx)
for k in [3,7]:
 for v in canonical_ops[7].values():
  assert all(c.denominator()(g=k)!=0 for c in v)
result={'schema':'Theory425IndependentMomentArity7-v1','canonical_checks':198,'covered_ordered_inputs':6**7,'nonzero_obstructions':56,'noncanonical_ordered_checks':checks,'changed_g':[3,7],'zero_l7_controls':changed,'independence':'Rebuilt d,l2 from sl2 matrices and wrote separate all-arity unshuffle composition. Retained l3..l6 and proposed l7 are data inputs. No constructor or imported sign functions used.','guards':['Q(g)','original l1..l6 unchanged','no g=0 specialization','no integral/divided or cyclic/Floer authority'],'seconds':time.time()-start,'automatic_promotions':0}
(D/'independent-moment-output-v1.json').write_text(json.dumps(result,indent=2,default=str)+'\n');print('PASS independent 198 arity7 identities',time.time()-start,flush=True)

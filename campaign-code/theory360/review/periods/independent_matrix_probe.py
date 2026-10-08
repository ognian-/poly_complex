"""New44 cross-periods and complete84 basis reconstruction from frozen inputs."""
from sage.all import CyclotomicField, matrix, ZZ
from itertools import product
from fractions import Fraction
from math import factorial,prod
from pathlib import Path
import json
OUT=Path('campaign-code/theory360/review/periods')
K=CyclotomicField(3);z=K.gen();eta=-z*z;T=z-z*z
vertices=list(product(range(3),repeat=4));root=79;labels=[i for i in range(81) if i!=root]
base={(0,0,0,0):1,(0,0,1,1):-1,(0,1,1,1):-1,(0,1,2,2):1}
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
def gamma(n):
 q=Fraction(n,3)
 if q.denominator==1:return None if q<=0 else(K(factorial(q.numerator-1)),0,0)
 r=n%3;k=(n-r)//3;c=1
 if k>0:c=prod(K(r)/3+j for j in range(k))
 if k<0:c=1/prod(K(r)/3-j for j in range(1,-k+1))
 return(K(c),int(r==1),int(r==2))
def mul(*ms):
 c=K(1);u=v=0
 for m in ms:c*=m[0];u+=m[1];v+=m[2]
 return c,u,v
def J(n):
 if n%3:return mul((z**n-1,0,0),gamma(n))
 if n>0:return(K(0),0,0)
 k=-n//3;return(T*((-1)**k)/factorial(k),1,1)
def P(a,b):
 g=gamma(a+b)
 return(K(0),0,0) if g is None else mul((-1/g[0],-g[1],-g[2]),J(a),J(b))
def period(a,p,sh):
 b=[a[i]for i in p]
 return mul((-sign(p)*eta**sum(b[1:])*z**sum(b[i+1]*sh[i]for i in range(4))/81,0,0),P(b[1],sum(b[2:])),P(b[2],sum(b[3:])),P(b[3],b[4]))
def native(p,sh):
 cs={}
 for origin,c in base.items():
  q=(0,)+tuple(origin[i]+sh[i]+1 for i in range(4))
  t=[q[p.index(i)]for i in range(5)]
  v=tuple((t[i]-t[0]-1)%3 for i in range(1,5));cs[v]=cs.get(v,0)+sign(p)*c
 return [cs.get(vertices[i],0)-cs.get(vertices[root],0)for i in labels]+[0]*4
old=json.load(open(OUT/'first-snapshot/actual-full-period-matrix.json'))
oldnative=json.load(open(OUT/'first-snapshot/marked-family-matrix.json'))
sel=json.load(open(OUT/'first-snapshot/projective-permutation-probe.json'))['selected_new_independent_producers']
newcols=[native(tuple(s['permutation']),tuple(s['sheet']))for s in sel]
oldcols=[[c.get(str(i),0)for i in range(84)]for c in oldnative['columns']]
C=matrix(ZZ,oldcols+newcols).transpose()
assert C.rank()==84
specs=[];covered=set()
for I,h in old['old_forms']:
 a=[0]*5;k,ell=[i for i in range(5)if i not in I];placement=[k]+I+[ell]
 if h:a[k]=-h;a[ell]=h+3;covered.add(tuple(x%3 for x in a))
 specs.append((tuple(a),3*sign(placement)/T**3,(3,3),h!=0))
for pair,f in old['new_forms']:
 j,x,y=[i for i in range(5)if i not in pair];r,s=pair;placement=(j,x,r,s,y)
 a=[0]*5;a[j]=1 if f==1 else-1;a[x]=a[y]=f
 target=(4,1)if f==1 else(1,4)
 norm=eta*T**2 if f==1 else 3/eta*T**2
 specs.append((tuple(a),3*sign(placement)/norm,target,True));covered.add(tuple(x%3 for x in a))
assert len(covered)==40 and len(specs)==44
newblock=[]
for a,c,exps,active in specs:
 row=[]
 for s in sel:
  if not active:row.append(K(0));continue
  m=period(a,tuple(s['permutation']),tuple(s['sheet']))
  if m[0]:assert m[1:]==exps
  row.append(c*m[0])
 newblock.append(row)
A=matrix(K,newblock)
prior=matrix(K,44,120)
for e in old['entries']:prior[e['row'],e['column']]=sum(K(x)*z**i for i,x in enumerate(e['coefficients']))
P44=prior.augment(A)
assert P44.rank()==44 and not P44*C.right_kernel_matrix().transpose()
analytic=json.load(open(OUT/'independent-exact-receipt.json'))
missing=[r for r in analytic['rows']if tuple((3-sum(r['character']),)+tuple(r['character']))not in covered]
# Membership modulo3, since a0 may be negative.
missing=[r for r in analytic['rows']if tuple(x%3 for x in (3-sum(r['character']),)+tuple(r['character']))not in covered]
assert len(missing)==40
full=P44
support_counts={4:0,5:0};zero_old=0
for r in missing:
 a=(3-sum(r['character']),)+tuple(r['character'])
 support=sum(x%3!=0 for x in a);assert support>=4;support_counts[support]+=1
 norm=r['normalization'];scalar=K(norm['coefficient']);powers=(norm['Gamma1_power'],norm['Gamma2_power'])
 row=[]
 for c in oldcols:
  value=sum(K(c[j])*z**sum(a[i+1]*(vertices[v][i]+1)for i in range(4))for j,v in enumerate(labels))
  assert value==0;zero_old+=1;row.append(value)
 for s,c in zip(sel,newcols):
  m=period(a,tuple(s['permutation']),tuple(s['sheet']))
  if m[0]:assert m[1:]==powers
  value=m[0]/scalar
  expected=sum(K(c[j])*z**sum(a[i+1]*(vertices[v][i]+1)for i in range(4))for j,v in enumerate(labels))
  assert value==expected;row.append(value)
 full=full.stack(matrix(K,[row]))
assert full.rank()==84 and not full*C.right_kernel_matrix().transpose()
claimed=json.load(open(OUT/'second-snapshot/full84-actual-period-matrix.json'))
frozen=matrix(K,[[sum(K(x)*z**i for i,x in enumerate(e))for e in row]for row in claimed['matrix']])
assert full==frozen and C.transpose()==matrix(ZZ,claimed['native_columns'])
compat=json.load(open(OUT/'second-snapshot/inherited44-compatibility.json'))
claimednew=matrix(K,[[sum(K(x)*z**i for i,x in enumerate(e))for e in row]for row in compat['new_entries']])
assert A==claimednew
out={'schema':'Theory360IndependentCompleteMatrixReview-v1','automatic_promotions':0,'primary_constructor_imports':0,'inherited_old44_block_preserved':True,'new44_cross_entries_exact':1760,'new40_on_old120_zero_by_actual_normal_deck_invariance':zero_old,'new40_on_new40_direct_Gamma_entries':1600,'matrix_shape':list(map(int,full.dimensions())),'entry_comparisons':int(full.nrows()*full.ncols()),'rank':int(full.rank()),'native_rank':int(C.rank()),'native_relations_annihilated':int(C.ncols()-C.rank()),'projective_support_counts':support_counts,'identity_chart_insufficient':True,'full_integral_basis':False,'weight_or_deck_split':False,'no_standing_Hodge_gate_discharge':True}
(OUT/'independent-matrix-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

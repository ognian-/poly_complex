from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,sys
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;parts=[r['partition']for r in json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics']]
counts=[81,324,486,324]
def diff(k,f):
 if k==3:return []
 return [sum(c*f[a]for a,c in C.boundary(k+1,{j:1}).items())for j in range(counts[k+1])]
def cup(p,a,q,b):
 if p+q>3:return []
 return [sum(c*a[x]*b[y]for((u,x),(v,y)),c in C.cellular_diagonal(p+q,j).items()if u==p and v==q)for j in range(counts[p+q])]
def avg(k,a,groups):
 n=len(C.AXIS_SETS[k]);out=[Q(0)]*len(a)
 for g in groups:
  for axis in range(n):
   v=sum(a[n*i+axis]for i in g)/len(g)
   for i in g:out[n*i+axis]=v
 return out
sub=lambda a,b:[x-y for x,y in zip(a,b)];add=lambda a,b:[x+y for x,y in zip(a,b)]
rows=[]
for pi,groups in enumerate(parts):
 def split(k,a):
  e=avg(k,a,groups);return(e,sub(a,e))
 def total(a):return add(*a)
 def paird(k,a):return split(k+1,diff(k,total(a)))
 def paircup(p,a,q,b):return split(p+q,cup(p,total(a),q,total(b)))
 checks=[]
 for p in range(4):
  for q in range(4-p):
   a=[Q((i*7+3)%17-8)for i in range(counts[p])];b=[Q((i*11+5)%19-9)for i in range(counts[q])]
   pp=paircup(p,split(p,a),q,split(q,b));assert total(pp)==cup(p,a,q,b)
   if p+q<3:
    lhs=diff(p+q,total(pp));rhs=add(cup(p+1,diff(p,a),q,b),[(-1)**p*x for x in cup(p,a,q+1,diff(q,b))]);assert lhs==rhs
   coarse=cup(p,avg(p,a,groups),q,avg(q,b,groups));corr=sub(pp[0],coarse);checks.append({'degrees':[p,q],'coarse_cup_defect_nonzero_entries':sum(x!=0 for x in corr)})
 a=[Q((i*7+3)%17-8)for i in range(81)];cross=sub(diff(0,avg(0,a,groups)),avg(1,diff(0,a),groups));assert any(cross)
 rows.append({'partition_index':pi,'graded_product_checks':checks,'dE_minus_Ed_nonzero_entries':sum(x!=0 for x in cross),'dE_minus_Ed_first_witness':next([i,str(x)]for i,x in enumerate(cross)if x),'degree0_fine_differential_components':[list(map(str,a))for a in paird(0,split(0,a))]})
out={'schema':'Theory410ActualGradedResidualPairDGA-v1','rows':rows,'exact_carrier':'Actual integral cubical3skeleton C, then rational coefficient extension; no ambient4cells adjoined.','definition':'T_k(a)=(E_k a,(1-E_k)a), inverse sum, image im(E_k) directsum ker(E_k). D=T d T^-1; pair product=T(cup(T^-1pair,T^-1pair)). All0..3 AW cup degrees actually executed.','theorem':'T is an isomorphism of rational DGAs onto this retained-pair model by conjugation. D^2=0, associativity and gradedLeibniz follow from the actual cubical diagonal. E need not commute with d and is not multiplicative; all mixed and fine terms are retained.','integrality':'On integral C retain the lattice T(C_Z) in the rational pair space. It is canonically isomorphic to original C_Z; coordinate denominators divide original block sizes. Replacing it by independent integral coarse/fine coordinates changes the lattice and can lose the inherited quotient torsion.','remaining':'This written/exact transported DGA is not a native grammar action, not the original source fine-history law or physical state/clock, and does not supply geometric deRhamHodge40 marking.','automatic_promotions':0}
(D/'graded-cup-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual graded residualpair',len(rows)*10,'products')

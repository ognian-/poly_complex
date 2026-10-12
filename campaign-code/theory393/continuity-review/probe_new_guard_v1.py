from common_v1 import *
from fractions import Fraction
# A new auxiliary receiver, not replay of the actual gasket or primary execution credit.
def diag(a):return [[int(i==j)*a[i]for j in range(3)]for i in range(3)]
def mul(a,b):return [[sum(a[i][k]*b[k][j]for k in range(3))for j in range(3)]for i in range(3)]
def sub(a,b):return [[a[i][j]-b[i][j]for j in range(3)]for i in range(3)]
def rank(a):
 a=[[Fraction(x)for x in r]for r in a];i=0
 for j in range(3):
  p=next((p for p in range(i,3)if a[p][j]),None)
  if p is None:continue
  a[i],a[p]=a[p],a[i];v=a[i][j];a[i]=[x/v for x in a[i]]
  for k in range(3):
   if k!=i:v=a[k][j];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
  i+=1
 return i
d=[[0,1,0],[0,0,0],[0,0,0]];P=diag([1,1,1]);cycle=diag([1,0,0]);pair=diag([1,1,0]);harm=diag([0,0,1]);zero=diag([0,0,0]);comm=lambda a:sub(mul(a,d),mul(d,a))
assert mul(d,d)==zero and rank(comm(sub(P,cycle)))==1
assert comm(sub(P,pair))==zero and sub(P,pair)==harm and comm(sub(P,harm))==zero
r=save('new-singular-pair-producer-probe-v1.json',dict(schema='Theory393ProspectiveSingularPairGuard-v1',question='Can a complete reducing singular pair repair the one-cell DPP chain obstruction?',receiver='Auxiliary three-dimensional real complex d(e2)=e1,d(e1)=d(e3)=0; not the original gasket.',boundary=d,cycle_only_defect_rank=1,whole_pair_defect_rank=0,retained_harmonic_rank=1,decision='A reducing singular pair is a viable next producer guard. Actual gasket singular-pair conditional law, retained section, cup and prism maps remain required.',original_test_ordinal=72,parents=['retained-splitting-parallel-transfer','metric-attachment-response','search-prospective-cross-lineage'],proof=pin(OUT/'watched-producer-comparisons-v1.md'),authority='exact auxiliary guard investigation; advisory, no atlas admission',new_original_receiver_executions=0,primary_execution_credit=0,novel_training_family_claimed=False,automatic_promotions=0))
print(r)

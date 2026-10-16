"""Receiver-local changed-precision and quantum-support probes."""
from common_v1 import *
from fractions import Fraction
raw=read('campaign-code/theory425/geometry/high-precision-FV-output-v1.json');out=[];mod=3**60
def mm(a,b):return[[sum(x*y for x,y in zip(row,col))%mod for col in zip(*b)]for row in a]
def tr(a):return list(map(list,zip(*a)))
for row in raw['rows']:
 g=row['genus'];n=2*g;assert row['precision']>=60
 f=[[int(x)%mod for x in r]for r in row['F']];v=[[int(x)%mod for x in r]for r in row['V']]
 cup=[[(-2 if i<g else 2) if (i+g)%n==j else 0 for j in range(n)]for i in range(n)]
 pi=[[3*int(i==j)for j in range(n)]for i in range(n)]
 assert mm(f,v)==pi==mm(v,f)
 assert mm(mm(tr(f),cup),f)==[[3*x%mod for x in r]for r in cup]
 # Gaussian elimination over F3 to verify both target ranks independently.
 a=[[x%3 for x in r]for r in f];rank=0
 for j in range(n):
  piv=next((i for i in range(rank,n)if a[i][j]),None)
  if piv is None:continue
  a[rank],a[piv]=a[piv],a[rank];a[rank]=[(x*pow(a[rank][j],-1,3))%3 for x in a[rank]]
  for i in range(n):
   if i!=rank:
    c=a[i][j];a[i]=[(x-c*y)%3 for x,y in zip(a[i],a[rank])]
  rank+=1
 assert rank==g
 out.append(dict(genus=g,precision=60,F=f,V=v,cup=cup,rank_mod3=rank,smith_valuations=[0]*g+[1]*g,tail_proof_inherited_from_pinned_higher_precision=True))
put('joint-crystalline-precision60-v1.json',dict(schema='Theory425JointTargetFVProbe-v1',status='PASS',receiver='actual-A5-and-J7-Z3-FV',rows=out,source=pin('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'),guard='Two target curves in named integral Cech bases; source AS3 comparison remains absent. Reduction of certified higher precision, not a new general p-adic algorithm.',automatic_promotions=0))
# On a head E_ab with D eigenvalues 2,1: Lindblad(D) E_ab=-1/2 E_ab.
# For omitted dyadic tail sum 2^-k, sum_{k>n}=2^-n. An ancillary
# diag(1,0) remains on its fixed 1-dimensional support, no ambient faithfulness.
quantum=[]
for n in [1,2,4]:
 coefficient=Fraction(2*1,1)-Fraction(2**2+1**2,2)
 omitted=Fraction(1,2**n)*coefficient
 assert omitted== -Fraction(1,2**(n+1))
 quantum.append(dict(tail_depth=n,head_crossing=[2,1],omitted_tail_coefficient=str(omitted),ancilla_density=[[1,0],[0,0]],ancilla_support_rank=1,ambient_ancilla_faithful=False))
put('quantum-support-probe-v1.json',dict(schema='Theory425QuantumSupportProbe-v1',status='PASS',rows=quantum,source=pin('campaign-code/theory425/analytic/entropy-ac-output-v1.json'),all_state_AC_authority='Written proof separately independently reviewed, not inferred from finite examples.',automatic_promotions=0))
print('PASS joint target precision60 and nonfaithful conserved ancillary support')

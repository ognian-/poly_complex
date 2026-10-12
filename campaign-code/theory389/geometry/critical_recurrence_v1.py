from sage.all import *
from itertools import product
from pathlib import Path
import json
P=Path(__file__).parent;F=GF(4,'a');a=F.gen();els=list(F)
def code(v):return int(v.polynomial()[0])+2*int(v.polynomial()[1])
def recurrence(A,n):
 # f_n=a_(n/2)^2 if n even, plus sum_(2i+j=n) a_i² a_j.
 return (A[n//2]**2 if n%2==0 else F(0))+sum((A[i]**2*A[n-2*i]for i in range(1,(n-1)//2+1)),F(0))
rows=[]
for N in [7,8,9]:
 fibres={};examples={}
 for co in product(els,repeat=N-1):
  A=[F(0)]+list(co);v=tuple(code(recurrence(A,n))for n in range(N));fibres[v]=fibres.get(v,0)+1;examples.setdefault(v,[code(x)for x in A])
 hist={str(m):sum(v==m for v in fibres.values())for m in sorted(set(fibres.values()))}
 assert sum(int(m)*v for m,v in hist.items())==4**(N-1)
 rows.append({'nilpotence_order':N,'domain_size':4**(N-1),'image_size':len(fibres),'multiplicity_histogram':hist,'sample_nonzero_fibres':[{'forcing':list(k),'multiplicity':fibres[k],'one_nilpotent_solution':examples[k]}for k in sorted(fibres)[-3:]],'coeff1_forcing1_unsolvable':not any(k[1]==1 for k in fibres)})
# First higher equation explicitly retains Frobeniuscriticalbranch.
S=PolynomialRing(GF(2),'a1,a2,a3,a4,a5,a6,a7,a8');aa=[S(0)]+list(S.gens());forms={str(n):str((aa[n//2]**2 if n%2==0 else 0)+sum(aa[i]**2*aa[n-2*i]for i in range(1,(n-1)//2+1)))for n in range(2,9)}
out={'schema':'Theory389CriticalRecurrence-v1','automatic_promotions':0,'ring_family':'F4[e]/e^N','equation':'u²+u³=f, y=1+u','all_order_recurrence':'f_n=1_(2|n) a_(n/2)²+sum_(i,j>=1,2i+j=n) a_i² a_j','recursion_is_triangular_but_not_unit_derivative':True,'new_coefficients':forms,'complete_changed_nilpotence_orders':rows,'valuation_guard':'Foru nonzero ofvaluationr with2r<N, valuationf=2r, leadingcoef=a_r²; if2r>=N thenf=0. Odd leadingforcingvaluation impossible.','native_EML_exponential':'ForN>=3, any additive-to-unit group homomorphism withE(e)=1+e mod e² contradictsE(e)²=1 becausecoefe² is1. Highernilpotence doesnotrepair tangent-one obstruction.','Kummer_comparison':'Milnor3-primary coefficient hasinvertible3 overchar2 andetale mu3; this recurrence ischar2criticalFrobenius. No realizationidentifies them.'}
(P/'critical-recurrence-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(rows)

from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement
import json,gzip,sys,time
P=Path(__file__).parent;t=time.time();sys.path.insert(0,'campaign-code/theory385/geometry');import cm11_blocks_v1 as b
L=[b.form(M,0)for M in b.D];R=[b.form(M,10)for M in b.D];P12=[b.cross(0,1,k)for k in range(10)];P13=[b.cross(0,2,k)for k in range(10)];P23=[b.cross(1,2,k)for k in range(10)];w=b.wedge
forms=[];names=[]
for i,a in enumerate(L):
 for j,c in enumerate(R):
  for k,e in enumerate(P13):forms.append(w(w(a,c),e));names.append([['L1',i],['L2',j],['P13',k]])
for i,a in enumerate(L):
 for j,c in enumerate(P12):
  for k,e in enumerate(P23):forms.append(w(w(a,c),e));names.append([['L1',i],['P12',j],['P23',k]])
for i,j in combinations_with_replacement(range(10),2):
 for k,e in enumerate(P13):forms.append(w(w(P12[i],P12[j]),e));names.append([['P12',i],['P12',j],['P13',k]])
p=json.load(gzip.open('campaign-code/theory388/geometry/CM11-adjacent321-v1.json.gz'));labels=[I+tuple(10+j for j in J)+(20+k,)for I in combinations(range(10),3)for J in combinations(range(10),2)for k in range(10)];W=matrix(ZZ,p['integer_right_inverse']);ids=p['selected_rows'];mons=[labels[i]for i in ids]
best=None
for j in range(250,1300,13):
 v=vector(ZZ,[forms[j].get(I,0)for I in mons]);c=-W*v;c[j]+=1
 score=(len(c.nonzero_positions()),sum(abs(v)for v in c))
 if c and (best is None or score<best[0]):best=(score,j,c)
score,j,c=best;rel={}
for i,v in enumerate(c):
 if v:
  for I,a in forms[i].items():rel[I]=rel.get(I,0)+v*a
assert all(a==0 for a in rel.values())
# Multiply relation into sharednextoverlap degree(5,2,1),ordinaryproducts.
quart={}
for i,v in enumerate(c):
 if v:
  for I,a in w(L[2],forms[i]).items():quart[I]=quart.get(I,0)+v*a
assert all(a==0 for a in quart.values())
# Rewrite chosen pivot bothbefore andafterordinary multiplication, withsamecoefficients.
pivot=next(i for i,v in enumerate(c)if abs(v)==1);coeff=c[pivot];rhs={}
for i,v in enumerate(c):
 if v and i!=pivot:
  for I,a in w(L[2],forms[i]).items():rhs[I]=rhs.get(I,0)-coeff*v*a
rhs={I:a for I,a in rhs.items()if a};assert rhs==w(L[2],forms[pivot])
out={'schema':'Theory389CM11ActualDivisorRelation-v1','automatic_promotions':0,'carrier':'characteristic-zero CM11 actualintegraldivisorforms onA³, retainedunimodularH1marking','base_multidegree':[3,2,1],'shared_overlap_multidegree':[5,2,1],'relation_terms':[{'coefficient':int(v),'factors':names[i]}for i,v in enumerate(c)if v],'term_count':score[0],'l1_coefficient_norm':int(score[1]),'unit_rewrite_pivot':names[pivot],'multiply_by':['L1',2],'all54000_base_coordinates_zero':True,'all_quartic_overlap_coordinates_zero':True,'normalize_then_multiply_equals_multiply_then_normalize':True,'ordinary_repeated_products_no_factorial_division':True,'global_Groebner_presentation_or_all_overlap_confluence':False,'special_characteristic3_NS_comparison':'NewfullgeometricNSmarking exists separately; nointegralgoodreductioncomparison betweenitsrank25andthischaracteristiczeroNSrank5 isclaimed. Rankjumpalreadyguardsagainstidentification.','seconds':time.time()-t}
(P/'CM11-divisor-relation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS relation',score,'seconds',time.time()-t)

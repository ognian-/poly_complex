"""Bounded arithmetic checks for a source-based low-weight de Rham-Witt proof.
The universal-property and homogeneous-kernel argument is written separately;
these finite tests do not manufacture a faithful de Rham-Witt presentation.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=3;N=10
# Polynomial basic differentials at length2: a_j=[e]^(j-1)d[e] over Z9,
# b_j=dV(e^j), j prime to3, over F3. Their weights are j and j/3.
a=[{'j':j,'weight':str(Q(j)),'order_in_polynomial':9,'F_exponent':3*j-1,'quotient_relation_weight_floor':str(Q(N,3)),'below_floor':Q(j)<Q(N,3)}for j in[1,2,3]]
assert all(x['below_floor']for x in a)
# Every candidate relation among V(e^(3j-1)de)=3a_j is tested in independent low-weight summands.
rels=[]
for cs in product(range(3),repeat=3):
 value=tuple(3*c%9 for c in cs);zero=all(x==0 for x in value);assert zero==(cs==(0,0,0));rels.append({'coefficients':cs,'polynomial_low_weight_coordinates':value,'zero':zero})
# Direct source operation formulas retain the quotient-kernel boundary:
# [e]^r dV(e^j)=(j/(3r+j))dV(e^(3r+j)); if3∤j no denominator divisible3.
# V(e^j)*dV(e^k)= k*3*a_((j+k)/3) if3 |j+k, else0 at length2.
host=[]
for n in[7,10,13]:
 kills=[]
 for j in range(n,n+9):
  if j%3==0:continue
  for k in range(1,10):
   if k%3 and (j+k)%3==0:
    target=(j+k)//3;coef=3*k%9
    if target<=5 and coef:kills.append({'zero_function':f'V(e^{j})','multiplier':f'dV(e^{k})','target_a':target,'coefficient_mod9':coef})
 host.append({'truncation':n,'relation_floor':str(Q(n,3)),'explicit_relations':kills})
assert any(x['target_a']==3 for x in host[0]['explicit_relations'])
assert not any(x['target_a']<=3 for x in host[1]['explicit_relations'])
source=Path('campaign-code/theory402/integral-history/hesselholt-text-v1.txt');raw=source.read_bytes()
out={'schema':'Theory403ActualWittLowWeightDetector-v1','ring':'F3[e]/e10','source':{'path':str(source),'sha256':hashlib.sha256(raw).hexdigest(),'anchors':'Definition2.1, Lemma2.3, Section4 basic typesII/IV and productsIII-IV, Theorem4.6; Section5 restriction independence'},'actual_three_classes':[f'V(e^{3*j-1} de)=3a_{j}'for j in[1,2,3]],'low_weight_summands':a,'all27_relation_tests':rels,'changed_truncation_hostiles':host,'chosen_nine_lift_group':'(Z/9)^3 direct_sum (Z/3)^6','proof_authority':'Source polynomial decomposition plus written receiver-local quotient argument; finite arithmetic checks validate coefficients and a changed truncation hostile. Root independent mathematical review required.','strict_floor':'Only weight<10/3 is proved unaffected by the actual quotient kernel. No blanket injection of V is claimed.','ordinary_vs_derived':'Ordinary finite-length p-typical deRham-Witt; does not supply derived Witt, Nygaard or solid tower comparison.','automatic_promotions':0}
(D/'witt-low-weight-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS27exactrelations; changed e7 quotient kills3a3 whilee10lowweights survive')

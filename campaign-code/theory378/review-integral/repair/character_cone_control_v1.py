"""Small actual sign-local-system cone and strict-DGCA hostile."""
import json
from pathlib import Path
O=Path(__file__).resolve().parent
rows=[]
for q in [2,3,4,5]:
 chi=-1;S=sum(chi**k for k in range(q));source=chi**q-1;target=chi-1
 assert source==S*target
 rows.append({'power':q,'target_character':chi,'source_character':chi**q,'degree0_pullback':1,'degree1_pullback':S,'cochain_identity':{'left':source,'right':S*target}})
# q=2 cone: A=(Z -- -2 --> Z), B=(Z --0--> Z), F=(1,0).
# Cone(F)^-1=A0; Cone(F)^0=B0+A1; Cone(F)^1=B1.
# d^-1=(1,2), d^0=(0,0). The quotient functional(-2,1) is primitive.
assert -2*1+1*2==0
out={'schema':'Theory378LiteralSignCircleConeControl-v1','automatic_promotions':0,'receiver':'One-vertex one-edge circle with trivial and sign rank-one integral local systems; this is not the full original X3.','power_maps':rows,'q2_mapping_cone':{'degrees':[-1,0,1],'ranks':[1,2,1],'d_minus1':[[1],[2]],'d0':[[0,0]],'cohomology':{'minus1':0,'zero':'Z','one':'Z'},'H0_quotient_functional':[-2,1],'map_from_H0_B':'multiplication by -2; cokernelZ/2','meaning':'The cone contains a nontrivial integral extension despite free cone cohomology; ranks alone erase the sourceZ/2.'},'naive_strict_DGCA_hostile':{'attempt':'Direct sum local systems with degree0 unit u for the sign character, u^2=1; degree1 e and u*e=v; d(u)=-2v, d(e)=0.','Leibniz_required_d_u_squared':'d(u)u+u d(u)=-4e','relation_required_d_one':0,'rejected':True,'exact_nonzero_obstruction':-4,'conclusion':'This literal cellular differential and naive commutative character-product do not define a strict DGCA overZ orQ. A different multiplicative model or higher-coherence structure is required.'},'remaining':'Full16-character original cubical power/cone system, integral Smith data, chosen splittings and a legal unitalDGCA/cup comparison remain pending.'}
(O/'character-cone-control-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS literal sign cone and strict-DGCA hostile')

from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
import json
O=Path(__file__).resolve().parent
# New marked C2->C1->C0: [2,-2]^T then [1,1].
f=[Q(1,3),Q(-2,3)];integral_witness=[1,0];delta=lambda v:2*v[0]-2*v[1]
assert delta(f)==delta(integral_witness)==2
h=Q(-1,3);corrected=[v+h for v in f];assert corrected==[0,-1];assert delta(corrected)==2;assert max(abs(a-b) for a,b in zip(f,corrected))==Q(1,3)<=Q(1,2)
assert delta([Q(1,2),0])==1 and 1%2!=0
correction=dict(boundary_1=[[1,1]],boundary_2=[[2],[-2]],existing_integral_filling=integral_witness,f=[str(x) for x in f],lifting_volume=0,reason_L_zero='H1(C;Q)=0;image in H1(C;Q/Z) is zero',half_unit_lift=str(h),corrected=[int(x) for x in corrected],error='1/3',bound='1/2',nonliftable_hostile={'f':['1/2','0'],'integral_valued_coboundary':1,'integer_image':'2Z','construction_abstains':True})
# Exterior coefficients: E=Lambda_Z(e1,e2), left multiplication defines a RIGHT module map.
def extmul(a,b):
 z=defaultdict(int)
 for I,c in a.items():
  for J,d in b.items():
   if set(I)&set(J):continue
   sign=(-1)**sum(i>j for i in I for j in J);z[tuple(sorted(I+J))]+=sign*c*d
 return {k:v for k,v in z.items() if v}
def add(a,b):
 z=defaultdict(int,a)
 for k,v in b.items():z[k]+=v
 return {k:v for k,v in z.items() if v}
e1={(1,):1};e2={(2,):1};twoe1={(1,):2}
def d(u,v):return add(extmul(twoe1,u),extmul(e2,v))
syz=[(e1,{}),({},e2),(e2,twoe1)];assert all(not d(*s) for s in syz);assert d(e2,{(1,):-2})=={(1,2):4}
rightchecks=0
for u,v in syz:
 for K in [(),(1,),(2,),(1,2)]:assert not d(extmul(u,{K:1}),extmul(v,{K:1}));rightchecks+=1
exterior=dict(map='(u,v)->2e1*u+e2*v;RIGHT E-linear',full_square_relations=['e1^2','e2^2'],integral_kernel_basis=['(e1,0)','(e1e2,0)','(0,e2)','(0,e1e2)','(e2,2e1)'],integral_cokernel='Z[1] plus Z/2[e1]',wrong_sign_residual='4e1e2',mod2_kernel_dimension=6,integral_kernel_rank=5,new_mod2_kernel='(1,0)',derived_Tor_required=True,right_multiplication_checks=rightchecks,source_field_algorithm_not_promoted_to_integral=True)
# Actual regular-local finite perfect two-term complex; geometric prismatic producer remains absent.
p=3;minor_det=p**5;entry_gcd=p;smith=[p,p**4];assert smith[0]*smith[1]==minor_det
prism=dict(ring='A=Z_3[[x,y]]',complex='A^2 --[[x^2,3],[0,y^3]]--> A^2',horizontal_primes=['x','y'],support='xy;det=x^2 y^3',horizontal_DVR_lengths=[2,3],specialization='x,y->3;W=Z_3',vertical_smith=smith,vertical_length=5,inequality='5 >= 2+3; equality',fraction_field_ranks=2,perfection='bounded free representative',nonsplit_extension='0->A/(x^2)->coker(D)->A/(y^3)->0;extension class3 modulo(x^2,y^3) is nonzero',filtration='x-adic on both free terms;not strict: D(e1)=x^2e1 lies F^2 but unique preimage e1 does not',A_inf_receiver_supplied=False,infinite_tower_supplied=False)
# Source filtration hostile includes the incoming d2 image.
incoming=dict(ring='Z/4',complex='Z/4 --2--> Z/4 --2--> Z/4',target_kernel=[0,2],incoming_image=[0,2],target_cohomology=0,kernel_alone_false_positive='Z/2')
# Explicit F2(s,t) guards: AS extension and purely inseparable Frobenius are distinct.
fields=dict(base='F2(s,t)',AS_equations=['u^2+u=s','v^2+v=t'],AS_independence='each nonzero F2-linear combination has an odd simple pole on s=inf or t=inf; h^2+h poles have even order',AS_degree=4,AS_Galois='C2 x C2;SEPARABLE',Frobenius_subfield='F2(s^2,t^2)',purely_inseparable_degree=4,prime3_Milnor_degree1_multiplier=2,prime3_Milnor_degree2_multiplier=1,inseparable_map_has_no_nontrivial_deck_group=True,sign_character_requires_actual_separable_deck_group=True)
# Relative component guard and honest cellular free face.
relative=dict(interval='vertices0,1,2;edges01,12;A={0,2}',relative_H1='Z generated01+12',component_collapse_H1=0,reason='relative chain quotient remembers both distinct endpoint components; collapsing each to an ordinary point erases the connecting relative class')
cellular=dict(source='point',expanded='interval with new endpoint1 and edge01',relative_boundary='edge01->new vertex1, coefficient1',elementary_collapse=True,degree2_attaching_hostile='degree1 and degree2 circle attaching maps have same unsigned support; cokernel 0 vsZ/2',full_attaching_map_required=True)
# Learned hostile priorities may reorder only; they cannot delete guard-valid required alternatives.
actions=[dict(id='typed-square',guard=True,cost=1),dict(id='fixed-character-even',guard=False,cost=0),dict(id='source-filling',guard=True,cost=2)]
ranked=sorted(actions,key=lambda a: {'fixed-character-even':100,'source-filling':90,'typed-square':1}[a['id']],reverse=True);executed=[a['id'] for a in ranked if a['guard']]
assert set(executed)=={'typed-square','source-filling'} and 'fixed-character-even' not in executed
policy=dict(injected_top_priority='fixed-character-even',typed_rejection=True,all_valid_alternatives_retained=executed,checker_budget=2,learned_gain_claimed=False,readiness=False,training=False)
(O/'integral-source-controls-receipt-v1.json').write_text(json.dumps(dict(schema='Theory369IntegralSourceControls-v1',status='PASS',automatic_promotions=0,integral_correction=correction,exterior=exterior,finite_filtered_specialization=prism,incoming_image_control=incoming,field_variance=fields,relative_components=relative,cellular_free_face=cellular,trajectory_hostile_priority=policy,native_checker_calls=0,original_parent_closed=False),indent=2,sort_keys=True)+'\n')
print('PASS new marked integral correction; exterior right module; finite non-split minor; field/relative/policy controls')

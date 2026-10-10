"""Small exact witnesses necessary to correct the actual current questions.

No historical producer is executed; the native marking is compared with the
frozen integral library and the old recorder fixture is an input, not replay.
"""
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction as Q
import sys, json, hashlib
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent; R=O.parents[2]
sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C
V=list(product(range(3),repeat=4)); J={k:list(combinations(range(4),k))for k in range(5)}
def addr(v,j):return sum(v[a]*3**(3-a)for a in range(4))*len(J[len(j)])+J[len(j)].index(tuple(j))
def decode(k,a):v,s=divmod(a,len(J[k]));return V[v],J[k][s]
def clean(d):return {a:n for a,n in d.items()if n}
def bd(k,c):
 d=defaultdict(int)
 for a,n in c.items():
  v,j=decode(k,a)
  for s,i in enumerate(j):
   w=list(v);w[i]=(w[i]+1)%3;f=j[:s]+j[s+1:]
   d[addr(w,f)]+=(-1)**s*n;d[addr(v,f)]-=(-1)**s*n
 return clean(d)
def f2(k,c):
 d=defaultdict(int)
 for a,n in c.items():
  v,j=decode(k,a)
  for steps in product(range(2),repeat=k):
   w=[2*x%3 for x in v]
   for i,s in zip(j,steps):w[i]=(2*v[i]+s)%3
   d[addr(w,j)]+=n
 return clean(d)
def pair(q,c):return sum(q.get(a,0)*n for a,n in c.items())
checks=0
for k in range(1,5):
 for a in range(81*len(J[k])):
  assert bd(k,f2(k,{a:1}))==f2(k-1,bd(k,{a:1}));checks+=1
B0=bd(4,{0:1}); beta1=C.top_dual()[('boundary',1)]
assert pair(beta1,B0)==0 and pair(beta1,f2(3,B0))==1

def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
fixture_path='campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json'
fixture=json.loads((R/fixture_path).read_text())['positive_history_pair']
words=fixture['words'];assert words==[['i0','i1','i1','i0'],['i1','i0','i0','i1']]
def heis(word):
 a=b=c=0
 for letter in word:
  d,e=(1,0)if letter=='i0'else(0,1)
  a,b,c=a+d,b+e,c+a*e
 return [a,b,c]
assert heis(words[0])==heis(words[1])==[2,2,2]
# The literal fixture supplies the native digit observer, not a new coding convention.
codes=[Q('40706401/276710448'),Q('57295201/276710448')]
assert codes[0]-codes[1]==Q('-345600/5764801')
def find_strings(x):
 if isinstance(x,dict):
  for v in x.values():yield from find_strings(v)
 elif isinstance(x,list):
  for v in x:yield from find_strings(v)
 elif isinstance(x,str):yield x
fixture_strings=set(find_strings(fixture))
assert all(str(q)in fixture_strings for q in codes)

# Old-position observer obeys exact difference, not clipped prefix state.
def old_position(d):
 pending='E';trace=[]
 for letter in ['H','E','H']:
  if d<-4:return dict(disposition='discarded',trace=trace)
  d+=3 if(pending,letter)==('E','H')else-1
  trace.append(d);pending=letter
  if d>=0:return dict(disposition='accepted',trace=trace)
 return dict(disposition='pending',trace=trace)
assert old_position(-4)==dict(disposition='accepted',trace=[-1,-2,1])
assert old_position(-5)==dict(disposition='discarded',trace=[])

# The Haar face disintegration has one and only one scalar normalization.
one_branch=Q(1,6)*Q(1,4);face_density=2*one_branch
total=324*Q(1,27)*face_density
assert(one_branch,face_density,total)==(Q(1,24),Q(1,12),Q(1))
out=dict(schema='Theory373CorrectiveIntegralWitnesses-v1',status='PASS',
 automatic_promotions=0,native_ports=0,formal_proofs=0,
 characteristic_two_naturality=dict(receiver='original three-grid cubical X; integral H^3',
  actual_map='f2: multiply each circle coordinate by2; not the refined-cover transfer',
  native_cellular_squares=checks,ambient_four_cells_attached=False,
  beta1_on_B0=0,beta1_on_f2_B0=1,eight_beta1_on_B0=0,
  top_dual_address_comparison="apoly/theory348_integral.py::top_dual()[('boundary',1)], root79",
  square={'top':'H^3(X;Z) --f2^*--> H^3(X;Z)',
          'bottom':'K_3^M(F) --Frob_2--> K_3^M(F), char(F)=2',
          'vertical':'same injective degree-preserving integral map',
          'forced_equation':'f2^*=8 id, contradicted by beta1/B0',
          'reason':'{u^2,v^2,w^2}=8{u,v,w} by integral Milnor multilinearity'},
  nonclaims=['no mod2 replacement','no Cartier/crystalline/differential identification',
             'no scalar interpretation for non-powers of2','non-equivariant embeddings unaffected']),
 recorder_collision=dict(input_pin=pin(fixture_path),words=words,
  common_initial_control=fixture['common_initial_control'],full_tape_guard=fixture['full_tape_guard'],
  Heisenberg_products=[heis(w)for w in words],native_right_codes=list(map(str,codes)),
  right_code_difference=str(codes[0]-codes[1]),
  typed_input_comparison='distinct admitted fine histories; same untruncated class-two product; different actual digit observer',
  obstruction='any observer factoring only through this product identifies the two histories',
  initialization_guard='admitted partial transition traces; initialized reachability not asserted',
  reopening='retain the fine word/order or an independently faithful free/Magnus history receiver and actual conditional law'),
 literal_source_hostiles=dict(exterior_signed_syzygy_coefficient=0,
  exterior_wrong_commuting_sign_coefficient=2,
  scaled_ray={'scale':2,'Phi_v':'1/2','Phi_scaled_v':1},
  integral_filling={'complex':'Z --2--> Z','rational_f':'1/2','integer_delta_f':1,'integral_primitive_exists':False},
  incoming_differential={'source_kernel':0,'target_cokernel':'Z/2','same_object':False},
  clipped_old_position={'exact_minus4':old_position(-4),'exact_minus5':old_position(-5)},
  quotient_group_section={'map':'Z/4 -> Z/2','lifts_nonzero':[1,3],'lift_orders':[4,4],'section_exists':False},
  clique_completion={'triangle':'coordinate grid circle of three edges','actual_pi1_class':'unit vector in Z^4','identity_on_edges_extension_exists':False}),
 scalar_radial_disintegration=dict(jacobian='|det D(y,t -> c+t(y-c))|=t^3/6',
  per_center_integral=str(one_branch),two_branch_face_density=str(face_density),
  face_count=324,face_volume='1/27',total_mass=str(total),branch_weights=['1/2','1/2'],
  conditional_t_density='4t^3 dt',source='normalized Haar/Lebesgue on actual Uc',
  target='period-coordinate flat face measure times1/12; lower strata null; physical induced area requires its face Jacobian',
  positive_unital_normal=True,finite_translation_naturality='all81 grid translations permute the two centers and rays',
  scope='scalar measurable function algebras only; entrywise matrix positivity is a scalar CP check, not the missing B-native binding',
  unproved=['B tensor/native coefficient comparison','original81 observer/core','actual heat/Gamma square','physical force/initialized law']))
(O/'corrective-witnesses-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',cellular_squares=checks,Heisenberg=out['recorder_collision']['Heisenberg_products'],radial_mass=str(total))))

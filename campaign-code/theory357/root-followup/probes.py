from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json
import sympy as s
from theory357_cutoff_spectral import certificate
from theory357_primitive_cm import certificate as cm
from theory357_computation import compile_recorder,recorder_geometry,routing_schedule,dispatch_pack,dispatch_recorder_transition
R=Path(__file__).resolve().parents[3]
f=json.loads((R/'theory329-scroll-receiver.json').read_text())['integral_cubic'];xs=s.symbols('x0:6');pol=s.sympify(f.replace('^','**'),locals=dict(zip([str(x) for x in xs],xs)))
planes=[]
for kept in combinations(range(6),3):
 restricted=s.Poly(pol.subs({x:0 for i,x in enumerate(xs) if i not in kept}),*xs)
 planes.append(dict(kept=list(kept),contained=restricted.is_zero,nonzero_terms=len(restricted.terms())))
assert not any(p['contained'] for p in planes)
cut=certificate();assert cut['integer_mellin_values']['-1']=='1/17'
zero_rejected=False
try:certificate(a='0')
except ValueError:zero_rejected=True
assert zero_rejected
states=['enter','stop'];alphabet=['a','b'];table={('enter','a'):('stop','a',0),('enter','b'):('stop','b',0)}
m=compile_recorder(states,alphabet,table,start='enter',halt='stop',blank='a');g=recorder_geometry(m);route=routing_schedule(g);names=list(g['charts']);count=0
for b in g['branches']:
 point=tuple(a+(z-a)*F(2,7) for a,z in b['source']);enc=(dispatch_pack(point[0],names.index(b['rule'].state)),point[1]);target=dispatch_recorder_transition(g,enc)
 assert dispatch_recorder_transition(g,target,inverse=True)==enc;count+=1
# Standard ordered prism on a2-simplex; exact orientation cancellation.
v=[('b',i) for i in range(3)]+[('t',i) for i in range(3)]
def bd(chain):
 out={}
 for simplex,c in chain.items():
  for i in range(len(simplex)):
   face=simplex[:i]+simplex[i+1:];out[face]=out.get(face,0)+c*(-1)**i
 return {x:c for x,c in out.items() if c}
def add(*cs):
 out={}
 for c in cs:
  for x,a in c.items():out[x]=out.get(x,0)+a
 return {x:a for x,a in out.items() if a}
def prism(simplex):
 return {tuple([('b',i) for i in simplex[:j+1]]+[('t',i) for i in simplex[j:]]):(-1)**j for j in range(len(simplex))}
a=tuple(range(3));lhs=add(bd(prism(a)),*[{x:c*y for x,y in prism(face).items()} for face,c in bd({a:1}).items()]);rhs={tuple(('t',i) for i in a):1,tuple(('b',i) for i in a):-1};assert lhs==rhs
p=dict(schema='Theory357PostRegistrationRootProbes-v1',automatic_promotions=0,coordinate_plane_family=planes,coordinate_planes_found=0,plane_family_exhaustive_only='twenty coordinate projective planes, not Grassmannian planes',cutoff_actual_diffuse=cut,zero_gap_rejected=zero_rejected,primitive_cm=cm(),new_two_symbol_recorder=dict(branches=count,slots=route['slot_count'],retained_dispatch_roundtrips=count,radius=route['neighborhood_radius']),singular_prism_boundary_identity=lhs==rhs,original_poly_C4_added=False,coercive_markov_tail_example=dict(p='1/4',M='2',R='10000',upper_bound='1/5'),gale_target_degree_guard=dict(actual_source_dimension=2,actual_target_dimension=2,desired_cubic_dimension=4,map_to_cubic_supplied=False),integral_snc_cast=False,native_log_metric_adapter_supplied=False)
(R/'campaign-code/theory357/root-followup/exact-probes.json').write_text(json.dumps(p,indent=2,default=str)+'\n');print('PASS',count,route['slot_count'],'post-registration probes')

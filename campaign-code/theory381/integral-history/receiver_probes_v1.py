"""Fresh receiver and literal-source controls beyond the main constructions."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
import runpy,json
D=Path(__file__).resolve().parent
def mm(M,N):return[[sum(M[i][k]*N[k][j]for k in range(2))for j in range(2)]for i in range(2)]
def det(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def contact(M):return M[0][0]*M[1][0]%2==0 and M[0][1]*M[1][1]%2==0
def lift(M,z):
 A,B=M[0];C,E=M[1];a,b,c=z
 return(A*a+B*b,C*a+E*b,det(M)*c+Q(A*C*a*a+B*E*b*b,2)+B*C*a*b)
gl2=[[[a,b],[c,d]]for a,b,c,d in product(range(2),repeat=4)if(a*d-b*c)%2]
theta=[M for M in gl2 if contact(M)];assert len(gl2)==6 and len(theta)==2
Ms=[[[1,2],[2,5]],[[0,1],[-1,0]],[[3,2],[2,2]]];checks=0
for M,N,z in product(Ms,Ms,product(range(-2,3),repeat=3)):
 assert contact(M)and contact(N)and contact(mm(M,N))
 assert lift(mm(M,N),z)==lift(M,lift(N,z));assert all(x.denominator==1 if isinstance(x,Q)else True for x in lift(M,z));checks+=1
# New exact conditional source fibre; same event for every fine graph.
edges=list(combinations(range(6),2));blocks=[0,0,0,1,1,1];inside=[[e for e in edges if blocks[e[0]]==blocks[e[1]]==b]for b in[0,1]];cross=[e for e in edges if blocks[e[0]]!=blocks[e[1]]];law=Counter();examples={}
for e0,e1 in product(*inside):
 for cs in combinations(cross,4):
  es=[e0,e1]+list(cs);degrees=[[0,0]for _ in range(6)]
  for i,j in es:degrees[i][blocks[j]]+=1;degrees[j][blocks[i]]+=1
  nxt=tuple(0 if a>b else 1 if b>a else blocks[i]for i,(a,b)in enumerate(degrees));law[nxt]+=1;examples.setdefault(nxt,es)
assert sum(law.values())==1134 and len(law)>1
# Actual prime-to-characteristic reduced Artin-Schreier family, changed field13.
degrees=[14,15,16,17];lead=[max(d for a,d in zip(c,degrees)if a)for c in product(range(13),repeat=4)if any(c)];assert len(lead)==13**4-1 and all(d%13 for d in lead)
# Primitive module reduction must not silently erase presentation torsion.
ex=json.loads((D/'exterior-changed-output-v1.json').read_text());assert ex['module_torsion_invariants']==[3]*4
# New retained-lift obstruction at27; its residue1 at9 differs from old zero3.
upper=[h for h in range(27)if 9*h%27==9];chosen=[h for h in upper if h%9==2];assert upper and not chosen
out=dict(schema='Theory381ReceiverControls-v1',integral_contact_lift_composition=dict(mod2_GL2=gl2,marked_contact_subgroup=theta,index_in_GL2Z=3,matrices=Ms,exact_composition_checks=checks,canonical_formula='q_M=AC*a^2/2+BD*b^2/2+BC*a*b',closed_semigroup=True,property_T_receiver=False,original_Work2_group_identification=False),conditional_graph_fibre=dict(edge_counts=[1,1,4],fine_count=1134,law=[dict(next=list(k),count=v,denominator=1134)for k,v in sorted(law.items())],two_examples=[dict(edges=examples[k],next=list(k))for k in list(examples)[:2]],original_box_router=False),Artin_Schreier_F13=dict(reduced_degrees=degrees,nonzero_combinations=len(lead),cover_degree=13**4,derivative_of_Frobenius=0,prime_to13_observer_possible=True,original_coefficient_square=False),retained_Z27_lift=dict(complex_differential=9,map_scalar=9,upper_nullhomotopies=upper,requested_lower_residue_mod9=2,compatible_upper=chosen,lower_equation_zero_equals_zero=True),torsion_localization_guard=dict(integral_quotient_torsion=[3]*4,rational_quotient_torsion=[],saturated_syzygy_does_not_make_presentation_image_saturated=True),automatic_promotions=0)
(D/'receiver-probes-v1.json').write_text(json.dumps(out,indent=2));print('contact',checks,'graph',len(law),'AS',len(lead))

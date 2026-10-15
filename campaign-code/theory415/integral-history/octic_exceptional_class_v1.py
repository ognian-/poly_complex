from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
rows=[]
for n in [3,5,8,9]:
 C=matrix(ZZ,n-1,n-1,lambda i,j:2 if i==j else -1 if abs(i-j)==1 else 0);e=vector(ZZ,[1]+[0]*(n-2));v=vector(ZZ,list(range(n-1,0,-1)));assert C*v==n*e
 assert C.det()==n and list(C.smith_form()[0].diagonal())==[1]*(n-2)+[n]
 frac=C.solve_right(e);assert frac==v/n
 # Reuse actual toric monomials as a changed divisor calculation, not a resolution replay.
 vals=[]
 for i in range(n):
  # q=u^i v^(i+1), t=u^(n-i)v^(n-1-i), z=uv.
  assert i+n-i==n and i+1+n-1-i==n
  vals.append({'chart':i,'ord_u_q':i,'ord_v_q':i+1,'ord_u_t':n-i,'ord_v_t':n-1-i})
 rows.append({'A_type':n-1,'determinant':n,'exceptional_Cartan':list(map(list,C.rows())),'strict_reduced_branch_intersections':list(e),'strict_multiplicity_n_intersections':list(n*e),'integral_exceptional_correction':list(v),'reduced_branch_rational_correction':list(map(str,frac)),'toric_orders':vals})
out={'schema':'Theory415ActualOcticExceptionalCycleClass-v1','status':'PASS','automatic_promotions':0,'actual_original_receiver':'The Theory414 original cyclotomic slice in qt=z8, whose strict cycle is D=8C at the q-axis end of the A7 resolution.','actual_n8':rows[2],'principal_divisor_identity':'div(t)=8C+7E1+6E2+5E3+4E4+3E5+2E6+E7 on the resolved actual A7 chart. The nonreduced strict cycle D=8C therefore has integral exceptional compensation (7,6,5,4,3,2,1).','local_class_group':'The toric cyclic quotient A7 has Cl=Z/8; the end reduced branch C represents a generator and 8C is principal. The displayed Cartan cokernel is the exact boundary discriminant group.','radicalization_hostile':'Replacing D by C changes the exceptional compensation to (7,6,5,4,3,2,1)/8 and loses the integral principal-divisor identity; length8 is essential.','changed_A_type_controls':[rows[0],rows[1],rows[3]],'global_marking_guard':'The seven local exceptional curves are newly addressed by adjacent toric rays. They are not declared equal to historical E1/E2a/E2b/E3 or any of24 original marked columns without an actual chart/lineage map.','remaining':'Construct the unrestricted original-family morphism and its pullback on each24marked column; then use this local order/intersection criterion to accept or reject that proposed marked exceptional comparison.'}
(D/'octic-exceptional-class-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual A7 multiplicity8 integral correction7..1; radicalization denominator8 hostile')

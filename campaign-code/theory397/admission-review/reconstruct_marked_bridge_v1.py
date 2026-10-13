"""Independent marked comparison on the changed modular PF receiver."""
from pathlib import Path
from hashlib import sha256
import json,runpy
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory397';O=D/'admission-review'
z=runpy.run_path(str(O/'reconstruct_pf_quotient_v1.py'));q=z['q'];group=z['group'];adj=z['adj'];inv=z['inv'];mm=z['mm'];rank=z['rank'];pin=z['pin']
def tr(a):return list(map(list,zip(*a)))
def ex2(a):
 ij=[(0,1),(0,2),(1,2)]
 return [[(a[i][k]*a[j][l]-a[i][l]*a[j][k])%5 for k,l in ij]for i,j in ij]
p=D/'review-integral-root/review-addendum-v2.json';v=json.loads(p.read_bytes());bp=D/'root/sl2-bockstein-v1.json';b=json.loads(bp.read_bytes());K=b['Bockstein_in_cup_basis'];J=[[2,0,0],[0,0,1],[0,1,0]]
assert v['trace_pairing_matrix']==J
assert mm(J,q)==v['H1_quotient_matrix']
assert mm(tr(K),mm(J,q))==v['cup_Bockstein_quotient_matrix']
assert rank(J)==rank(K)==3
rows={tuple(r['g']):r for r in v['rows']};assert set(rows)==set(group)
for g in group:
 a=adj(g);left=tr(adj(inv(g)));cup=ex2(left)
 assert mm(J,a)==mm(left,J)
 assert mm(cup,tr(K))==mm(tr(K),left)
 assert rows[g]['adjoint']==a and rows[g]['H1_left_action']==left and rows[g]['cup_image_left_action']==cup
assert all(sum(row)%5==0 for row in q)
result={'schema':'Theory397AdmissionIndependentMarkedBridge-v1','status':'PASS','inputs':[pin(p),pin(bp),pin(O/'independent-pf-quotient-v1.json')],'actual_group_elements':120,'J':J,'nondegenerate_trace_pairing':True,'H1_quotient_exact':True,'cup_Bockstein_quotient_exact':True,'all120_marking_and_variance_identities':True,'unit_killed':True,'no_equivariant_section':'Inherited independent Jordan reconstruction applies under the two invertible target markings.','kernel_Jordan_reason':'Over R=F5[t]/t^5, a surjection R^24 onto R/(t^3) has a unit coefficient and changes basis to the first-coordinate quotient. Its kernel is R^23 plus (t^3)=J2. The96 zero-mapped trivial padding summands remain J1. Thus23J5+J2+96J1.','current_residuals':['Full SL2(F5) extension class beyond C5 restriction','Full22/31 cellular lift and nine other H2 directions','Integral, positive/state, filtration and operator-domain adapters'],'historical_residual_superseded':'The first independent PF quotient receipt predates this marked comparison; its pending arithmetic marking is now completed by the checked J and K^T J maps.','automatic_promotions':0}
f=O/'independent-marked-bridge-v1.json';b=(json.dumps(result,indent=2)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b);print(json.dumps(pin(f)))

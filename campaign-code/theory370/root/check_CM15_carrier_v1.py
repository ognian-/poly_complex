from pathlib import Path
import json,math,hashlib
R=Path(__file__).resolve().parents[3]
P={a for a in range(1,15) if math.gcd(a,15)==1};J3={5,10};J5={3,6,9,12}
assert len(P)==8 and len(J3)==2 and len(J5)==4 and P|J3|J5==set(range(1,15)) and not(P&J3 or P&J5 or J3&J5)
units=sorted(P)
rows=[]
for u in units:
 s={u*a%15 for a in (1,7,10,12)};dims=(len(s&P),len(s&J3),len(s&J5));assert dims==(2,1,1);rows.append(dict(u=u,support=sorted(s),factor_multidegree=list(dims)))
other={1,6,11,12};assert (len(other&P),len(other&J3),len(other&J5))==(2,0,2)
proof=R/'campaign-code/theory370/geometry/CM15-rational-descent-and-surface-separator-v1.md'
r=dict(status='PASS',full_Jacobian_genus=7,full_H1_rank=14,full_H4_coordinates=math.comb(14,4),primitive_factor_dimension=4,primitive_H1_rank=8,primitive_H4_coordinates=math.comb(8,4),rational_factor_labels=dict(X15=sorted(P),J3=sorted(J3),J5=sorted(J5)),trace_support_multidegrees=rows,other_orbit_multidegree=[2,0,2],projection_to_primitive_fourth_wedge='zero',primitive_integral_vector_not_primitive_factor=True,integral_product_decomposition_claimed=False,cycle_claimed=False,automatic_promotions=0,primary_proof=dict(path=str(proof.relative_to(R)),sha256=hashlib.sha256(proof.read_bytes()).hexdigest()))
p=R/'campaign-code/theory370/root/CM15-carrier-exact-receipt-v1.json';p.write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print({'status':'PASS','full_coordinates':1001,'primitive_coordinates':70,'multidegree':[2,1,1]})

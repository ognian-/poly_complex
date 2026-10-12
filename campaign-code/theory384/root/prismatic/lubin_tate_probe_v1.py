from sage.all import EllipticCurve,GF,QQ
from pathlib import Path
import json,sys
E=EllipticCurve(GF(3),[-1,0])
xy=E.multiplication_by_m(-3)
x,y=xy[0].parent().gens()
assert xy[0]==x**9 and xy[1]==y**9
F=EllipticCurve(QQ,[-1,0]).formal_group()
series=F.mult_by_n(-3,prec=18)
assert series[1]==-3 and series[9]%3==1
assert all(series[j]%3==0 for j in range(18) if j!=9)
out=dict(schema="ActualCMLubinTateProbe-v1",automatic_promotions=0,status="PASS",curve="y^2=x^3-x",prime=3,base="Q3(i), residue cardinality9",uniformizer="-3",points_over_F3=int(E.cardinality()),full_special_fibre_rational_map=[str(z)for z in xy],formal_series=str(series),linear_coefficient=str(series[1]),exact_mod3_map="[-3]=Frob3^2, hence in parameter t=-x/y the full series is t^9 modulo3",authority="Exact full rational-map and finite rational-series computations; Lubin-Tate Galois theorem is a separate source import, not a numeric inference.")
print(json.dumps(out,indent=2,sort_keys=True))

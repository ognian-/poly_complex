from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory433/geometry/cubic-regular-chart-output-v1.json'));A=PolynomialRing(QQ,8,'a');AF=A.fraction_field();N=matrix(AF,[[AF(s)for s in r]for r in old['basis_matrix']]);S=PolynomialRing(QQ,6,'x');mons=list(S.monomials_of_degree(2));p=[0,0,0,0,-QQ(1)/3,0,0,-1];rows=[]
for lab,pt in [('boundary',p),('boundary_changed_a0',[1,0,0,0,-QQ(1)/3,0,0,-1]),('boundary_changed_a1',[0,2,0,0,-QQ(1)/3,0,0,-1]),('interior_changed_a4',[0,0,0,0,QQ(2)/3,0,0,-1])]:
 try:NN=matrix(QQ,[[c.numerator()(*pt)/c.denominator()(*pt)for c in r]for r in N])
 except ZeroDivisionError:rows.append(dict(label=lab,status='outside_new_pivotopen'));continue
 eq=[sum(c*m for c,m in zip(r,mons))for r in NN];I=S.ideal(eq);hp=I.hilbert_polynomial();print(lab,hp,flush=True);rows.append(dict(label=lab,point=list(map(str,pt)),quadrics=list(map(str,eq)),hilbert_polynomial=str(hp),dimension=int(I.dimension()),groebner_degrees=[int(g.degree())for g in I.groebner_basis()],saturated=(I.saturation(S.ideal(S.gens()))[0]==I)))
out=dict(schema='Theory434CubicBoundarySchemeFibers-v1',rows=rows,remaining='FiberHilbertagreement alone doesnotproveflatnessoveralleightparameters; produceuniformresolutionorlocalGroebnerbasis onactualpivotopen, retainperiod/Hodgemarking.',automatic_promotions=0,seconds=time.time()-start)
(D/'cubic-boundary-scheme-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

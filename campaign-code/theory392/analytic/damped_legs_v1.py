from pathlib import Path
from sage.all import QQ, RealIntervalField,matrix
import json
P=Path(__file__).parent; R=RealIntervalField(160)
x=json.load(open('campaign-code/theory391/analytic/thorin-refine2-output-v1.json'))
v=[R(*map(QQ,r['original_L_2c']))for r in x['original_law_rows']]
# Literal independent time-five Thorin X,Y, g1=exp(-2X/3),g2=exp(-4Y/3).
G=matrix(R,[[v[1],v[0]*v[1]],[v[0]*v[1],v[2]]]);det=G.det();assert det.lower()>0
enc=lambda z:[str(z.lower().exact_rational()),str(z.upper().exact_rational())]
x={'receiver':'two independent copies X,Y of literal time-five Thorin law','observers':['exp(-2X/3)','exp(-4Y/3)'],'independent_streams':['X','Y'],'both_iterated_integrals':'L5(2/3)*L5(4/3), equality by bounded nonnegative Fubini','Gram':[[enc(v)for v in row]for row in G],'determinant':enc(det),'integrability':'All observers and products <=1; cutoff tail <=exp(-2R/3) per damped leg; inherited certified Laplace integral cutoffs retained','cutoff_R':30,'tail_per_leg_upper':'exp(-20)','shared_leg_hostile':'If Y=X, cross entry is L5(2), strictly greater than product because both observers strictly decrease and the law is nondegenerate; independence factorization then rejects','consumed_positive_Laplace_enclosures':'campaign-code/theory391/analytic/thorin-refine2-output-v1.json','physical_original_access_map':False,'native_composition':False,'automatic_promotions':0}
(P/'damped-legs-output-v1.json').write_text(json.dumps(x,indent=2)+'\n')
print(json.dumps({'positive_Gram':True,'determinant':enc(det)}))

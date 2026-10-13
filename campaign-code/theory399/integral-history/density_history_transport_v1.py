from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'t');t=R.gen();F=10*t**3-15*t**4+6*t**5;G=3*t**2-2*t**3;H=t
assert F(0)==G(0)==0 and F(1)==G(1)==1 and F.derivative()==30*t**2*(1-t)**2 and G.derivative()==6*t*(1-t)
p=QQ(4)/9;naive=F(p)*(1-p);correct=p*(1-p);q=9*F-4;fac=q.factor();K=NumberField(q,'a');group=pari(q).polgalois()[0];roots=q.roots(AA,multiplicities=False);r=next(x for x in roots if 0<x<1)
# Rational isolating interval is exact and monotonicity certifies uniqueness.
lo=QQ(0);hi=QQ(1)
for k in range(40):
 mid=(lo+hi)/2
 if q(mid)<0:lo=mid
 else:hi=mid
assert q(lo)<0<q(hi)
# The exact inverse-CDF square restores the declared biased initialized law on same geometric density.
out={'schema':'Theory399DensityHistoryTransport-v1','source_density':'N3 partial-correlation density proportional(1-a1²)^2(1-a2²), normalizer128/45, under a_i=2t_i-1','normalized_unitcube_density':'30*t1²*(1-t1)² *6*t2*(1-t2), t3 uniform','CDF_transport':[str(F),str(G),'t3'],'Jacobian_identity':'d(F(t1),G(t2),t3)=normalized_density dt1dt2dt3','naive_same_threshold_event_mass':str(naive),'original_initialized_event_mass':str(correct),'changed_correct_event':'F(t1)<=4/9 and t3>4/9 has exact mass20/81; source inverse threshold is the unique real root in(0,1) of54t5-135t4+90t3-4.','irreducible_threshold_polynomial':str(q),'factor_degrees':[int(f.degree())for f,e in fac],'Galois_group_order':int(group),'threshold_isolating_interval':[str(lo),str(hi)],'affine_preimage_obstruction':'The exact corrected boundary is an irreducible quintic algebraic number, so a compiler restricted to rational affine inequalities cannot encode this same threshold by a finite rational affine endpoint. An algebraic-branch or computable-real constraint type is required.','EML_guard':'Galois order120 excludes radical formulas for this irreducible quintic; it does not prove nondefinability by arbitrary exp/log or EML inverses. The finite interval observer gives one allowed external algebraic-real name; no generating classification follows.','history_guard':'This is an explicit law-preserving initial-coordinate map for the declared product density. It supplies no prescribed physical force, instruction-time clock, geometric full-tail routing or allowed native inverse primitive.','automatic_promotions':0}
(D/'density-history-law-transport-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('original20/81 restored;naive',naive,'threshold irreducibledegree5 Galois',group)

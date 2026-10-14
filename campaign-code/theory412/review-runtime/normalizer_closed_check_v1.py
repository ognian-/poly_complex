"""Independent a=1 closed survival transform, without producer import."""
from sage.all import RealBallField,QQ
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(256)
x=json.loads((D/'normalizer-a1-output-v1.json').read_text());u=QQ(x['request']['u']);need=lambda c:None if c else (_ for _ in()).throw(AssertionError())
# The selected normalizer is E[1-Q(a,T)]. At a=1, Q(1,T)=exp(-T),
# hence Z=1-L_u(1). The opposite event T<=Gamma_1 instead has probability L_u(1).
z=R(QQ(3)/4).sqrt();psi=z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-R.pi()/2)
closed=1-(-u*psi).exp();reported=R(x['value_ball']);need(reported.overlaps(closed));need(reported.rad()<QQ(x['request']['absolute_error']))
out=dict(schema='Theory412IndependentNormalizerClosedCheck-v1',status='PASS',automatic_promotions=0,u=str(u),a='1',reported=str(reported),closed=str(closed),overlap=True,primary_implementation_imported=False,identity='For a=1, Gamma survival exp(-t) gives Z=1-L_u(1); evaluation uses the independently written real special-function formula.',scope='One independent changed-parameter identity checks normalization/sign; it does not replace the generic contour proof or produce a global TV bound.')
(D/'normalizer-closed-check-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent a=1 closed identity')

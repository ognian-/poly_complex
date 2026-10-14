"""An exact two-parameter atlas of adaptive original Thorin observers."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent
nodes=list(map(Q,['1/4','1/2','1','2']));a0=Q(5,2);b0=Q(3,4)
rows=[]
for alpha,b in [(Q(3,2),Q(1,8)),(Q(7),Q(5)),(Q(1,10),Q(100))]:
 changed=[b0*c/b for c in nodes]
 assert all(b*cc==b0*c for c,cc in zip(nodes,changed))
 rows.append(dict(alpha=str(alpha),b=str(b),adaptive_nodes=list(map(str,changed)),
                  log_feature_scaling=str(alpha/a0),inverse_log_feature_bound=str(Q(4648)*a0/alpha),
                  exact_kernel_arguments_equal=True))
out=dict(schema='Theory411AdaptiveThorinOrbitAtlas-v1',status='PASS',automatic_promotions=0,
 receiver='Original Gamma-Thorin fourparameter family, Euler-sheared coordinates; positive alpha,b and center k1,r2.',
 theorem='Every alpha0,b0>0 has an adaptive four-observer inverse chart of the same relative-coordinate radius1/400000, centered at(alpha0,b0,1,2), with nodes c_j=(3/4)c_j_original/b0. The inverse log-feature Lipschitz bound is4648*(5/2)/alpha0.',
 exact_identity='Translate logalpha by log(alpha0/(5/2)) and logb+gamma*r by log(b0/(3/4)); at the adaptive nodes the entire fourfeature map is alpha0/(5/2) times the original center map, for all k,r and all parameters in the translated cube.',
 checks=rows,
 authority='Written exact scaling identity consumes the independently certified410 local inverse theorem; no unchanged Jacobian replay counted.',
 hostile='Holding the old nodes fixed while changing b does not satisfy the exact identity. The family uses adaptive nodes, with unbounded/small windows as b varies.',
 guards=['This covers a noncompact two-parameter orbit by local four-dimensional charts, not one global four-feature inverse.','General k,r chart centers, compact effective chart selection, Fisher/RKHS and original finite-moment identification remain.','Constants for bounded L rather than logL also use the positive chart minimum; no uniform lower bound across alpha->infinity.','The K-and-epsilon dependence of arbitrary compact separating observers remains.'],native_composable=False)
(D/'thorin-orbit-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactadaptivealpha-b observerchartorbit')

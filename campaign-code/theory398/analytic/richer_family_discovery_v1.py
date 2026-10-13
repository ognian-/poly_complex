from pathlib import Path
import numpy as np,json,math
from scipy.optimize import least_squares
from scipy.special import gamma
from fractions import Fraction as F
D=Path(__file__).parent
m=[float(F(x))for x in json.load(open(D/'moment-probe-output-v1.json'))['moments']]
a=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'))
p=[sum(float(F(x))for x in row['interval'])/2 for row in a['rows']]
T=2/math.sqrt(math.pi)*math.exp(5*(np.euler_gamma+math.log(.75)/2));qs=np.array([0,1,2,3,4,5,-2.5,-1.5,-.5]);targets=np.array(m[:6]+[T,3*T*p[0],T*p[1]])
# Five positive nodes, ten unknowns; fix last node25 to make9 square.
def unpack(v):return np.exp(np.r_[v[:4],math.log(25)]),np.exp(v[4:])
def fun(v):z,w=unpack(v);return (np.dot(z[:,None]**qs,w)if False else np.sum(w[:,None]*z[:,None]**qs,axis=0))/targets-1
best=None
for seed in range(14):
 rng=np.random.default_rng(seed);z=np.array([.08,.23,.8,4.]);w=np.array([.003,.2,.74,.057,.00001]);v=np.log(np.r_[z,w])+rng.normal(0,.35,9)
 r=least_squares(fun,v,max_nfev=2500,ftol=1e-13,xtol=1e-13,gtol=1e-13,bounds=(-30,12))
 err=np.max(np.abs(fun(r.x)))
 if best is None or err<best[0]:best=(err,r.x)
 if err<1e-10:break
err,v=best;z,w=unpack(v)
out={'schema':'Theory398RicherPositiveDiscovery-v1','numerical_only':True,'residual_max':float(err),'inverse_scales':z.tolist(),'tilted_weights':w.tolist(),'targets':targets.tolist(),'p1_p2':p,'log_unknowns':v.tolist(),'source_regular_intervals':'corrected-regular-moment-output-v2','equations':'six right residues + probability normalization + p1+p2','fixed_inverse_scale':25,'automatic_promotions':0}
(D/'richer-family-discovery-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

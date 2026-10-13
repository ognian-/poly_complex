import numpy as np,json,math
from scipy.optimize import least_squares
from pathlib import Path
D=Path(__file__).parent
old=json.load(open('campaign-code/theory393/analytic/thorin-output-v1.json'))
from fractions import Fraction as F
p=sum(float(F(x)) for x in old['original_regular_moment'])/2
T=2/math.sqrt(math.pi)*math.exp(5*(0.5772156649015329+math.log(.75)/2))
m=[8/9,272/189,23680/5103,14279168/505197]
qs=[1,2,3,4,-2.5,-1.5];targets=np.array(m+[T,3*T*p])
rng=np.random.default_rng(397)
rows=[]
for zz in [8,12,20,40,100]:
 def fn(v):
  z=np.r_[np.exp(v[:3]),zz];w=np.exp(np.r_[v[3:],0]);w/=sum(w)
  return (np.array([sum(w*z**q) for q in qs])-targets)/targets
 best=None
 for k in range(5):
  v=np.r_[np.log([.15,.7,3])+rng.normal(0,.2,3),[-1,1,-2]+rng.normal(0,.2,3)]
  o=least_squares(fn,v,max_nfev=1000)
  if best is None or np.linalg.norm(o.fun)<best[0]:best=(float(np.linalg.norm(o.fun)),o.x)
 err,v=best;z=list(np.r_[np.exp(v[:3]),zz]);w=np.exp(np.r_[v[3:],0]);w/=sum(w)
 rows.append(dict(z4=zz,error=err,z=z,w=list(w)))
(D/'prospective-law-output-v1.json').write_text(json.dumps(dict(authority='numerical proposal only',rows=rows),indent=2)+'\n')
print(rows)

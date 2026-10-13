"""Prospective eighth-residue/four-observer positive branch search."""
from pathlib import Path
from fractions import Fraction as F
import json,math,numpy as np
from scipy.optimize import least_squares
D=Path(__file__).parent
m=[float(F(x))for x in json.load(open('campaign-code/theory398/analytic/moment-probe-output-v1.json'))['moments']]
mid=lambda x:sum(float(F(t))for t in x)/2
half=mid(json.load(open('campaign-code/theory399/analytic/half-mellin-output-v1.json'))['interval'])
three=mid(json.load(open(D/'three-half-mellin-output-v1.json'))['interval'])
old=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'));p1,p2=[mid(x['interval'])for x in old['rows']]
T=2/math.sqrt(math.pi)*math.exp(5*(np.euler_gamma+math.log(.75)/2))
qs=np.r_[np.arange(8),[-2.5,-2,-1.5,-1,-.5]];tar=np.r_[m[:8],[T,3*math.pi*T*half/4,3*T*p1,3*math.pi*T*three/4,T*p2]]
history=[];best=None
for fixed in [60,120,240]:
 def unpack(v):return np.exp(np.r_[v[:6],np.log(fixed)]),np.exp(v[6:])
 def fun(v):
  z,w=unpack(v);return np.sum(w[:,None]*z[:,None]**qs,axis=0)/tar-1
 for seed in range(8):
  rng=np.random.default_rng(seed);v=np.log(np.r_[[.03,.1,.32,1.1,4,16],[.00005,.013,.3,.6,.08,.001,1e-10]])+rng.normal(0,.3,13)
  r=least_squares(fun,v,max_nfev=2500,ftol=1e-13,xtol=1e-13,gtol=1e-13,bounds=(-65,16));err=float(max(abs(r.fun)));history.append({'fixed':fixed,'seed':seed,'residual':err,'nfev':r.nfev})
  z,w=unpack(r.x)
  if best is None or err<best['residual']:
   ix=np.argsort(z);best={'residual':err,'inverse_scales':z[ix].tolist(),'tilted_weights':w[ix].tolist(),'fixed':fixed,'ninth_prediction':float(sum(w*z**8)),'ninth_target':m[8]}
  if err<1e-10:break
 if err<1e-10:break
out={'schema':'Theory400SevenScaleProposal-v1','targets':tar.tolist(),'exponents':qs.tolist(),'attempts':history,'best':best,'numerical_only':True,'automatic_promotions':0}
(D/'seven-scale-discovery-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(best)

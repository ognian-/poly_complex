"""Prospective numerical proposal, no authority from residual minimization."""
from pathlib import Path
from fractions import Fraction as F
import json,math,numpy as np
from scipy.optimize import least_squares
D=Path(__file__).parent
m=[float(F(x))for x in json.load(open('campaign-code/theory398/analytic/moment-probe-output-v1.json'))['moments']]
old=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'))
pp=[sum(float(F(x))for x in row['interval'])/2 for row in old['rows']]
half=sum(float(F(x))for x in json.load(open(D/'half-mellin-output-v1.json'))['interval'])/2
T=2/math.sqrt(math.pi)*math.exp(5*(np.euler_gamma+math.log(.75)/2))
qs=np.array([0,1,2,3,4,5,6,-2.5,-2,-1.5,-.5]);targets=np.array(m[:7]+[T,3*math.pi*T*half/4,3*T*pp[0],T*pp[1]])
def unpack(v):return np.exp(np.r_[v[:5],math.log(30)]),np.exp(v[5:])
def fun(v):
 z,w=unpack(v);return np.sum(w[:,None]*z[:,None]**qs,axis=0)/targets-1
best=None;history=[]
for seed in range(40):
 rng=np.random.default_rng(seed);z=[.06,.18,.6,2.4,12];w=[.003,.10,.65,.23,.017,1e-8]
 v=np.log(np.r_[z,w])+rng.normal(0,.45,11)
 r=least_squares(fun,v,max_nfev=3500,ftol=5e-14,xtol=5e-14,gtol=5e-14,bounds=(-50,15))
 err=float(max(abs(fun(r.x))));history.append({'seed':seed,'max_residual':err,'nfev':r.nfev})
 if best is None or err<best[0]:best=(err,r.x)
 if err<1e-10:break
err,v=best;z,w=unpack(v);order=np.argsort(z);z=z[order];w=w[order]
out={'schema':'Theory399SixScaleProposal-v1','inverse_scales':z.tolist(),'tilted_weights':w.tolist(),'regular_targets':{'half':half,'p1':pp[0],'p2':pp[1]},'targets':targets.tolist(),'residual_max':err,'attempts':history,'seventh_residue_target':m[6],'eighth_prediction':float(sum(w*z**7)),'eighth_target':m[7],'fixed_last_node':30,'numerical_only':True,'automatic_promotions':0}
(D/'six-scale-discovery-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

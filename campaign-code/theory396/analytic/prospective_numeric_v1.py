from pathlib import Path
import numpy as np,json,math
from scipy.optimize import least_squares
from fractions import Fraction
D=Path(__file__).parent
# Three positive atoms, three ordinary moments, normalization and one regular Mellin point.
m1=8/9;m2=272/189;m3=23680/5103
T=2/math.sqrt(math.pi)*math.exp(5*(np.euler_gamma+.5*math.log(.75)))
target=.097
# Root's original p1 interval is broad: this is discovery only, no law certificate.
def calc(v):
 z=np.exp(v[:3]);w=np.exp(np.r_[v[3:],0]);w=w/w.sum()
 f=np.array([w@z/m1-1,w@z**2/m2-1,w@z**3/m3-1,w@z**(-2.5)/T-1,(w@z**(-1.5))/(3*T*target)-1])
 return f,z,w
rows=[]
for z0 in [[.2,1,4],[.1,.6,8],[.3,1.5,5],[.05,.9,20]]:
 o=least_squares(lambda v:calc(v)[0],np.r_[np.log(z0),0,0],max_nfev=2000)
 f,z,w=calc(o.x);rows.append({'z':z.tolist(),'w':w.tolist(),'residual':f.tolist(),'norm':float(np.linalg.norm(f))})
(D/'prospective-numeric-v1.json').write_text(json.dumps({'positive_three_scale_discovery':rows,'target_p1_exploratory':target,'authority':'numerical-discovery-only'},indent=2)+'\n');print(rows)

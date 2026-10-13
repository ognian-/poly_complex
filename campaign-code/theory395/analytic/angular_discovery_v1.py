"""Prospective numerical candidates, explicitly not certificates."""
import numpy as np,json
from scipy.optimize import minimize,root
from pathlib import Path
D=Path(__file__).parent;sig=np.diag([1/18,1/9,1/6]);ls=np.log(np.diag(sig));Hs=[]
for i,j in [(0,1),(0,2),(1,2)]:
 H=np.zeros((3,3));H[i,j]=H[j,i]=1;Hs.append(H)
def calc(x):
 V=sum(t*H for t,H in zip(x,Hs));A=sig+V;ev,U=np.linalg.eigh(A)
 if min(ev)<=0:return 1e6+np.linalg.norm(x)*1e3,np.ones(3)*1e3
 L=U@np.diag(np.log(ev))@U.T-np.diag(ls);Ent=np.trace(A@L);I=np.trace(V@L)
 if Ent<1e-14:return 2.,np.zeros(3)
 divided=np.array([[1/ev[i]if i==j else(np.log(ev[i])-np.log(ev[j]))/(ev[i]-ev[j])for j in range(3)]for i in range(3)])
 G=[]
 for H in Hs:
  DL=U@(divided*(U.T@H@U))@U.T;dD=np.trace(H@L);dI=dD+np.trace(V@DL);G.append((dI*Ent-I*dD)/Ent**2)
 return I/Ent,np.array(G)
rows=[]
for t in [.015,.018,.02]:
 x=t*np.array([1,1.3,1.125]);r=minimize(lambda a:calc(a),x,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':1000});rows.append({'start':x.tolist(),'x':r.x.tolist(),'ratio':r.fun,'grad':r.jac.tolist(),'success':bool(r.success)})
(D/'angular-discovery-v1.json').write_text(json.dumps({'status':'numerical-candidates-only','rows':rows},indent=2)+'\n');print(rows)

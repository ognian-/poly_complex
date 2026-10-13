"""Bounded actual nine-variable coupled entropy stationary search; numerical proposals only."""
from pathlib import Path
import json,numpy as np
from scipy.optimize import minimize
D=Path(__file__).parent;q=.4;lam=1.7;pairs=[(0,1),(0,2),(1,2)]
# Parameter p_i determines all original diagonal populations; six real couplings remain independent.
def data(v):
 ps=1/(1+np.exp(-np.clip(v[:3],-40,40)));cs=np.tanh(v[3:]).reshape(2,3)
 blocks=[]
 for r in range(2):
  p=ps if r==0 else 1-ps;row=[];used=set()
  for k,(i,j) in enumerate(pairs):
   aa=9*i+j;bb=9*j+i;used|={aa,bb};off=cs[r,k]*np.sqrt(p[i]*p[j])/27
   row.append(([(aa,bb)],np.array([[p[j],27*off],[27*off,p[i]]])/27))
  for ix in range(27):
   if ix not in used:row.append(([(ix,)],np.array([[p[ix%3]/27]])))
  blocks.append(row)
 return ps,cs,blocks
def evalv(v):
 ps,cs,blocks=data(v);E=0.;I=0.;mine=1.
 for r in range(2):
  ref=q if r==0 else 1-q
  for k,(_,A)in enumerate(blocks[r]):
   es,U=np.linalg.eigh(A);mine=min(mine,min(es))
   if min(es)<=1e-14:return 1e6,None
   log=(U*np.log(es/ref*27))@U.T;G=lam*(A-np.diag(np.diag(A)))+A-ref*(blocks[0][k][1]+blocks[1][k][1]);E+=np.trace(A@log);I+=np.trace(G@log)
 npt=[]
 for r in range(2):
  p=ps if r==0 else 1-ps;pt=np.diag(p/27)
  for k,(i,j)in enumerate(pairs):pt[i,j]=pt[j,i]=cs[r,k]*np.sqrt(p[i]*p[j])/27
  npt.append(float(min(np.linalg.eigvalsh(pt))))
 return (I/E if E>1e-12 else 1e6),{'entropy':float(E),'production':float(I),'positive_floor':float(mine),'partial_transpose_minima':npt,'populations':ps.tolist(),'couplings':cs.tolist()}
rows=[]
for seed in range(8):
 rng=np.random.default_rng(seed);v=np.r_[np.log(np.array([.3,.4,.5])/(1-np.array([.3,.4,.5]))),np.arctanh([-.6,-.7,-.8,-.6,-.7,-.8])]+rng.normal(0,.15,9)
 r=minimize(lambda x:evalv(x)[0],v,method='BFGS',options={'maxiter':600,'gtol':2e-7});val,aux=evalv(r.x)
 if aux is not None:rows.append({'seed':seed,'objective':float(val),'reported_success':bool(r.success),'gradient_max':float(max(abs(r.jac))),'iterations':int(r.nit),'parameters':r.x.tolist(),'receiver':aux,'NPT':min(aux['partial_transpose_minima'])<0})
out={'schema':'Theory400ActualCoupledStationarySearch-v1','tests':[45,9],'budget':{'starts':8,'max_iterations':600,'method':'BFGS realninecoordinates withlogisticpositivepopulationsandtanhspectralcouplingguards'},'rows':rows,'numerical_only':True,'no_critical_point_claimed':True,'retained_reference':'q2/5, pinchingrate17/10, same54sourcecoordinatesand27dimensionalfixedalgebra','interpretation':'FindingPPT ornearzeroentropy exits doesnot solve originalNPTcriticalpoint problem. Finite searchfailure isbounded tothisparameterizationandbudget. Originalangulartransport andallpositiveNPTstationarybranches remainopen.','automatic_promotions':0}
(D/'coupled-search-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(x['objective'],x['gradient_max'],x['NPT'])for x in rows])

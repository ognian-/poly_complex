from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).parent;A=D.parent/'analytic';R=RealIntervalField(240);old=json.loads((A/'coupled-stationary-output-v1.json').read_text());p=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5];dv=[-1,1,0];q=QQ(2)/5
# Reconstruct full27x27 states, then exact invariant 2x2 logarithms and derivatives;
# no author eigenprojection/divided-difference routine is imported.
def matrices(t):
 states=[];hs=[]
 for r in range(2):
  pp=p if r==0 else [1-v for v in p];sgn=(-1)**r;M=diagonal_matrix(AA,[(pp[j%3]+sgn*t*dv[j%3])/27 for j in range(27)]);H=diagonal_matrix(AA,[QQ(sgn*dv[j%3])/27 for j in range(27)])
  for eta,(i,j) in zip(etas,itertools.combinations(range(3),2)):
   a,b=9*i+j,9*j+i;M[a,b]=M[b,a]=(-eta*sqrt(AA(pp[i]*pp[j]))-sgn*t)/27;H[a,b]=H[b,a]=-QQ(sgn)/27
  states.append(M);hs.append(H)
 return states,hs
pairs=[(9*i+j,9*j+i) for i,j in itertools.combinations(range(3),2)];paired=set(sum(([i,j] for i,j in pairs),[]));parts=[list(x) for x in pairs]+[[j] for j in range(27) if j not in paired]
def logs(M,H):
 L=matrix(R,27);dL=matrix(R,27)
 for ids in parts:
  aa=M.matrix_from_rows_and_columns(ids,ids).change_ring(R);hh=H.matrix_from_rows_and_columns(ids,ids).change_ring(R);n=len(ids);eye=identity_matrix(R,n)
  if n==1:ll=matrix(R,[[aa[0,0].log()]]);dd=matrix(R,[[hh[0,0]/aa[0,0]]])
  else:
   gap=((aa[0,0]-aa[1,1])**2+4*aa[0,1]**2).sqrt();gp=((aa[0,0]-aa[1,1])*(hh[0,0]-hh[1,1])+4*aa[0,1]*hh[0,1])/gap
   lm,lp=(aa.trace()-gap)/2,(aa.trace()+gap)/2;dm,dp=(hh.trace()-gp)/2,(hh.trace()+gp)/2;g=(lp.log()-lm.log())/gap;dg=((dp/lp-dm/lm)*gap-(lp.log()-lm.log())*gp)/gap**2
   ll=lm.log()*eye+g*(aa-lm*eye);dd=dm/lm*eye+dg*(aa-lm*eye)+g*(hh-dm*eye)
  for i,ii in enumerate(ids):
   for j,jj in enumerate(ids):L[ii,jj]=ll[i,j];dL[ii,jj]=dd[i,j]
 return L,dL
def at(t):
 states,hs=matrices(t);E=R(0);Ep=R(0);I=R(0);Ip=R(0);witness=[];floor=AA(1)
 for r in range(2):
  M,H=states[r],hs[r];L,dL=logs(M,H);ref=q if r==0 else 1-q;L-=R(ref/27).log()*identity_matrix(R,27);Mr,Hr=M.change_ring(R),H.change_ring(R)
  E+=(Mr*L).trace();Ep+=(Hr*(L+identity_matrix(R,27))).trace()
  K=QQ(17)/10*(Mr-diagonal_matrix(R,Mr.diagonal()))+Mr-ref*(states[0]+states[1]).change_ring(R)
  Kp=QQ(17)/10*(Hr-diagonal_matrix(R,Hr.diagonal()))+Hr-ref*(hs[0]+hs[1]).change_ring(R)
  I+=(K*L).trace();Ip+=(Kp*L+K*dL).trace()
  # Independent tensorindex partial transpose: M_(a,b;c,d)->M_(a,d;c,b).
  PT=matrix(AA,27,27,lambda j,k:M[3*(j//3)+k%3,3*(k//3)+j%3]);v=vector(AA,[0]*27)
  for j in range(3):v[10*j]=1/sqrt(AA((p if r==0 else [1-a for a in p])[j]))
  witness.append(v*PT*v)
  for ids in parts:floor=min(floor,*M.matrix_from_rows_and_columns(ids,ids).eigenvalues())
 return {'ratio':I/E,'derivative':(Ip*E-I*Ep)/E**2,'floor':floor,'witness':witness}
vals=[at(QQ(x)) for x in old['bracket']];base=at(QQ(0));assert vals[0]['derivative'].upper()<0<vals[1]['derivative'].lower();assert all(v['floor']>0 and all(x<0 for x in v['witness']) and v['ratio'].upper()<base['ratio'].lower() for v in vals)
def en(x):x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory398IndependentCoupledBracket-v1','method':'Direct full states and analytic2x2 matrix log via trace/discriminant; derivative differentiated scalar invariant coefficients, independent of author spectral projector implementation.','bracket':old['bracket'],'endpoints':[{k:[en(x) for x in v] if k=='witness' else en(v) for k,v in z.items()} for z in vals],'base_ratio':en(base['ratio']),'interior_minimum_exists':True,'unique_or_all_direction_stationary':False,'automatic_promotions':0};(D/'coupled-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('Independent coupled endpoint signs, positive floors and NPT pass')

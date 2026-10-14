"""Exact restricted stationary system and certified new center on actual54-state receiver."""
from pathlib import Path
import json,os
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;os.chdir(ROOT)
src=(ROOT/'campaign-code/theory407/analytic/npt_joint_v1.py').read_text();ns={'__file__':str(D/'npt_stationarity_v1.py')};exec(src[:src.index('\nbase=evaluate')],ns)
QQ,AA,R,matrix,blocks,spectral,q,lam,enc,evaluate=[ns[k]for k in ['QQ','AA','R','matrix','blocks','spectral','q','lam','enc','evaluate']]
base_t=[QQ(1)/50,QQ(1)/50,-QQ(1)/50];base=evaluate(base_t);Ent=R(*[QQ(x)for x in base['entropy']]);grad=[];lower=[]
from sage.all import PolynomialRing
P=PolynomialRing(QQ,'t');t=P.gen();C=(1-6*t*t+t**4)/(1+t*t)**2;S=4*t*(1-t*t)/(1+t*t)**2
for k in range(3):
 M=matrix(R,2);g=R(0)
 for r in range(2):
  A=blocks[r][k][1];x=R(A[0,1]);z=R((A[0,0]-A[1,1])/2)
  eig=sorted(A.eigenvalues());c1=(R(eig[1]).log()-R(eig[0]).log())/(R(eig[1])-R(eig[0]))
  M+=c1*matrix(R,[[x*x,x*z],[x*z,z*z]])
  xt=R(C(base_t[k]))*x+R(S(base_t[k]))*z
  dt=R(C.derivative()(base_t[k]))*x+R(S.derivative()(base_t[k]))*z
  g+=4*R(lam)*c1*xt*dt/Ent
 assert not g.contains_zero();grad.append(g)
 disc=((M[0,0]-M[1,1])**2+4*M[0,1]**2).sqrt()
 lower.append((M[0,0]+M[1,1]-disc)/2)
step=QQ(1)/1000;direction=[-1 if g.lower()>0 else 1 for g in grad];new_t=[a+step*s for a,s in zip(base_t,direction)];changed=evaluate(new_t)
assert changed['admissible'] and changed['NPT_verified']
assert R(*[QQ(x)for x in changed['quotient']]).upper()<R(*[QQ(x)for x in base['quotient']]).lower()
out={'schema':'Theory408ActualNPTStationarySystem-v1','automatic_promotions':0,'baseline_parameters':list(map(str,base_t)),'baseline':base,'restricted_gradient_intervals':[enc(g)for g in grad],'changed_parameters':list(map(str,new_t)),'changed':changed,
'stationary_system':'For each common2x2 block rotation, let A_r=m_r I+x_r sigma_x+z_r sigma_z and c_r=(log lambda_plus-log lambda_minus)/(lambda_plus-lambda_minus). Set M_k=sum_r c_r [[x_r²,x_r z_r],[x_r z_r,z_r²]]. Its pinching cost is2 lambda v(theta)^T M_k v(theta), v=(cos2theta,sin2theta). Restricted critical directions are eigenvectors of M_k; the unconstrained minimum on that orbit is2lambda*lambda_min(M_k). Reset production and entropy are invariant under these common rotations.',
'orbit_lower_eigenvalue_intervals':[enc(x)for x in lower],
'conclusion':'The previous joint witness at(1/50,1/50,-1/50) is not stationary even within the3 common-rotation family. All3 gradient signs are certified. A new rational step opposite those signs is positive, NPT and strictly lowers the complete quotient at the same q2/5,lambda17/10 and zero originalL81 spatial cost.',
'guards':['The spectral orbit lower bound permits PPT states; it is not a constrained NPT optimum.','Population, independent-corner, all54-state and smooth angular directions remain outside this restricted stationary system.','The new geometric M81 lift is a separate operator-algebra receiver, not a proof of original angular metric identification.'],'native_composable':False}
(D/'npt-stationarity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3 certified gradient signs and strict changed positiveNPT improvement')

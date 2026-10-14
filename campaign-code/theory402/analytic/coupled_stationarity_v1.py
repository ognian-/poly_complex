"""Full reference-sensitive quotient derivatives and nine-coordinate exclusion box."""
from pathlib import Path
import json
D=Path(__file__).parent
# Reuse only the completed actual54-dimensional receiver definitions as input.
# The predecessor experiment body is not executed and no old file is written.
src=Path('campaign-code/theory401/analytic/coupled_npt_v1.py').read_text().split('# New simultaneous')[0]
ns={'__file__':str(D/'coupled_stationarity_v1.py')};exec(compile(src,'inherited-actual-pinching-definitions','exec'),ns)
QQ,AA,R,matrix=ns['QQ'],ns['AA'],ns['R'],ns['matrix'];blocks=ns['blocks'];old=ns['olddirs'];tm=ns['tm'];tangent=ns['tangent'];evaluate=ns['evaluate'];enc=ns['enc']
names=[('population',j)for j in range(3)]+[('coupling',r,j)for r in range(2)for j in range(3)]
Hs=[tangent(x)for x in names]
grad0=[evaluate(tm,H)[1]for H in Hs];signs=[1 if g.lower()>0 else -1 if g.upper()<0 else 0 for g in grad0];assert all(signs)
step=QQ(1)/1000
combined=[[sum((-signs[j]*Hs[j][r][k]for j in range(9)),matrix(AA,A.nrows()))for k,(_,A)in enumerate(br)]for r,br in enumerate(blocks)]
for r in range(2):
 for k,(inds,A)in enumerate(blocks[r]):blocks[r][k]=(inds,A+tm*old[r][k]+step*combined[r][k])
gradient=[evaluate(QQ(0),H)[1]for H in Hs];floor=evaluate(QQ(0),Hs[0])[2]
assert floor>QQ(1)/10000
# Uniform analytic Hessian bound from log resolvents on the full9-dimensional box.
# ||Hj||<=1/27, ||G||<=4, ||G_j||<=4/27, ||logrho-logsigma||<=30.
radius=QQ(1)/10**18;m=QQ(1)/10000;h=QQ(1)/27;n=QQ(54);ell=QQ(30)
# Reconstruct entropy D directly in the actual blocks at the changed center.
entropy=R(0);production=R(0)
for r in range(2):
 for k,(_,A)in enumerate(blocks[r]):
  log,_=ns['spectral'](A,matrix(AA,A.nrows()));log+=R(QQ(27)/(ns['q']if r==0 else 1-ns['q'])).log()*matrix.identity(R,A.nrows())
  Ar=A.change_ring(R);entropy+=(Ar*log).trace()
  G=ns['lam']*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(ns['q']if r==0 else 1-ns['q'])*(blocks[0][k][1]+blocks[1][k][1]).change_ring(R)
  production+=(G*log).trace()
d=QQ(entropy.lower().exact_rational())/2;assert d>0 and 9*radius*n*h*ell<d
D1=n*h*ell;D2=n*h*h/m;I0=n*4*ell;I1=n*(4*h*ell+4*h/m);I2=n*(8*h*h/m+4*h*h/m**2)
Hbound=I2/d+(2*I1*D1+I0*D2)/d**2+2*I0*D1**2/d**3
variation=9*radius*Hbound
exclusions=[]
for name,g in zip(names,gradient):
 bound=R(g)+R(-variation,variation);exclusions.append({'coordinate':list(name),'gradient_at_center':enc(g),'gradient_on_box':enc(bound),'nonzero':not bound.contains_zero()})
assert any(x['nonzero']for x in exclusions)
# Actual reference-sensitive constant spatial profiles: all three skew directions.
sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);xs=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];pairs=[(0,1),(0,2),(1,2)];A=matrix(QQ,sig)
for (i,j),x in zip(pairs,xs):A[i,j]=A[j,i]=x
es=A.change_ring(AA).eigenvalues();Ps=[];Id=matrix.identity(AA,3)
for lam in es:
 P=Id
 for mu in es:
  if mu!=lam:P=P*(A-mu*Id)/(lam-mu)
 Ps.append(P.change_ring(R))
logs=[R(x).log()for x in es];L=sum((logs[i]*Ps[i]for i in range(3)),matrix(R,3))-matrix.diagonal(R,[R(x).log()for x in sig.diagonal()]);V=A-sig
Ent=(A*L).trace();I=(V*L).trace();angular=[]
for i,j in pairs:
 S=matrix(QQ,3);S[j,i]=1;S[i,j]=-1;H=S*A-A*S;GH=H-matrix.diagonal(QQ,H.diagonal())
 dl=sum((((1/R(es[a]))if a==b else(logs[a]-logs[b])/(R(es[a])-R(es[b])))*Ps[a]*H*Ps[b]for a in range(3)for b in range(3)),matrix(R,3))
 Dp=(H*L).trace();Ip=(GH*L+V*dl).trace();correct=(Ip*Ent-I*Dp)/Ent**2;wrong=Ip/Ent
 angular.append({'pair':[i,j],'D_derivative':enc(Dp),'I_derivative':enc(Ip),'quotient_derivative':enc(correct),'incorrect_frozen_denominator_derivative':enc(wrong),'omitted_reference_correction':enc(correct-wrong)})
out={'schema':'Theory402CoupledStationarityAndReference-v1','changed_NPT_center':'Inherited401 simultaneous step1/1000 from actual398bracket midpoint','nine_gradient_entries':exclusions,'box_radius':str(radius),'uniform_each_Hessian_entry_bound':str(Hbound),'gradient_variation_bound':str(variation),'positive_floor_at_center':enc(floor),'entropy_at_center':enc(entropy),'quotient_at_center':enc(production/entropy),
 'stationarity_result':'This explicit full9-dimensional positive box contains no stationary point: at least one stationarity equation is uniformly nonzero. It bounds the branch locally, not every positiveNPT branch or its eventual stationary endpoint.',
 'angular_constant_profile':angular,'angular_general_profile_formula':'H=i f[T,rho]; Qprime=(Tr((L H)(logrho-logsigma)+(Lrho)Dlog_rho[H])*D-I*Tr(H(logrho-logsigma)))/D^2, with spatial integration and actual unchangedL. sigma is fixed.',
 'angular_guard':'Numeric rows concern actual rational constant angular center in its pinching restriction (rates normalized). The full nonconstant original profile still requires actual spatialL H and source/core bounds; these are not inferred from its constant restriction.',
 'source_mechanism':'2609.15902v1 BKM log Frechet calculus on actual faithful reference; source simple/fixedalgebra conditions preserved.',
 'automatic_promotions':0,'native_ports':0}
(D/'coupled-stationarity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('nonzero gradient equations',sum(x['nonzero']for x in exclusions),'angular derivatives',[x['quotient_derivative']for x in angular])

"""Nonperturbative same-generator angular ray and NPT parameter boxes."""
from sage.all import QQ,AA,RealIntervalField,matrix,vector
from pathlib import Path
import json,math
D=Path(__file__).parent;R=RealIntervalField(180)
def enc(v):return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
sigma=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);logsigma=matrix.diagonal(R,[R(x).log()for x in sigma.diagonal()]);W=matrix(QQ,[[0,1,QQ(13)/10],[1,0,QQ(9)/8],[QQ(13)/10,QQ(9)/8,0]])
E=matrix(QQ,[[0,1,0],[1,0,0],[0,0,0]]);eps=QQ(1)/10**12

def calc(t):
 V=t*W;A=sigma+V;es=A.change_ring(AA).eigenvalues();minl=min(es)
 if minl<=0:return {'t':str(t),'PSD':False}
 ps=[];Id=matrix.identity(AA,3)
 for lam in es:
  P=Id
  for eta in es:
   if eta!=lam:P=P*(A.change_ring(AA)-eta*Id)/(lam-eta)
  ps.append(P.change_ring(R))
 logA=sum((R(lam).log()*P for lam,P in zip(es,ps)),matrix(R,3,3));LR=logA-logsigma
 def frechet(H):
  return sum(((R(1)/R(es[i])if i==j else(R(es[i]).log()-R(es[j]).log())/(R(es[i])-R(es[j])))*ps[i]*H*ps[j]for i in range(3)for j in range(3)),matrix(R,3,3))
 Vr=V.change_ring(R);Wr=W.change_ring(R)
 Ent=(A.change_ring(R)*LR).trace();Ip=(Vr*LR).trace();dD=(Wr*LR).trace();dI=(Wr*LR+Vr*frechet(Wr)).trace();G=dI*Ent-Ip*dD
 m=QQ(1)/10000
 assert AA(m)<minl-eps
 v=max(sum(abs(x)for x in row)for row in V.rows());w=max(sum(abs(x)for x in row)for row in W.rows());L=R(30)
 eD=3*eps*L;eI=3*(3*eps*L+v*eps/m);eDp=3*w*eps/m;eIp=3*w*(4*eps/m+v*eps/m**2)
 err=R(abs(dI).upper())*eD+eIp*R(abs(Ent).upper())+eIp*eD+R(abs(Ip).upper())*eDp+eI*R(abs(dD).upper())+eI*eDp
 total=G+R(-err.upper(),err.upper())
 return{'t':str(t),'PSD':True,'min_eigenvalue':enc(R(minl)),'ratio_divided_by_lambda':enc(Ip/Ent),'radial_numerator_divided_by_lambda':enc(total),'radial_sign':-1 if total.upper()<0 else 1 if total.lower()>0 else 0,'epsilon':str(eps),'perturbation_error':enc(err),'base_three_gradients':[enc(((H.change_ring(R)*LR+Vr*frechet(H.change_ring(R))).trace()*Ent-Ip*(H.change_ring(R)*LR).trace()))for H in [E,matrix(QQ,[[0,0,1],[0,0,0],[1,0,0]]),matrix(QQ,[[0,0,0],[0,0,1],[0,1,0]])]]}
rows=[calc(QQ(k)/1000)for k in [1,5,10,15,20,25,30,35,40]]
negative=[r for r in rows if r.get('radial_sign')==-1];positive=[r for r in rows if r.get('radial_sign')==1]
assert negative and positive
bracket=[negative[-1]['t'],positive[0]['t']]
out={'schema':'Theory394NonperturbativeAngular-v1','rows':rows,'stationary_ray_bracket':bracket,'scope':'A stationary point alongthedeclaredray bycontinuity, notfullthreegradientstationarity or globaloptimality','same_reference':['1/18','1/9','1/6'],'actual_generator':'G=lambda+ B on angularmode; lambda=Psi(2973/200),1<=lambda<=10; B g=h-g,||Bg||<=2','actual_nonconstant_g':'g=(1+B)^-1((cosu1-mu(cosu1))/2), ||g||<=1','nonconstant_state':'rho_t=sigma+tW+10^-12*gE12','perturbation_bounds':'dimension3 log Lipschitz eps/m and Frechet-log perturbation eps||W||/m²; normalized Gstate differs fromlambdaV byatmost3eps','common_original_entangled_generator_map':False,'automatic_promotions':0,'native_composition':False}
(D/'angular-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

# IntervalNPT boxes, each retains completefixedexpectation and faithfulstate.
def entangled(eta,ps):
 q=QQ(2)/5;probs=[ps,[1-p for p in ps]];target=[0,3,6];diags=[[R(probs[r][j]/27)for i in range(9)for j in range(3)]for r in[0,1]]
 pairs=[(3*target[i]+j,3*target[j]+i,i,j)for i in range(3)for j in range(i+1,3)];logs=[[v.log()for v in row]for row in diags];off={};Ipin=R(0);Ent=R(0)
 for r in[0,1]:
  for aa,bb,i,j in pairs:
   a=diags[r][aa];b=diags[r][bb];v=-eta*(R(probs[r][i]*probs[r][j])).sqrt()/27
   assert (a*b-v*v).lower()>0
   delta=((a-b)**2+4*v*v).sqrt();lm=(a+b-delta)/2;lp=(a+b+delta)/2;coeff=(lp.log()-lm.log())/delta
   logs[r][aa]=lm.log()+coeff*(a-lm);logs[r][bb]=lm.log()+coeff*(b-lm);off[r,aa,bb]=(v,coeff*v);Ipin+=2*v*v*coeff
  for k,v in enumerate(diags[r]):Ent+=v*(logs[r][k]-(R(q if r==0 else 1-q)/27).log())
  for aa,bb,_,_ in pairs:Ent+=2*off[r,aa,bb][0]*off[r,aa,bb][1]
 Ipop=R(0)
 for k in range(27):Ipop+=((1-q)*diags[0][k]-q*diags[1][k])*(logs[0][k]-logs[1][k]-(R(q)/(1-q)).log())
 for aa,bb,_,_ in pairs:Ipop+=2*((1-q)*off[0,aa,bb][0]-q*off[1,aa,bb][0])*(off[0,aa,bb][1]-off[1,aa,bb][1])
 assert Ent.lower()>0
 return (R(QQ(17)/10)*Ipin+Ipop)/Ent
boxes=[]
for center in [QQ(1)/3,QQ(2)/5,QQ(1)/2,QQ(3)/5]:
 for eta in [QQ(51)/100,QQ(3)/5,QQ(3)/4,QQ(9)/10]:
  e=R(eta-QQ(1)/10000,eta+QQ(1)/10000);ps=[R(center-QQ(1)/100),R(center),R(center+QQ(1)/100)];ratio=entangled(e,ps)
  boxes.append({'eta':enc(e),'population':list(map(str,[center-QQ(1)/100,center,center+QQ(1)/100])),'ratio_lower_at_lambda17over10':enc(ratio),'rules_out_improvement_below19865032over10e7':ratio.lower()>R('1.9865032').upper()})
assert all(r['rules_out_improvement_below19865032over10e7']for r in boxes)
(D/'entangled-output-v1.json').write_text(json.dumps({'schema':'Theory394NPTIntervalBoxes-v1','boxes':boxes,'number':len(boxes),'certified_for_every_eta_in_each_box':True,'expectation':'samefullEpinEpopreference, M3ancilla retained,fixedalgebra dimension243','PSD':'0<p_j<1,eta<1; each2x2det=p_i p_j(1-eta²)/27²>0','NPT':'eta>1/2 givesnegativeallonesquadraticinpartialtransposecongruentcorner','global_optimum':False,'actual_angular_transport_supplied':False,'automatic_promotions':0,'native_composition':False},indent=2)+'\n')
print('angular ray stationary bracket',bracket,'NPTboxes',len(boxes))

"""A global complete lower bound on the actual reset/dephasing receiver."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(192)
def logmat(A):
 if A.nrows()==1:return matrix(R,[[A[0,0].log()]])
 gap=((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt();es=[(A.trace()-gap)/2,(A.trace()+gap)/2];assert es[0].lower()>0
 I=identity_matrix(R,2)
 return sum((es[i].log()*(A-es[1-i]*I)/(es[i]-es[1-i])for i in range(2)),matrix(R,2))
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','coherence','corner_weight'}or z['schema']!='Theory429NPTGlobalRequest-v1'or z['receiver']!='actual-M27-plus-M27-q2over5-dephase17over10-reset1':raise ValueError('exact reset-corner receiver required')
 c=rational(z['coherence'],QQ,QQ(1)/8,QQ(3)/2);w=rational(z['corner_weight'],QQ,QQ(1)/4,QQ(3)/4);q=QQ(2)/5;lam=QQ(17)/10
 weights0=[QQ(1)/10 if i in[0,10] else 2 if i in[1,9] else 1 for i in range(27)];weights1=[QQ(2)if i==9 else QQ(1)for i in range(27)];s0=sum(weights0);s1=sum(weights1)
 indices=[[1,9]]+[[i]for i in range(27)if i not in[1,9]];state=[]
 for r,ww,scale in[(0,weights0,w/s0),(1,weights1,(1-w)/s1)]:
  row=[]
  for ids in indices:
   A=diagonal_matrix(R,[scale*ww[i]for i in ids])
   if len(ids)==2:A[0,1]=A[1,0]=scale*(c if r==0 else QQ(1)/5)
   row.append(A)
  state.append(row)
 S=[A+B for A,B in zip(*state)];HD=R(0);HR=R(0);HE=R(0);EPD=R(0);EPR=R(0)
 for r in range(2):
  pr=q if r==0 else 1-q
  for A,T in zip(state[r],S):
   DD=diagonal_matrix(R,A.diagonal());RR=pr*T;EE=pr*diagonal_matrix(R,T.diagonal());L=logmat(A);LD=logmat(DD)if DD.nrows()==1 else diagonal_matrix(R,[x.log()for x in DD.diagonal()]);LR=logmat(RR);LE=diagonal_matrix(R,[x.log()for x in EE.diagonal()]);HD+=(A*(L-LD)).trace();HR+=(A*(L-LR)).trace();HE+=(A*(L-LE)).trace();EPD+=((A-DD)*(L-LE)).trace();EPR+=((A-RR)*(L-LE)).trace()
 EP=lam*EPD+EPR
 assert(HD+HR-HE).lower()>0 and(EPD-HD).lower()>0 and(EPR-HR).lower()>0 and(EP-HE).lower()>0
 assert(QQ(1)/100-c*c)<0
 return dict(schema='Theory429NPTGlobalOutput-v1',status='PASS',request=z,original_rates=['17/10','1'],D_to_joint_fixed_expectation=str(HE),D_to_dephasing=str(HD),D_to_reset=str(HR),tensorization_slack=str(HD+HR-HE),dephasing_production=str(EPD),reset_production=str(EPR),full_production=str(EP),quotient=str(EP/HE),strict_NPT_witness='The first corner partial transpose moves the(1,9) coherence to(0,10), whose determinant is positive_scale²*(1/100-coherence²)<0. The original state blocks remain positive.',global_theorem='For every faithful state of the actual M27 directsum M27 receiver, and every finite tracial ancillary amplification, EP>=min(lambda,1)*D_E=D_E. Therefore alpha_complete>=1/2 in the source convention EP>=2alphaD. No PPT or NPT assumption is needed.',proof='D and R are commuting reference-preserving expectations with E=DR. Pythagoras and data processing give D_E<=D(rho||D rho)+D(rho||R rho). Each reset/dephasing production equals its forward plus reverse relative entropy and dominates the forward term.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),remaining='The bound is nonsharp. It does not classify the strict-NPT infimum, stationary boundary components, original spatial couplings or unrestricted-original-M54 dynamics. A declared extension by commuting expectations is not silently identified with that original receiver.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

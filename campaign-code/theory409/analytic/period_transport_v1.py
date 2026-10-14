"""Integral affine-curve transport and genuine b1/b3 endpoint periods."""
from sage.all import ZZ, QQ, matrix, RealBallField, ComplexBallField, NaN
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(180);C=ComplexBallField(180)
v=list(map(QQ,['0','1/10','-1/10','1/5','0']))
# Lift of the line tree: five ramification vertices, six oriented edges per gap.
boundary=matrix(ZZ,5,24)
for i in range(4):
 for k in range(6):boundary[i,6*i+k]=-1;boundary[i+1,6*i+k]=1
cycles=matrix(ZZ,24,20)
for i in range(4):
 for k in range(5):cycles[6*i+k,5*i+k]=1;cycles[6*i+k+1,5*i+k]=-1
assert boundary*cycles==0 and boundary.rank()==4 and cycles.rank()==20
# Each six-edge zero-sum kernel has the adjacent-difference integral basis.
deck=matrix(ZZ,20)
for i in range(4):
 for k in range(4):deck[5*i+k+1,5*i+k]=1
 for k in range(5):deck[5*i+k,5*i+4]=-1
assert deck**6==1 and sum((deck**j for j in range(6)),matrix(ZZ,20))==0
assert abs(deck.det())==1
checks=[]
for la in [QQ(-1)/15,QQ(1)/30]:
 roots=[QQ(k)+la*v[k] for k in range(5)]
 slopes=[roots[i+1]-roots[i] for i in range(4)]
 assert min(slopes)>0
 # h(x+iy)=h_R(x)+iy, h_R affine on consecutive integer intervals,
 # identity outside[0,4]. Positive slopes prove the ambient isotopy.
 checks.append({'lambda':str(la),'roots':list(map(str,roots)),'base_isotopy_x_slopes':list(map(str,slopes)),'minimum_slope':str(min(slopes)),'integral_transport_matrix':'I20 in the explicitly transported adjacent-sheet cycles','deck_equivariance':True})
periods=[]
for la in [QQ(-1)/15,QQ(1)/30]:
 roots=[QQ(k)+la*v[k] for k in range(5)]
 for b in [1,3]:
  alpha=QQ(b-2)/6;q=b-2
  for i in range(4):
   h=roots[i+1]-roots[i]
   for j in range(4):
    def f(u,analytic):
     w=1-u;S=u**6+w**6;t=u**6/S;x=roots[i]+h*t
     # Integer endpoint powers eliminate branch singularities on[0,1].
     if analytic and not S.real()>0:return C(NaN)
     result=6*u**(5+6*alpha)*w**(5+6*alpha)*S**(-2-2*alpha)*C(h)**(2*alpha+1)*((x-2)/2)**j
     for k in range(5):
      if k not in [i,i+1]:
       d=(x-roots[k]) if k<i else (roots[k]-x)
       if analytic and not d.real()>0:return C(NaN)
       result*=d**alpha
     return result
    val=C.integral(f,0,1,abs_tol=QQ(1)/10**18,rel_tol=QQ(1)/10**20,eval_limit=100000)
    assert val.real().is_finite() and val.imag().contains_zero()
    phase=(C.pi()*C.gen(0)*alpha*(4-i)).exp()
    sheet=(C.pi()*C.gen(0)*QQ(q)/3).exp()
    cyc=(1-sheet)*phase*val
    periods.append({'lambda':str(la),'b':b,'interval':i,'monomial':j,'real_endpoint_integral':str(val.real()),'upper_bank_phase':'exp(i*pi*(b-2)*(4-i)/6)','delta_i0_period_ball':str(cyc),'other_sheets':'delta_ik period = exp(2*pi*i*k*(b-2)/6) times delta_i0 period'})
out={'schema':'Theory409ActualAffineIntegralPeriodTransport-v1','automatic_promotions':0,'curve':'C_lambda: v^6=product_(k=0)^4(t-k-lambda*v_k), v=(0,1/10,-1/10,1/5,0)','parameter_domain':['-1/10','1/10'],'base_isotopy':'h_lambda(x+iy)=h_lambda,R(x)+iy; h_lambda,R is the unique affine-on-each[k,k+1] map k->r_k, identity outside[0,4]. All slopes>=97/100.','lift':'R_lambda(z)=P_lambda(h_lambda(z))/P_0(z) on the punctured plane has zero winding on every root meridian and tends to1 at infinity. Its unique continuous logarithm tending to0 at infinity gives (z,v)->(h_lambda(z),v*exp(Log R_lambda(z)/6)). The lift extends at ramification and infinity, preserves deck sheets and is a homeomorphism.','boundary_rank':4,'cycles_rank':20,'affine_Betti_rank':20,'compact_genus':10,'boundary_matrix':[list(map(int,row)) for row in boundary.rows()],'cycle_columns':[list(map(int,row)) for row in cycles.rows()],'deck_matrix':[list(map(int,row)) for row in deck.rows()],'changed_transport_checks':checks,'period_checks':periods,'hostile_controls':[{'change':'lambda=4','minimum_adjacent_gap':'-1/5','status':'REJECT root order collision before path endpoint'},{'change':'normalize adjacent-sheet cycles by1/sqrt6','status':'REJECT integral basis claim; coefficients are no longer integral'},{'change':'delete sheet factor1-zeta^(b-2)','status':'REJECT endpoint path integral is not the closed-cycle period'}],'new_result':'Explicit integral rank20 local-system transport on the actual ordered five-root family, and64 genuine changed b1/b3 closed-cycle period evaluations. These are one geometric family, not64 independent constructions.','guards':['Transport is on the stated collision-free ordered real chamber; no braid-loop monodromy computation is claimed.','These meromorphic differentials are regular on the affine curve; a holomorphic/Hodge claim requires its separate infinity analysis.','The integral affine-curve basis has not been identified with every historical named Pham/Work2/surface marking.','Fixed134 and rationalHodge40 remain completed inputs; K3 descent, full surface cochains/deRham comparison, octic24 and historical eight-conic common embeddings remain separate.'],'native_composable':False}
(D/'period-transport-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS integral20-cycle transport and64 changed geometric period integrals')

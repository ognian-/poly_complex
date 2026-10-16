"""Correct original degree-one Hplus bubble moments, retaining its potential."""
from sage.all import *
from pathlib import Path
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);P=PolynomialRing(QQ,'x');x=P.gen();RB=RealBallField(224)
labels=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));fib=labels['outgoing_fibers'];ells=list(map(QQ,labels['lengths']));ports=json.load(open('campaign-code/theory423/analytic/positive-port-output-v1.json'))['rows']
def integ(f):return f.integral()(1)-f.integral()(0)
def ratint(f,k,ell):
 # Exactly integral f(x)/(1+ell*x)^k = A+B log(1+ell).
 a=QQ(0);b=QQ(0)
 for m,c in enumerate(f.list()):
  for r in range(m+1):
   q=c*binomial(m,r)*(-1)**(m-r)/ell**(m+1);v=r-k+1
   if v==0:b+=q
   else:a+=q*((1+ell)**v-1)/v
 return vector(QQ,[a,b])
def val(ab,ell):return RB(ab[0])+RB(ab[1])*RB(1+ell).log()
cache={};base=[]
for p in [2,3,4]:
 b=x**p*(1-x)**p;N=integ(b*b);alpha=integ(b.derivative()**2)/N;beta=integ(b.derivative(2)**2)/N
 for ell in sorted(set(ells)):
  d=ell**-2;I2=ratint(b*b,2,ell)/N;I4=ratint(b*b,4,ell)/N;J2=ratint(b.derivative(2)*b,2,ell)/N
  a=vector(QQ,[alpha*d+QQ(1)/4,0])-I2/4
  m2=vector(QQ,[beta*d*d+alpha*d/2+QQ(1)/16,0])+d*J2/2-I2/8+I4/16
  A=val(a,ell);M=val(m2,ell);var=M-A*A
  assert A>0 and var>0 and A>RB(alpha*d)
  cache[p,ell]=(A,M,var);base.append(dict(power=p,ell=str(ell),mean_rational_log=list(map(str,a)),second_rational_log=list(map(str,m2)),mean_ball=str(A),second_ball=str(M),internal_variance_ball=str(var),old_unperturbed_mean=str(alpha*d),actual_minus_unperturbed_mean_ball=str(A-RB(alpha*d))))
rows=[]
for port in ports:
 Q=matrix(QQ,[[QQ(v)for v in a]for a in port['ucp_observable_rows']]);r=Q.nrows()
 for p in [2,3,4]:
  for a in range(r):
   for k in range(4):
    E=sum((RB(Q[a,j])*cache[p,ells[fib[j][k]]][0]for j in range(81)),RB(0));M=sum((RB(Q[a,j])*cache[p,ells[fib[j][k]]][1]for j in range(81)),RB(0));internal=sum((RB(Q[a,j])*cache[p,ells[fib[j][k]]][2]for j in range(81)),RB(0));mix=sum((RB(Q[a,j])*cache[p,ells[fib[j][k]]][0]**2 for j in range(81)),RB(0))-E**2;defect=M-E**2;assert internal>0 and defect>0 and (defect-internal-mix).contains_zero()
    rows.append(dict(port_rank=r,power=p,output=a,slot=k,mean_ball=str(E),second_ball=str(M),memory_defect_ball=str(defect),internal_variance_ball=str(internal),length_mixing_ball=str(mix)))
out=dict(schema='Theory426ActualCablePotentialCorrection-v1',status='PASS',receiver='Degree-one edge Hilbert space directsum L2(0,ell), original endpoint-flux derivative domain, Hplus=dd*+1/4-1/[4(1+s)^2], amplified by the retained119/93 Stinespring environments',original_operator_authority='campaign-code/theory413/analytic/primary-proofs-v1.md:288-310',corrects_current_interpretation_of='Theory425 cable alpha/beta formulas are exact for unperturbed dd* only; they omitted the original nonconstant bounded potential when calling those moments Hplus moments. Preserve historical bytes and qualify current search.',edge_cases=base,actual_port_cases=rows,domain='b and bprime vanish at both endpoints. Every original signed endpoint functional v_a is zero, and -fprime(endpoint)=v_a holds. This is not the degree-zero continuity domain.',memory_proof='For Hplus selfadjoint nonnegative and finite-range W contained in its domain, C=(I-WW*)Hplus W is bounded. Removing bounded off-diagonal blocks leaves a selfadjoint complementary D. The retained memory equation and initial-detail term remain exact. The corrected positive defect gives nonzero C for every saved port and slot.',source='2609.22685v1 Stinespring variance mechanism, now applied with actual unbounded-domain moment calculations and the original bounded potential.',guard='No unrestricted original PF state/core/clock intertwiner or operator-domain invariance of allM81 matrix units. The corrected moments alone do not supply those maps.',automatic_promotions=0)
(D/'cable-actual-potential-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(base),'edge expressions',len(rows),'actualport moments')

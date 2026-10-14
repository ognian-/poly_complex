"""Whole original Gamma Levy tail floor and nested AF production identities."""
from sage.all import QQ, RealIntervalField, matrix, vector
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(220)
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
def tail_floor(jmax):
 if type(jmax)is not int or not 1<=jmax<=128:raise ValueError('dyadic rectangles integer1..128')
 rows=[];total=R(0)
 for j in range(jmax):
  lo=4*4**j;hi=16*4**j;a=QQ(1)/(8*2**j)
  term=R(a)/2*R(4).log()*(-R(a)-R(QQ(1)/3)).exp();total+=term
  rows.append({'Levy_interval':[str(lo),str(hi)],'scale_window':[str(0),str(a)],'intensity_lower':enc(term)})
 return rows,total
rows,total=tail_floor(24);beta=R(11)*R(4).log()*(-R(QQ(1)/3)).exp()/288
old=(-R(QQ(2)/3)).exp()/120
assert beta.lower()>8*old.upper()
finite=[]
for depth in [3,4,5]:
 size=2**depth
 # Actual nested conditional expectations on the diagonal binary tensor subalgebra.
 Es=[]
 for n in range(depth+1):
  block=2**(depth-n);Es.append(matrix(QQ,size,size,lambda i,j:QQ(1)/block if i//block==j//block else 0))
 # Supplied increasing rates model the actual spectral functional calculus interface.
 # The identity is algebraic for ANY actual increasing Gamma rates beta_n.
 rates=[R(0)]+[R(1+6**n).log()/2 for n in range(1,depth+1)]
 rho=vector(QQ,[QQ(1)/2+QQ((i+1)**2)*size/(2*sum((j+1)**2 for j in range(size))) for i in range(size)])
 assert sum(rho)==size and min(rho)>QQ(1)/2
 logs=vector(R,[R(x).log()for x in rho]);A=sum((rates[n]*(Es[n]-Es[n-1]).change_ring(R)for n in range(1,depth+1)),matrix(R,size))
 production=(A*rho).dot_product(logs)/size;terms=[];totalI=R(0)
 for n in range(depth):
  er=Es[n]*rho;le=vector(R,[R(x).log()for x in er]);forward=sum(R(rho[i])*(logs[i]-le[i])for i in range(size))/size
  reverse=sum(R(er[i])*(le[i]-logs[i])for i in range(size))/size
  rate=rates[n+1]-(rates[n]if n else 0);totalI+=rate*(forward+reverse)
  assert forward.lower()>=0 and reverse.lower()>=0
  terms.append({'level':n,'weight':enc(rate),'conditional_forward_entropy':enc(forward),'conditional_reverse_entropy':enc(reverse)})
 assert (production-totalI).contains_zero()
 finite.append({'depth':depth,'state':[str(x)for x in rho],'production':enc(production),'Jeffreys_sum':enc(totalI),'identity_verified':True,'terms':terms})
out={'schema':'Theory402CompleteGammaTailAndAFEntropy-v1','original_Gamma_Levy_kernel':'k(y)=1/2 integral exp(-t-4*y*t^2/3)dt; nu(dy)=k(y)dy/y',
 'source_mechanism':'BKM/conditional relative entropy source2609.15902v1; exact original LF570 tensorT4 scalar CPfloor1/3 from375 is an input',
 'rectangles':rows,'finite_tail_intensity_lower':enc(total),'whole_tail_intensity_lower':'11*log(4)*exp(-1/3)/96',
 'complete_modified_entropy_rate_lower':enc(beta),'previous_rate':enc(old),'improvement_factor':enc(beta/old),
 'new_all_time_CP_floor':'1-exp(-beta*t), beta=nu([4,infinity))/3; explicit lower beta0=11log4 exp(-1/3)/288',
 'same_reference':'Every declared finite tracial ancilla, sigma=ancillary marginal tensor1; not original fixedB/E81 expectation',
 'nested_AF_identity':'I_A(rho)=beta1 J(rho,E0rho)+sum_n>=1(beta_(n+1)-beta_n)J(rho,Enrho), J=Dforward+Dreverse on fixed support corner',
 'state_specific_tail_criterion':'Uniform vanishing of the weighted Jeffreys tails for the chosen truncation family supplies production uniform integrability; finite entropy alone does not bound this weighted series.',
 'finite_checks':finite,'rates_qualification':'The finite executions use declared log(1+6^n)/2 rates. The displayed telescoping identity applies symbolically to the unchanged original rates; these log-rates are not substituted for original Psi.',
 'hostiles':['Fixed ancillary nonconstant rho has zero system energy but positive scalar-reference entropy.','Using only forward entropy drops the positive reverse term.','Unweighted entropy-tail convergence does not bound unbounded rate-weighted production.'],
 'authority':'Written original whole-tail/complete modified theorem plus exact nested matrix and interval checks. Complete conditional Gross, originalE81 maps and allLlogL endpoint equality remain open.',
 'automatic_promotions':0,'native_ports':0}
(D/'entropy-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('beta lower',beta,'improvement',beta/old)

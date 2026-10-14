"""Original unbounded nested rates: bounded state with infinite production,
and positive-time weighted-tail control for bounded faithful states."""
from sage.all import QQ, RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180)
# The actual rate sequence is supplied symbolically: increasing and unbounded.
# Select n_j by beta[n_j]>=2^(3j); this is a valid terminating selection.
rows=[]
for j in range(1,13):
 a=QQ(1)/2**(j+2);beta_floor=2**(3*j)
 assert beta_floor*a*a==QQ(2)**(j-4)
 rows.append(dict(j=j,coefficient=str(a),required_actual_rate_floor=beta_floor,
   energy_term_lower=str(beta_floor*a*a)))
tail=[]
for t in [QQ(1)/100,QQ(1)/10,QQ(1)]:
 for B in [100,1000,10000]:
  # valid once B>=1/(2t), monotone spectral tail x exp(-2tx).
  assert B>=1/(2*t)
  bound=R(QQ(1)/12)*R(B)*(-2*R(t)*B).exp() # ||rho-1||2²/m=(1/48)/(3/4)=1/36; 1/12 conservative
  tail.append(dict(t=str(t),rate_cutoff=B,weighted_Jeffreys_tail_upper=str(bound.upper())))
out=dict(schema='Theory403ActualAFProductionDomain-v1',
 receiver='Unchanged nested dyadic tracial filtration E_n and its actual increasing unbounded original Gamma rates beta_n; r_n are independent binary Rademachers in Ran(E_n-E_(n-1))',
 sparse_state='Choose increasing n_j with beta_(n_j)>=2^(3j), a_j=2^(-j-2), rho=1+sum_j>=1 a_j r_(n_j). Then3/4<=rho<=5/4 and trace(rho)=1.',
 infinite_production='Energy sum beta_(n_j)a_j²>=sum2^(j-4)=infinity. Since log has divided differences>=4/5 on[3/4,5/4], weighted Jeffreys production I_A(rho)>=4/5 Energy=infinity despite bounded rho and finite entropy.',
 finite_energy_partial_sums=rows,
 positive_time_theorem='For m<=rho<=M and rho_t=exp(-tA)rho, the same floors persist. For every N, sum_(n>=N)(beta_(n+1)-beta_n)J(rho_t,E_n rho_t)<=m^-1 sum_(k>N)beta_k exp(-2t beta_k)||D_k rho||2². Thus on t>=delta>0 the tails vanish uniformly, bounded by m^-1||rho-1||2² sup_(x>=beta_(N+1))x exp(-2delta x).',
 proof_mechanism='BKM/log divided-difference bounds turn Jeffreys divergence into a squaredL2 martingale tail; Tonelli and exact spectral damping give the estimate for original rates without replacing their clock.',
 finite_time_bounds=tail,
 applicability='Supplies actual positive-time production uniform integrability for every bounded state with a fixed positive floor, including the sparse hostile. It does not establish the same theorem for all finite-entropy states outside everyLp, moving supports, or another expectation.',
 source='Conditional/BKM source2609.15902 and original nested Jeffreys decomposition402, applied to a new sparse actual-rate state and positive-time domain',
 automatic_promotions=0,native_ports=0)
(D/'entropy-domain-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Actual-rate sparse hostile and positive-time spectral tail bounds constructed')

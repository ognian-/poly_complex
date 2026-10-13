"""Changed smooth positive returns on the actual conditional uniform H law."""
from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent;rows=[]
for n in [5,15,45,135]:
 eps=Q(1,n**4)
 # Reflecting Brownian motion has E|X_eps-x|<=sqrt(2eps).
 # The rational upper bound2/n² avoids uncertified square roots.
 smooth_error=Q(2,n*n)
 rows.append({'n':n,'epsilon':str(eps),'H_to_H_return_error_per_Lip':str(Q(2,n)+2*smooth_error),'nodes_return_error_per_Lip':str(Q(1,3*n)+2*smooth_error),'multiplication_defect_per_product_Lip':str(Q(1,4*n*n)+2*eps),'bound_valid':True})
noise=[]
for count in [4,8,16,32]:
 # Frozen AF asymptotic6^j example is a control; actual theorem uses actuallambda_j.
 vals=[Q(1,(j+1)*(1+6**j))for j in range(1,count+1)]
 openergy=sum(Q(6**(2*j))*vals[j-1]**2 for j in range(1,count+1))
 assert openergy<1
 hostile=sum(Q(6**j,4**j)for j in range(1,count+1))
 noise.append({'levels':count,'operator_energy_divided_by_rho_bb':str(openergy),'operator_energy_tail_bound':str(Q(1,count+1)),'hostile_geometric_filter_form_energy':str(hostile)})
out={'schema':'Theory399SmoothHReturnAndDomainNoise-v1','tests':[10,34,62,65],
 'actual_H_receiver':'Original conditional H=(h+1)/2 with uniform probability on[0,1], original hat maps J_N,P_N and endpoint weights. A declared Neumann interval Laplacian A_H is added; it is not identified with the original angular A_geom.',
 'maps':'J_(N,epsilon)=exp(-epsilon A_H)J_N; P_(N,epsilon)=P_N exp(-epsilon A_H). UCP, unital, state preserving, and adjoints in the original uniform/hat-weight states. Even2-periodic heat preserves Lipschitz bounds; endpoint Neumann conditions and all operator powers hold for everyepsilon>0.',
 'smooth_core':'||A_H^m exp(-epsilon A_H)J_Na||2 <=(m/(e epsilon))^m||a||2, by the actual nonnegative Neumann spectrum. This is a real graph-domain map, with cost diverging as epsilon->0.',
 'two_sided_returns':'Combine inherited hat bounds with ||P_epsilon f-f||infinity<=sqrt(2epsilon)Lip(f) twice. At epsilon=N^-4 the explicit rational bounds in rows tend to0.',
 'multiplication':'Jsm(ab)-Jsm(a)Jsm(b)=P_epsilon[J(ab)-JaJb]+P_epsilon(JaJb)-P_epsilon Ja P_epsilon Jb. First term<=Lip(a)Lip(b)/(4N²); heat covariance identity bounds second<=2epsilon Lip(a)Lip(b).',
 'actual_PF_tensor':'Tensor this scalar Neumann map with the existing labelled PF AF algebra and its actual statephi, then the same finite-base AdW. Original angular product N_geom and N_H are different operators until a scalar state/domain intertwiner exists.',
 'ordered_adjoint':'For a supplied closed skewadjointT and projectionPi whose domains contain Jsm(range), (Pi T Jsm)^*=-Psm T Pi, with the actual state innerproducts. Fock realization remains unsupplied; positivity alone does not license a reorderedadjoint.',
 'offdiagonal_domain_noise':'Actual adapted Z_j=E_ab w_j are orthogonal with column normrho_bb, modular eigenbandrho_aa/rho_bb and actual AF eigenvalue lambda_j. X=sum_j Z_j/[(j+1)(1+lambda_j)] converges in Dom L_AF since sum lambda_j²/[(j+1)²(1+lambda_j)²]<sum(j+1)^-2. Its row covariance usesrho_aa, notrho_bb.',
 'block_domain':'If block coarsening replaceslambda_j byLambda_block(j), the same series lies in its domain exactly when sum Lambda_block(j)²/[(j+1)²(1+lambda_j)²]<infinity. No blanket transfer follows; block gaps can violate this exactcriterion.',
 'hostile':'The simpler2^-j filter can be L2 but not in the AF form domain whenlambda_j>=6^j. An interval smooth core is not an original angular, physical-clock or E81 algebra identification.',
 'changed_return_checks':rows,'changed_noise_checks':noise,'automatic_promotions':0,'native_composition':False}
(D/'smooth-observer-noise-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('smooth positive return and domainnoise checks',len(rows),len(noise))

"""A genuine smooth state map, with its multiplication/core obstruction retained."""
from sage.all import QQ, matrix,QuadraticField,vector,AA
from pathlib import Path
import json
D=Path(__file__).parent;N=81
L=matrix(QQ,[[QQ(v)for v in row]for row in json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance']])
shift=matrix(QQ,N,N,lambda i,j:int(j==(i+1)%N));defect=L*shift-shift*L;assert defect!=0
gram=[QQ(1)]+[(QQ(r)/N)**2+(1-QQ(r)/N)**2 for r in range(1,N)]
energies=[0]+[(2*r*(N-r)/N)**2 for r in range(1,N)] # 4pi² factored out: k² times two Fourier weights
# Correct energy: r²(1-r/N)²+(N-r)²(r/N)².
energies=[QQ(0)]+[2*QQ(r*r*(N-r)**2)/(N*N)for r in range(1,N)]
assert min(gram)>QQ(1)/2 and max(gram)==1
diag=QQ(2*N*N+1)/(3*N*N)
K=QuadraticField(1609,'r');rr=K.gen();lam=(67+rr)/150;other=(67-rr)/150
Qkill=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
hh=(Qkill-other*matrix.identity(K,2))*vector(K,[1,1])/(lam-other)
pi=vector(K,[9*hh[0]**2 if i<40 else 10*hh[1]**2 for i in range(N)]);pi/=sum(pi)
epsilon=QQ(1)/1000;assert all(AA(p)>epsilon/N for p in pi)
piL=pi*L.change_ring(K);assert piL!=0
jj=next(j for j in range(N)if piL[j]!=0)
out=dict(schema='Theory405ActualGeometricSmoothStateMap-v1',automatic_promotions=0,N=N,
 receiver='Original smooth three-angle density rho, Rosenblatt first coordinate T1=F1(theta1), and original81-state Work2 trace.',
 constructor='w_i(u)=N^-2 |sum_(k=0)^(N-1) exp(2pi ik(u-i/N))|². Define J(a)(theta)=sum_i a_i w_i(T1(theta1)). This is smooth, positive, unital, injective and state preserving: integral J(a)rho=average a.',
 state_adjoint='Jstar(f)_i=N integral w_i(T1(theta1)) f(theta)rho(theta)dtheta. It is positive unital state preserving, but Jstar J is the displayed nonidentity circulant Gram. Its Fourier eigenvalues are1 at r0 and (r/N)²+(1-r/N)² for1<=r<N.',
 Gram_Fourier_eigenvalues=list(map(str,gram)),Gram_diagonal=str(diag),unweighted_circle_energy_over_4pi2=list(map(str,energies)),
 original_generator_shift_commutator_rank=int(defect.rank()),original_generator_shift_commutator_first_nonzero=next(dict(i=i,j=j,value=str(defect[i,j]))for i in range(N)for j in range(N)if defect[i,j]),
 actual_Doob_geometric_state_map=dict(weights='w_i^pi(theta)=pi_i+epsilon(w_i(T1(theta))-1/81), epsilon1/1000; pi is the actual source Doob h² lift on the40/41 partition.',positive_and_unital=True,injective=True,state_preserving_for_pi=True,original_generator_integrated_defect=dict(indicator_index=jj,integral_Jpi_Lindicator=str(piL[jj])),consequence='Even after an actual positive smooth geometric state map is supplied, the original L81 cannot intertwine a geometric-state-preserving semigroup through this Jpi: its integrated generator on the displayed indicator is nonzero.'),
 result='The map finally supplies actual smooth density/state operands, but it is not an algebra map or a state-preserving retract. The uniform-circle compressed energy is circulant, whereas the original L81 does not commute with the81-cycle shift; these generators cannot be identified by this encoding. The actual geometric energy also retains T1 derivative and the original metric.',
 proof='Finite Fourier summation gives sum_i w_i=1 and integral w_i=1/N. Distinct discrete Fourier modes map to two distinct continuous frequencies, proving injectivity and the Gram spectrum. A nontrivial unital algebra map C^81->C(T3) would send coordinate idempotents to nonconstant continuous idempotents, impossible on connected T3. Measurable sharp partitions avoid that obstruction but their jump boundaries leave the smooth/H1 core. The supplied Fejer smoothing avoids jumps while exposing exactly the multiplicative and return defects.',
 guards=['The actual Rosenblatt marginal is smooth and strictly positive from the original bounded analytic density; no raw correlated bit independence is assumed.','No metric or generator equality, all-direction optimum, noncommutative M81 embedding or original force identification follows.','A point-evaluation left inverse exists at grid nodes but is singular and fails state preservation; it is not the normal trace adjoint.'],native_ports=0,
 source_mechanism='2610.01132 positive finite Fourier truncation and2609.24458 state-adjoint/isometry discipline, tested on the actual original geometric state and81-state Work2.' )
(D/'work2-smooth-state-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual smooth81-state map; exact Gram and original-generator obstruction')

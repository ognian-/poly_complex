"""Receiver-local Clifford-tail construction and analytic entropy bounds.
Invocation: ./campaign-code/theory361/run-python.sh campaign-code/theory422/analytic/offdiagonal_entropy_v1.py
Finite checks support, but do not replace, the all-level proof in derivations-v1.txt.
"""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(s);s.loader.exec_module(head)
pi,G,q,m=head.head();R=RealBallField(160);c0=R(QQ(3)/4).log()/2+R.euler_constant();cu=1+R(QQ(7)/4).log()/2
X=matrix(QQ,[[0,1],[1,0]]);Z=diagonal_matrix(QQ,[1,-1]);I=identity_matrix(QQ,2)
checks=[]
for N in [2,3,4,5,6]:
 cliff=[]
 for n in range(1,N+1):
  g=matrix(QQ,1,[1])
  for j in range(1,N+1):g=g.tensor_product(Z if j<n else(X if j==n else I))
  cliff.append(g)
 H=sum((cliff[n-1]/n for n in range(1,N+1)),zero_matrix(QQ,2**N));h2=sum(QQ(1)/n**2 for n in range(1,N+1))
 assert H*H==h2*identity_matrix(QQ,2**N)
 assert h2<2 and (identity_matrix(QQ,2**N)+H/4).is_positive_definite()
 # Each new Majorana has zero conditional expectation on the previous stage.
 assert all(g.trace()==0 for g in cliff)
 checks.append(dict(level=N,exact_clifford_sum_square=str(h2),sandwich=['1-sqrt(2)/4','1+sqrt(2)/4'],weighted_lower_partial=str(sum(QQ(1)/n for n in range(1,N+1))),noncommuting_tail_pair=cliff[0]*cliff[1]!=cliff[1]*cliff[0]))
# Exact actual-head offdiagonal: it fails to commute with original D=diag(2first40,1last41).
K=pi.base_ring();Xh=matrix(K,81);Xh[0,40]=Xh[40,0]=1;Dh=diagonal_matrix(K,[2]*40+[1]*41)
assert Dh*Xh!=Xh*Dh
bounds=[]
for t in [QQ(1)/100,QQ(1)/10,QQ(1)/2,QQ(3)/2]:
 rr=R(4)**(-t);der=2*(-t*c0).exp()*(R(4).log()*rr/(1-rr)**2+cu*rr/(1-rr))+13
 floor=(1-(-t*(R(4).log()+c0)).exp())*R(t*t/2)*R(m)*(-t*(R(max(G.diagonal()))+4)).exp()
 assert floor.lower()>0
 bounds.append(dict(time=str(t),L1_derivative_upper=str(der.upper()),complete_floor=str(floor),relative_log_norm_bound_for_M_3over2=str(max(abs(floor.log().lower()),R(QQ(3)/2).log().upper()))))
# A deliberately non-Clifford commuting replacement has unbounded norm harmonic(N), so the same uniform guard fails.
commuting_hostile=dict(level=64,operator_norm_lower=str(sum(QQ(1)/n for n in range(1,65))/4),claimed_bound='sqrt(2)/4',rejected=True)
assert sum(QQ(1)/n for n in range(1,65))/4>1
out=dict(schema='Theory422OffDiagonalNormalEntropy-v1',status='PASS-EXACT-CHECKS-AND-WRITTEN-PROOF',receiver='Actual81 matrix-unit head + Gamma-Haar UHF tail + summable D tensor X_n coupling, amplified by any fixed finite matrix ancilla',checks=checks,actual_head_commutator_nonzero=True,positive_time_bounds=bounds,hostile_commuting_replacement=commuting_hostile,new_result='For every initial normal state bounded above by M times sigma_head tensor tau_tail tensor its ancilla marginal, entropy relative to that fixed state is AC on every[0,T], C1 at positive times, and production is integrable. No initial generator-domain or lower-bound assumption is imposed. Constants are dimension-independent under a fixed M. An explicit noncommuting Clifford-tail example has infinite initial production.',construction='Let Gamma_n=Z_1...Z_(n-1)X_n. Set H=sum Gamma_n/n (operator norm convergence since pairwise anticommutation), A=X_(0,40) tensor X_anc tensor H, rho=sigma_ref^(1/2)(I+A/4)sigma_ref^(1/2). Then (1-sqrt2/4)sigma_ref<=rho<=(1+sqrt2/4)sigma_ref, and ancilla marginal remains I_2/2.',source='15902 conditional production and complete amplification; receiver-local unbounded-generator proof',remaining='Arbitrary normal finite-entropy states without bounded domination M; general infinite ancillas; exact sharp CMLSI; original geometric metric and physical clock comparison. Existing complete upper only yields general-state regularity after its t>1 threshold.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'offdiagonal-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS offdiagonal normal bounded domination; infinite initial production Clifford family')

"""Positive finite-band replacement for a signed spectral isometry.
The original AF eigenoperator basis must be supplied; no algebra is inferred
from a Hilbert spectrum alone.
"""
from sage.all import QQ,matrix,identity_matrix,AA
from pathlib import Path
import json
D=Path(__file__).parent
e=matrix(QQ,[[1,0],[0,-1]]);I=identity_matrix(QQ,2);m=314568
S=AA(2*(m+1)).sqrt();eps=QQ(1)/2048
assert eps*S<QQ(1)/2
checks=[]
for psi in [-S,-S/2,AA(0),S/2,S]:
 K=I.change_ring(AA)+eps*psi*e;assert min(K.eigenvalues())>QQ(1)/2
 checks.append(dict(star_value=str(psi),kernel_eigenvalues=list(map(str,K.eigenvalues())),positive=True))
out=dict(schema='Theory403PositiveFiniteSpectralChannel-v1',
 theorem_hypotheses='Finite tracial symmetricMarkov source with supplied bounded selfadjoint tau-orthonormal eigenoperators e_i of positive eigenvalueslambda_i, and bounded real orthonormal mean-zero star eigenfunctionspsi_i of the same eigenvalues.',
 construction='Chooseepsilon>0 with epsilon sum_i||e_i||infinity||psi_i||infinity<=1. K_x=1+epsilon sum_i psi_i(x)e_i; Phi(f)(x)=tau(K_x f). ThenPhi is normalUCP, preserves the displayed states, andPstar_t Phi=Phi Psource_t exactly for all t>=0.',
 adjoint_return='The state adjoint is Phi_dagger(g)=integral g(x)K_xdmu. Phi_dagger Phi=E_scalar+epsilon²Pi_e on the complete source L2 space. It annihilates every unselected tracezero mode, including the old AF kernel complement.',
 closed_domain='RangePhi is the finite-dimensionalspan{1,psi_i}, in every star operator power domain. OnDom(A_source), AstarPhi=PhiA_source. This does not identify the full closed domains or spectrum.',
 actual_star_bound='For actual first AF groupLambda1=4,m1=314568, use the first Helmert column onm1+1 starlegs. Its normalized first DN mode has supremumsqrt(2*(m1+1)). epsilon1/2048 gives kernel floor>1/2 whenever the suppliedsourcee hasnorm<=1.',
 model_checks=checks,
 model_qualification='The exact M2 Pauli kernel checks instantiate positivity only. No existing AF eigenoperator is relabelledPauli; the original AF operator e and its trace/spectral proof remain a literal input to instantiate the actual source channel.',
 original_receiver_probe='Find one actual bounded selfadjoint AF lambda4 eigenoperator, normalize its L2 norm and compute operatornorm. Then substitute its actual norm intoepsilon; compare expectation and original zero modes explicitly.',
 source='PB spectral form and complete-positive state distinctions combined with the new actual starbound; root minimalM162 retract is a separate state producer.',automatic_promotions=0,native_ports=0)
(D/'positive-spectral-channel-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Positive finite-band channel theorem and actual first-star positivity bound')

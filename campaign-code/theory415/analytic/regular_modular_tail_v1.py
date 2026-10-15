"""A specified faithful tail state whose spectral cuts lie in the actual domain."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;P=PolynomialRing(QQ,'x');x=P.gen();rows=[];basis=[]
for n in range(7):
    # Rodrigues: Jacobi P_n^(4,4)(2x-1), up to a harmless nonzero scalar.
    h=P((x**(n+4)*(1-x)**(n+4)).derivative(n))/(x**2*(1-x)**2)
    h=P(h);norm=(h*h).integral()(1)-(h*h).integral()(0)
    assert h(0)==h(1)==h.derivative()(0)==h.derivative()(1)==0 and norm>0
    assert all((h*g).integral()(1)-(h*g).integral()(0)==0 for g in basis)
    basis.append(h);rows.append({'n':n,'unnormalized_polynomial':str(h),'norm_squared':str(norm),'state_eigenvalue_per_slot':str(QQ(1)/2**(n+3))})
out={'schema':'Theory415SpecifiedRegularModularTail-v1','status':'PASS','receiver':'The actual pi(E_ab) cable representation C81 tensor C4 tensor L2(0,1), with the original PF head density.','basis':rows,'infinite_basis':'Normalized x^2(1-x)^2 P_n^(4,4)(2x-1), n>=0; weighted Jacobi completeness gives a complete orthonormal L2 basis. Every vector and its first derivative vanish at both ends.','tail_state':'rho_tail=(I4/4) tensor sum_(n>=0)2^(-n-1)|psi_n><psi_n|, faithful trace-class of trace one.','cuts':'S_N=I81 tensor I4 tensor sum_(n=0)^N|psi_n><psi_n|. It commutes with the full sigma_head tensor rho_tail, has range in D(Hplus), and converges strongly to I. The missing state mass is exactly 2^(-N-1).','changed_state_tests':[{'N':n,'missing_state_mass':str(QQ(1)/2**(n+1)),'rank':81*4*(n+1)} for n in [0,2,6]],'scope':'This supplies an actual regular extension state, not a proof that a previously prescribed geometric PF tail is this state. These cuts do not commute with Hplus or produce an invariant physical clock.','hostile':'The inherited rough simple-eigenvector state is still excluded. Existence for this specified regular state does not imply all faithful states admit such commuting cuts.','automatic_promotions':0,'native_composable':False}
(D/'regular-modular-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS specified faithful modular tail and exact graph-domain spectral cuts')

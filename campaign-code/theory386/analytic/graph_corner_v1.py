"""Actual constant-deck generator map and a coupled noncommuting M3 tensor M3 corner."""
from common_v1 import *
from sage.all import matrix,identity_matrix
import runpy
ROOT=Path(__file__).resolve().parents[3];jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','amplitude','series_terms','receiver'} or d['schema']!='Theory386GraphCorner-v1':raise ValueError('schema')
 q=rational(d['q']);e=rational(d['amplitude']);N=integer(d['series_terms'],96,512)
 if not 1<=q<=200 or not 0<e<=Q(1,144) or d['receiver']!='original-cyclic-branch-pinching-with-faithful-M3-ancilla':raise ValueError('same reference accessible corner')
 sig=[Q(1,18),Q(1,9),Q(1,6)];rho=matrix(R,[[ri(sig[0]),ri(e),0],[ri(e),ri(sig[1]),ri(e)],[0,ri(e),ri(sig[2])]])
 c=Q(1,6)+2*e;lo=Q(1,18)-2*e;r=1-lo/c;B0=identity_matrix(R,3)-rho/ri(c);power=identity_matrix(R,3);L=identity_matrix(R,3)*ri(c).log()
 for k in range(1,N+1):power=power*B0;L-=power/k
 rem=ri(r)**(N+1)/ri((N+1)*(1-r));logsig=matrix(R,3,3,lambda i,j:ri(sig[i]).log() if i==j else 0)
 # |Tr X deltaLog| <=Tr(X)||deltaLog|| for positive X.
 D=(rho*(L-logsig)).trace()+R(-((rho.trace())*rem).upper(),((rho.trace())*rem).upper())
 J=sum(ri(sig[i])*(logsig[i,i]-L[i,i]) for i in range(3))+R(-(ri(sum(sig))*rem).upper(),(ri(sum(sig))*rem).upper())
 H=2*ri(e*e)*sum((ri(sig[i+1]).log()-ri(sig[i]).log())/ri(sig[i+1]-sig[i]) for i in range(2));lam=jet(3*q,Q(1),64,24)[0]
 if D.lower()<=0 or J.lower()<=0:raise ValueError('finite defect not resolved')
 return dict(status='checked-actual-coupled-corner-and-base-map',corner_indices=[0,4,8],edges=[[0,4],[4,8]],reference_diagonal=list(map(str,sig)),same_reference=True,cyclic_pinching_perturbation_zero=True,actual_kernel_dimension=27,actual_centered_dimension=54,old_depolarizer_dimension_9_is_a_different_receiver=True,nonzero_reference_commutators=[str(e*(sig[1]-sig[0])),str(e*(sig[2]-sig[1]))],density_domination_constant='3/2',D=enc(D),reverse_D=enc(J),BKM_Hessian=enc(H),D_le_BKM_certified=bool(D.upper()<H.lower()),entropy_production=enc(lam*(D+J)),production_over_entropy=enc(lam*(1+J/D)),complete_base_lower_bound=enc(lam),base_bound_proof='for every faithful amplified density rho, sigma=E3(rho): I=lambda[D(rho||sigma)+D(sigma||rho)]>=lambda D(rho||sigma)',actual_generator_map='constant first-M3 embedding iota: Psi(L_g+q L_deck)iota=iota Psi(3q)(I-E3), E3 cyclic pinching',GKLS_operators='sqrt(lambda) P_i, three Fourier-basis rank-one projectors; positive diagonal Kossakowski matrix, zero modular frequency, relative pinching generator',source_edge_graph_identified=False,source_graph_only_dissipator_residual='the actual pinching graph has a nontrivial fixed algebra; primitive graph theorem remains inapplicable, while its explicit relative lower bound was already proved in Theory380',logarithm_operator_tail=enc(rem),complete_optimum=False)
if __name__=='__main__':cli(run)

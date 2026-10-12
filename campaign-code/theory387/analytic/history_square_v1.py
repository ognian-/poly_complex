"""Exact event-normalized CIR diffusion on the corrected local ruled chart."""
from common_v1 import *
import sympy as S

def run(d):
 strict(d,'schema probability event eta y velocity_x velocity_y chart','Theory387HistorySquare-v1')
 p=rational(d['probability']);eta=rational(d['eta']);y=rational(d['y']);vx=rational(d['velocity_x']);vy=rational(d['velocity_y'])
 if not 0<p<1 or eta!=p*(1-p) or d['event']!='initial-work-bit0=1,bit2=0' or d['chart']!='z=x/8,W=y+z²' or y<=0:raise ValueError('literal attained common event/ruled chart')
 z,W,Y,v1,v2=S.symbols('z W Y v1 v2',real=True);Phi=S.Matrix([z/8,Y+(z/8)**2]);J=Phi.jacobian([z,Y]);A=S.diag(0,Y);symbol=S.simplify(J*A*J.T);drift=S.simplify(J*S.Matrix([v1,1-Y+v2])+S.Matrix([sum(A[i,j]*S.diff(f,[z,Y][i],[z,Y][j])for i in range(2)for j in range(2))for f in Phi]))
 U=ri(eta)*(-ri(y)).exp();a=ri(y)*U**2;b=-(1-2*ri(y))*U
 return dict(status='checked-exact-common-event-ruled-CIR-symbol',common_event_mass=str(eta),event_product_mass=str(p*(1-p)),Gamma_uniform_coordinate=enc(U),Gamma_uniform_symbol=enc(a),Gamma_uniform_drift=enc(b),ruled_Jacobian=str(J),ruled_symbol=str(symbol),ruled_drift=str(drift),declared_velocity_substitution={str(v1):str(vx),str(v2):str(vy)},ruled_drift_at_declared_velocity=str(drift.subs({v1:S.Rational(str(vx)),v2:S.Rational(str(vy))})),rank_of_added_noise=1,deterministic_original_symbol=0,original_Psi_local_diffusion_intertwining=False,separating_core='f(z,W)=W, W²: Gamma_CIR(W,W)=Y>0; deterministic recorder derivation has Gamma=0; original Psi is nonlocal on full angular core',physical_noise_control='requires independent Brownian source dY=(1-Y)dt+sqrt(2Y)dB, plus actually prescribed physical force/routing',stationary_history=False)
if __name__=='__main__':cli(run)

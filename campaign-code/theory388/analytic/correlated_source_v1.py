"""Exact full-symbol/full-drift local metric pullback with its actual state factor."""
from common_v1 import *
import sympy as S,itertools

def metric_at(theta):
 pi=S.pi;zs=[S.expand_complex(S.exp(6*pi*S.I*S.Rational(str(t))))/64 for t in theta];h=1+sum(zs);a=S.Matrix([S.simplify(z/h)for z in zs]);H=S.eye(3)+S.Matrix(3,3,lambda i,j:S.simplify(S.re(a[i]*S.conjugate(a[j]))));D=[]
 for k in range(3):
  da=[S.simplify(6*pi*S.I*((zs[i]*h if i==k else 0)-zs[i]*zs[k])/h**2)for i in range(3)]
  D.append(S.Matrix(3,3,lambda i,j:S.simplify(S.re(da[i]*S.conjugate(a[j])+a[i]*S.conjugate(da[j])))))
 return H,D

def run(d):
 strict(d,'schema phase t probability event state boundary cells','Theory388CorrelatedSource-v1');phase=d['phase'];ts=list(map(rational,d['t']));p=rational(d['probability']);N=integer(d['cells'],2,16)
 if phase!=[0,1,2] or ts!=[Q(1,2)]*3 or not 0<p<1 or d['event']!='initial-work-bit0=1,bit2=0' or d['state']!='geometric-pullback' or d['boundary']!='stopped-open-chart':raise ValueError('literal marked cube, attainable event and declared local state/domain')
 eta=p*(1-p);theta=[Q(v,12)+t/3 for v,t in zip(phase,ts)];H,D=metric_at(theta);Ginv=S.simplify(H.inv()/(4*S.pi**2));btheta=S.Matrix([S.simplify(sum((-H.inv()*D[j]*H.inv())[j,i]/(4*S.pi**2)+Ginv[j,i]*S.trace(H.inv()*D[j])/2 for j in range(3)))for i in range(3)])
 # dY_i/dtheta_i=-3/t_i, and d²Y_i/dtheta_i²=9/t_i².
 J=S.diag(*[-3/S.Rational(str(t))for t in ts]);AY=S.simplify(J*Ginv*J.T);bY=S.simplify(J*btheta+S.Matrix([9*Ginv[i,i]/S.Rational(str(ts[i]))**2 for i in range(3)]));DYtoTheta=J.inv();symbol_res=S.simplify(DYtoTheta*AY*DYtoTheta.T-Ginv);drift_res=S.simplify(DYtoTheta*bY+S.Matrix([S.Rational(str(ts[i]))*AY[i,i]/3 for i in range(3)])-btheta);assert symbol_res==S.zeros(3) and drift_res==S.zeros(3,1)
 avg=R(0)
 for cells in itertools.product(range(N),repeat=3):
  angles=[R.pi()*6*(ri(Q(ph,12))+R(ri(Q(j,N)).lower(),ri(Q(j+1,N)).upper())/3)for ph,j in zip(phase,cells)];z=[C(0,B(v)).exp()/64 for v in angles];hh=1+sum(z);aa=[v/hh for v in z];M=[[R((aa[i]*aa[j].conjugate()).real())for j in range(3)]for i in range(3)];det=1+sum(M[i][i]for i in range(3))+sum(M[i][i]*M[j][j]-M[i][j]**2 for i in range(3)for j in range(i+1,3));avg+=det.sqrt()/N**3
 C0=ri(Q(3724,3721));avg=R(max(R(1).lower(),avg.lower()),min((C0**ri(Q(3,2))).upper(),avg.upper()));mu=ri(Q(str(H.det()))).sqrt()
 alternate,_=metric_at([Q(0),Q(0),Q(0)]);state_nonconstant=S.simplify(alternate.det()-H.det());assert state_nonconstant!=0
 return dict(status='checked-correlated-local-symbol-drift-state',common_event_mass=str(eta),same_event_used_once=True,normalized_period_H=[[str(v)for v in row]for row in H.tolist()],metric_derivative_H=[[[str(v)for v in row]for row in M.tolist()]for M in D],geometric_theta_drift=[str(v)for v in btheta],source_Y_symbol=[[str(v)for v in row]for row in AY.tolist()],source_Y_drift=[str(v)for v in bY],full_symbol_residual=str(symbol_res),full_drift_residual=str(drift_res),noise='dY=bY dt+sqrt(2 A_Y) dB, unique positive symmetric root locally',source_density='pi_Y(Y)=exp(-sum Y) mu(theta(Y))/I; I=int_(0,1)^3 mu(phase/12+t/3)dt',I_enclosure=enc(avg),density_at_Y_log2=enc(mu/(8*avg)),density_ratio_to_independent_Gamma1=enc(mu/avg),geometric_volume_theta='(2pi)^3 mu(theta)',mass_simplex_density='S² exp(-S) mu(theta(SP))/I, simplex not independent of S',normalization_uses_Gamma3_Dirichlet111_identity=True,independent_Gamma_stationary_state_rejected=True,state_nonconstant_determinant_witness=str(state_nonconstant),source_rank=3,local_diffusion_cannot_equal_original_nonlocal_Psi=True,subordinate_transport='Psi(L_Y) intertwines Psi(L_geo) only after same stopped/reflected domain; full original periodic-domain/seam map remains absent',original_force_not_derived=True,automatic_promotions=0)
if __name__=='__main__':cli(run)

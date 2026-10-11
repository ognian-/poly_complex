from pathlib import Path
import json, math
import sympy as S
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh

D=Path(__file__).resolve().parent
f1,f2,l1,l2,m11,m21,m22=S.symbols('f1 f2 l1 l2 m11 m21 m22')
F=S.Matrix([f1,f2]); L=S.Matrix([l1,l2]); M=S.Matrix([[m11,0],[m21,m22]])
sq=lambda v:S.Matrix([v[0]**2,v[0]*v[1],v[1]**2])
SM=S.Matrix([[m11*m11,0,0],[m11*m21,m11*m22,0],[m21*m21,2*m21*m22,m22*m22]])
MF=M*F
lower=S.Matrix([2*MF[0]*l1+l1*l1,MF[0]*l2+MF[1]*l1+l1*l2,2*MF[1]*l2+l2*l2])
q2=all(S.expand(v)==0 for v in sq(M*F+L)-SM*sq(F)-lower)
n11,n21,n22,k1,k2=S.symbols('n11 n21 n22 k1 k2')
N=S.Matrix([[n11,0],[n21,n22]]);K=S.Matrix([k1,k2])
cocycle=all(S.expand(v)==0 for v in sq(N*(M*F+L)+K)-sq(N*M*F+N*L+K))
x,y=S.symbols('x y',real=True);mu=S.Function('mu')(x,y);psi=S.sin(2*S.pi*x)*S.sin(2*S.pi*y)
v=S.Matrix([S.diff(psi,y)/mu,-S.diff(psi,x)/mu]);div=S.simplify(S.diff(mu*v[0],x)+S.diff(mu*v[1],y))
vflat=v.subs(mu,1);lie11=S.simplify(2*S.diff(vflat[0],x));lie_value=lie11.subs({x:0,y:0})
assert q2 and cocycle and div==0 and lie_value!=0

# Actual matrix positivity/order and BKM divided differences, numerical logs separate.
sig=np.kron(np.diag([.5,1/3,1/6]),np.eye(3)/3)
X=np.array([[0,1,0],[1,0,0],[0,0,0]],float);Z=np.diag([1.,-1.,0.]);eps=.03
AA=eps*np.kron(X,Z);rho=sig+AA;z=.4;out=sig+z*AA
sv=np.diag(sig)
def logmat(v):
 vals,U=np.linalg.eigh(v);assert min(vals)>0
 return (U*np.log(vals))@U.T
def rel(v):return float(np.trace(v@(logmat(v)-np.diag(np.log(sv)))))
C=float(max(eigvalsh(np.diag(1/np.sqrt(sv))@rho@np.diag(1/np.sqrt(sv)))))
H=0.
for i in range(9):
 for j in range(9):
  fac=1/sv[i] if sv[i]==sv[j] else (math.log(sv[i])-math.log(sv[j]))/(sv[i]-sv[j])
  H+=AA[i,j]**2*fac
defect=rel(rho)-rel(out);bound=(1-z*z)*H/(2*C)
assert defect>bound>0
matrix={'density_min_eigenvalue':float(min(eigvalsh(rho))),'reference_noncommutator_norm':float(np.linalg.norm(sig@AA-AA@sig)),
 'C_relative_order':C,'BKM_H':H,'entropy_defect':defect,'source_lower_bound':bound,
 'strict_pass':True,'E_system_operator_kernel_dimension':9,'centered_operator_dimension':72,
 'original_E81_identified':False}

# Bounded finite-Fourier source6 probe, not an analyticity certificate.
def psi_original(lam):
 if lam==0:return 0.
 return quad(lambda t:.5*math.exp(-t)*math.log1p(.75*lam/(t*t)),0,np.inf,epsabs=1e-9)[0]
ev=np.array([psi_original(4*math.pi**2*n*n)for n in range(65)])
mesh=8192;bands=[]
for size in [8,16,32,64]:
 for u in [.1,.5,1.,4.]:
  mult=u*ev[:size+1]*np.exp(-u*ev[:size+1]);coeff=np.zeros(mesh,dtype=complex)
  coeff[:size+1]=mult;coeff[-size:]=mult[1:][::-1]
  kernel=np.fft.ifft(coeff)*mesh
  zz=np.exp(3j*math.pi/4);res=zz/(zz-ev[:size+1]);rc=np.zeros(mesh,dtype=complex)
  rc[:size+1]=res;rc[-size:]=res[1:][::-1];rk=np.fft.ifft(rc)*mesh
  bands.append({'N':size,'u':u,'scalar_derivative_multiplier_max':float(max(mult)),
   'truncated_kernel_L1_mesh_diagnostic':float(np.mean(np.abs(kernel))),
   'complex_resolvent_kernel_L1_mesh_diagnostic':float(np.mean(np.abs(rk)))})
res={'automatic_promotions':0,'weight10_full_filtered_transition_exact':q2,'weight10_cocycle_exact':cocycle,
 'weighted_toral_conservative_divergence_exact':str(div),'flat_flow_Lie_metric_11_at_origin':str(lie_value),
 'BKM_same_reference_matrix_probe':matrix,
 'finite_Fourier_operator_slice':{'mesh':mesh,'actual_exponent':'original whole Psi','rows':bands,
 'authority':'numerical finite slice diagnostics; no uniform Banach/sector bound or original81 comparison'},
 'gap_derivative_jump_exact':'-2*pi^2; after original Psi multiply by positive Psi_prime(gap)',
 'new_source_claims_promoted':0}
(D/'literal-action-checks-v1.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items()if k!='finite_Fourier_operator_slice'},indent=2))

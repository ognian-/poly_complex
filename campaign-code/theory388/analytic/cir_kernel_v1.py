"""Exact stopped A=1/2,b=0 CIR interface via a Brownian sine kernel."""
from common_v1 import *
def run(d):
 strict(d,'schema epsilon R x y time lambda kappa terms common_event_eta','Theory388CIRKernel-v1');e,z,x,y,t,lam,kap,eta=[rational(d[k])for k in ['epsilon','R','x','y','time','lambda','kappa','common_event_eta']];N=integer(d['terms'],8,256)
 if not 0<e<x<z<=4 or not e<y<z or not Q(1,64)<=t<=4 or min(lam,kap)<0 or max(lam,kap)>Q(1,10) or not 0<eta<1:raise ValueError('fixed stopped interval and nonnegative killing')
 ze=2*ri(e).sqrt();zz=2*ri(z).sqrt();zx=2*ri(x).sqrt();zy=2*ri(y).sqrt();L=zz-ze;r=(zx-ze)/L;s=(zy-ze)/L;H=1-r;Hy=1-s;a=R.pi()**2*ri(t)/L**2
 kernel=2/L*sum((-a*n*n).exp()*(R.pi()*n*r).sin()*(R.pi()*n*s).sin()for n in range(1,N+1));surv=2/(R.pi()*H)*sum((-a*n*n).exp()*(R.pi()*n*r).sin()/n for n in range(1,N+1));tail=(-a*N*N).exp()/(2*a*N);err=2/L*tail;serr=2/(R.pi()*H*N)*tail;cond=(kernel+R(-err.upper(),err.upper()))*Hy/H/ri(y).sqrt();surv+=R(-serr.upper(),serr.upper());atom=1-surv
 k=(Q(1,2)+1)/e;T=(ri(k*(z-e))).exp()/ri(k);unif=T*ri(lam+kap/e)
 return dict(status='checked-conditioned-interior-kernel-with-absorbing-atom',A='1/2',b='0',coordinate='z=2sqrt(x); L=d²/dz²',conditioned_density_dx=enc(cond),interior_survival_mass=enc(surv),lower_exit_atom=enc(atom),normalization='interior mass + lower-exit atom =1 exactly by Doob H harmonic; upper exit atom0',series_tail_bound=enc(serr),uniform_joint_killing_error=enc(unif),conditioned_joint_killing_error=enc(unif/H),product_kernel='P_history(event)*Q_t^H(x,dy); eta appears once and conditioning divides by eta once',common_event_eta=str(eta),epsilon_to_zero_entrance='probability started at absorbing0 isdelta0; nontrivial excursion entrance requires separate scale-normalized sigma-finite law',inverse_radius_zero_clock_finite=False,full_general_A_b_kernel=False)
if __name__=='__main__':cli(run)

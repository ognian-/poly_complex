"""Nonfaithful actual noncentral endpoint, fixed-tail-marginal regularization."""
from sage.all import *
import importlib.util
from service_common_v1 import run,rational,pin
sp=importlib.util.spec_from_file_location('noncentral428','campaign-code/theory428/analytic/noncentral_entropy_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
R=RealBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','head_pair','tail_level','time','regularization'}or z['schema']!='Theory430EntropyBoundaryRequest-v1'or z['receiver']!='actual81-UHF-noncentral-nonfaithful-fixed-tail-marginal':raise ValueError('exact nonfaithful receiver required')
 ij=z['head_pair'];n=z['tail_level'];t=rational(z['time'],QQ,QQ(1)/2**20,1);eps=rational(z['regularization'],QQ,QQ(1)/1024,QQ(1)/2)
 if type(ij)is not list or len(ij)!=2 or any(type(i)is not int or not 0<=i<81 for i in ij)or ij[0]>=ij[1]or old.pi[ij[0]]==old.pi[ij[1]]or type(n)is not int or not 1<=n<=8:raise ValueError('unequal actual head pair and literal taillevel required')
 i,j=ij;p=R(old.pi[i]);q=R(old.pi[j]);di=2 if i<40 else 1;dj=2 if j<40 else 1;lam=R(old.psi(old.C(16**n)))+R((old.G[i,i]+old.G[j,j])/2+QQ((di-dj)**2)/2+QQ(2*di*dj)/2**n)
 def quantities(coh):
  gap=((p-q)**2+4*p*q*coh**2).sqrt();plus=(p+q+gap)/2;minus=(p+q-gap)/2
  ent=plus*plus.log()+minus*minus.log()-p*p.log()-q*q.log();prod=2*lam*p*q*coh**2/gap*(plus/minus).log();return ent,prod,minus
 H,P,minor=quantities((-lam*t).exp());He,Pe,_=quantities(R(1-eps));H0=(p+q)*(p+q).log()-p*p.log()-q*q.log();assert H.lower()>0 and P.lower()>0 and minor.lower()>0 and((1-eps)*H0-He).lower()>0
 lead=2*lam*p*q/(p+q)
 return dict(schema='Theory430EntropyBoundaryOutput-v1',status='PASS',request=z,ordinary_head_trace_density='rho=sigma0+sqrt(pi_i*pi_j)(Eij+Eji) tensor Z_n tensor v; sigma0=diag(pi),tr(v)=0,v²=1. Normalized-head-trace r=81rho.',fixed_tail_conditional_marginal=True,initial_block_determinants_exact_zero=True,initial_entropy=str(H0),positive_time_entropy=str(H),positive_time_production=str(P),positive_time_minimum_block_eigenvalue=str(minor),actual_decay_eigenvalue=str(lam),production_log_singularity_coefficient=str(lead),endpoint_result='P(t)=2lambda*pi_i*pi_j/(pi_i+pi_j)*log(1/t)+O(1) as tdown0. Entropy is finite at0 but has right derivative -infinity, so a finite C1 extension to all nonfaithful states is false.',improper_integrated_identity='D(rho_t||sigma0)=D(rho_0||sigma0)-integral_0^t P(s) ds; log singularity integrable. Proved by faithful identity on[tau,t] and tau->0.',regularized_entropy=str(He),regularized_production=str(Pe),regularization='rho_epsilon=(1-epsilon)rho+epsilon*sigma0 preserves the exact conditional tail marginal and trace, and is faithful. Its entropy is <=(1-epsilon)D(rho||sigma0).',guard='This is an explicit finite-mode nonfaithful family, not a maximal unbounded log-domain theorem; no sharp original MLSI or typeIII extension.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

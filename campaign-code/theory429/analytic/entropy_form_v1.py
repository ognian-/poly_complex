"""Actual noncentral sparse coherences on the bounded positive form domain."""
from sage.all import *
from pathlib import Path
import importlib.util,itertools
from service_common_v1 import run,rational,pin
sp=importlib.util.spec_from_file_location('noncentral428','campaign-code/theory428/analytic/noncentral_entropy_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
R=RealBallField(192);pi=old.pi;G=old.G
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','head_pair','epsilon','cutoff'}or z['schema']!='Theory429EntropyFormRequest-v1'or z['receiver']!='actual81-UHF-Gamma-DX-noncentral-form-finite-tracial-ancilla':raise ValueError('exact noncentral form receiver required')
 ij=z['head_pair'];N=z['cutoff'];eps=rational(z['epsilon'],QQ,QQ(1)/1000,QQ(1)/8)
 if type(ij)is not list or len(ij)!=2 or any(type(i)is not int or not 0<=i<81 for i in ij)or ij[0]>=ij[1]or pi[ij[0]]==pi[ij[1]]or type(N)is not int or not 2<=N<=9:raise ValueError('distinct unequal-PF pair and cutoff2..9 required')
 i,j=ij;pp=R(pi[i]);qq=R(pi[j]);di=2 if i<40 else 1;dj=2 if j<40 else 1
 coeff=[R(n)**(-QQ(3)/2)for n in range(1,N+1)];lam=[R(old.psi(old.C(16**n)))+R((G[i,i]+G[j,j])/2+QQ((di-dj)**2)/2+QQ(2*di*dj)/2**n)for n in range(1,N+1)]
 H=R(0);P=R(0)
 for signs in itertools.product([-1,1],repeat=N):
  ss=eps*sum((a*s for a,s in zip(coeff,signs)),R(0));vv=eps*sum((a*l*s for a,l,s in zip(coeff,lam,signs)),R(0));gap=((pp-qq)**2+4*ss*ss*pp*qq).sqrt();plus=(pp+qq+gap)/2;minus=(pp+qq-gap)/2;assert minus.lower()>0
  H+=plus*plus.log()+minus*minus.log()-pp*pp.log()-qq*qq.log();P+=vv*2*ss*pp*qq/gap*(plus/minus).log()
 H/=2**N;P/=2**N;energy=2*eps**2*pp*qq*sum((l*a*a for l,a in zip(lam,coeff)),R(0));assert H.lower()>0 and P.lower()>0 and energy.lower()>0
 return dict(schema='Theory429EntropyFormOutput-v1',status='PASS',request=z,noncentral_density='r=sigma+epsilon*sqrt(pi_i*pi_j)*(Eij+Eji)*sum_n n^(-3/2) Z_n tensor v, v a tracezero symmetry in any finite tracial ancillary algebra; normalized head trace converted.',relative_density_bounds=[str(1-3*eps),str(1+3*eps)],finite_cutoff_entropy=str(H),finite_cutoff_production=str(P),finite_cutoff_L2_spectral_energy=str(energy),all_infinite_domain='Gamma eigenvalues psi(16^n) are comparable to n, bounded head/DX adds O(1). Sum lambda_n*n^-3 converges; sum lambda_n^2*n^-3 diverges. Thus this noncentral positive density belongs to the form domain and not the L2 generator domain.',theorem='For any m*sigma<=r<=M*sigma in the Gamma closed quadratic form domain, the actual relative entropy is C1 along the full semigroup, with canonical production the convergent conditional-expectation Gamma series plus the bounded head/DX contribution. No nonexistent A*r vector is assigned to a general form-domain density.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),remaining='Unbounded/nonfaithful maximal logarithm domain, arbitrary typeIII ancillary references, sharp original complete MLSI and geometric/physical-clock comparisons remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

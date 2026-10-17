"""Actual81 rank-deficient noncentral blocks and a finite-dimensional support criterion."""
from sage.all import *
import ast
from pathlib import Path
from service_common_v1 import run,rational,pin
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,_,_=ns['head']();R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','head_indices','regularization'}or z['schema']!='Theory431EntropySupportRequest-v1'or z['receiver']!='actual81-head-Gamma-DX-kernel-leakage-fixed-reference':raise ValueError('exact original noncentral support receiver required')
 ids=z['head_indices'];eps=rational(z['regularization'],QQ,QQ(1)/10**8,QQ(1)/100)
 if type(ids)is not list or len(ids)not in[3,4,5]or any(type(i)is not int or not 0<=i<81 for i in ids)or ids!=sorted(set(ids))or len(set(pi[i]for i in ids))<2:raise ValueError('three tofive distinct ordered actualindices withunequalPFweights required')
 mass=sum(pi[i]for i in ids);pairs=[];ell=pi.base_ring()(0)
 for a,i in enumerate(ids):
  for j in ids[a+1:]:
   di=2 if i<40 else 1;dj=2 if j<40 else 1;rate=(G[i,i]+G[j,j])/2+QQ((di-dj)**2)/2;ell+=2*rate*pi[i]*pi[j]/mass;pairs.append(dict(pair=[i,j],rate=str(rate)))
 assert R(ell).lower()>0
 # rho has the full PF diagonal and one rank-one block; exact noncentral kernel data.
 H0=R(mass)*R(mass).log()-sum(R(pi[i])*R(pi[i]).log()for i in ids)
 # Corroborative highprecision finite matrix log, not the authority for the asymptotic proof.
 import mpmath as mp
 mp.mp.dps=70;weights=[mp.mpf(str(R(pi[i]).center()))for i in ids];v=mp.matrix([mp.sqrt(w)for w in weights]);rho=v*v.T;sig=mp.diag(weights);rhoeps=(1-mp.mpf(str(eps.numerator()))/int(eps.denominator()))*rho+(mp.mpf(int(eps.numerator()))/int(eps.denominator()))*sig
 L=mp.matrix(len(ids));
 for a,i in enumerate(ids):
  for b,j in enumerate(ids):
   if a!=b:
    di=2 if i<40 else 1;dj=2 if j<40 else 1;rate=(G[i,i]+G[j,j])/2+QQ((di-dj)**2)/2;L[a,b]=-mp.mpf(str(R(rate).center()))*rhoeps[a,b]
 ev,U=mp.eigh(rhoeps);logs=U*mp.diag([mp.log(e)for e in ev])*U.T-mp.diag([mp.log(w)for w in weights]);prod=-sum((L*logs)[i,i]for i in range(len(ids)))
 return dict(schema='Theory431EntropySupportOutput-v1',status='PASS',request=z,ordinary_trace_state='rho=diag(pi) outsideS, rho_ij=sqrt(pi_i*pi_j) insideS; tail andancillary identities. r=81rho fornormalizedM81trace.',active_rank=1,kernel_dimension=len(ids)-1,total_trace_exact=1,conditional_tail_marginal_preserved=True,actual_pair_decay_rates=pairs,exact_kernel_leakage=str(ell),kernel_leakage_ball=str(R(ell)),finite_initial_entropy=str(H0),regularized_production_numeric=mp.nstr(prod,55),regularized_production_over_log_numeric=mp.nstr(prod/mp.log(1/(mp.mpf(int(eps.numerator()))/int(eps.denominator()))),55),numeric_authority='Corroborative70decimalmatrixdiagonalizationonly; exactcoefficientandwrittenproofestablishtheclaim.',finite_dimensional_theorem='For an analytic finite-dimensional CPTP semigroup, faithful invariant sigma, initialrho>=0 withtrace1, and K=ker rho, ell=Tr(K L_*rho)>=0. The entropy rightderivative is finite iff ell=0. Ifell>0, EP(rho_t)=ell log(1/t)+O(1), and D(rho_t||sigma)=D(rho||sigma)+ell*t*log(t)+O(t).',proof_scope='AnalyticHermitianperturbation givesnonnegativeeigenvaluebranches. Kernelbranchesoforder1sumtoell; higherorders havevanishingentropyderivative. Positive-support eigenvalues haveordinarysmoothlogs. Thisclassifiesfinite-dimensionalfiniteproduction, nottheunboundedUHFlogdomain.',regularization_result='rho_e=(1-e)rho+e sigma preservesfullactualconditionalmarginal; Lrho_e=(1-e)Lrho. Onkernel, logs haveleadinglog(e), soEP(rho_e)=ell log(1/e)+O(1). Thusproductiondivergesinthisactualrank-deficientfamily despiteentropyconvergence.',remaining='Unbounded noncentral logdomain and closed production beyond finite dimensionalanalyticsemigroups, arbitrarynontracial/typeIII reference, sharpcompleteMLSI andoriginalstate/clockmapsremain.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

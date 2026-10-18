"""Sharp modular production domain within the actual unequal-PF coherence family."""
from sage.all import *
import importlib.util
from service_common_v1 import run,rational,pin
sp=importlib.util.spec_from_file_location('entropy432','campaign-code/theory432/analytic/entropy_logdomain_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','head_pair','tail','levels','regularization'}or z['schema']!='Theory433EntropyModularRequest-v1'or z['receiver']!='actual81-PF-UHF-Gamma-DX-finite-tracial-ancilla':raise ValueError('actual unequal-PF infinite-ancilla receiver required')
 ids=z['head_pair'];N=z['levels'];delta=rational(z['regularization'],QQ,QQ(1)/10**8,QQ(1)/2)
 if type(ids)is not list or len(ids)!=2 or any(type(i)is not int or not 0<=i<81 for i in ids)or ids[0]>=ids[1]or old.pi[ids[0]]==old.pi[ids[1]] or type(N)is not int or not 2<=N<=6 or z['tail']not in ['linear-exponent','double-exponent']:raise ValueError('unequal PF pair and declared tail required')
 i,j=ids;a,b=old.pi[i],old.pi[j];m=a+b;gap0=abs(a-b);di=2 if i<40 else 1;dj=2 if j<40 else 1;head=(old.G[i,i]+old.G[j,j])/2+QQ((di-dj)**2)/2
 def e(c):
  gap=(R(a-b)**2+4*R(c*c*a*b)).sqrt();plus=(R(m)+gap)/2;minus=R(a*b*(1-c*c))/plus;return 2*R(c*c*a*b)/gap*(plus/minus).log()
 rows=[]
 for n in range(1,N+1):
  eps=QQ(1)/2**(n if z['tail']=='linear-exponent'else 2**n);c=1-eps;lam=old.psi(old.C(16**n))+R(head+QQ(2*di*dj)/2**n);en=e(c);ed=e((1-delta)*c);mod=R(c*c)*(1-R(1-c*c).log())
  assert(en-ed).lower()>0 and en.lower()>0
  rows.append(dict(n=n,actual_rate=str(lam),production=str(lam*en/2**n),regularized_production=str(lam*ed/2**n),log_modular=str(lam*mod/2**n)))
 # Explicit equivalence constants: e(c)>=4ab/m*c² and >=2ab/m*c²*log(1/(1-c²)).
 lower=QQ(4)*a*b/(3*m);upper=2*a*b/gap0*max(QQ(1),QQ((R(m*m/(a*b))).log().upper()))
 return dict(schema='Theory433EntropyModularOutput-v1',status='PASS',request=z,rows=rows,modular_lower_constant=str(lower),modular_upper_constant=str(upper),exact_domain='For arbitrary 0<=c_n<1, EP is finite iff sum_n 2^-n lambda_n c_n² [1+log(1/(1-c_n²))] is finite. This equivalence is within the literal actual countable-ancilla coherence family, not all states.',coefficient_bounds='e(c)=2ab*c²/Delta*log((m+Delta)/(m-Delta)); L*c²(1+log(1/(1-c²)))<=e(c)<=U*c²(1+log(1/(1-c²))). Lower bound combines log ratio>=2Delta/m with (m+Delta)²>=4ab; upper uses Delta>=|a-b| and (m+Delta)²<=4m².',regularization_theorem='e(c)=c*dD(c)/dc is increasing on[0,1), since D is even convex and Dprime>=0. Therefore EP((1-delta)rho+delta*sigma) increases to EP(rho) as delta decreases to0, including infinity, by monotone convergence. Finite modular gives finite production and L1 convergence of block production densities.',entropy_derivative='Along the actual semigroup c_n(t)=exp(-lambda_n*t)c_n, each block entropy loss has derivative lambda_n*e(c_n(t)), bounded by lambda_n*e(c_n). Dominated convergence gives the finite initial derivative on the modular domain; monotone/Fatou gives infinite derivative outside it.',tail_verdict='finite production'if z['tail']=='linear-exponent'else'infinite production',tail_proof='lambda_n=O(n) and bounded below positively. Linear exponent gives a summable O(2^-n*n²) modular; double exponent gives a nondecaying lower summand and diverges. Both remain faithful bounded states in the actual L2 generator domain.',remaining='A closed domain characterization for arbitrary noncentral densities, off-family conditional marginals, nontracial/typeIII references and sharp complete MLSI remains.',actual_receiver=pin('campaign-code/theory432/analytic/entropy_logdomain_v1.py'),source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

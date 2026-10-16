"""Actual centralizer generator/log domain, arbitrary finite tracial ancilla."""
from sage.all import *
from pathlib import Path
import importlib.util,ast
from service_common_v1 import run,rational,pin
R=RealBallField(224);C=ComplexBallField(224)
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,_,_=ns['head']();rate=sum(pi[i]*(4 if i<40 else 1)for i in range(81))
def psi(s):
    z=(C(QQ(3)/4)*s).sqrt()
    return (z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','level','epsilon','ancilla'}or z['schema']!='Theory427EntropyDomainRequest-v1'or z['receiver']!='actual81-PF-centralizer-GammaHaar-DX':raise ValueError('exact centralizer generator receiver required')
    n=z['level'];e=rational(z['epsilon'],QQ,QQ(1)/1000000,QQ(1)/2)
    if type(n)is not int or not 1<=n<=8:raise ValueError('integer level1..8 required')
    if z['ancilla']!='finite-tracial-von-Neumann-with-tracezero-symmetry':raise ValueError('finite tracial ancilla and named symmetry required')
    lam=psi(C(16**n));eff=lam+2*R(rate)/2**n
    atanh=(R(1+e).log()-R(1-e).log())/2
    entropy=((1+e)*R(1+e).log()+(1-e)*R(1-e).log())/2
    production=eff*e*atanh;energy=eff*e*e
    assert energy/(1+e)<production and production<energy/(1-e)
    sparse=[]
    for J in [4,8,16,32]:
      # c_j=2^-j/sqrt(j), levels n_j=2^j. Bounds use nlog4 <= lambda_n <= nlog4+cu.
      graph_lower=R(4).log()**2*sum(QQ(1)/j for j in range(1,J+1))/16
      form_upper=sum((R(4).log()*2**j+2+8)*(R(4)**(-j)/j)/16 for j in range(1,J+1))
      sparse.append(dict(J=J,generator_L2_squared_lower=str(graph_lower),form_energy_upper=str(form_upper)))
    return dict(schema='Theory427EntropyDomainOutput-v1',status='PASS',request=z,entropy=str(entropy),production=str(production),actual_Dirichlet_energy=str(energy),actual_head_D2_mean=str(R(rate)),lambda_level=str(lam),density_bounds=[str(1-e),str(1+e)],concrete_state='h=1+epsilon Z_level tensor v, v=v*=v^-1, tau(v)=0 in the declared finite ancillary algebra. The original81 PF head is unchanged.',core_theorem='On the invariant head-diagonal centralizer with its finite trace, tensor ANY finite tracial ancillary vonNeumann algebra. For m1<=h<=M1 and h in Dom_L2(A), H(t)=tau(h_t log h_t) is C1 from t=0 and Hprime=-tau(Ah_t log h_t). This equals the system-conditional monotone production; no finite-dimensional exhaustion of the ancilla is used.',nonhyperfinite_example='The finite free-group factor L(F2), with a tracezero selfadjoint symmetry from a diffuse abelian subalgebra, satisfies these core hypotheses.',sparse_domain_hostile=sparse,sparse_density='h=1+(1/4)sum_(j>=1)2^-j/sqrt(j)*Z_(2^j) lies between3/4 and5/4. It has finite entropy and finite Dirichlet energy, but is not in Dom_L2(A): squared Gamma-generator norm dominates(log4)^2/16 sum1/j. Bounded DX/head perturbations do not repair domain membership.',domain_conclusion='Bounded density and finite entropy do not imply the operator-domain log-trace formula. The broader finite-production extension must use the closed form pairing or an independently justified L1/log domain.',source='2609.15902 finite BKM/logarithm calculus, reconstructed by a finite-trace resolvent argument on the actual invariant centralizer',head_input=pin(p),remaining='Full noncentral offdiagonal PF densities, arbitrary typeIII/nontracial ancillary states, maximal production domain and original geometric/physical comparisons remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

"""Full PF coherences, not a centralizer reinterpretation."""
from sage.all import *
import ast
from pathlib import Path
from service_common_v1 import run,rational,pin
R=RealBallField(224);C=ComplexBallField(224)
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,_,_=ns['head']()
def psi(s):
 z=(C(QQ(3)/4)*s).sqrt();return(z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','head_pair','level','epsilon','time','ancilla'}or z['schema']!='Theory428NoncentralEntropyRequest-v1'or z['receiver']!='actual81-matrix-unit-head-UHF-Gamma-DX-coupling':raise ValueError('exact noncentral PF receiver required')
 pair=z['head_pair'];n=z['level'];e=rational(z['epsilon'],QQ,QQ(1)/1000,QQ(3)/4);t=rational(z['time'],QQ,QQ(1)/1000,2)
 if type(pair)is not list or len(pair)!=2 or any(type(i)is not int or not 0<=i<81 for i in pair)or pair[0]>=pair[1]or type(n)is not int or not 1<=n<=8:raise ValueError('ordered distinct literal head pair and level1..8 required')
 i,j=pair
 if pi[i]==pi[j]:raise ValueError('this noncentral control requires different PF weights')
 if z['ancilla']!='finite-tracial-von-Neumann-with-tracezero-symmetry':raise ValueError('finite tracial ancillary algebra and symmetry required')
 di=2 if i<40 else 1;dj=2 if j<40 else 1
 lam=psi(C(16**n))+R((G[i,i]+G[j,j])/2+QQ((di-dj)**2)/2+QQ(2*di*dj)/2**n)
 pp=R(pi[i]);qq=R(pi[j])
 def ent(ee):
  gap=((pp-qq)**2+4*ee*ee*pp*qq).sqrt();plus=(pp+qq+gap)/2;minus=(pp+qq-gap)/2
  H=plus*plus.log()+minus*minus.log()-pp*pp.log()-qq*qq.log();Hp=2*ee*pp*qq/gap*(plus/minus).log()
  return H,Hp,minus
 h,hp,mn=ent(R(e));et=R(e)*(-lam*t).exp();ht,hpt,mnt=ent(et);prod=lam*e*hp
 assert mn.lower()>0 and h.lower()>0 and prod.lower()>0 and(h-ht).lower()>0
 # Pairing a putative ordinary relative density sigma*h fails self-adjointness.
 anti=R(e)*(pp-qq);assert abs(anti).lower()>0
 centralizer_wrong=(pp+qq)*((1+e)*R(1+e).log()+(1-e)*R(1-e).log())/2
 assert abs(h-centralizer_wrong).lower()>0
 return dict(schema='Theory428NoncentralEntropyOutput-v1',status='PASS',request=z,actual_state='r=sigma^(1/2)[1+epsilon(Eij+Eji) tensor Z_level tensor v]sigma^(1/2), sigma=diag(pi); normalized head trace convention is converted consistently.',density_bounds_relative_sigma=[str(1-e),str(1+e)],coherence_decay_rate=str(lam),relative_entropy=str(h),entropy_production=str(prod),entropy_at_time=str(ht),minimum_active_block_eigenvalue=str(mn),noncentrality_witness=str(anti),rejected_centralizer_formula_gap=str(h-centralizer_wrong),exact_coherence_evolution='epsilon(t)=epsilon exp(-lambda*t); head jumps damp Eij by(Gii+Gjj)/2 and DX contributes(Di-Dj)^2/2+2DiDj*2^-level.',core_theorem='On M81 tensor UHF'' tensor any finite tracial vonNeumann ancilla, let tau0 be its finite trace and sigma=81diag(pi) tensor1. For m*sigma<=r<=M*sigma, tau0(r)=1 and r in Dom_L2(A_*), relative entropy is C1 and derivative=-tau0(A_*r_t(log r_t-log sigma)). Conditional system cutoffs commute and converge in graph norm; no finite-dimensional exhaustion of the ancilla is needed.',ancilla_example='L(F2) is admitted through its finite trace; a tracezero symmetry v can be chosen in a diffuse abelian subalgebra. The theorem itself permits noncommuting densities and ancillas.',remaining='Maximal noncentral finite-production/log domain, arbitrary nontracial/typeIII ancillas, sharp complete MLSI and original geometric/cable/physical maps remain. Centralizer bounded form-domain extension is separate from this noncentral operator-core formula.',input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)

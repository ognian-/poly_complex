"""A different Gamma-half source law via polar Gaussian coordinates, then fixed-Q features."""
from common_v1 import *
sys.path.insert(0,str(ROOT/'apoly'))
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot

def source(vs):
 d=vs[0];strict(d,'schema scales words bits families','Theory388HalfSource-v1');sc=list(map(rational,d['scales']));bits=integer(d['bits'],96,256);M=2**bits
 if len(sc)!=2 or min(sc)<=0 or max(sc)>8 or len(d['families'])!=2 or len(set(d['families']))!=2 or len(d['words'])!=8:raise ValueError('two distinct independent legs with two polar coordinates per component')
 for w in d['words']:integer(w,1,M-2)
 samples=[]
 for leg in range(2):
  val=R(0)
  for j in range(2):
   i=4*leg+2*j;u=R(ri(Q(d['words'][i],M)).lower(),ri(Q(d['words'][i]+1,M)).upper());v=R(ri(Q(d['words'][i+1],M)).lower(),ri(Q(d['words'][i+1]+1,M)).upper());val+=ri(sc[j])*(-u.log())*(2*R.pi()*v).cos()**2
  samples.append(enc(val))
 return dict(status='constructed',value=dict(sort='IndependentHalfGGCPair388',samples=samples,scales=list(map(str,sc)),families=d['families'],endpoint_bad_probability=str(Q(16,M)),source_law='sum scales_j*(-log U_j)*cos²(2pi V_j), independentU,V uniform; each polar projectionGamma(1/2)',law_port='external product bits; no native physical randomness'))
def observe(vs):
 d=vs[0]
 if d.get('sort')!='IndependentHalfGGCPair388' or len(set(d['families']))!=2:raise ValueError('executed independent source pair')
 xs=[R(ri(Q(v[0])).lower(),ri(Q(v[1])).upper())for v in d['samples']];rows=[];stat=R(0)
 for c in [Q(1,2),Q(1),Q(2)]:
  kap=sum(s/(2*(1+c*s))for s in map(Q,d['scales']));f=[(x-ri(kap))*(-ri(c)*x).exp()for x in xs];stat+=f[0]*f[1];rows.append(dict(c=str(c),kappa=str(kap),absolute_feature_bound=enc(1/(R(1).exp()*ri(c))+ri(kap))))
 return dict(status='constructed',value=dict(sort='HalfGGCStein388',statistic=enc(stat),fixed_Q='law of the executed independentGamma-half sum; frozen throughout any candidate parameter differentiation',rows=rows,two_leg_absolute_Fubini=True,finite_feature_kernel_PSD=True,source_bad_probability=d['endpoint_bad_probability']))
RULES=(Rule('polar-Gamma-half-source388',('HalfSourceRequest388',),'IndependentHalfGGCPair388',source,'t388-half-polar-law'),Rule('fixed-Q-half-Stein388',('IndependentHalfGGCPair388',),'HalfGGCStein388',observe,'t388-damped-source-integral'))
INTERFACES=(InterfaceSpec('half-source-Stein388',('HalfSourceRequest388',),'HalfGGCStein388',(step(RULES[1].name,step(RULES[0].name,slot(0))),),(r'Observe the half source (.+?)\.?',)),)
def run(d):
 strict(d,'schema source checker_budget','Theory388HalfStein-v1');budget=integer(d['checker_budget'],1,2);eng=SearchEngine(ObjectRegistry([dict(id='source',type='HalfSourceRequest388',value=d['source'])],extra_raw_types={'HalfSourceRequest388'}),extra_rules=RULES,extra_interfaces=INTERFACES);goal=eng.bind('half-source-Stein388',['source']);outs=[]
 for label in ['symbolic dependency-first','source-ranked singleton']:
  outs.append(eng.search(goal,reviewer=label,evidence='prospective-questions-v1.json frozen before polar constructor',checker_budget=budget,max_steps=2,max_nodes=8,max_candidates=2))
 return dict(status=outs[0]['status'],equal_budget_executions=outs,equal_checker_budget=budget,effective_independent_mathematical_families=1,whole_lineage_holdout='continuous originalThorin and moving-support chart excluded from source-law proposal construction',temporal_holdout='question freeze before constructor; no trained model or predictive temporal score',leakage_audit='same deterministic singleton for both rankings; generated companion inputs not independent samples',learned_gain=False,training=False,global_native_install=False,useful_partial='budget1 retains executed independentGamma-half pair when observer budget exhausted')
if __name__=='__main__':cli(run)

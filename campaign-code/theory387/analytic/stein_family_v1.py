"""New finite-GGC source family and damped two-leg observer in an actual local typed engine."""
from common_v1 import *
import sys
sys.path.insert(0,str(ROOT/'apoly'))
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot

def produce(vs):
 try:
  d=vs[0];strict(d,'schema scales left_words right_words bits families','Theory387FiniteGGCSource-v1');bits=integer(d['bits'],64,256);scales=list(map(rational,d['scales']))
  if len(scales)!=2 or min(scales)<=0 or max(scales)>8 or len(set(d['families']))!=2:raise ValueError('two positive scales and disjoint source families')
  M=2**bits;samples=[]
  for name in ['left_words','right_words']:
   if len(d[name])!=2:raise ValueError('two independent exponentials per leg')
   terms=[]
   for w,c in zip(d[name],scales):
    integer(w,1,M-2);u=R(ri(Q(w,M)).lower(),ri(Q(w+1,M)).upper());terms.append(-ri(c)*u.log())
   samples.append(enc(sum(terms)))
  return dict(status='constructed',value=dict(sort='IndependentFiniteGGCPair387',samples=samples,scales=list(map(str,scales)),families=d['families'],source_law='independent scale1 Gamma(1) components times declared positive support scales',source_bad_probability=str(Q(8,M)),source_premise='disjoint product fair bits external premise',automatic_promotions=0))
 except (ValueError,KeyError,TypeError)as e:return dict(status='rejected',value={'reason':str(e)})
def observe(vs):
 d=vs[0]
 if d.get('sort')!='IndependentFiniteGGCPair387' or len(set(d['families']))!=2:return dict(status='rejected',value={'reason':'executed independent family required'})
 samples=[R(ri(Q(v[0])).lower(),ri(Q(v[1])).upper())for v in d['samples']];rows=[];stat=R(0);error=R(0)
 for c in [Q(1,2),Q(1),Q(2)]:
  k=sum(s/(1+c*s)for s in map(Q,d['scales']));features=[(x-ri(k))*(-ri(c)*x).exp()for x in samples];bound=1/(R(1).exp()*ri(c))+ri(k);stat+=features[0]*features[1];error+=4*bound**2*ri(Q(d['source_bad_probability']));rows.append(dict(c=str(c),kappa=str(k),feature_bound=enc(bound)))
 return dict(status='constructed',value=dict(sort='DampedFiniteGGCKernel387',statistic=enc(stat),rows=rows,unconditional_endpoint_coupling_error=enc(error),kernel_PSD=True,both_iterated_integrals_absolutely_bounded=True,finite_feature_ID=False))
RULES=(Rule('finite-GGC-independent-source387',('DeclaredFiniteGGC387',),'IndependentFiniteGGCPair387',produce,'t387-finite-GGC-source'),Rule('finite-GGC-damped-observer387',('IndependentFiniteGGCPair387',),'DampedFiniteGGCKernel387',observe,'t387-damped-GGC-source-observer'))
INTERFACES=(InterfaceSpec('finite-GGC-discrepancy387',('DeclaredFiniteGGC387',),'DampedFiniteGGCKernel387',(step(RULES[1].name,step(RULES[0].name,slot(0))),),(r'Compare the damped independent law from (.+?)\.?',)),)
def run(d):
 strict(d,'schema question source checker_budget','Theory387ProspectiveStein-v1');budget=integer(d['checker_budget'],1,2)
 eng=SearchEngine(ObjectRegistry([dict(id='source',type='DeclaredFiniteGGC387',value=d['source'])],extra_raw_types={'DeclaredFiniteGGC387'}),extra_rules=RULES,extra_interfaces=INTERFACES,pins={str(Path(__file__).relative_to(ROOT)):hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
 binding=eng.translate(d['question'])
 if binding['status']!='bound':return dict(status=binding['status'],translation=binding,automatic_promotions=0)
 goal=binding['goal']
 out=eng.search(goal,reviewer='advisory bounded local mechanism execution',evidence='prospective-questions-v1.json before source-family constructor',checker_budget=budget,max_steps=2,max_nodes=8,max_candidates=2)
 ranked=eng.search(goal,reviewer='fixed source-reviewed candidate ranking: singleton tie',evidence='same frozen raw goal and checker budget; no training',checker_budget=budget,max_steps=2,max_nodes=8,max_candidates=2)
 assert out['checker_calls']==ranked['checker_calls'] and out['status']==ranked['status']
 return dict(status=out['status'],actual_local_engine=out,actual_fixed_ranked_engine=ranked,equal_checker_budget=budget,raw_question=d['question'],desired_AST_supplied=False,installed_native_rules=0,equal_budget_ranked_comparison='symbolic and fixed source-reviewed ranking have one valid dependency-closed program; exact tie, no learned superiority claimed',training=False,holdout_family='finite atomic GGC from independent exponentials; original continuousThorin-u2 excluded',effective_sample_size=1,temporal_holdout='question freeze precedes constructor; no training-set temporal performance estimate',automatic_promotions=0)
if __name__=='__main__':cli(run)

"""Unadmitted two-rule draft using the actual object-bound planner/executor.

Only the source premise sort is raw. Intermediate retained-law ports are produced
by execution and cannot be injected as raw certificates. No atlas is changed.
"""
from common_v1 import *
import sys,runpy,hashlib
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'));sys.path.append(str(ROOT/'campaign-code/theory383/analytic'))
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,ref,GoalBinding
producer=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/independent_thorin_v1.py'))['run'];jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def source_call(vs):
 try:
  d=vs[0]
  if not isinstance(d,dict) or set(d)!={'schema','product_source_id','left_family','right_family','physical_source_claim','producer','requested_tail','max_features'} or d['schema']!='Theory386DeclaredThorinSource-v1':raise ValueError('source schema')
  if not all(isinstance(d[k],str) and 0<len(d[k])<=80 for k in ['product_source_id','left_family','right_family']):raise ValueError('named source coordinates')
  if d['left_family']==d['right_family'] or d['physical_source_claim']!='external-product-measure-premise-no-certification':raise ValueError('disjoint independent source families required')
  cap=integer(d['max_features'],1,16);tail=rational(d['requested_tail'])
  if not 0<tail<1:raise ValueError('positive requested uniform tail')
  m=1
  while m<cap and Q(1,2**m)>tail:m+=1
  if not isinstance(d['producer'],dict):raise ValueError('producer object')
  if d['producer'].get('observers')!=['1']:raise ValueError('source stage fixed auxiliary observer')
  o=producer(d['producer'])
  if not isinstance(o,dict) or o.get('status')!='checked-producer-and-observer':raise ValueError('original source producer did not return checked-producer-and-observer')
  value=dict(output_sort='RetainedOriginalU2ThorinPair386',source=dict(id=d['product_source_id'],left=d['left_family'],right=d['right_family'],premise=d['physical_source_claim']),feature_count=m,requested_tail=str(tail),max_features=cap,producer=o,automatic_promotions=0)
  value['retained_digest']=hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
  return dict(status='constructed',value=value)
 except (ValueError,TypeError,KeyError) as e:return dict(status='rejected',value=dict(reason=str(e),automatic_promotions=0))
def observer_call(vs):
 try:
  d=vs[0]
  if not isinstance(d,dict) or d.get('output_sort')!='RetainedOriginalU2ThorinPair386':raise ValueError('executed retained law sort')
  if set(d)!={'output_sort','source','feature_count','requested_tail','max_features','producer','automatic_promotions','retained_digest'} or d['retained_digest']!=hashlib.sha256(json.dumps({k:v for k,v in d.items() if k!='retained_digest'},sort_keys=True,separators=(',',':')).encode()).hexdigest():raise ValueError('retained source/history digest mismatch; digest is integrity only, typed runtime supplies provenance')
  m=integer(d['feature_count'],1,16);o=d['producer'];x=Q(o['left_sample']);y=Q(o['right_sample'])
  def interval(z):return R(ri(Q(z[0])).lower(),ri(Q(z[1])).upper())
  beta=interval(o['coupling_bad_probability_per_leg']);dx=interval(o['good_event_absolute_sample_error']);k1=jet(Q(1),Q(2),64,24)[1];Bstar=1/R(1).exp()+k1;stat=R(0);error=R(0);rows=[]
  for j in range(1,m+1):
   c=Q(1)+Q(1,j+1);k=jet(c,Q(2),64,24)[1];w=ri(Q(1,2**j))/Bstar**2;hx=(ri(x)-k)*(-ri(c*x)).exp();hy=(ri(y)-k)*(-ri(c*y)).exp();bound=1/(ri(c)*R(1).exp())+k;eta=(2+ri(c)*k)*dx+2*bound*beta;stat+=w*hx*hy;error+=2*w*bound*eta;rows.append(dict(damping=str(c),weight=enc(w),feature_bound=enc(bound)))
  return dict(status='constructed' if Q(1,2**m)<=Q(d['requested_tail']) else 'budget-stop',value=dict(output_sort='GrowingBoundedOriginalSteinKernel386',requested_tail=d['requested_tail'],target_tail_met=Q(1,2**m)<=Q(d['requested_tail']),source=d['source'],retained_histories=dict(left=o['left_history'],right=o['right_history']),kernel=rows,statistic=enc(stat),unconditional_expected_cross_error=enc(error),infinite_kernel_uniform_tail=str(Q(1,2**m)),identification='infinite positive series only; c_j accumulates at1, original Laplace ODE identifies law',finite_feature_identification=False,physical_randomness_certified=False,automatic_promotions=0))
 except (ValueError,TypeError,KeyError) as e:return dict(status='rejected',value=dict(reason=str(e),automatic_promotions=0))
RULES=(Rule('declared-original-thorin-pair-386',('DeclaredTwoLegProductBits386',),'RetainedOriginalU2ThorinPair386',source_call,'t386-source-law-coupling-v1'),Rule('growing-original-stein-kernel-386',('RetainedOriginalU2ThorinPair386',),'GrowingBoundedOriginalSteinKernel386',observer_call,'t386-growing-Stein-v1'))
INTERFACES=(InterfaceSpec('original-thorin-growing-stein386',('DeclaredTwoLegProductBits386',),'GrowingBoundedOriginalSteinKernel386',(step(RULES[1].name,step(RULES[0].name,slot(0))),)),)
RAW_TYPES=frozenset({'DeclaredTwoLegProductBits386'})
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','source','checker_budget'} or d['schema']!='Theory386DraftComposition-v1':raise ValueError('draft composition schema')
 given=[dict(id='declared-source',type='DeclaredTwoLegProductBits386',value=d['source'])]
 pins={str(Path(__file__).resolve().relative_to(ROOT)):hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 eng=SearchEngine(ObjectRegistry(given,extra_raw_types=RAW_TYPES),extra_rules=RULES,extra_interfaces=INTERFACES,pins=pins)
 goal=GoalBinding('GrowingBoundedOriginalSteinKernel386',(step(RULES[1].name,step(RULES[0].name,ref('declared-source'))),),('constructed',),'prospective requested-tail adaptive stochastic composition')
 o=eng.search(goal,reviewer='advisory-author-local-test-not-root-admission',evidence='Theory386 prospective question and exact retained-law proof',checker_budget=integer(d['checker_budget'],1,2),max_steps=2,max_nodes=8,max_candidates=1)
 return dict(status=o['status'],actual_planner_execution=o,draft_only=True,installed_native_rules=0,admission_required='fresh root mathematics and runtime dependency review; raw source premise remains external',automatic_promotions=0)
if __name__=='__main__':cli(run)

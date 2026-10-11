"""Generic exact six-period environment; evaluation only, no trained ranking."""
from pathlib import Path
import hashlib,json,sys,copy
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from integral_degree_two import analyze
O=R/'campaign-code/theory377/trajectory'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,x):
 b=canonical(x)+b'\n';f=O/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
 return pin(str(f.relative_to(R)))
base=dict(coefficient='Z',atomwise='cocycle-with-all-six-fixed-periods',marking='four-coordinate-increasing-axis',target='marked-grid-subgroup-descent',input=dict(schema='MarkedIntegralDegreeTwoInput-v1',N=3,periods=[3,0,0,0,0,9],subgroup_generators=[[1,0,0,0],[0,0,1,0],[0,0,0,1]]))
actions=[]
def add(**kw):
 a=copy.deepcopy(base);a.update(kw);actions.append(a)
add()
a=copy.deepcopy(base['input']);a['subgroup_generators']=[[1,0,0,0],[0,1,0,0]];add(input=a)
a=copy.deepcopy(base['input']);a.update(N=15,periods=[15,0,0,0,0,225]);add(input=a)
a=copy.deepcopy(base['input']);a.update(N=4,periods=[4,0,0,0,0,16]);add(input=a)
add(coefficient='Q');add(atomwise='zero-only-in-expectation');add(marking='unmarked-isomorphic-lattice')
add(target='original-Fold-full-tail-inverse');add(target='actual-polarized-line-bundle-descent')
a=copy.deepcopy(base['input']);a['N']=True;add(input=a)
freeze=save('environment-freeze-v1.json',dict(schema='Theory377TypedEnvironment-v1',baseline=pin('theory377-baseline.json'),configuration=pin('theory376-search-current-v1.json'),atlas=pin('atlas-deltas/theory376/atlas/manifest.json'),grammar=pin('atlas-deltas/theory376/grammar-manifest.json'),coordinates=pin('theory376-coordinate-delta.json'),blind=pin('campaign-code/theory377/blind/seal-v1.json'),environment=pin('apoly/integral_degree_two.py'),driver=pin(str(Path(__file__).relative_to(R))),independent_cellular_oracle=pin('campaign-code/theory377/root/callable-cellular-oracle-check-v1.json'),family='Marked integral degree-two torus descent',actions=actions,automatic_promotions=0))
def execute(a):
 for key,value in [('coefficient','Z'),('atomwise','cocycle-with-all-six-fixed-periods'),('marking','four-coordinate-increasing-axis')]:
  if a[key]!=value:return dict(terminal='invalid',accepted=False,reason='Missing exact '+key+' guard',arithmetic_calls=0)
 try:r=analyze(a['input'])
 except (ValueError,ArithmeticError) as exc:return dict(terminal='invalid',accepted=False,reason=str(exc),arithmetic_calls=1)
 if not r['subgroup']['integral_descent_feasible']:return dict(terminal='separator',accepted=False,arithmetic=r,arithmetic_calls=1)
 if a['target']=='original-Fold-full-tail-inverse':return dict(terminal='useful-partial',accepted=False,arithmetic=r,residual_ast=dict(missing='actual-full-tail-transition-and-inverse',given='integral-subgroup-law'),arithmetic_calls=1)
 if a['target']=='actual-polarized-line-bundle-descent':return dict(terminal='useful-partial',accepted=False,arithmetic=r,residual_ast=dict(missing=['positive-compatible-complex-structure','actual-line-bundle','actual-translation-points','retained-flat-twist'],given='marked-integral-period-and-subgroup-data'),arithmetic_calls=1)
 if a['target']!='marked-grid-subgroup-descent':return dict(terminal='invalid',accepted=False,reason='Unknown target sort',arithmetic_calls=1)
 return dict(terminal='validated-scoped-computation',accepted=True,arithmetic=r,arithmetic_calls=1)
orders={'typed_symbolic':[0,2,3,7,8,1,4,5,6,9],'uniform_fixed_seed':[6,1,9,3,7,4,0,8,5,2]}
runs=[]
for name,order in orders.items():
 events=[]
 for step,i in enumerate(order):
  state=dict(environment=freeze,typed_action=actions[i],remaining_checker_budget=10-step,source_interface='MarkedIntegralPeriodAndTranslationInput',target_interface=actions[i]['target'],construction_ast=dict(operator='AnalyzeDegreeTwoDescent',input=actions[i]['input']),native_realization_inferred=False)
  result=execute(actions[i]);events.append(dict(state=state,state_hash=hashlib.sha256(canonical(state)).hexdigest(),action_index=i,checker_result=result,checker_calls=1,authority_before='candidate',authority_after='candidate-exact-output-pending-root-admission',authority_mutations=0))
 runs.append(dict(policy=name,checker_budget=10,checker_calls=10,arithmetic_calls=sum(e['checker_result']['arithmetic_calls'] for e in events),events=events))
for r in runs:
 assert sum(e['checker_result']['accepted'] for e in r['events'])==3
 assert sum(e['checker_result']['terminal']=='useful-partial' for e in r['events'])==2
 assert sum(e['checker_result']['terminal']=='invalid' for e in r['events'])==4
 assert sum(e['checker_result']['terminal']=='separator' for e in r['events'])==1
save('evaluation-v1.json',dict(schema='Theory377TrajectoryEvaluation-v1',status='PASS-BOUNDED-ENVIRONMENT-DIAGNOSTIC',freeze=freeze,runs=runs,advancement='Replace the predecessor finite lookup table by a generic strict-integer six-period arithmetic environment. It can evaluate composite moduli beyond the independent small-grid oracle, under the written theorem and fresh review.',canonical_independent_families=1,independent_family_ESS=1,raw_actions=10,training_effective_sample_size=0,training=False,model_calls=0,automatic_promotions=0,semantic_native_ports_added=0,hostile_abstention='Four coefficient/atomwise/marking/malformed-input hostiles rejected before acceptance; one pairing obstruction separated exactly.',useful_partials='Feasible arithmetic does not manufacture either a Fold inverse or an actual polarized geometric receiver.',equal_checker_budget='Ten checker calls per symbolic baseline, seven arithmetic calls each; outcomes equal, no learned or efficiency advantage claimed.',temporal_holdout=dict(scored=False,reason='Authored after discovery; no pre-discovery trained ranking.'),whole_lineage_holdout=dict(scored=False,reason='One mathematical family; no model and no unrelated held-out policy test.'),leakage_audit='No feature matrix, no weights, no labels admitted for training. Artifact paths and claim outcomes remain provenance only. Ten actions are not ten independent mathematical families.',readiness_gate=False,return_conditioned_training=False,RL=False,canonical_export_after_root_adjudication=True))
print('PASS:20 checker calls,14 arithmetic calls; no training or promotion')

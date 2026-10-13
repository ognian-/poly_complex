from pathlib import Path
from fractions import Fraction as F
import json,hashlib,ast,subprocess
D=Path(__file__).parent;ROOT=D.parents[2]
def read(p):return json.loads(Path(p).read_text())
A=read(ROOT/'campaign-code/theory395/root/assignment-analytic-v1.json');tests=read(D/'per-test-results-v1.json')['records'];bindings=read(D/'binding-local-followups-v1.json')['rows'];source=read(D/'source-actions-v1.json')
assert sorted(t['ordinal']for t in tests)==sorted(t['ordinal']for t in A['tests'])
assert len(tests)==21 and all(t['changed_pass']and not t['whole_parent_closed']and t['automatic_promotions']==0 for t in tests)
assert set((r['commitment_id'],r['facet_id'])for r in bindings)==set(map(tuple,A['binding_pairs']))and len(bindings)==950
prior={r['binding_index']:r for r in read(ROOT/'campaign-code/theory394/analytic/binding-handoff-v1.json')['rows']}
for r in bindings:
 assert not r['whole_binding_closed']
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_guards','literal_guards_sha256','all_context_indices']:assert r[k]==prior[r['binding_index']][k],(r['binding_index'],k)
assert sorted(r['source_action_ordinal']for r in source['rows'])==A['literal_source_action_ordinals']
assert set(r['id']for r in source['supplemental_rows'])==set(A['supplemental_source_ids'])
pins={}
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in['path','bytes','sha256']):pins[(x['path'],x['sha256'])]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in D.glob('*.json'):
 if p.name.startswith(('seal','advisory-packet','validation')):continue
 walk(read(p))
for(_,digest),p in pins.items():
 path=ROOT/p['path'];assert path.exists(),path;assert path.stat().st_size==p['bytes']and hashlib.sha256(path.read_bytes()).hexdigest()==digest,path
for p in D.glob('*.py'):ast.parse(p.read_text())
for p in D.rglob('*'):
 if p.is_file():assert p.stat().st_size<100000000,p
ang=read(D/'angular-certificate-output-v1.json');assert ang['interval_newton_certified']and ang['strict_local_minimum'];assert F(ang['self_mapping_bound'][1])<F(ang['radius']);assert F(ang['contraction_bound'][1])<1
obj=read(D/'boundary-minimizer-output-v1.json');assert obj['stationary_roots']==1 and obj['Bernstein_signs_global']==[1,1,1,1,1,-1];assert F(obj['weight_interval'][0])>0 and F(obj['weight_interval'][1])<1
mix=read(D/'three-residue-mixture-output-v1.json');assert F(mix['regular_p1'][0])>F(mix['literal_regular_p1'][1])
near=read(D/'near-pole-output-v1.json')
for r in near['rows']:
 t=r['trace']
 for k in ['real_interval','imag_interval']:assert F(t[k][1])-F(t[k][0])<F(1,2**t['requested_absolute_bits'])
beta=read(D/'beta-validation-v1.json');assert len(beta['rows'])==6 and beta['all_pass']
# Two additional real parser probes: duplicate keys and oversized input.
parser=[]
for name,raw in [('duplicate','{"schema":"Theory395BetaRatioRequest-v1","schema":"bad"}'),('oversize',' '*4097)]:
 path=D/('beta-parser-'+name+'-input-v1.txt');path.write_text(raw);run=subprocess.run(['python3',str(D/'beta_ratio_service_v1.py'),'--input',str(path)],capture_output=True,text=True);assert run.returncode==2;parser.append({'name':name,'result':json.loads(run.stdout)})
mark=read(D/'graded-marked-period-output-v1.json');assert mark['completed_top_kernel_rank']==80 and mark['total_retained_graded_rank']==95
restart=read(D/'restart-joint-output-v1.json');lo,hi=map(F,restart['mean_decision_time_interval']);assert 1<lo<hi<2
bulk=read(D/'bulk-form-output-v1.json');assert all(0<F(r['density_relative_error'])<1 for r in bulk['rows'])
event=read(D/'event-residual-output-v1.json');assert event['checks']==288 and all(r['exact_factorization']for r in event['joint_checks']);assert sum(F(r['conditional_mass_given_E'])for r in event['joint_checks'])==1
e=read(D/'effort-v1.json');assert e['paper_implementation_fraction']>=1/3
out={'schema':'Theory395AnalyticValidation-v1','tests':21,'bindings':950,'facets':len(read(D/'facet-results-v1.json')['facets']),'parents':len(read(D/'parent-results-v1.json')['parents']),'literal_sources':12,'supplements':7,'unique_pins_verified':len(pins),'beta_calls':6,'additional_parser_hostiles':parser,'near_pole_widths':4,'event_joint_cylinders':288,'full_original_predicates_unchanged':True,'substantive_units':e['substantive_units'],'paper_implementation_units':e['paper_implementation_units'],'all_checks_passed':True,'root_review_still_required':True,'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))

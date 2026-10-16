import json,pathlib,subprocess,sys,hashlib,collections
R=pathlib.Path(__file__).resolve().parents[3];D=pathlib.Path(__file__).resolve().parent
pins=[]
def pin(p):
 p=pathlib.Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rd(p):
 p=pathlib.Path(p);p=p if p.is_absolute()else R/p;pins.append(pin(p));return json.loads(p.read_text())
seal=rd('campaign-code/theory426/runtime/seal-v1.json')
for p in seal['files']:assert pin(p['path'])==p
checks=[]
def call(name,service,req,expected):
 path=D/(name+'-request-v1.json');path.write_text(json.dumps(req));cmd=[sys.executable,str(R/'campaign-code/theory426/runtime/checked_candidates_v1.py'),service,str(path)]
 q=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=100);out=json.loads(q.stdout);(D/(name+'-response-v1.json')).write_text(q.stdout);assert q.returncode==expected,(name,q.returncode,q.stdout);checks.append(dict(name=name,status=out['status'],input=pin(path),output=pin(D/(name+'-response-v1.json'))));return out
f=dict(schema='Theory426C49PeriodCoordinatesRequest-v1',receiver='actual-C49-saturated-old-six-with-two-Prym-periods',mode='forward',coefficients=[[7,2],[-5,2],[11,2],[-9,2],[15,2],[3,2]])
a=call('changed-prym-forward','c49-period-coordinates',f,0);result=a['result']['result']
print('forward result keys',list(result))
inv=dict(schema=f['schema'],receiver=f['receiver'],mode='inverse',elliptic_pushforward=result['elliptic_pushforward'],period_boxes=result['period_boxes'])
b=call('changed-prym-inverse','c49-period-coordinates',inv,0);assert b['status']=='CHECKED-CONDITIONAL-CANDIDATE' and b['existence_certified']is False
assert b['result']['result']['coefficients']==f['coefficients']
call('wrong-prym-receiver','c49-period-coordinates',dict(f,receiver='arbitrary-original-Work2-marking'),2)
call('changed-gamma','gamma-selection',dict(schema='Theory426GammaSelectionRequest-v1',receiver='original-k1-r2-b3over4-Gamma-Thorin-selected',alpha='7/5',selection_shape='5/4',s='9/7',order=6),0)
ann=rd('campaign-code/theory426/runtime/annotated-results-v1.json');un=rd('campaign-code/theory426/runtime/unannotated-results-v1.json');contracts=rd('campaign-code/theory426/runtime/producer-contracts-v1.json');proto=rd('campaign-code/theory426/runtime/prospective-protocol-v1.json');old=rd(proto['old_contracts']['path']);qs=rd(proto['questions']['path'])['questions']
assert contracts['records'][:19]==old['records'] and len(contracts['records'])==25
assert [r['complete_original_question']for r in contracts['records'][-6:]]==qs
assert len(ann['rows'])==96 and len(un['rows'])==24
for row in ann['rows']:
 assert row['checker_calls']==len(row['checks'])<=3
 if row['phase']!='annotated-visible':assert row['first_useful']is None
 if row['phase']=='whole-lineage-held-out':
  assert all(c['family']not in row['excluded_families']for c in row['checks'])
  if row['question_id']=='t426-joint-crystal-comparison':assert set(row['excluded_families'])=={'crystalline','crystalline-A5-J7'}
 for c in row['checks']:
  if c['useful']:assert c['full_question_closed']is False
assert len(ann['service_probes'])==6
for c in ann['service_probes']:assert pin(c['input']['path'])==c['input'] and pin(c['output']['path'])==c['output']
model=rd('campaign-code/theory426/trajectory/model-card-v1.json');assert model['training_effective_sample_size']==0 and model['training_examples']==0 and model['reinforcement_readiness']is False
out=dict(schema='Theory426IndependentRuntimeTrajectoryReview-v1',status='PASS-SCOPED',runtime_seal=pin('campaign-code/theory426/runtime/seal-v1.json'),runtime_seal_files=len(seal['files']),new_actual_cli_checks=checks,episodes=120,question_families=6,training_ESS=0,budget=3,manual_annotation_disclosed=True,all_original_questions_open=True,registered_public_configuration_tested=False,authority='Independent wrapper/source and accounting review plus four new CLI calls. Candidate snapshot only; immutable public dispatcher still requires root execution.',inputs=pins,automatic_promotions=0)
(D/'runtime-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ['inputs','new_actual_cli_checks']},indent=2))

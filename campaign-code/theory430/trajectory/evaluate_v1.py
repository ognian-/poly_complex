from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json,subprocess,sys,copy,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=D/'requests';R.mkdir(exist_ok=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,p):
 s=importlib.util.spec_from_file_location(name,ROOT/p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
a=load('inverse','campaign-code/theory430/root/plane_pairing_inverse_v1.py');b=load('action','campaign-code/theory429/root/octic_actions_service_v1.py')
changed=json.loads((ROOT/'campaign-code/theory430/root/requests/plane-changed-v1.json').read_bytes())
base=dict(schema='Theory430PlanePipelineInput-v1',receiver=changed['receiver'],target_pairings=changed['target_pairings'],s='1/3',t='-2/5',action_kind='fiber-automorphism',word=['r-i','q-invert'],checker_budget=2)
cases=[('positive',copy.deepcopy(base),True)]
z=copy.deepcopy(base);z.update(action_kind='root-field-monodromy',word=['r-invert','q-i']);cases.append(('changed-action',z,True))
z=copy.deepcopy(base);w=[F((i*i+7*i)%19-9)for i in range(512)];p=a.projector(w);mean=sum(p)/512;z['target_pairings']=list(map(str,[64*(x-mean)for x in p]));cases.append(('dense-new-target',z,True))
# Temporal data are frozen429 output weights, not a fabricated zero replay.
temp=ROOT/'campaign-code/theory429/root/service-requests/plane-action-changed-request-v1.json';old=json.loads(temp.read_bytes());z=copy.deepcopy(base);z['target_pairings']=list(map(str,b.cup(list(map(F,old['weights'])))));cases.append(('frozen429-temporal-target',z,True))
for name,key,val in [('CM3-whole-lineage','receiver','original-CM3-to-C15-elliptic-factor'),('original24','receiver','original24-Pham'),('one-checker','checker_budget',1),('boolean-budget','checker_budget',True),('too-many-checkers','checker_budget',5),('bad-action','action_kind','based-parameter-loop'),('bad-word','word',['unknown']),('boolean-word','word',[True]),('outside-box','s','2')]:
 z=copy.deepcopy(base);z[key]=val;cases.append((name,z,False))
z=copy.deepcopy(base);z['target_pairings']=['1']+['0']*511;cases.append(('outside-module',z,False))
z=copy.deepcopy(base);z['target_pairings']=['1']*512;cases.append(('useful-first-stage-nonprimitive',z,False))
z=copy.deepcopy(base);z['target_pairings'][0]='0/1';cases.append(('noncanonical',z,False))
rows=[]
for name,x,ok in cases:
 req=R/(name+'.json');req.write_text(json.dumps(x,sort_keys=True)+'\n')
 p=subprocess.run([sys.executable,str(D/'plane_pipeline_v1.py'),str(req)],capture_output=True,text=True,cwd=ROOT);out=R/(name+'-output.json');out.write_text(p.stdout);(R/(name+'-stderr.txt')).write_text(p.stderr)
 y=json.loads(p.stdout);assert (y['status']=='PASS')==ok
 row=dict(name=name,request=pin(req),output=pin(out),expected_accept=ok,status=y['status'],exit_code=p.returncode)
 if ok:
  q1={k:x[k]for k in ['receiver','target_pairings','s','t']};q1['schema']='Theory430PlanePairingInput-v1';r1=a.execute(q1)
  weights=['0']*512
  for term in r1['cycle_terms']:
   i,j,k=term['root_labels'];weights[64*i+8*j+k]=term['coefficient']
  r2=b.execute(dict(schema='Theory429OcticActionsRequest-v1',receiver=b.RECEIVER,weights=weights,kind=x['action_kind'],word=x['word'],claim='evaluate-plane-class-action-and-cup'))
  assert y['output']==r2;row.update(symbolic_baseline_equal=True,proposal_checker_calls=2,symbolic_checker_calls=2)
 if name=='useful-first-stage-nonprimitive':
  q1={k:x[k]for k in ['receiver','target_pairings','s','t']};q1['schema']='Theory430PlanePairingInput-v1';part=a.execute(q1);assert part['status']=='PASS' and not part['primitive'];row['useful_partial_construction']=dict(terms=len(part['cycle_terms']),degree=part['degree'],second_stage_refused=True)
 rows.append(row)
for name,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"x":NaN}')]:
 req=R/(name+'.json');req.write_text(raw);p=subprocess.run([sys.executable,str(D/'plane_pipeline_v1.py'),str(req)],capture_output=True,text=True,cwd=ROOT);y=json.loads(p.stdout);assert y['status']=='REFUSED';out=R/(name+'-output.json');out.write_text(p.stdout);rows.append(dict(name=name,request=pin(req),output=pin(out),expected_accept=False,status=y['status']))
result=dict(schema='Theory430TrajectoryEvaluation-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',rows=rows,positive=sum(r['expected_accept']for r in rows),hostile=sum(not r['expected_accept']for r in rows),temporal_input=pin(temp),whole_lineage_holdout='CM3 receiver is correctly refused; no positive whole-lineage transfer is claimed.',effective_mathematical_families=1,effective_training_samples=0,model='Deterministic typed symbolic proposal; no learned model',ranking_gain_claimed=False,training_readiness=False,reinforcement_training=False,leakage_audit='Changed same-family examples are not independent samples. Frozen429 temporal input is a regression/transfer probe, not a held-out learned test.',automatic_promotions=0,native_composable=False,atlas_mutations=0)
(D/'evaluation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status=result['status'],positive=result['positive'],hostile=result['hostile'])))

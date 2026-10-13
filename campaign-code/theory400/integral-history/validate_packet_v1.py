from pathlib import Path
import json,gzip,hashlib,subprocess,sys
D=Path(__file__).parent
read=lambda p:json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
A=read('campaign-code/theory400/root/assignment-integral-history-v1.json');P=read(D/'proposed-records-v1.json');B=read(D/'complete-binding-handoff-v1.json.gz');S=read(D/'literal-source-coverage-v1.json');C=read(D/'discovery-consumer-results-v1.json')
assert len(P['records'])==24 and {x['id']for x in P['records']}=={x['id']for x in A['tests']}
assert len(B['rows'])==750 and {(x['commitment_id'],x['facet_id'])for x in B['rows']}==set(map(tuple,A['binding_pairs']))
assert len(S['source_actions'])==22 and {x['source_action_ordinal']for x in S['source_actions']}==set(A['literal_source_action_ordinals'])
assert len(C['rows'])==202 and {(x['discovery_id'],x['consumer_test_ordinal'])for x in C['rows']}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in A['additional_accepted_scope']['mandatory_current_discovery_pairs']}
checked={}
def scan(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}.issubset(x) and Path(x['path']).exists():
   p=x['path']
   if p not in checked:
    b=Path(p).read_bytes();checked[p]=(len(b),hashlib.sha256(b).hexdigest())
   assert checked[p]==(x['bytes'],x['sha256']),p
  if 'automatic_promotions'in x:assert type(x['automatic_promotions'])is int and x['automatic_promotions']==0
  for k,v in x.items():scan(v)
 elif isinstance(x,list):
  for z in x:scan(z)
for f in ['advisory-packet-v1.json','proposed-records-v1.json','complete-binding-handoff-v1.json.gz','literal-source-coverage-v1.json','supplemental-source-coverage-v1.json','discovery-consumer-results-v1.json','successor-proposals-v1.json']:scan(read(D/f))
valid=subprocess.run([sys.executable,str(D/'observer_dag_v1.py'),'--request',str(D/'dag-valid-request-v1.json')],capture_output=True,text=True);hostile=subprocess.run([sys.executable,str(D/'observer_dag_v1.py'),'--request',str(D/'dag-hostile-request-v1.json')],capture_output=True,text=True);assert valid.returncode==0 and hostile.returncode==2
assert all(type(r['native_ports'])is int and r['native_ports']==0 and not r['original_parent_closed']for r in P['records'])
out={'schema':'Theory400IntegralValidation-v1','tests':24,'bindings':750,'facets':B['unique_facet_count'],'literal_sources':22,'supplements':3,'discovery_consumers':202,'pinned_files_verified':len(checked),'public_valid':json.loads(valid.stdout),'public_hostile':json.loads(hostile.stdout),'full_original_predicates_claimed_closed':0,'native_ports':0,'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['tests'],out['bindings'],out['facets'],22,3,202,'pins',len(checked))

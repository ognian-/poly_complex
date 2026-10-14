from pathlib import Path
import hashlib,json,subprocess,datetime,concurrent.futures,time
ROOT=Path.cwd(); OUT=ROOT/'campaign-code/theory410/blind'; BASE='e75655eaac64d1431cc09ae1f9b03b33b9396e29'
def write(name,obj):
 p=OUT/name
 with p.open('x') as f:json.dump(obj,f,indent=2,sort_keys=True);f.write('\n')
def pin(path):
 b=(ROOT/path).read_bytes();return {'path':path,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
assert subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()==BASE
config=json.loads((ROOT/'search-current.json').read_text())
registry=json.loads((ROOT/'benchmark-clients/manifest-v31.json').read_text())
paths=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json',config['immutable_configuration'],config['immutable_manual'],'benchmark-clients/manifest-v31.json','apoly/current_atlas_search_389.py','apoly/reviewed_frontier_qualified.py','apoly/checked_source_service_qualified.py','campaign-code/theory361/run-python.sh']+[c['path'] for c in registry['clients']]
for key in ['current_written_atlas','current_written_grammar'] :paths.append(config[key]['path'])
paths += list(config['data'].values())
paths += [config['reviewed_frontier']['manifest']['path'],config['reviewed_frontier']['current_receiver_qualifications']['path'],config['checked_source_services']['manifest']['path']]
pins=[pin(p) for p in dict.fromkeys(paths)]
for p in pins:
 old=subprocess.check_output(['git','show',BASE+':'+p['path']]);assert hashlib.sha256(old).hexdigest()==p['sha256'],p['path']
for src,dst in [('search-current.json','baseline-search-current.json'),('search-manual.md','baseline-search-manual.md')]:
 with (OUT/dst).open('xb') as f:f.write((ROOT/src).read_bytes())
clients=[json.loads((ROOT/c['path']).read_text()) for c in registry['clients']]
write('client-specifications-v1.json',clients)
write('baseline-pins-v1.json',{'schema':'Theory410BlindBaseline-v1','created_utc':stamp(),'baseline_commit':BASE,'pins':pins,'corpus_consulted':False,'campaign_plan_or_successors_consulted':False,'automatic_promotions':0,'native_service_counts':{'Source_rules':427,'Source_interfaces':439,'entrypoint_union_rules':430,'entrypoint_union_interfaces':440,'separately_callable_services':241,'reviewed_records':2575},'authority':'pinning only'})
broad=[('classical-hodge','integral cycle polynomial ideal class family filtered comparison'),('categorical-kahler','off diagonal categorical response natural carrier nonlinear moment'),('discrete-lie','lattice boundary building equivariant stabilizer chain'),('condensed-perfectoid','solid completed tensor inverse limit Nygaard finite free'),('orthogonal-surprise','Bloch trace boundary CM11 etale orientation')]
queries=[{'id':cid+'-broad','client':cid,'kind':'broad-current-reviewed','question':q,'limit':4} for cid,q in broad]
for c in clients:
 for ob in c['hard_obligations']:queries.append({'id':ob['id'].lower(),'client':c['client_id'],'obligation_id':ob['id'],'kind':'typed-obligation-current-reviewed','question':ob['expected_type']+' '+ob['statement'],'limit':2})
write('prospective-suite-v1.json',{'schema':'Theory410BlindProspectiveSuite-v1','frozen_utc':stamp(),'baseline_commit':BASE,'queries':queries,'bounds':{'broad_queries':5,'typed_obligation_queries':15,'adaptive_exact_queries_max':6,'service_calls_max':3,'native_executions':0,'corpus_calls':0,'per_query_timeout_seconds':90},'proposed_probe':'Run documented current reviewed-only retrieval; inspect exact source/target guards; address current records directly if broad top4 misses; bounded changed-input Hodge service may test historical domain reopening. No result will imply native realization.','non_claims':['No complete recall estimate','No broad benchmark discharge','No atlas or grammar promotion','No absence inference beyond named slice, limit and inputs']})
write('prospective-seal-v1.json',{'schema':'Theory410BlindProspectiveSeal-v1','created_utc':stamp(),'pins':[pin(str((OUT/n).relative_to(ROOT))) for n in ['prospective-suite-v1.json','baseline-pins-v1.json','client-specifications-v1.json','baseline-search-current.json','baseline-search-manual.md','run-blind-v1.py']]})
config_path='campaign-code/theory410/blind/baseline-search-current.json'
def run(q):
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',config_path,'query',q['question'],'--reviewed-only','--limit',str(q['limit'])]
 start=stamp();t=time.monotonic();p=subprocess.run(cmd,text=True,capture_output=True,timeout=90)
 for suffix,body in [('stdout.json',p.stdout),('stderr.txt',p.stderr)]:
  with (OUT/(q['id']+'.'+suffix)).open('x') as f:f.write(body)
 return {'id':q['id'],'command':cmd,'started_utc':start,'elapsed_seconds':round(time.monotonic()-t,3),'exit_code':p.returncode,'stdout':pin(str((OUT/(q['id']+'.stdout.json')).relative_to(ROOT))),'stderr':pin(str((OUT/(q['id']+'.stderr.txt')).relative_to(ROOT)))}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,queries))
write('execution-v1.json',{'schema':'Theory410BlindExecution-v1','created_utc':stamp(),'baseline_commit':BASE,'executions':results,'automatic_promotions':0})
for e in results:
 d=json.loads((ROOT/e['stdout']['path']).read_text()) if e['exit_code']==0 else {}
 f=d.get('result',{}).get('reviewed_frontier',{})
 print(e['id'],e['exit_code'],json.dumps(f)[:150])

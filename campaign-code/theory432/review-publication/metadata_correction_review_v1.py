"""Narrow installed V2 metadata checks after the root receiver correction."""
from pathlib import Path
from hashlib import sha256
import concurrent.futures,json,subprocess,time
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(v,m):
 if not v:raise ValueError(m)
def write(name,o):
 p=OWN/name;p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(o,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
 need(not p.exists()or p.read_bytes()==b,'Immutable review output conflict')
 if not p.exists():p.write_bytes(b)
 return pin(p)
def main():
 cfg='theory432-search-current-v2.json';manual='theory432-search-manual-v2.md';cp=pin(cfg);mp=pin(manual)
 old=read('theory432-search-current-v1.json');new=read(cfg)
 for key in ['data','runtime_revision','entrypoint','current_written_atlas','current_written_grammar','current_written_coordinates','checked_source_services']:
  need(old[key]==new[key],'Unchanged installed authority/data: '+key)
 a=read(old['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']
 b=read(new['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']
 need(len(a)==len(b)==1064,'1064 current qualifications')
 for p,q in zip(a,b):
  need(p['record_id']==q['record_id']and p['historical_record_sha256']==q['historical_record_sha256']and p.get('historical_record_manifest')==q.get('historical_record_manifest'),'Historical record binding retained')
  need(set(p['current_guards'])<=set(q['current_guards']),'Old current guard dropped')
 changed=[q['record_id']for p,q in zip(a,b)if p.get('current_actual_receiver')!=q.get('current_actual_receiver')]
 need(len(changed)==155,'155 affected current receiver projections')
 decision=read('campaign-code/theory432/root/theta-DGR-receiver-correction-v1.json')
 byid={q['record_id']:q for q in b};need(byid['t432-geometry-theta']['current_actual_receiver']==decision['corrected_actual_receiver'],'Exact admitted theta receiver')
 need(decision['guard']in byid['t432-geometry-theta']['current_guards']and decision['guard']in byid['t432-analytic-cm']['current_guards'],'Explicit cross-receiver guard on both current constructions')
 cases=[]
 def add(name,argv,ident=None,reject=False):cases.append(dict(name=name,argv=argv,record_id=ident,expected_policy_rejection=reject))
 add('reviewed-info',['python3','-B','apoly/reviewed_frontier_qualified_428.py','--config',cfg,'info'])
 for ident in ['t432-geometry-theta','t432-analytic-cm','t425-geometry-17']:
  add(ident,['python3','-B','apoly/reviewed_frontier_qualified_428.py','--config',cfg,'query',ident,'--limit','1'],ident)
 add('combined-corrected-theta',['python3','-B','apoly/current_atlas_search_qualified_428.py','--config',cfg,'query','t432-geometry-theta','--reviewed-only','--limit','1'],'t432-geometry-theta')
 add('service-list',['python3','-B','apoly/checked_source_service_context_429.py','--config',cfg,'list','--query','t432'])
 add('pipeline-partial-current-config',['python3','-B','apoly/checked_source_service_context_429.py','--config',cfg,'execute','t432-Pham-equations-pairing-pipeline-checked-v1','--input','campaign-code/theory432/trajectory/requests/partial-budget-v1.json'])
 add('retained-Source-policy-rejection',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_428.py','--config',cfg,'query','t432-geometry-theta','--limit','1'],reject=True)
 def one(c):
  start=time.monotonic();p=subprocess.run(c['argv'],cwd=ROOT,capture_output=True,text=True,timeout=310)
  receipt=write('metadata-correction-v1/'+c['name']+'.json',dict(case=c,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,elapsed_seconds=time.monotonic()-start,automatic_promotions=0))
  if c['expected_policy_rejection']:need(p.returncode==2 and 'changed reviewed source AGENTS.md'in p.stdout+p.stderr,'Retained Source rejection')
  else:
   need(p.returncode==0,c['name']+' exit '+str(p.returncode));o=json.loads(p.stdout)
   if c['record_id']:
    o=o.get('result',{}).get('reviewed_frontier',o);r=o['matches'][0]['record']
    need(o['matches'][0]['id']==c['record_id']and o['matches'][0]['exact_address'],'Exact current query')
    need(r['actual_receiver']==byid[c['record_id']]['current_actual_receiver'],'Current receiver projection used')
    if c['record_id']!='t432-analytic-cm':need(decision['corrected_actual_receiver']in r['actual_receiver'],'Corrected theta receiver propagated')
    need(r['historical_actual_receiver']!=r['actual_receiver']or c['record_id']=='t432-analytic-cm','Historical receiver evidence preserved separately')
   if c['name']=='reviewed-info':need(o['records']==4249 and len(o['current_qualified_record_ids'])==1064,'Unchanged reviewed record/qualification counts')
   if c['name']=='service-list':need(len(o['matches'])==12,'Same twelve432 services')
   if c['name']=='pipeline-partial-current-config':need(o['output']['child_status']=='REFINE'and o['output']['child_output']['partial_construction']and o['admitted_service_context']['child_output_preserved']is True,'Preserved useful partial/current config')
  return dict(name=c['name'],receipt=receipt,status='PASS')
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,cases))
 need(pin(cfg)==cp and pin(manual)==mp,'Correction configuration/manual stable')
 out=write('metadata-correction-review-v1.json',dict(schema='Theory432CurrentReceiverMetadataReview-v1',status='PASS',configuration=cp,manual=mp,semantic_decision=pin('campaign-code/theory432/root/theta-DGR-receiver-correction-v1.json'),cases=results,case_count=len(results),current_qualification_count=1064,changed_receiver_rows=155,historical_bindings_preserved=True,atlas_grammar_services_unchanged=True,whole_current_ID_replay=False,automatic_promotions=0,implementation=pin(__file__)))
 print(json.dumps(out))
if __name__=='__main__':main()

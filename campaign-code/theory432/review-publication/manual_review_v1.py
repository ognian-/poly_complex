"""Execute installed Theory432 recipes and every current exact ID; no admissions."""
from pathlib import Path
from hashlib import sha256
import concurrent.futures,json,shlex,subprocess,time

ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
def need(ok,why):
 if not ok:raise ValueError(why)
def write(name,value):
 p=OWN/name;p.parent.mkdir(parents=True,exist_ok=True)
 b=(json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 need(not p.exists()or p.read_bytes()==b,'Immutable review output conflict')
 if not p.exists():p.write_bytes(b)
 return pin(p)

def main():
 cfg='theory432-search-current-v1.json';manual='theory432-search-manual-v1.md';cp=pin(cfg);mp=pin(manual)
 configuration=read(cfg);baseline=read('theory431-search-current-v1.json')
 selected=read('campaign-code/theory432/publication-engineering/root-inputs-v2/selected-records-input.json')
 byid={r['id']:r for r in selected['records']};need(len(byid)==37,'37 current IDs')
 qualifications=read(configuration['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']
 need(len(qualifications)==1064,'1064 exact qualifications')
 need(configuration['data']==baseline['data']and configuration['runtime_revision']==baseline['runtime_revision']and configuration['entrypoint']==baseline['entrypoint'],'Inherited native routing unchanged')
 aliases=dict(configuration=(ROOT/'search-current.json').read_bytes()==(ROOT/cfg).read_bytes(),manual=(ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes())
 cases=[];queries=set();deferred=[];in_bash=False
 for line in (ROOT/manual).read_text().splitlines():
  if line=='```bash':in_bash=True;continue
  if line=='```':in_bash=False;continue
  if not in_bash or not line.strip():continue
  argv=shlex.split(line)
  if any(token in line for token in ['prepare_native_view_v1.py','policy_bound_search_417.py','research_commitments_segmented_v1.py']):
   deferred.append(dict(argv=argv,reason='Documented post-alias native/closure phase; immutable installation currently precedes root alias activation.'));continue
  query=argv[argv.index('query')+1]if'query'in argv and argv[argv.index('query')+1]in byid else None
  if query:queries.add(query)
  cases.append(dict(name='manual-'+str(len(cases)+1),argv=argv,expected_returncode=0,query_id=query,documented=True))
 for ident in sorted(set(byid)-queries):
  cases.append(dict(name='exact-'+ident,argv=['python3','-B','apoly/reviewed_frontier_qualified_428.py','--config',cfg,'query',ident,'--limit','1'],expected_returncode=0,query_id=ident,documented=False))
 cases.append(dict(name='expected-original-Source-policy-rejection',argv=['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_428.py','--config',cfg,'query','t432-analytic-cm','--limit','1'],expected_policy_rejection=True,query_id=None,documented=False))
 def one(c):
  start=time.monotonic();p=subprocess.run(c['argv'],cwd=ROOT,capture_output=True,text=True,timeout=310)
  receipt=write('manual-installed-v1/'+c['name']+'.json',dict(case=c,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,elapsed_seconds=time.monotonic()-start,automatic_promotions=0))
  if c.get('expected_policy_rejection'):
   need(p.returncode!=0 and 'AGENTS.md'in p.stdout+p.stderr,'Expected retained Source owner policy rejection')
   return dict(name=c['name'],receipt=receipt,status='PASS',query_id=None)
  need(p.returncode==c['expected_returncode'],c['name']+' exit '+str(p.returncode))
  output=json.loads(p.stdout)
  if c['query_id']:
   result=output.get('result',{}).get('reviewed_frontier',output)
   need(result['matches'][0]['id']==c['query_id']and result['matches'][0]['exact_address']is True,'Exact ID result')
   r=result['matches'][0]['record'];original=byid[c['query_id']]
   need(r['actual_receiver']==original['actual_receiver']and r['remaining_operand']==original['remaining_operand'],'Exact current receiver/residual projection')
   need(r['automatic_promotions']==0 and r['semantic_executable']is False and r['full_parent_closed']is False,'Written result boundary')
  if output.get('schema')=='ReviewedFrontierInfo-v2':
   need(output['records']==4249 and len(output['current_qualified_record_ids'])==1064 and set(byid)<=set(output['ids']),'Current library and qualification dimensions')
  if output.get('schema')=='CheckedSourceServiceDiscovery-v2':need(len(output['matches'])==12,'All twelve new services discoverable')
  if 'execute'in c['argv']:
   need(output['admitted_service_context']['child_output_preserved']is True,'Public service context')
   if 'partial-budget-v1.json'in c['argv'][-1]:need(output['output']['child_status']=='REFINE'and output['output']['child_output']['partial_construction'],'Documented useful partial')
  return dict(name=c['name'],receipt=receipt,status='PASS',query_id=c['query_id'])
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,cases))
 need({r['query_id']for r in results if r['query_id']}==set(byid),'Every current exact ID retrieved')
 need(pin(cfg)==cp and pin(manual)==mp,'Installed configuration/manual changed during review')
 report=write('manual-installed-review-v1.json',dict(schema='Theory432InstalledManualRuntimeReview-v1',status='PASS',current_configuration=cp,current_manual=mp,current_aliases_at_start=aliases,cases=results,case_count=len(results),current_exact_ids=sorted(byid),current_record_count=37,current_qualification_count=1064,documented_case_count=sum(c['documented']for c in cases),expected_original_Source_rejection=True,native_routing_metadata_unchanged=True,deferred_post_alias_recipes=deferred,canonical_mutations=0,automatic_promotions=0,implementation=pin(__file__)))
 print(json.dumps(report))
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Execute documented/public commands only after an explicit activation receipt.

This is a dispatch/integration audit, not a mathematical admission. Two worker
slots at most; documented prepare/run commands are kept sequential.
"""
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
from hashlib import sha256
import datetime,gzip,json,os,re,shlex,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
MANUAL='theory388-search-manual-v1.md';CONFIG='theory388-search-current-v1.json'
RECIPES='campaign-code/theory388/review-runtime/public-contract-recipes-v1.json'
AUDIT='campaign-code/theory388/review-runtime/service-audit-v1.json'

def read(p):
 p=ROOT/p
 with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:return json.load(f)
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 assert len(b)<100_000_000,('artifact exceeds100MB',str(p),len(b))
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,d):
 p=OUT/name;p.write_text(json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True)+'\n');return pin(p)
def require(x,message):
 if not x:raise AssertionError(message)
def input_info(tokens):
 if 'execute' not in tokens:return None
 i=tokens.index('execute')
 if i+1>=len(tokens)or'--input'not in tokens:return None
 return tokens[i+1],tokens[tokens.index('--input')+1]
def extract_commands(text):
 blocks=re.findall(r'^```bash\s*\n(.*?)^```\s*$',text,re.M|re.S)
 cmds=[]
 for bi,b in enumerate(blocks):
  pending=''
  for line in b.splitlines():
   if not pending and (not line.strip() or line.lstrip().startswith('#')):continue
   pending+=line+'\n'
   if line.rstrip().endswith('\\'):continue
   require('<<'not in pending,'Heredoc manual command needs explicit parser review')
   cmds.append({'fence':bi+1,'command':pending.rstrip('\n')});pending=''
  require(not pending,'Unfinished manual continuation')
 require(bool(cmds),'No literal bash commands found')
 return cmds

def run_command(label,command,kind,expected_returncode=0):
 receipt=OUT/(label+'.receipt.json')
 if receipt.exists():
  old=json.loads(receipt.read_text())
  if old.get('command')==command and old.get('default_config')==pin('search-current.json') and old.get('returncode')==expected_returncode:
   require(pin(old['stdout']['path'])==old['stdout'] and pin(old['stderr']['path'])==old['stderr'],'Changed captured command output')
   return dict(old,reused_exact_same_config_command_receipt=True)
 op=OUT/(label+'.stdout.json');ep=OUT/(label+'.stderr.txt')
 started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
 env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
 with op.open('wb')as of,ep.open('wb')as ef:
  proc=subprocess.run(['bash','-c',command],cwd=ROOT,env=env,stdout=of,stderr=ef,timeout=900)
 item=dict(label=label,kind=kind,default_config=pin('search-current.json'),command=command,argv=['bash','-c',command],returncode=proc.returncode,expected_returncode=expected_returncode,started_utc=started,elapsed_seconds=round(time.monotonic()-t,3),stdout=pin(op),stderr=pin(ep),passed=False)
 write(label+'.receipt.json',item)
 return item

def load_stdout(item):
 try:return read(item['stdout']['path'])
 except Exception as e:raise AssertionError('Invalid JSON output: '+item['label'])from e

def expected_outputs():
 out={}
 for p in read(AUDIT)['probe_results']:
  if not p.get('pass_contract'):continue
  inp=read(p['input']['path']);key=(p['service'],sha256(canonical(inp)).hexdigest())
  old=read(p['output']['path'])
  out[key]=(old['output'],p['output'])
 # These declared documented calls use a changed actual receiver, not recipe default.
 pairs=[('t388-optimal-graded-chain-section','campaign-code/theory388/root/chain-examples/stage3-global-input-v1.json','campaign-code/theory388/root/chain-examples/stage3-global-output-v1.json'),('t388-heisenberg-metric-ricci','campaign-code/theory388/root/nilmanifold-examples/changed-input-v1.json','campaign-code/theory388/root/nilmanifold-examples/changed-output-v1.json')]
 for sid,ip,op in pairs:
  inp=read(ip);digest=sha256(canonical(inp)).hexdigest();value=read(op)
  value=dict(value,input_sha256=digest)
  out[(sid,digest)]=(value,pin(op))
 return out

def check_invocation(item,sid,ip,expected,config_sha,expected_status='checked'):
 d=load_stdout(item);digest=sha256(canonical(read(ip))).hexdigest()
 require(item['returncode']==item['expected_returncode'],'Unexpected return code: '+item['label'])
 require(d.get('schema')=='CheckedSourceServiceInvocation-v2','Qualified public invocation schema missing')
 require(d.get('service')==sid and d.get('supplied_input_sha256')==digest,'Wrong service/input identity')
 require(d.get('status')==expected_status,'Wrong dispatch status: '+str(d.get('status')))
 require(d.get('configuration',{}).get('sha256')==config_sha,'Invocation used wrong default config')
 require(d.get('automatic_promotions')==0 and d.get('atlas_mutated')is False and d.get('native_source_port')is False and d.get('geometry_or_unsupplied_receiver_inferred')is False,'Authority boundary changed')
 value=d['output'];checks=['public identity and canonical supplied input digest','expected dispatch status','current default configuration digest','no mutation, automatic promotion or inferred native receiver']
 if expected_status=='guard-rejected':
  require(value.get('status')in('guard-rejected','rejected','GUARD_REJECTED') and bool(value.get('reason')),'Hostile receiver has no actual rejection reason')
  checks.append('nested guard rejection with reason')
 else:
  require((sid,digest)in expected,'No reviewed semantic baseline for '+sid+' '+ip)
  old,oldpin=expected[(sid,digest)]
  if value!=old:
   write(item['label']+'.semantic-difference.json',{'expected':old,'actual':value,'expected_pin':oldpin})
  require(value==old,'Nested mathematical output differs from reviewed receiver: '+sid)
  item['reviewed_mathematical_output']=oldpin;checks.append('complete nested mathematical output equals pinned reviewed same-input result; canonical transport input hash verified and reconciled only for direct root-service baselines')
  if sid=='t388-analytic-interval':
   require(value['direct_comparison_counts_as_engine_success']is False and value['global_native_rule_mutations']==0,'Unbudgeted reference helper or native promotion misclassified')
   require(value['checker_budget_scope']=='local_typed_engine search only','Checker budget scope lost')
   if expected_status=='checked-partial':
    require(value['engine_success_only']is False,'Partial engine reported success')
    require(value['local_typed_engine']['checker_calls']==1,'Partial engine checker budget not1')
   checks.append('engine checker budget separated from full direct/reference helper')
  if sid=='t388-analytic-correlated':
   require(value['stopped_chart_stationary_probability_claim']is False and value['original_global_state_or_Psi_port_constructed']is False and 'symmetrizing'in value['density_authority'],'Source density guard lost')
   checks.append('stopped-chart density is symmetrizing; no stationary/original-Psi law claim')
  if sid=='t388-analytic-contact':
   require(value['finite_delta_fixed_set_mass_claim']is False and value['Robin_identity_domain_map_proved']is False,'Contact/Robin guard lost')
   checks.append('limiting mass distinguished from finite-delta mass and Robin domain realization')
 item.update(service_id=sid,input=pin(ip),output=item['stdout'],semantic_checks=checks,passed=True,public_status=d['status'])
 return item

def check_nonservice(item,config_sha,library_ids,current_ids):
 require(item['returncode']==item['expected_returncode'],'Unexpected manual return code')
 d=load_stdout(item);tokens=shlex.split(item['command']);checks=[]
 require(d.get('automatic_promotions',0)==0,'Unexpected automatic promotion')
 if 'reviewed_frontier_qualified.py'in item['command'] and 'info'in tokens:
  require(d['schema']=='ReviewedFrontierInfo-v2' and d['records']==928 and set(d['ids'])==library_ids,'Reviewed info content mismatch')
  checks.append('actual reviewed info returns exact928 published record identities')
 elif 'current_atlas_search_qualified.py'in item['command'] and 'query'in tokens:
  require(d['configuration']['sha256']==config_sha,'Query used wrong default config')
  q=d['result']['reviewed_frontier'];query=tokens[tokens.index('query')+1]
  require(q['query']==query and q['library_records']==928 and q['native_checker_calls']==0 and q['receiver_scope_binding']is False,'Reviewed query boundary mismatch')
  require(bool(q['matches']),'Documented query unexpectedly empty')
  if query in library_ids:require(q['matches'][0]['id']==query and q['matches'][0]['exact_address'],'Exact documented record query missed its ID')
  for m in q['matches']:
   r=m['record'];require(r['id']in library_ids and r['semantic_executable']is False and r['native_ports']==0 and r['full_parent_closed']is False,'Returned reviewed authority boundary changed')
   if r['id']in current_ids:
    for a in r.get('source_action_results',[]):
     require(a.get('source_association_class')in{'receiver-local-mechanism-execution','receiver-local-source-guard-investigation','independently-derived-adjacent-mathematics','campaign-context-only'},'Current source role missing')
     require(a.get('source_context_only')==(a['source_association_class']=='campaign-context-only'),'Current source role/context conflict')
  checks.append('exact query IDs, complete current source roles and reviewed non-execution guards')
 elif 'checked_source_service_qualified.py'in item['command'] and 'list'in tokens:
  require(d['schema']=='CheckedSourceServiceDiscovery-v2' and d['configuration']['sha256']==config_sha and d['execution_requires_literal_input']is True,'Discovery schema/config/authority mismatch')
  require(len({r['id']for r in d['matches']})==len(d['matches']),'Duplicate discovery identity')
  checks.append('current public discovery identities/config and literal-input boundary')
 elif 'corpus_card_search.py'in item['command']:
  require(d.get('schema')=='CorpusCardSearchResult-v1','Corpus schema mismatch')
  ci=next(i for i,t in enumerate(tokens)if t.endswith('corpus_card_search.py'))
  require(d['question']==tokens[ci+1] and d['native_checker_calls']==0 and d['composable']is False and d['source_claims_verified']is False and d['no_path_claimed']is False,'Corpus question or authority mismatch')
  expected_libraries={tokens[tokens.index('--library')+1]}if'--library'in tokens else {'literature/september-2026','literature/october-2026-high-value'}
  require({r['library']for r in d['libraries']}==expected_libraries,'Corpus library selection changed')
  require(d['bounds']['per_library_card_limit']==int(tokens[tokens.index('--limit')+1]),'Corpus display bound changed')
  checks.append('exact corpus question/library/display bounds; advisory noncomposable source retrieval with no native execution or no-path claim')
 elif 'policy_bound_search.py'in item['command']:
  require(d.get('schema')in('HistoricalPolicySearchView-v1','PolicyBoundSearchResult-v1'),'Policy view schema mismatch')
  if 'run'in tokens:
   require(d['returncode']==0 and isinstance(d['result'],dict) and d['historical_verifiers_unmodified']is True,'Policy-bound backend result invalid')
  checks.append('actual documented policy-view preparation/run returned structured successful backend output')
 else:raise AssertionError('Unreviewed documented command kind: '+item['command'])
 item.update(semantic_checks=checks,passed=True)
 return item

def main():
 require('--activated'in sys.argv,'Explicit --activated required after parent ACTIVATED message')
 activation=read(str((OUT/'activation-v1.json').relative_to(ROOT)))
 require(activation.get('parent_message')=='ACTIVATED','Root activation receipt missing')
 recipe=read(RECIPES);require(len(recipe['services'])==21,'Expected21 services')
 before={p:pin(p)for p in [MANUAL,CONFIG,'search-manual.md','search-current.json']}
 require((ROOT/MANUAL).read_bytes()==(ROOT/'search-manual.md').read_bytes(),'Manual alias differs')
 require((ROOT/CONFIG).read_bytes()==(ROOT/'search-current.json').read_bytes(),'Config alias differs')
 config=read(CONFIG);cfgsha=before[CONFIG]['sha256'];registry=read(config['checked_source_services']['manifest']['path'])
 require(len(registry['services'])==155,'Current registry is not155 services')
 manifest=read(config['reviewed_frontier']['manifest']['path']);allrecords=[]
 for lib in manifest['libraries']:allrecords+=read(lib['records']['path'])['records']
 require(len(allrecords)==928 and sum(r['record_kind']=='scoped-result'for r in allrecords)==683 and sum(r['record_kind']=='pending-question'for r in allrecords)==245,'Reviewed library category counts differ')
 library_ids={r['id']for r in allrecords};current_ids={r['id']for r in read('campaign-code/theory388/root/selected-records-input-v2.json')['records']}
 commands=extract_commands((ROOT/MANUAL).read_text());write('execution-plan-v1.json',{'manual':before[MANUAL],'config':before[CONFIG],'commands':commands,'recipes':pin(RECIPES),'concurrency_cap':2,'reuse_manual_service_invocations':True,'automatic_promotions':0})
 expected=expected_outputs();manual=[];invocations=[]
 for i,x in enumerate(commands):
  item=run_command(f'manual-{i+1:02d}',x['command'],'literal-manual');item['fence']=x['fence'];inf=input_info(shlex.split(x['command']))
  if inf:
   item=check_invocation(item,*inf,expected,cfgsha);invocations.append(item)
  else:item=check_nonservice(item,cfgsha,library_ids,current_ids)
  manual.append(item);write(item['label']+'.receipt.json',item);print(json.dumps({'manual':i+1,'passed':True,'command':item['command']}),flush=True)
 done={x['service_id']for x in invocations}
 pending=[r for r in recipe['services']if r['service_id']not in done]
 with ThreadPoolExecutor(max_workers=2)as pool:
  futures={pool.submit(run_command,'service-'+r['service_id'],shlex.join(r['command']),'new-service'):r for r in pending}
  for future in as_completed(futures):
   r=futures[future];item=check_invocation(future.result(),r['service_id'],r['positive_input']['path'],expected,cfgsha);invocations.append(item);write(item['label']+'.receipt.json',item);print(json.dumps({'service':r['service_id'],'passed':True}),flush=True)
 partial=recipe['partial_recipe'];pitem=run_command('interval-useful-partial',shlex.join(partial['command']),'partial')
 pitem=check_invocation(pitem,'t388-analytic-interval',partial['command'][-1],expected,cfgsha,'checked-partial');write('interval-useful-partial.receipt.json',pitem)
 hostile=[]
 for sid in ['t388-analytic-correlated','t388-checked-schreyer']:
  r=next(r for r in recipe['services']if r['service_id']==sid);cmd=list(r['command']);cmd[-1]=r['hostile_input']['path']
  item=run_command('hostile-'+sid,shlex.join(cmd),'hostile',2);item=check_invocation(item,sid,cmd[-1],expected,cfgsha,'guard-rejected');hostile.append(item);write(item['label']+'.receipt.json',item)
 discovery=run_command('discovery-all','python3 apoly/checked_source_service_qualified.py list','discovery')
 discovery=check_nonservice(discovery,cfgsha,library_ids,current_ids);disc=load_stdout(discovery)
 require({r['id']for r in disc['matches']}=={r['id']for r in registry['services']},'Full155 public discovery identity set differs');write('discovery-all.receipt.json',discovery)
 after={p:pin(p)for p in before};require(before==after,'Published manual/config or aliases changed during public validation')
 require({r['service_id']for r in invocations}>={r['service_id']for r in recipe['services']},'Some new services not executed')
 files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()]
 report={'schema':'Theory388ActualPublicIntegrationReview-v1','status':'PASS','advisory_only':True,'root_adoption_required':True,'automatic_promotions':0,'checked_services_discovered':len(disc['matches']),'reviewed_library':{'total':928,'scoped_results':683,'pending_questions':245},'aliases_equal_published_snapshots':True,'published_manual_and_config_unchanged':True,'literal_fenced_commands':len(manual),'checked_invocations':invocations,'manual_commands':manual,'partial_invocation':pitem,'hostile_invocations':hostile,'full_discovery':discovery,'before':before,'after':after,'inherited134_services_reexecuted':False,'relevant_existing_instances_only_for_new_public_dispatch':True,'no_mathematical_promotion':True,'all_artifacts_under100MB':True,'evidence':files}
 write('review-v1.json',report);print(json.dumps({'status':'PASS','manual_commands':len(manual),'new_services':21,'partial':'checked-partial','hostile_rejections':2,'discovered':155}),flush=True)

if __name__=='__main__':
 try:main()
 except Exception as e:
  write('failure-v1.json',{'status':'FAIL','error':repr(e),'automatic_promotions':0,'no_mathematical_admission':True})
  raise

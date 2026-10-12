"""Actual postactivation CLI validation; --prepare makes only frozen local plans.
Root notification and --execute are required before current-alias observations.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse,copy,gzip,json,os,re,shlex,subprocess,sys
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as public
ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
CONFIG='theory391-search-current-v1.json';MANUAL='theory391-search-manual-v1.md'
def need(ok,why):
 if not ok:raise ValueError(why)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;need(p.resolve().is_relative_to(R),'repository-contained pin');raw=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def save(name,x,raw=False):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);b=x if raw else (json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
 need(p.resolve().is_relative_to(D),'only own directory');need(not p.exists()or p.read_bytes()==b,'frozen output differs '+name);p.write_bytes(b);return pin(p)
def manual_commands(text):
 out=[]
 for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```',text,flags=re.S):
  pending=''
  for raw in block.splitlines():
   line=raw.strip()
   if not line or line.startswith('#'):continue
   if line.endswith('\\'):pending+=line[:-1]+' ';continue
   literal=pending+line;pending='';argv=shlex.split(literal)
   need(not any(t in {'|','||','&&',';','>','>>','<'}for t in argv),'unreviewed shell syntax')
   need(argv and argv[0]in {'python','python3','./campaign-code/theory361/run-python.sh'},'unsupported manual command')
   need(not any('PATH.json'in t or 'SIBLING_DIRECTORY'in t for t in argv),'manual placeholder')
   out.append(dict(command=literal,actual_argv=argv))
  need(not pending,'unterminated manual continuation')
 return out

def prepare():
 manual='campaign-code/theory391/root/manual-input-v1.md';rows=read('atlas-deltas/theory391/checked-source-services-v1.json')['services'];old=read('atlas-deltas/theory390/checked-source-services-v1.json')['services'];need(rows[:len(old)]==old and len(rows)==182,'exact177prefix→182')
 commands=manual_commands((R/manual).read_text());need(len(commands)==14,'expected14literalrecipes')
 source=read('campaign-code/theory391/review-runtime/trajectory/prospective-cases-v1.json')['cases'][:4];goal=read('campaign-code/theory389/root/native-probes/positive-goal-v1.json');request=read('campaign-code/theory389/root/native-probes/positive-request-v1.json')
 cases=[]
 for c,kind in zip(source,['positive','changed','partial','hostile']):
  given=save('native-'+kind+'-given-v1.json',c['literal_input']);req=save('native-'+kind+'-request-v1.json',request);g=save('native-'+kind+'-goal-v1.json',goal)
  cases.append(dict(case_class=kind,given=given,request=req,goal=g,checker_budget=c['checker_budget'],expected_status={'positive':'constructed','changed':'constructed','partial':'budget-stop','hostile':'no-certificate'}[kind]))
 selected=read('campaign-code/theory391/root/selected-records-input-v3.json')['records'];queryordinals=[1,3,16,28,37,56,60,61,63,66,69,70];ids=[r['id']for r in selected if r['ordinal']in queryordinals]
 p=save('prepared-plan-v1.json',dict(schema='Theory391PostactivationPreparedPlan-v1',status='PREPARED-NOT-EXECUTED',draft_manual=pin(manual),registry=pin('atlas-deltas/theory391/checked-source-services-v1.json'),commands=commands,native_cases=cases,current_record_queries=ids,planned_service_cases=[dict(service=r['id'],case_class=k,input=r[k+'_example'])for r in rows[len(old):]for k in ['positive','changed','hostile']],activation_notification_required=True,no_current_alias_checks_performed=True,automatic_promotions=0))
 print(json.dumps(dict(status='PREPARED-NOT-EXECUTED',plan=p,commands=len(commands),services=15,native=4,queries=len(ids))))

def run(name,argv,expected=0):
 try:p=subprocess.run(argv,cwd=R,capture_output=True,text=True,timeout=300,env=ENV)
 except subprocess.TimeoutExpired as e:
  save(name+'-timeout-v1.json',dict(command=argv,timeout_seconds=300,stdout=str(e.stdout),stderr=str(e.stderr),status='RESOURCE-STOP',mathematical_obstruction_claimed=False,automatic_promotions=0));raise
 output=save(name+'-output-v1.json.gz',gzip.compress((json.dumps(dict(command=argv,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr),sort_keys=True,indent=2)+'\n').encode(),mtime=0),True)
 row=dict(name=name,command=argv,returncode=p.returncode,expected_returncode=expected,output=output,passed=p.returncode==expected)
 need(row['passed'],'CLIexit differs '+name+' stderr:'+p.stderr[:500])
 try:v=json.loads(p.stdout)
 except json.JSONDecodeError:v=None
 return row,v

def service_case(task):
 row,kind=task;name='service-'+row['id']+'-'+kind;argv=['python3','apoly/checked_source_service_qualified.py','execute',row['id'],'--input',row[kind+'_example']['path']]
 report,value=run(name,argv,2 if kind=='hostile'else 0)
 need(value['schema']=='CheckedSourceServiceInvocation-v2'and value['service']==row['id'],'qualifiedserviceidentity')
 need(value['status']==('guard-rejected'if kind=='hostile'else'checked'),'serviceoutcome')
 need(value['automatic_promotions']==0 and value['atlas_mutated']is False and value['native_source_port']is False,'authorityboundary')
 need(value['configuration']['sha256']==pin(CONFIG)['sha256'],'alias routed anotherconfig')
 if kind!='hostile':need(value['output']['schema']==row['output_schema'],'checkedschema')
 report.update(service_id=row['id'],case_class=kind,input=row[kind+'_example']);return report

def main():
 p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--execute',action='store_true');args=p.parse_args()
 need(args.prepare!=args.execute,'choose one explicit mode')
 if args.prepare:prepare();return
 planned=read(str((D/'prepared-plan-v1.json').relative_to(R)));cfg=read(CONFIG)
 need(cfg['schema']=='Theory391CurrentSearch-v1'and cfg['immutable_configuration']==CONFIG and cfg['immutable_manual']==MANUAL,'current391immutableconfig')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()and(R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'activationmustprecedeexecution')
 need((R/MANUAL).read_bytes()==core.read_pin(planned['draft_manual']),'preparedmanualchanged')
 loaded=public.load(str(R/CONFIG));rows,_,spec,quals=loaded;old=read('atlas-deltas/theory390/checked-source-services-v1.json')['services'];need(rows[:177]==old and len(rows)==182,'serviceprefix')
 need(spec['manifest']==planned['registry'],'registrychangedafterpreparation')
 initial=dict(configuration=pin(CONFIG),manual=pin(MANUAL),registry=spec['manifest'],admission=spec['admission'],implementation=pin(__file__),source_runtime=pin('apoly/current_atlas_search_389.py'),automatic_promotions=0);start=save('start-v1.json',initial)
 base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint']]
 info_row,info=run('current-info',base+['info']);need(info['configuration']['sha256']==initial['configuration']['sha256'],'info used differentconfig')
 frontier=info['result']['reviewed_frontier'];nativeinfo=info['result']['native_composition_extension'];publication=read('theory391-scoped-math-publication-v1.json');library=read(cfg['reviewed_frontier']['manifest']['path']);records=[]
 for lib in library['libraries']:records.extend(json.loads(core.read_pin(lib['records']))['records'])
 counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result'for r in records),pending_questions=sum(r['record_kind']=='pending-question'for r in records))
 need(counts==dict(total=1141,scoped_results=896,pending_questions=245),'currentlibrarycounts')
 need(counts==dict(total=publication['cumulative_reviewed_records'],scoped_results=publication['cumulative_scoped'],pending_questions=publication['cumulative_pending']),'publicationcounts')
 need(frontier['records']==1141 and set(frontier['ids'])=={r['id']for r in records},'publicinfoscompleteIDs')
 selected=read('campaign-code/theory391/root/selected-records-input-v3.json')['records'];need({r['id']for r in selected}<={r['id']for r in records},'all70currentIDs')
 qualsids=cfg['reviewed_frontier']['required_qualification_record_ids'];need(set(qualsids)==set(frontier['current_qualified_record_ids']),'currentqualifications')
 ids=list(dict.fromkeys(qualsids+planned['current_record_queries']))
 def query(task):
  i,ident=task;row,data=run('query-'+str(i),base+['query',ident,'--reviewed-only','--limit','1']);matches=data['result']['reviewed_frontier']['matches'];need(matches and matches[0]['id']==ident and matches[0]['exact_address']is True,'exactquery '+ident)
  rec=matches[0]['record']
  if ident in qualsids:need(rec.get('current_receiver_qualification')is not None,'missingcurrentqualification '+ident)
  expected=next((r for r in selected if r['id']==ident),None)
  if expected:need(rec['statement']==expected['statement']and rec['remaining_operand']==expected['remaining_operand'],'correctedcurrentstatement/guards '+ident)
  row.update(query=ident,qualified_record=ident in qualsids,corrected_current_record=expected is not None);return row
 with ThreadPoolExecutor(max_workers=3)as pool:queries=list(pool.map(query,enumerate(ids)))
 listrow,discovered=run('service-discovery',['python3','apoly/checked_source_service_qualified.py','list']);need({r['id']for r in discovered['matches']}=={r['id']for r in rows},'service182discovery')
 with ThreadPoolExecutor(max_workers=3)as pool:checked=list(pool.map(service_case,[(r,k)for r in rows[177:]for k in ['positive','changed','hostile']]))
 native=[]
 for c in planned['native_cases']:
  kind=c['case_class'];argv=base+['native','--given',c['given']['path'],'--request',c['request']['path'],'--goal',c['goal']['path'],'--execute','--reviewer','Theory391-independent-postactivation-review','--evidence',start['path'],'--checker-budget',str(c['checker_budget']),'--max-steps','3'];row,data=run('native-'+kind,argv);r=data['result']['result'];need(r['status']==c['expected_status']and r['checker_calls']<=c['checker_budget'],'nativeoutcome '+kind)
  if kind=='partial':need(r['checker_calls']==2 and r['result']is None and r['certificate']is None and len(r['partial_constructions'])==2,'usefulpartialboundary')
  if kind=='hostile':need(r['checker_calls']==1 and r['result']is None,'positive-shapeguard')
  row.update(case_class=kind,result_status=r['status'],checker_calls=r['checker_calls'],input=c['given']);native.append(row)
 commands=manual_commands((R/MANUAL).read_text());need(commands==planned['commands'],'literalcommandschanged')
 def manual(task):
  i,c=task;row,_=run('manual-'+str(i),c['actual_argv']);row.update(command=c['command'],actual_argv=c['actual_argv'],literal_fenced_command=True);return row
 with ThreadPoolExecutor(max_workers=3)as pool:manuals=list(pool.map(manual,enumerate(commands)))
 need(public.load(str(R/CONFIG))==loaded,'servicepolicychangedduringreview')
 need(pin(CONFIG)==initial['configuration']and pin(MANUAL)==initial['manual'],'configuration/manualchangedduringreview')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()and(R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'currentaliaseschanged')
 need(nativeinfo['inherited_rules']==427 and nativeinfo['inherited_interfaces']==439 and nativeinfo['current_entrypoint_rule_union']==430 and nativeinfo['current_entrypoint_interface_union']==440,'actualpublicnativecounts')
 report=dict(schema='Theory391ActualCurrentPublicReview-v1',status='PASS',authority='Independent actual postactivation public CLI and literal manual checks; root alone admits mathematics.',current_configuration=initial['configuration'],current_manual=initial['manual'],native_entrypoint=cfg['entrypoint'],current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,inherited_Source_rules=427,inherited_Source_interfaces=439,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,local_engine_count_qualification=pin('campaign-code/theory391/review-runtime/trajectory/publication-qualification-v1.json'),aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,checked_services_discovered=182,reviewed_library=counts,all_selected_ids_discovered=True,qualification_ids=qualsids,checked_invocations=checked,native_invocations=native,manual_commands=manuals,literal_fenced_commands=len(manuals),retrieval_invocations=queries,current_info=info_row,service_discovery=listrow,start_pins=start,implementation=pin(__file__),automatic_promotions=0,aliases_mutated=False,implementations_mutated=False,limitations=['Public checked instances remain separate from native composition and written proofs.','Algebraic Qprocess record is retrieved; rational PB checker has no algebraic-number input adapter.','Only inherited Euler native component exercised; unchanged427-ruleSource predicates were not replayed.','Source cards remain advisory and no new Hodge/CM15/physical-domain gate is discharged.'])
 out=save('review-v1.json',report);print(json.dumps(dict(status='PASS',review=out,checked=len(checked),native=len(native),manual=len(manuals),queries=len(queries))))
if __name__=='__main__':main()

"""Assemble actual postactivation Theory409 public evidence; no admission.

Consumes validate_public_after_activation_v2.py output, executes any remaining
literal fenced recipes (currently two corpus queries and two optional rankers),
and verifies selected/current-qualified rows through the actual public owner.
Run only after root activation. Existing sealed runtime roles are unchanged.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,gzip,subprocess,time,re,shlex,sys
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
from reviewed_frontier_qualified import QualifiedReviewedFrontier
from verify_published_contracts_v1 import verified_publication_contracts

def need(ok,message):
 if not ok:raise ValueError(message)
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(ref):
 need(pin(ref['path'])=={k:ref[k]for k in ['path','bytes','sha256']},'Changed input '+ref['path']);return read(ref['path'])
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def main():
 p=argparse.ArgumentParser();p.add_argument('--configuration',default='theory409-search-current-v1.json');p.add_argument('--manual',default='theory409-search-manual-v1.md');p.add_argument('--output-directory',default='campaign-code/theory409/root/public-validation');p.add_argument('--base-validation');a=p.parse_args()
 dest=ROOT/a.output_directory;dest.mkdir(parents=True,exist_ok=True);cfg=read(a.configuration);need(cfg['schema']=='Theory409CurrentSearch-v1','Actual409 activation required')
 cfgpin=pin(a.configuration);manpin=pin(a.manual);start=(cfgpin,manpin)
 need((ROOT/'search-current.json').read_bytes()==(ROOT/a.configuration).read_bytes(),'Current configuration alias differs from snapshot')
 need((ROOT/'search-manual.md').read_bytes()==(ROOT/a.manual).read_bytes(),'Current manual alias differs from snapshot')
 pub=read('theory409-scoped-math-publication-v1.json');proposal=read(D/'candidate-service-contract-proposals-v1.json');registry=checked(cfg['checked_source_services']['manifest']);old=read('atlas-deltas/theory408/checked-source-services-v1.json');contractcheck=verified_publication_contracts(ROOT,registry,old,proposal)
 basepath=Path(a.base_validation)if a.base_validation else dest/'validation-v1.json';basepath=basepath if basepath.is_absolute()else ROOT/basepath
 if not basepath.exists():
  subprocess.run(['python3','-B',str(D/'validate_public_after_activation_v2.py'),'--config',a.configuration,'--manual',a.manual,'--output-directory',str(dest)],cwd=ROOT,check=True)
 base=read(basepath);need(base['status']=='PASS','Primary actual public review failed')
 for k,ref in [('configuration',cfgpin),('manual',manpin)]:need(all(base[k][n]==ref[n]for n in['bytes','sha256']),'Primary public bytes differ')
 def save(name,value):
  path=dest/name;path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return pin(path)
 def invoke(name,cmd,expected=0,timeout=300):
  t=time.monotonic();proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=timeout);elapsed=time.monotonic()-t
  out=dest/(name+'-stdout.json.gz');err=dest/(name+'-stderr.txt');out.write_bytes(gzip.compress(proc.stdout,mtime=0));err.write_bytes(proc.stderr)
  receipt=dict(name=name,command=cmd,returncode=proc.returncode,exit_code=proc.returncode,expected_returncode=expected,passed=proc.returncode==expected,output=pin(out),stderr=pin(err),elapsed_seconds=elapsed,automatic_promotions=0)
  save(name+'-receipt-v1.json',receipt);need(receipt['passed'],'Actual public command failed '+name+': '+proc.stderr.decode()[:500]);return receipt,json.loads(proc.stdout)if proc.stdout.strip()else None
 commands={tuple(x['command']):x for x in base['commands']}
 def base_receipt(x):
  checked(x['stdout']);checked(x['stderr'])if x['stderr']['path'].endswith('.json')else need(pin(x['stderr']['path'])==x['stderr'],'Changed stderr')
  return dict(name=x['label'],command=x['command'],returncode=x['exit_code'],exit_code=x['exit_code'],expected_returncode=x['expected_exit_code'],passed=x['passed'],output=x['stdout'],stderr=x['stderr'],elapsed_seconds=x['wall_seconds'],automatic_promotions=0)
 # Every literal executable fenced line must have an actual command receipt.
 manual=[];manualvalues=[]
 for block in re.findall(r'```(?:bash|sh)?\n(.*?)```',(ROOT/a.manual).read_text(),re.S):
  for line in block.splitlines():
   line=line.strip()
   if not line or line.startswith('#'):continue
   cmd=shlex.split(line);need(not any(x in cmd for x in[';','&&','|','>','<']),'Only literal argv recipes accepted')
   need(not any(x in line for x in['PATH.json','SIBLING_DIRECTORY','COMMAND']),'Concrete fenced recipe required')
   if tuple(cmd)in commands:r=base_receipt(commands[tuple(cmd)]);value=checked(r['output'])
   else:r,value=invoke('remaining-manual-'+str(len(manual)),cmd)
   r=dict(r,literal_fenced_command=True,literal_command=line);need(r['returncode']==0,'Manual success recipe rejected');manual.append(r);manualvalues.append(value)
   if 'corpus_card_search.py'in line:need(value.get('native_checker_calls',0)==0,'Corpus executed a checker')
   if 'current_field_ranker_v1.py'in line:need(value['native_checker_calls']==0 and value['atlas_mutations']==0 and value['returned_guards_unchanged']is True,'Optional ranker authority/guards differ')
 # Exact nested new-service results must equal reviewed preactivation arithmetic.
 calls=[]
 for item in base['commands']:
  cmd=item['command']
  if 'execute'not in cmd or 'checked_source_service_qualified.py'not in ' '.join(cmd):continue
  sid=cmd[cmd.index('execute')+1]
  if sid not in{r['id']for r in proposal['services']}:continue
  inp=cmd[cmd.index('--input')+1];value=checked(item['stdout']);r=base_receipt(item)
  need(value['service']==sid and value['automatic_promotions']==0 and value['native_source_port']is False and value['atlas_mutated']is False,'Checked invocation scope changed')
  expectation='guard-rejected'if item['expected_exit_code']==2 else'checked';need(value['status']==expectation,'Public child status differs')
  # Primary suite family labels identify exact independently executed request bytes.
  label=item['label'];ref=D/'outputs'/('typed-forward-full-scan-'+label+'-stdout.json.gz')
  same=None
  if ref.exists():need(value['output']==read(ref),'Public nested arithmetic differs from preactivation '+label);same=True
  calls.append(dict(r,service_id=sid,input=pin(inp),case_class=label.rsplit('-',1)[-1],nested_status=value['output'].get('status'),identical_to_exact_prepublication_result=same))
 need({r['service_id']for r in calls if r['returncode']==0}=={r['id']for r in proposal['services']},'Missing successful new public service')
 discovery_r,discovery=invoke('complete-service-discovery',['python3','-B','apoly/checked_source_service_qualified.py','--config',a.configuration,'list'])
 need(len(discovery['matches'])==241,'Actual public service discovery count differs')
 info_item=next(x for x in base['commands']if x['label']=='current-info');info=checked(info_item['stdout']);need(info['data']==cfg['data'],'Actual info data differs');info_r=base_receipt(info_item);ext=info['result']['native_composition_extension']
 roles=checked(cfg['root_input_versions']);selected_ref=roles['inputs']['selected_records'];selected=checked(selected_ref)['records'];need(len(selected)==89,'Expected complete89 selection')
 owner=QualifiedReviewedFrontier(cfg)
 try:
  owner.verify();byid={r['id']:r for r in owner._records};need(all(byid[r['id']]==r for r in selected),'Current owner differs from exact selected89')
  counts=dict(total=len(byid),scoped_results=sum(r['record_kind']=='scoped-result'for r in owner._records),pending_questions=sum(r['record_kind']=='pending-question'for r in owner._records));need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Current library counts differ')
  need(info['result']['reviewed_frontier']['records']==len(byid)and set(info['result']['reviewed_frontier']['ids'])==set(byid),'Public info omitted a current record')
  selected_rows=[]
  for row in selected:
   view=owner.current_view(row);need(view['automatic_promotions']==0 and set(row['guards'])<=set(view['guards']),'Selected guard/promotion boundary changed')
   selected_rows.append(dict(id=row['id'],ordinal=row['ordinal'],exact_selected_row=True,current_view_sha256=sha256(canonical(view)).hexdigest(),guards_preserved=True,remaining_operand=view.get('remaining_operand'),status=view.get('current_local_status',view.get('status'))))
  qrows=[];required=cfg['reviewed_frontier']['required_qualification_record_ids'];need(len(required)==26,'Current26 qualification scope changed')
  for ident in required:
   qual=owner._qualifications[ident];view=owner.current_view(byid[ident]);need(view['statement']==qual['current_statement']and set(qual['current_guards'])<=set(view['guards']),'Current qualification missing '+ident)
   qrows.append(dict(id=ident,current_view_sha256=sha256(canonical(view)).hexdigest(),current_statement=view['statement'],current_guards=view['guards'],remaining_operand=view.get('remaining_operand')))
  residuals=[]
  for amendment in read('campaign-code/theory408/review-publication/qualification-extension-v1/residual-amendments-v1.json')['amendments']:
   ident=amendment['record_id'];view=owner.current_view(byid[ident]);need(view['remaining_operand']==amendment['retained_residual']and view['historical_remaining_operand']==byid[ident]['remaining_operand'],'Current residual/historical projection differs')
   residuals.append(dict(id=ident,remaining_operand=view['remaining_operand'],historical_remaining_operand=view['historical_remaining_operand']))
  erratum=owner.current_view(byid['t405-discussion-geometric-cochain-comparison']);need(all(s in json.dumps(erratum).lower()for s in['float','coerc','exact','correct']),'Old405 error qualification missing');owner.verify()
 finally:owner.close()
 selected_receipt=save('selected89-owner-comparison-v1.json',dict(schema='Theory409ActualSelectedOwnerComparison-v1',status='PASS',automatic_promotions=0,selected=selected_ref,rows=selected_rows))
 qreceipt=save('current26-owner-comparison-v1.json',dict(schema='Theory409ActualQualificationComparison-v1',status='PASS',automatic_promotions=0,rows=qrows));resreceipt=save('current8-residual-comparison-v1.json',dict(schema='Theory409ActualResidualComparison-v1',status='PASS',automatic_promotions=0,rows=residuals))
 support_r,support=invoke('actual-support-counts',['./campaign-code/theory361/run-python.sh','-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"],timeout=60)
 need((support['rules'],support['interfaces'])==(25,33),'Supporting engine counts differ')
 native=[dict(x,output=x['stdout'],returncode=x['exit_code'],expected_returncode=x['expected_exit_code'])for x in base['native_invocations']];need({'positive','changed','partial','hostile'}<={x['case_class']for x in native}and all(x['passed']for x in native),'Actual native coverage missing')
 countsnative=dict(new_native_rules=0,new_native_interfaces=0,inherited_Source_rules=ext['inherited_rules'],inherited_Source_interfaces=ext['inherited_interfaces'],current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],local_Euler_supporting_engine_rules=support['rules'],local_Euler_supporting_engine_interfaces=support['interfaces']);need(tuple(countsnative.values())==(0,0,427,439,430,440,25,33),'Native counts changed')
 need(start==(pin(a.configuration),pin(a.manual)),'Published snapshots changed during validation');need((ROOT/'search-current.json').read_bytes()==(ROOT/a.configuration).read_bytes()and(ROOT/'search-manual.md').read_bytes()==(ROOT/a.manual).read_bytes(),'Public aliases changed')
 review=dict(schema='Theory409ActualCurrentPublicReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,authority='Actual postactivation public execution and exact current owner comparison; root adoption required.',current_configuration=cfgpin,current_manual=manpin,current_selected_role=selected_ref,publication=pin('theory409-scoped-math-publication-v1.json'),implementation=pin(__file__),aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,aliases_mutated=False,implementations_mutated=False,checked_services_discovered=len(discovery['matches']),inherited_237_rows_exactly_preserved=True,public_contract_adoption=contractcheck,checked_invocations=calls,manual_commands=manual,literal_fenced_commands=len(manual),native_invocations=native,native_entrypoint=cfg['entrypoint'],reviewed_library=counts,current_info=info_r,service_discovery=discovery_r,supporting_engine_observation=support_r,all_selected_ids_discovered=True,all_selected_records_equal_exact_root_selection=True,all_selected_records_equal_admitted_fields=True,all_selected_current_guards_compared=True,current89_fields=selected_receipt,current_required_qualification_count=26,current26_qualifications=qreceipt,current8_residuals=resreceipt,old405_float_coercion_erratum_retrieved=True,all_selected_ids_exactly_retrieved=False,ranking_gain_claimed=False,goal_scope_achieved=False,retained_source_no_change=dict(status='FRESH-BLIND-GATE-SENTINELS-CONSUMED',source=pin('campaign-code/theory409/blind/advisory-packet-v1.json'),scope='Existing four clients and15 native gates remain open; no expensive retained-source full-client replay.'),limitations=['All89 selected rows compared by actual qualified owner; a subset of exact addresses and every manual recipe are actual CLI calls.','New services remain detached, all237 inherited contracts unchanged.','Native positive/changed/partial/hostile calls validate changed current409 routing, without new mathematical research credit.','Optional current field rankers/corpus recipes do not imply ranking gains or native construction.'],**countsnative)
 # Exact closure-level field contract, without invoking campaign closure or mutating root authority.
 need(all(r['passed']and type(r['returncode'])is int and {'path','bytes','sha256'}<=set(r['input'])and {'path','bytes','sha256'}<=set(r['output'])for r in calls),'Closure service invocation shape')
 need(len(manual)==review['literal_fenced_commands']and all(r['passed']and r['returncode']==r['expected_returncode']for r in manual),'Closure manual shape')
 save('review-advisory-v1.json',review);print('PASS actual409 public review:',len(calls),'checkedinvocations,',len(manual),'literalrecipes,89selected,26qualifications,4nativeclasses')
if __name__=='__main__':main()

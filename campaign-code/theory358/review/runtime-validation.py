"""Independent current runtime checks, explicitly gated on root activation.

Use freeze after the root activation signal, then execute separately. Only
the19 new bindings receive positive constructor calls. Old27 are byte checked.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import importlib,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'apoly')]

def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def hash_obj(value):return sha256(canonical(value).encode()).hexdigest()
def hash_file(path):return sha256((ROOT/path).read_bytes()).hexdigest()
def save(name,value):
 p=OUT/name;p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return {'path':str(p.relative_to(ROOT)),'sha256':hash_file(str(p.relative_to(ROOT)))}
def read(path):return json.loads((ROOT/path).read_text())
def prepare():
 import theory358_services as service
 service.verify()  # Never bypass activation here.
 config=read('search-current.json');assert config['backend']=='theory358_live_search_current'
 backend=importlib.import_module(config['backend'])
 assert backend.CURRENT==config['data'],'Default backend CURRENT differs from published CLI data'
 rows=[json.loads(s) for s in (ROOT/'adjudication/theory358/records.jsonl').read_text().splitlines()]
 old=[json.loads(s) for s in (ROOT/'adjudication/theory357/records.jsonl').read_text().splitlines()]
 assert len(rows)==46 and len(old)==27 and rows[:27]==old
 new=rows[27:];assert len(new)==19
 questions=read('theory358-commitment-adjudication.json')['full_questions'];assert len(questions)==64
 paths=['search-current.json','search-manual.md','theory358-commitment-adjudication.json',
   'adjudication/theory358/manifest.json','adjudication/theory358/records.jsonl',
   'adjudication/theory357/manifest.json','adjudication/theory357/records.jsonl',
   'theory358-runtime-dependencies.json','apoly/theory358_services.py',
   'apoly/theory358_interfaces.py','apoly/theory358_live_search_current.py',
   'apoly/theory358_search.py','apoly/theory358_adjudication.py',
   'campaign-code/theory358/review/final-integration-snapshot-theory358_services.py',
   'campaign-code/theory358/search/states-before-proposals.json',
   'theory358-baseline-search-current.json',
   'campaign-code/theory358/review/runtime-validation.py']+list(config['data'].values())
 for row in new:
  binding=row['native_binding'];paths += [binding[k] for k in ['input_path','request_path','goal_path']]
 pins={p:hash_file(p) for p in sorted(set(paths))}
 active=(ROOT/'apoly/theory358_services.py').read_text();token="DEPENDENCY_SHA = '"+service.DEPENDENCY_SHA+"'"
 assert active.count(token)==1
 reconstructed=active.replace(token,"DEPENDENCY_SHA = 'PENDING'",1)
 draft=(ROOT/'campaign-code/theory358/review/final-integration-snapshot-theory358_services.py').read_text()
 assert reconstructed==draft
 plan={'schema':'Theory358IndependentRuntimeFrozenPlan-v1','config':config,'pins':pins,
  'bindings':new,'questions':questions,'positive_native_calls_before_freeze':0,
  'native_budget_per_profile':1,'all46_registry_records_checked':True,'old27_literal_records_unchanged':True,
  'active_boundary':{'dependency_sha256':service.DEPENDENCY_SHA,
    'reviewed_draft_sha256':sha256(draft.encode()).hexdigest(),
    'physical_active_sha256':pins['apoly/theory358_services.py'],
    'only_reviewed_activation_literal_changed':True},
  'query_scope':'Every literal full original question against new default source; no inferred native inputs or parent closure',
  'automatic_promotions':0}
 assert not (OUT/'runtime-plan.json').exists()
 ref=save('runtime-plan.json',plan);save('runtime-question-freeze.json',{'plan':ref,'automatic_promotions':0})
 print(canonical({'frozen':True,'bindings':19,'questions':64,'plan':ref}),flush=True)

def execute():
 frozen=read('campaign-code/theory358/review/runtime-question-freeze.json');assert hash_file(frozen['plan']['path'])==frozen['plan']['sha256']
 plan=read(frozen['plan']['path']);assert all(hash_file(p)==h for p,h in plan['pins'].items())
 config=plan['config'];entry=ROOT/config['entrypoint']
 assert not (OUT/'runtime-execution-summary.json').exists()
 import theory358_services as service
 service.verify()
 import theory358_search as current_cli
 # Actual info dispatch chooses the documented dedicated cache root.
 args=current_cli.cli.parser().parse_args(['info']);info=current_cli.dispatch(args,config)
 save('runtime-info-dispatch.json',info)
 module=importlib.import_module(config['backend'])
 all_given=[]
 for row in plan['bindings']:all_given+=read(row['native_binding']['input_path'])
 hostile=deepcopy(next(read(r['native_binding']['input_path'])[0] for r in plan['bindings'] if r['native_binding']['profile']=='cosine-gamma-heat-metric'))
 hostile['id']='runtime_source_card_cast_hostile';hostile['value']['source_card_cast']=True
 all_given.append(hostile)
 live=module.AtlasObjectBoundSearch(given=all_given,use_catalogue=False,config=config['data'])
 native=live.native;positive=[]
 try:
  for row in plan['bindings']:
   binding=row['native_binding'];request=read(binding['request_path']);goal=read(binding['goal_path'])
   translation=native.translate(request);assert translation['status']=='bound' and translation['goal']==goal
   packet=native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1)
   output=native.execute(packet,goal=goal,reviewer='Theory358 independent runtime reviewer',
    evidence='Frozen literal input and independently supplied documented goal; advisory receiver-local execution',checker_budget=1)
   assert output['certificate'] is not None and output['status']=='constructed' and output['checker_calls']==1
   assert type(output['automatic_promotions']) is int and output['automatic_promotions']==0
   value=output['result'];result=value['analysis']['result']
   assert result['output_sort']==binding['output_sort']
   assert type(value['automatic_promotions']) is int and value['automatic_promotions']==0
   assert type(result['automatic_promotions']) is int and result['automatic_promotions']==0
   ref=save('runtime-native-'+binding['profile']+'.json',{'request':request,'goal':goal,
    'translation':translation,'plan':packet,'execution':output})
   positive.append({'profile':binding['profile'],'output_sort':result['output_sort'],'checker_calls':1,'receipt':ref})
   print(canonical({'positive_profile':binding['profile'],'status':'constructed'}),flush=True)
  sample=plan['bindings'][0]['native_binding'];request=read(sample['request_path']);goal=read(sample['goal_path'])
  packet=native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1)
  zero=native.execute(packet,goal=goal,reviewer='Theory358 independent budget control',evidence='Same frozen explicit request; zero checker budget',checker_budget=0)
  assert zero['certificate'] is None and zero['checker_calls']==0 and zero['status']=='budget-stop'
  wrong=deepcopy(goal);wrong['output_type']='GlobalAlgebraicCycleRealization'
  try:
   native.execute(packet,goal=wrong,reviewer='Theory358 independent target control',evidence='Wrong independently supplied output target',checker_budget=1)
   raise AssertionError('Wrong target accepted')
  except ValueError as e:wrong_reason=str(e)
  hrequest={'interface':'cosine-gamma-heat-metric','inputs':[hostile['id']]}
  hg=native.translate(hrequest)['goal'];hp=native.plan(hg,max_steps=1,max_nodes=1,max_candidates=1)
  hout=native.execute(hp,goal=hg,reviewer='Theory358 independent source-card control',evidence='Literal source_card_cast true, deliberately outside native domain',checker_budget=1)
  assert hout['certificate'] is None and hout['checker_calls']==1
  controls=save('runtime-hostile-controls.json',{'zero_budget':zero,'wrong_output_target_rejected':wrong_reason,'source_card_cast':hout})
  # Every source call is freshly made after the new data activation. Save full
  # results; lexical receiver matches are never treated as a route or input.
  queries=[]
  for index,question in enumerate(plan['questions'],1):
   live.verify();result=live.source.query(question['question'],limit=4)
   manual=result['current_manual_receiver_bindings'];assert manual['automatic_promotions']==0 and manual['query_executes_constructors'] is False
   matches=manual['matches'];new_matches=[r for r in matches if r['id'].startswith('t358-')]
   qref=save('runtime-full-question-'+str(index).zfill(2)+'.json',result)
   queries.append({'commitment_id':question['commitment_id'],'literal_full_question':question['question'],
    'root_completion_test':question['completion_test'],'remaining':question['remaining'],
    'new_native_binding_matches':[{'binding_id':r['id'],'native_binding':r['native_binding']} for r in new_matches],
    'all_returned_manual_binding_ids':[r['id'] for r in matches],
    'missing_producer_residual':{'op':'unexecuted-full-receiver-construction',
      'research_question_id':question['commitment_id'],'completion_test':question['completion_test'],
      'remaining':question['remaining'],'formal_target_sort':'not inferred from prose',
      'matching_partial_native_output_sorts':[r['native_binding']['output_sort'] for r in new_matches],
      'same_carrier_adapter_and_full_completion_not_checked':True},
    'native_input_inferred':False,'native_checker_calls':0,'parent_closed':False,'receipt':qref})
   print(canonical({'full_question':index,'new_binding_matches':len(new_matches)}),flush=True)
  qsummary=save('runtime-full-question-revisit.json',{'schema':'Theory358PostActivationFullQuestionRevisit-v1',
   'config':config,'queries':queries,'full_questions':64,'native_checker_calls':0,
   'automatic_promotions':0,'interpretation':'Literal source retrieval after changed dependencies; matches are candidate partial ports, not whole-question producers or inferred inputs'})
 finally:live.close()
 # Actual CLI main/dispatch and JSON envelopes are exercised in fresh processes.
 state=read('campaign-code/theory358/search/states-before-proposals.json')['states'][0]
 state_ref=save('runtime-cli-mechanism-state.json',state)
 commands=[['info'],['query','SNC triple torus actual period integral','--limit','2'],
  ['grammar','--name','actual-snc-triple-torus','--limit','2'],
  ['coordinates','--id','coord-t358-snc-boundary-lattice','--limit','2'],
  ['mechanisms','--state',str(ROOT/state_ref['path']),'--round-id','T358.runtime.cli','--limit','1','--index-limit','64']]
 # Same installed interpreter/loader environment as this script. The loader
 # prefix is needed on this host, without changing system Python or HOME.
 executable=[str(Path.home()/'.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2'),
   '--library-path',str(Path.home()/'.local/glibc-runtime/usr/lib/x86_64-linux-gnu')+':'+str(Path.home()/'.local/sage-10.9/lib'),sys.executable]
 cli_results=[]
 for command in commands:
  proc=subprocess.run(executable+[str(entry)]+command,cwd=ROOT,capture_output=True,text=True)
  assert proc.returncode==0,(command,proc.stderr[-1000:])
  result=json.loads(proc.stdout);assert type(result['automatic_promotions']) is int and result['automatic_promotions']==0 and result['atlas_mutated'] is False
  ref=save('runtime-cli-'+command[0]+'.json',result);cli_results.append({'command':command,'exit_code':proc.returncode,'receipt':ref})
  print(canonical({'cli_command':command[0],'exit_code':proc.returncode}),flush=True)
 oldproc=subprocess.run(executable+[str(ROOT/'apoly/theory357_search.py'),'--config',str(ROOT/'theory358-baseline-search-current.json'),'info'],cwd=ROOT,capture_output=True,text=True)
 assert oldproc.returncode==0,oldproc.stderr[-1000:]
 oldinfo=json.loads(oldproc.stdout);assert oldinfo['backend']=='theory357_live_search_current'
 oldref=save('runtime-historical357-info.json',oldinfo)
 assert all(hash_file(p)==h for p,h in plan['pins'].items()),'Pinned publication changed during independent validation'
 summary={'schema':'Theory358IndependentActiveRuntimeValidation-v1','config':config,'active_boundary':plan['active_boundary'],
  'all46_bindings_preserved':True,'old27_native_positive_replays':0,'new19_actual_native_profiles':positive,
  'new_positive_checker_calls':19,'hostile_source_card_checker_calls':1,'zero_budget_checker_calls':0,
  'controls':controls,'full64_question_revisit':qsummary,'cli_results':cli_results,'historical357_read_only_info':oldref,
  'automatic_promotions':0,'atlas_or_ledger_mutations':False,
  'authority':'Independent runtime execution and retrieval receipts; no broad mathematical or benchmark promotion'}
 save('runtime-execution-summary.json',summary)
 print(canonical({'complete':True,'new_profiles':19,'full_questions':64,'cli_commands':5,'automatic_promotions':0}),flush=True)

if __name__=='__main__':
 if sys.argv[1:]==['freeze']:prepare()
 elif sys.argv[1:]==['execute']:execute()
 else:raise SystemExit('Wait for root activation, then freeze and execute')

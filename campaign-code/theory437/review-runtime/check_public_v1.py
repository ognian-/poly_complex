"""Independent final configured437 route review; never activate aliases."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,sys,shlex
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
CFG='theory437-search-current-v1.json';DISPATCH='apoly/checked_source_service_context_429.py'
OUT=HERE/'public-v1';OUT.mkdir(exist_ok=True)
def pin(name):
 p=ROOT/name;b=p.read_bytes();return {'path':name,'bytes':len(b),'sha256':sha256(b).hexdigest()}
def read(name):return json.loads((ROOT/name).read_bytes())
def pinned(ref):assert pin(ref['path'])==ref;return read(ref['path'])
aliases={n:pin(n) for n in ('search-current.json','search-manual.md')}
stage=pinned(pin('campaign-code/theory437/publication/publication-stage-v1.json'))
assert len(stage['outputs'])==27
installed=[]
for row in stage['outputs']:
 assert row['mutable'] is False
 assert pin(row['staged']['path'])==row['staged'] and pin(row['destination'])==row['expected']
 assert (ROOT/row['staged']['path']).read_bytes()==(ROOT/row['destination']).read_bytes()
 installed.append(row['expected'])
for ref in stage['input_pins']:assert pin(ref['path'])==ref
cfg=read(CFG);old=read('theory436-search-current-v1.json')
for key in ('data','runtime_revision','entrypoint','native_composition_extension','native_principal_product_extension','native_recorder_continuation_extension','native_recorder_principal_extension'):
 assert cfg[key]==old[key],key
for key in ('entrypoint','combined_entrypoint','operator_dependencies','current_receiver_qualifications'):
 assert cfg['reviewed_frontier'][key]==old['reviewed_frontier'][key],key
for ref in cfg['reviewed_frontier']['operator_dependencies']:assert pin(ref['path'])==ref
assert cfg['reviewed_frontier']['qualification_overlays'][:-1]==old['reviewed_frontier']['qualification_overlays']
lib=pinned(cfg['reviewed_frontier']['manifest']);oldlib=pinned(old['reviewed_frontier']['manifest'])
assert lib['libraries'][:-1]==oldlib['libraries']
records=pinned(lib['libraries'][-1]['records'])['records'];assert len(records)==10
registry=pinned(cfg['checked_source_services']['manifest']);oldregistry=pinned(old['checked_source_services']['manifest'])
assert len(registry['services'])==435 and registry['services'][:432]==oldregistry['services']
new=registry['services'][432:];assert len(new)==3
for row in registry['services']:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},(row['id'],ref['path'])
qual=pinned(cfg['reviewed_frontier']['qualification_overlays'][-1]);qs={r['record_id']:r for r in qual['qualifications']}
assert len(qs)==19 and {r['id'] for r in records}<=set(qs)
# Source-chain verification is repeated against the exact newly configured registry.
crow=next(r for r in new if r['id']=='t437-curved-marked-cycle-checked-v1');cpins={r['path']:r for r in crow['dependencies']}
seed='campaign-code/theory418/root/octic/native-source-graph-output-v1.json';exact='campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json';imp='campaign-code/theory437/root/curved/marking_checker_v1.py'
assert {seed,exact,imp}<=set(cpins);nested=pinned(cpins[seed])['exact_parameter_data']
assert Path(nested['path']).resolve()==ROOT/exact and nested['bytes']==cpins[exact]['bytes'] and nested['sha256']==cpins[exact]['sha256']

calls=[]
def call(label,argv,expected=0):
 z=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=320)
 assert z.returncode==expected,(label,z.returncode,z.stderr.decode()[-2500:],z.stdout.decode()[-1500:])
 value=json.loads(z.stdout);assert type(value['automatic_promotions']) is int and value['automatic_promotions']==0
 dest=str((OUT/(label+'.json')).relative_to(ROOT));(ROOT/dest).write_bytes(z.stdout)
 calls.append({'label':label,'argv':argv,'returncode':z.returncode,'response':pin(dest)})
 return value
combined=call('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_435.py','--config',CFG,'info'])
assert combined['result']['reviewed_frontier']['records']==4351 and combined['atlas_mutated'] is False
native_failure=pinned(pin('campaign-code/theory437/review-runtime/native-routing-failure-v1.json'))
assert native_failure['status']=='INHERITED_FAIL_CLOSED'
native_rules=cfg['runtime_revision']['native_rules'];native_interfaces=cfg['runtime_revision']['native_interfaces']
for key in ('native_composition_extension','native_principal_product_extension','native_recorder_continuation_extension','native_recorder_principal_extension'):
 native_rules+=cfg[key]['new_native_rules'];native_interfaces+=cfg[key]['new_native_interfaces']
assert (native_rules,native_interfaces)==(436,443)
info=call('reviewed-info',[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py','--config',CFG,'info'])
assert info['records']==4351 and set(qs)<=set(info['current_qualified_record_ids'])
query=call('manual-query',[sys.executable,'-B','apoly/current_atlas_search_qualified_435.py','--config',CFG,'query','Theory437','--reviewed-only','--limit','6'])
assert query['result']['reviewed_frontier']['library_records']==4351

def get(ident):
 value=call('get-'+ident,[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py','--config',CFG,'get',ident])
 assert value['found'] is True and value['identifier']==ident and value['library_records']==4351
 assert value['record']['current_receiver_qualification']==qs[ident]
 assert value['native_checker_calls']==0 and value['atlas_mutations']==0
 return ident
with ThreadPoolExecutor(max_workers=3) as ex:retrieved=list(ex.map(get,sorted(qs)))
listed=call('services',[sys.executable,'-B',DISPATCH,'--config',CFG,'list','--query','Theory437'])
assert {r['id'] for r in new}<={r['id'] for r in listed['matches']}

cases=[]
for row in new:
 for field in ('positive','changed'):cases.append((row,field,row[field],True))
 for i,ref in enumerate(row['hostiles']):cases.append((row,'hostile-'+str(i+1),ref,False))
 for i,ref in enumerate(row.get('additional_valid',[])):cases.append((row,'additional-valid-'+str(i+1),ref,True))
def execute(case):
 row,label,ref,expected=case
 v=call(row['id']+'-'+label,[sys.executable,'-B',DISPATCH,'--config',CFG,'execute',row['id'],'--input',ref['path']],0 if expected else 2)
 assert v['status']==('checked' if expected else 'guard-rejected') and v['atlas_mutated'] is False and v['native_source_port'] is False
 ctx=v['admitted_service_context'];assert ctx['guards']==row['guards'] and ctx['authority']==row['authority'] and ctx['child_output_preserved'] is True
 assert v['output']['status']==('checked' if expected else 'guard-rejected')
 if expected:
  assert v['output']['atlas_mutations']==0 and v['output']['native_composable'] is False
  if '-curved-' in row['id'] and label=='changed':assert len(v['output']['child_output']['cycle_recipe']['terms'])==2048
  if '-octic-' in row['id'] and label.startswith('additional-valid'):assert v['output']['child_output']['ambient_integral_under_written_period_theorem'] is False
 return {'service':row['id'],'case':label,'expected_accept':expected}
with ThreadPoolExecutor(max_workers=3) as ex:executed=list(ex.map(execute,cases))
# Necessary new-config inheritance probe: the repaired public421 route, not historical mathematics replay.
repaired=next(r for r in oldregistry['services'] if r['id']=='t421-octic-marked-recipe-checked-v1')
r=call('repaired421-changed',[sys.executable,'-B',DISPATCH,'--config',CFG,'execute',repaired['id'],'--input',repaired['changed']['path']])
assert r['status']=='checked'
prior=read('campaign-code/theory436/review-runtime/public-v1/repaired421-changed.json')
normalize=lambda v:{k:x for k,x in v['output'].items() if k!='runtime_snapshot'}
assert normalize(r)==normalize(prior)
# Confirm every documented shell command was actually covered by the above calls.
manual=(ROOT/'theory437-search-manual-v1.md').read_text();documented=[]
for line in manual.splitlines():
 if line.startswith(('python3 ','bash ')):documented.append(line)
normalized_commands={' '.join(['python3' if a==sys.executable else a for a in c['argv'] if a!='-B']) for c in calls}
assert {tuple(shlex.split(x)) for x in documented}<={tuple(shlex.split(x)) for x in normalized_commands}
for row in stage['outputs']:assert pin(row['destination'])==row['expected']
for ref in stage['input_pins']:assert pin(ref['path'])==ref
assert {n:pin(n) for n in aliases}==aliases
result={'schema':'Theory437IndependentPublicRuntimeReview-v1','status':'PASS_WRITTEN_AND_SERVICES_WITH_INHERITED_NATIVE_BLOCKER','automatic_promotions':0,
 'configuration':pin(CFG),'manual':pin('theory437-search-manual-v1.md'),'staging_manifest':pin('campaign-code/theory437/publication/publication-stage-v1.json'),
 'script':pin(str(Path(__file__).relative_to(ROOT))),'installed_outputs_exact_stage':installed,'all_stage_input_pins_verified':True,
 'new_records':10,'total_records':4351,'retrieved_current_qualifications':retrieved,'inherited_service_contracts_unchanged':432,'total_services':435,
 'new_service_cases':executed,'new_valid_cases':sum(x['expected_accept'] for x in executed),'new_hostile_cases':sum(not x['expected_accept'] for x in executed),
 'unchanged435_frontends':True,'native_rules':436,'native_interfaces':443,'native_counts_authority':'unchanged declared union; direct native router currently fails closed','native_routing_failure':pin('campaign-code/theory437/review-runtime/native-routing-failure-v1.json'),'repaired421_changed_output_unchanged':True,
 'curved_import_seed_and_nested_parameter_pins_verified':True,'documented_manual_commands_executed':documented,
 'calls':sorted(calls,key=lambda x:x['label']),'alias_pins_before_and_after':aliases,
 'mathematical_admission_performed':False,'publication_staged':False,'aliases_activated':False,
 'limits':'Independent exact installed-output and configured-runtime review; no new mathematical admission or campaign closure.'}
(HERE/'public-review-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'calls':len(calls),'installed_outputs':len(installed),'qualifications':len(retrieved),'valid':result['new_valid_cases'],'hostile':result['new_hostile_cases']}))

"""Actual immutable public configuration calls; separate v1/v2 receipts."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,copy,gzip,json,shlex,subprocess,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,choices=[1,2],required=True);version=ap.parse_args().version
cfg=f'theory440-search-current-v{version}.json';man=f'theory440-search-manual-v{version}.md'
OUT=HERE/f'configured-v{version}-runs';OUT.mkdir(exist_ok=True)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
refs=[pin(ROOT/cfg),pin(ROOT/man)];config=json.loads((ROOT/cfg).read_bytes())
records=json.loads((ROOT/'atlas-deltas/theory440/reviewed-records-v1.json').read_bytes())['records']
qual=json.loads((ROOT/'campaign-code/theory440/root/receiver-qualifications-v2.json').read_bytes())['qualifications']
services=json.loads((ROOT/'campaign-code/theory440/runtime/publication/candidate-services-v1.json').read_bytes())['services']
assert len(records)==10 and len(qual)==22 and len(services)==3
base=json.loads((ROOT/'theory439-search-current-v2.json').read_bytes())
for k in ('entrypoint','backend','data','data_dependency','runtime_revision','native_composition_extension','native_principal_product_extension','native_recorder_continuation_extension','native_recorder_principal_extension','policy_bound_native_search','current_native_policy_admission','current_native_policy_metadata_admission','theory438_policy_migration'):assert config[k]==base[k]
stage=json.loads((ROOT/'campaign-code/theory440/runtime/publication/publication-stage-v2.json').read_bytes())
for row in stage['outputs']:
 assert pin(ROOT/row['destination'])==row['expected']
 assert pin(ROOT/row['staged']['path'])==row['staged']
for ref in stage['input_pins']:assert pin(ROOT/ref['path'])==ref
if version==2:
 first=json.loads((ROOT/'theory440-search-current-v1.json').read_bytes())
 allowed={'schema','documentation_revision','immutable_configuration','immutable_manual','manual','previous_documentation_configuration','current_runtime_validation','current_configuration_verification_pending','status','runtime_overlay_command'}
 assert {k:v for k,v in first.items()if k not in allowed}=={k:v for k,v in config.items()if k not in allowed}
 assert config['current_configuration_verification_pending']is False
 assert config['current_runtime_validation']==pin(HERE/'configured-public-review-v1.json')
cases=[];seen=set()
def add(name,argv,kind='ordinary',expected=0):
 key=tuple(argv)
 if key not in seen:cases.append(dict(name=name,argv=argv,kind=kind,expected=expected));seen.add(key)
manual=[]
for line in (ROOT/man).read_text().splitlines():
 if line.startswith('python3 '):manual.append(shlex.split(line))
for i,argv in enumerate(manual):
 # v2 only changes documentation; the slow unchanged Source arm was executed
 # publicly under v1. Actual v2 info, reviewed-only and native routes still run.
 if version==2 and 'split_route_v1.py' in ' '.join(argv) and 'query' in argv and '--reviewed-only' not in argv:continue
 add(f'manual-{i:02}',argv,'manual')
if version==1:
 for row in records+qual:
  ident=row.get('id',row.get('record_id'));add('get-'+ident,['python3','apoly/reviewed_frontier_qualified_435.py','--config',cfg,'get',ident],'get')
for service in services:
 ref=service['hostiles'][0]
 add('hostile-'+service['id'],['python3','apoly/checked_source_service_context_429.py','--config',cfg,'execute',service['id'],'--input',ref['path']],'service-hostile',2)
prefix=['python3','campaign-code/theory440/runtime/split_route_v1.py','run','--config',cfg,'--directory','/home/ogi-agent/github/poly_complex-theory439-independent-v2','--']
native=['native','--request','campaign-code/theory439/review-runtime/configured-native-request-v1.json','--given','campaign-code/theory439/review-runtime/configured-native-given-v1.json','--goal','campaign-code/theory439/review-runtime/configured-native-goal-v1.json','--execute','--checker-budget','2','--max-steps','2','--reviewer',f'Theory440-independent-configured-v{version}','--evidence','campaign-code/theory440/review-runtime/initial-review-receipt-v1.json']
add('native-positive',prefix+native,'native-positive')
native[native.index('--given')+1]='campaign-code/theory439/review-runtime/configured-native-hostile-v1.json';add('native-hostile',prefix+native,'native-hostile')
def run(c):
 start=time.time();p=subprocess.run(c['argv'],cwd=ROOT,capture_output=True,timeout=900)
 for channel in ['stdout','stderr']:(OUT/(c['name']+'-'+channel+'.gz')).write_bytes(gzip.compress(getattr(p,channel),mtime=0))
 assert p.returncode==c['expected'],(c['name'],p.returncode,p.stderr[-1500:],p.stdout[-1500:])
 raw=p.stdout if p.stdout else p.stderr;o=json.loads(raw)
 assert type(o.get('automatic_promotions'))is int and o['automatic_promotions']==0
 if 'get' in c['argv']:
  assert o['found'] is True and o['library_records']==4380 and o['record']['id']==c['argv'][-1]
  if c['argv'][-1]in {q['record_id']for q in qual}:
   current=o['record']['current_receiver_qualification'];assert current['inherited_qualification_context'] and current['current_remaining_operand'] and current['current_next_exact_test']
 if o.get('schema')=='ReviewedFrontierInfo-v2':assert o['records']==4380
 if o.get('schema')=='CheckedSourceServiceInvocation-v1':
  assert o['status']==('guard-rejected'if c['expected']==2 else'checked')
  assert o['native_source_port']is False and o['atlas_mutated']is False and o['admitted_service_context']['automatic_promotions']==0
 if o.get('schema')=='Theory440SplitRuntimeResult-v1':
  assert o['review_mode']=='root-admitted' and o['root_admission_pending']is False and o['configuration']==refs[0]
  if c['kind'].startswith('native'):
   r=o['execution']['result']['result']['result']
   if c['kind']=='native-positive':assert r['status']=='constructed' and r['certificate']is not None and r['checker_calls']==2
   else:assert r['status']=='no-certificate' and r['certificate']is None and r['events'][0]['result']['status']=='rejected'
 return dict(case=c['name'],argv=c['argv'],returncode=p.returncode,kind=c['kind'],status='PASS',seconds=time.time()-start,stdout=pin(OUT/(c['name']+'-stdout.gz')),stderr=pin(OUT/(c['name']+'-stderr.gz')))
start=time.time();results=[]
with ThreadPoolExecutor(max_workers=3)as pool:
 pending={pool.submit(run,c):c for c in cases}
 for future in as_completed(pending):
  result=future.result();results.append(result);print('PASS '+result['case'],flush=True)
for ref in refs:assert pin(ROOT/ref['path'])==ref
out=dict(schema='Theory440ConfiguredPublicRuntimeReview-v1',status=f'PASS-ACTUAL-CONFIGURED-V{version}',configuration=refs[0],manual=refs[1],publication_stage=pin(ROOT/'campaign-code/theory440/runtime/publication/publication-stage-v2.json'),new_records=10,qualification_rows=22,total_written_records=4380,total_services=445,new_services=3,native_rules=436,native_interfaces=443,manual_recipes_documented=len(manual),manual_recipes_executed=sum(c['kind']=='manual' for c in cases),omitted_recipe='Unchanged inherited Source combined query already executed publicly under v1; v2 info/reviewed/native/service routes executed anew.'if version==2 else None,results=sorted(results,key=lambda x:x['case']),full_Source_query_executed=version==1,unchanged_Source_input_comparison='All native/backend/source bindings equal exact439v2; v2 also preserves all nondocumentation v1 fields.',aliases_activated_by_review=False,automatic_promotions=0,new_native_ports=0,elapsed_seconds=time.time()-start)
(HERE/f'configured-public-review-v{version}.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'cases':len(results),'receipt':pin(HERE/f'configured-public-review-v{version}.json')}))

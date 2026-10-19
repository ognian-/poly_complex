"""Actual root-admitted public policy route checks; no fixture admissions."""
from pathlib import Path
from copy import deepcopy
import importlib.util,gzip,json,shlex,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;BASE=ROOT/'campaign-code/theory438/policy-migration'
s=importlib.util.spec_from_file_location('actualrootpolicy',BASE/'policy_bound_search_438_v3.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p);m=p.migration_validator()
CONFIG='theory438-search-policy-v1.json';VIEW=ROOT.parent/'poly_complex-theory438-policy-live-v1';config=json.loads((ROOT/CONFIG).read_text());rows=[]
def save_receipt(final=False):
 value=dict(schema='Theory438FinalPolicyNativePublicReview-v1',status='PASS-ADVISORY' if final else 'RUNNING',root_adjudicated=False,automatic_promotions=0,configuration=m.pin(CONFIG),wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),current_policy=m.POLICY,tests=rows,authority='Independent review of actual root-admitted isolated configuration; final mathematical publication/current aliases remain separate')
 (HERE/'final-policy-native-review-v1.json').write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
def record(name,out):
 path=HERE/f'final-policy-{name}-output-v1.json.gz';path.write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));rows.append(dict(name=name,status='PASS',evidence=m.pin(path)));save_receipt();print(name,'PASS',flush=True)
def route(name,args,check,cli=False):
 if cli:
  template=shlex.split(config['policy_bound_native_search']['run']);assert template.pop()=='COMMAND';command=template+args
  proc=subprocess.run(command,cwd=ROOT,text=True,capture_output=True);assert proc.returncode==0,proc.stderr;out=json.loads(proc.stdout);out['tested_documented_cli_argv']=command
 else:out,code=p.run(VIEW,args);assert code==0,out['stderr']
 assert out['review_mode']=='root-admitted' and out['root_admission_pending'] is False
 check(out);record(name,out)
def reject(name,action):
 try:action()
 except (ValueError,TypeError,KeyError,OSError) as exc:rows.append(dict(name=name,status='EXPECTED-REJECTION',reason=str(exc)));save_receipt();return
 raise AssertionError(name+' accepted')
manifest=json.loads((BASE/'preservation-manifest-v2.json').read_text())
for ref in manifest['source_pins']:m.checked(ref)
before=p.verify(VIEW);assert before==json.loads((ROOT/'campaign-code/theory438/root/policy-view-preparation-v1.json').read_text())
router,admissions=p.live_native_binding(CONFIG)
assert 'policy_migration_candidate_only' not in config
binding=config['policy_bound_native_search'];assert(binding['native_rules'],binding['native_interfaces'])==(436,443);assert(binding['inherited_Source_native_rules'],binding['inherited_Source_native_interfaces'])==(427,439)
for key in ['prepare','run']:assert '_v2.py' not in binding[key]
for n,front,key in [(415,router.previous.previous,'recorder415'),(416,router.previous,'continuation416'),(417,router,'current')]:
 given=str(HERE.relative_to(ROOT)/f'input-{n}-given-v1.json');request=str(HERE.relative_to(ROOT)/f'input-{n}-request-v1.json');goal=str(HERE.relative_to(ROOT)/f'input-{n}-goal-v1.json')
 def interface(out):assert [x['name'] for x in out['result']['result']['interfaces']]==[front.INTERFACE]
 route(f'interfaces-{n}',['interfaces','--output-sort',front.OUTPUT,'--given',given],interface)
 args=['native','--given',given,'--request',request,'--goal',goal,'--execute','--checker-budget','2','--max-steps','2','--reviewer','Theory438-independent-actual-root-public-review','--evidence','campaign-code/theory438/review-runtime/independent-review-v3.json']
 def positive(out):
  result=out['result']['result']['result'];assert result['status']=='constructed';assert result['checker_calls']==2
  value=result['certificate']['result']['value']
  if n in [415,416]:assert value['product']=={415:133,416:1357}[n]
  else:assert value['sort']=='OriginalProductPullback417' and value['factor']==1 and len(value['cycle_coefficients'])==352
  assert out['execution_cwd']==str(ROOT);assert out['new_component_uses_historical_policy_view'] is False
 route(f'native-{n}-positive',args,positive,cli=n==415)
 bad=args.copy();bad[bad.index('--given')+1]=str(HERE.relative_to(ROOT)/f'hostile-{n}-boolean-v1.json')
 def hostile(out):assert out['result']['result']['result']['status']=='no-certificate'
 route(f'native-{n}-boolean-hostile',bad,hostile)
 # Full historical contract, including engine digest, remains preserved by validator.
 old=m.historical(n)[1];assert admissions[key]['engine_contract_digest']==old['engine_contract_digest']
 bad_doc=deepcopy(admissions[key]);i=next(i for i,x in enumerate(bad_doc['dependencies']) if x['path']=='AGENTS.md');bad_doc['dependencies'][i]=next(x for x in old['dependencies'] if x['path']=='AGENTS.md')
 reject(f'root-admitted-{n}-old-policy-pin',lambda:m.validate(bad_doc,n))
def info(out):
 assert out['execution_route']=='Source435-combined-current-records-historical-policy-view';last=out['result']['result']['native_principal_product_extension'];assert(last['current_entrypoint_rule_union'],last['current_entrypoint_interface_union'])==(436,443)
route('combined-info',['info'],info)
oldroot=p.ROOT
with tempfile.TemporaryDirectory(prefix='final-policy-refusal-') as temp:
 root=Path(temp);(root/p.SNAPSHOT).parent.mkdir(parents=True);(root/p.SNAPSHOT).write_bytes((ROOT/p.SNAPSHOT).read_bytes())
 for name,data in [('archived-policy',(ROOT/p.SNAPSHOT).read_bytes()),('old415-policy',(BASE/'historical-active-policy-415-417.md').read_bytes()),('changed-live-policy',(ROOT/'AGENTS.md').read_bytes()+b'\nchanged\n')]:
  (root/'AGENTS.md').write_bytes(data)
  try:p.ROOT=root;reject(name,p.policy)
  finally:p.ROOT=oldroot
for ref in manifest['source_pins']:m.checked(ref)
assert p.verify(VIEW)==before
rows.append(dict(name='preservation-and-view-before-after',status='PASS',unchanged_existing_inputs=len(manifest['source_pins']),preparation_helper=m.pin(BASE/'prepare_indexed_view_v1.py')))
save_receipt(True);print('PASS',len(rows),'actual root-admitted route checks',flush=True)

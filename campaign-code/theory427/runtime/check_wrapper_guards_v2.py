"""Isolated synthetic child controls; no mutation of mathematical evidence."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,tempfile,subprocess,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('wrapper427',D/'checked_candidates_v2.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def test(label,out=None,child_action=None,pre_mutation=None,key='test',request=None,accepted=None,expect='reject',exitcode=0,timeout=3,dep_path=None):
 with tempfile.TemporaryDirectory(prefix='t427-wrapper-guard-')as temp:
  root=Path(temp);dependency=root/'data.json';dependency.write_text('{"frozen":1}')
  caller=root/'caller.json';request=request or dict(schema='SyntheticRequest',receiver='synthetic-bounded-receiver');caller.write_bytes(canonical(request))
  lock=root/'dependency-lock.json';child=root/'child.py'
  actions={'dependency':'Path('+repr(str(dependency))+').write_text("changed")','lock':'Path('+repr(str(lock))+').write_text("changed")','caller':'Path('+repr(str(caller))+').write_text("changed")','child-input':'Path(sys.argv[1]).write_text("changed")','self':'Path(__file__).write_text("changed")','timeout':'time.sleep(3)'}
  output=out or dict(schema='SyntheticOutput',status='PASS',automatic_promotions=0,native_composable=False)
  child.write_text('from pathlib import Path\nimport json,sys,time\n'+(actions[child_action]+'\n'if child_action else'')+'print('+repr(json.dumps(output))+')\nraise SystemExit('+str(exitcode)+')\n')
  def pin(p):
   raw=p.read_bytes();return dict(path=str(p.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest())
  deps=[pin(dependency),pin(child)]
  if dep_path:deps[0]['path']=dep_path
  row=dict(child='child.py',environment='python',input_schema='SyntheticRequest',receiver='synthetic-bounded-receiver',child_output_schema='SyntheticOutput',max_input_bytes=20000,child_timeout_seconds=timeout,accepted_child_statuses=accepted or['PASS'],dependencies=deps,scope='Isolated synthetic software control only.')
  lock.write_bytes(canonical(dict(services={key:row})));m.R=root;m.LOCK=lock;m.LOCK_SHA=sha256(lock.read_bytes()).hexdigest()
  if pre_mutation=='dependency':dependency.write_text('changed')
  if pre_mutation=='lock':lock.write_text('changed')
  if pre_mutation=='duplicate':caller.write_text('{"schema":"wrong",'+json.dumps(request)[1:])
  if pre_mutation=='nonfinite':caller.write_text(json.dumps(request)[:-1]+',"bad":NaN}')
  if pre_mutation=='bytecap':caller.write_text(' '*20001)
  try:
   result,code=m.execute('unknown'if pre_mutation=='unknown-service'else key,caller);observed='accept'if code==0 else'refuse';reason=result.get('reason',result['status']);child_preserved=result.get('result')==output
  except subprocess.TimeoutExpired as error:observed='timeout';reason=str(error);child_preserved=False
  except(ValueError,KeyError,TypeError,OSError)as error:observed='reject';reason=str(error);child_preserved=False
  assert observed==expect,(label,observed,reason)
  return dict(control=label,expected=expect,observed=observed,reason=reason,child_output_preserved=child_preserved,passed=True,synthetic=True)
rows=[test('valid-literal-child',expect='accept'),test('refused-exit-zero',out=dict(schema='SyntheticOutput',status='REFUSED',reason='guard',automatic_promotions=0),expect='refuse'),test('changed-child-schema',out=dict(schema='wrong',status='PASS',automatic_promotions=0)),test('native-authority',out=dict(schema='SyntheticOutput',status='PASS',automatic_promotions=0,native_composable=True)),test('native-port-authority',out=dict(schema='SyntheticOutput',status='PASS',automatic_promotions=0,native_source_port=True)),test('promotion-authority',out=dict(schema='SyntheticOutput',status='PASS',automatic_promotions=1)),test('boolean-promotion',out=dict(schema='SyntheticOutput',status='PASS',automatic_promotions=False))]
for mutation in ['dependency','lock','duplicate','nonfinite','bytecap','unknown-service']:rows.append(test('pre-'+mutation,pre_mutation=mutation))
for mutation in ['dependency','lock','caller','child-input','self']:rows.append(test('during-'+mutation,child_action=mutation))
rows.append(test('timeout-bounded',child_action='timeout',timeout=1,expect='timeout'))
rows.append(test('path-escape',dep_path='../outside.json'))
request=dict(schema='SyntheticRequest',receiver='synthetic-bounded-receiver',mode='inverse')
for value in [None,True,0]:
 out=dict(schema='SyntheticOutput',status='UNIQUE-CONDITIONAL-CANDIDATE',automatic_promotions=0,result=dict(existence_certified=value,conditional_statement='Conditional only'))
 rows.append(test('inverse-false-existence-'+repr(value),out=out,key='expanded-c49-observer',request=request,accepted=['UNIQUE-CONDITIONAL-CANDIDATE']))
out=dict(schema='SyntheticOutput',status='CHECKED-CONDITIONAL-COMPOSITION',automatic_promotions=0,existence_certified=False,conditional_statement='Conditional only',generic_composition=False,retained_guards=[])
rows.append(test('lost-composition-guards',out=out,key='c49-conditional-composition',accepted=['CHECKED-CONDITIONAL-COMPOSITION']))
out=dict(schema='SyntheticOutput',status='REFINE',automatic_promotions=0,accepted=None)
rows.append(test('gamma-useful-refine',out=out,key='gamma-prefix-cost',accepted=['PASS','REFINE'],expect='accept'))
out=dict(schema='SyntheticOutput',status='REFINE',automatic_promotions=0,accepted={'bad':True})
rows.append(test('false-gamma-refinement',out=out,key='gamma-prefix-cost',accepted=['PASS','REFINE']))
result=dict(schema='Theory427UnifiedWrapperGuardControls-v2',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),controls=len(rows),passed=len(rows),rows=rows,scope='Synthetic subprocess/schema and before/after mutation controls in temporary roots only. No real repository dependency was mutated; these are software controls, not new mathematical evidence.',automatic_promotions=0)
(D/'wrapper-guard-controls-v2.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='rows'}))

"""Isolated future394 rendering, parent routing and hostile binding checks."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from types import SimpleNamespace
import ast, copy, importlib.util, json, sys
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;E=D.parent.parent;R=E.parents[2]
checks=[]
def require(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):require(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,AssertionError,FileNotFoundError):checks.append(dict(name=name,status='PASS',hostile='REJECTED'));return
 raise ValueError('Hostile accepted: '+name)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,p):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def execute(nodes,env):exec(compile(ast.Module(body=nodes,type_ignores=[]),'<bounded-future-fragment>','exec'),env)
old=load('old_policy_transition',E/'transition_v9.py');new=load('new_policy_transition',E/'transition_v10.py')
protected=[R/'theory393-search-current-v1.json',R/'theory393-search-manual-v1.md',R/'apoly/policy_bound_search.py',R/'planning/after-theory393/scope-v1.json',R/'discovery-frontier/commitments-v1.jsonl']
original=[pin(p)for p in protected]
files=new.engine(394);prior=old.engine(394)
check('All twelve future roles render and parse',len(files)==12 and all(ast.parse(b.decode())for b in files.values()))
changed={'preflight_v3.py','run_publication_v12.py','publish_scoped_math_v8.py','assemble_records_v9.py','finalize_continuity_v5.py'}
for p,b in files.items():
 if Path(p).name not in changed:check('Unchanged future role '+Path(p).name,b==prior[p])
check('Future394 retains ordinary closure4',files['campaign-code/theory394/closure-prep/finish_campaign_v4.py']==prior['campaign-code/theory394/closure-prep/finish_campaign_v4.py'])
# New assembler/finalizer change only the preflight import, preserving current fixes.
for a,b in [('assemble_records_v8.py','assemble_records_v9.py'),('finalize_continuity_v4.py','finalize_continuity_v5.py')]:
 oldsource=(R/'campaign-code/theory393/publication-prep'/a).read_text();check('Only preflight import changes '+b,(D/b).read_text()==oldsource.replace('from preflight_v2 import','from preflight_v3 import'))
current=json.loads((R/'theory393-search-current-v2.json').read_bytes());capture=dict(current_search=pin('theory393-search-current-v2.json'),current_manual=pin('theory393-search-manual-v2.md'),native_rules=427,native_interfaces=439)
pub=files['campaign-code/theory394/publication-prep/publish_scoped_math_v8.py'].decode()
check('Publisher has no hardcoded predecessor393 v1 snapshot','theory393-search-current-v1.json'not in pub and 'theory393-search-manual-v1.md'not in pub)
start=pub.index('policy_route=copy.deepcopy(');end=pub.index("\nassert cfg['runtime_revision']",start);fragment=compile(pub[start:end],'<future-policy-binding>','exec')
def policy_fixture(cfg):
 env=dict(copy=copy,previous_cfg=deepcopy(cfg),cfg=dict(entrypoint=cfg['entrypoint']),capture=capture,pin=pin);exec(fragment,env);return env['cfg']['policy_bound_native_search']
route=policy_fixture(current)
check('Actual393 v2 policy route preserved into394 with current command config',all(route[k]==current['policy_bound_native_search'][k]for k in route if k not in('prepare','run')) and '--config theory394-search-current-v1.json'in route['prepare']and route['run'].startswith('python3 apoly/policy_bound_search_393.py run'))
for name,change in [('stale wrapper hash',lambda q:q['policy_bound_native_search']['implementation'].update(sha256='0'*64)),('stale qualified frontend hash',lambda q:q['policy_bound_native_search']['qualified_entrypoint'].update(sha256='0'*64)),('old unqualified wrapper',lambda q:q['policy_bound_native_search'].update(entrypoint='apoly/policy_bound_search.py')),('current policy mismatch',lambda q:q['policy_bound_native_search']['current_policy'].update(sha256='0'*64)),('native count change',lambda q:q['policy_bound_native_search'].update(native_rules=428))]:
 cfg=deepcopy(current);change(cfg);reject('Publisher rejects '+name,lambda cfg=cfg:policy_fixture(cfg))
preflight=ast.parse(files['campaign-code/theory394/publication-prep/preflight_v3.py'].decode());fn=next(n for n in preflight.body if isinstance(n,ast.FunctionDef)and n.name=='validate')
loops=[n for n in ast.walk(fn)if isinstance(n,ast.For)and isinstance(n.target,ast.Tuple)]
parentloop=next(n for n in loops if [x.id for x in n.target.elts if isinstance(x,ast.Name)]==['alias','parent'])
parentmap={'search-current.json':b'current-config-v2','search-manual.md':b'current-manual-v2',capture['current_search']['path']:b'current-config-v2',capture['current_manual']['path']:b'current-manual-v2'}
execute([parentloop],dict(capture=capture,raw_bytes=lambda p:parentmap[p],require=require));check('Publish preflight accepts captured393 v2 aliases',True)
badmap=dict(parentmap,**{'search-current.json':b'old-config-v1'});reject('Publish preflight rejects stale393 v1 alias',lambda:execute([parentloop],dict(capture=capture,raw_bytes=lambda p:badmap[p],require=require)))
base_loop=next(n for n in loops if [x.id for x in n.target.elts if isinstance(x,ast.Name)]==['key','path'])
paths=eval(compile(ast.Expression(base_loop.iter),'<baseline-routes>','eval'),dict(capture=capture));check('Baseline preflight routes current config/manual via captured paths',dict(paths)['current_search']==capture['current_search']['path']and dict(paths)['current_manual']==capture['current_manual']['path'])
runner=ast.parse(files['campaign-code/theory394/publication-prep/run_publication_v12.py'].decode());act=next(n for n in runner.body if isinstance(n,ast.FunctionDef)and n.name=='activation');nodes=[n for n in act.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id in('capture','aliases')for t in n.targets)];env=dict(load_capture=lambda:capture);execute(nodes,env)
check('Activation exact predecessor routes are393 v2',env['aliases']==[('search-current.json','theory394-search-current-v1.json',capture['current_search']['path']),('search-manual.md','theory394-search-manual-v1.md',capture['current_manual']['path'])])
ali_fn=next(n for n in runner.body if isinstance(n,ast.FunctionDef)and n.name=='activate_aliases');env['io']=SimpleNamespace(require=require,raw_bytes=lambda p:{**parentmap,'theory394-search-current-v1.json':b'new-cfg','theory394-search-manual-v1.md':b'new-manual'}[p]);execute([ali_fn],env);env['activate_aliases'](env['aliases']);check('Activation accepts captured v2 parent',True)
env['io']=SimpleNamespace(require=require,raw_bytes=lambda p:{**parentmap,'search-current.json':b'old-v1','theory394-search-current-v1.json':b'new-cfg','theory394-search-manual-v1.md':b'new-manual'}[p]);reject('Activation rejects stale v1 parent',lambda:env['activate_aliases'](env['aliases']))
preview=next(n for n in ast.parse((E/'transition_v10.py').read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='preview');fields={'historical_predecessor_search_snapshots','current_manual','current_search_configuration'}
nodes=[n for n in preview.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Subscript)and isinstance(t.value,ast.Name)and t.value.id=='scope'and isinstance(t.slice,ast.Constant)and t.slice.value in fields for t in n.targets)]
inherited=json.loads((R/'planning/after-theory393/scope-v1.json').read_bytes());scope=deepcopy(inherited);execute(nodes,dict(scope=scope,c=dict(capture,complete_predecessor_scope=pin('planning/after-theory393/scope-v1.json'))))
check('New394 opening preserves historical393 v1 refs and names captured v2 operational snapshots',scope['historical_predecessor_search_snapshots']['manual']==inherited['current_manual']and scope['historical_predecessor_search_snapshots']['configuration']==inherited['current_search_configuration']and scope['current_manual']==capture['current_manual']and scope['current_search_configuration']==capture['current_search'])
check('New394 opening leaves complete question core and addenda unchanged',scope['questions']==inherited['questions']and scope['question_addenda']==inherited['question_addenda'])
for name in ('pin','read','campaign','predecessor_verifier','state_gate','compact_successor','dynamic_counts'):
 a=next(n for n in ast.parse((E/'transition_v9.py').read_text()).body if isinstance(n,ast.FunctionDef)and n.name==name);b=next(n for n in ast.parse((E/'transition_v10.py').read_text()).body if isinstance(n,ast.FunctionDef)and n.name==name);check('Exact retained transition guard '+name,ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False))
check('Frozen393 v1 evidence and actual ledger untouched',[pin(p)for p in protected]==original)
newpaths=[*sorted(p for p in D.glob('*.py')if p.name not in ('check_v1.py',)),E/'engine-sources-v11.json',E/'transition_v10.py',E/'opening-support/prepare_opening_v5.py']
receipt=dict(schema='Theory393PolicyRouteFutureEngineReview-v1',status='PASS',checks=checks,count=len(checks),implementation=pin(__file__),new_files=[pin(p)for p in newpaths],captured_snapshot_fixture=capture,original_files=original,rendered394=[dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())for p,b in sorted(files.items())],automatic_promotions=0,root_adoption_required=True,publication_executed=False,capture_executed=False,successor_opened=False,limitations=['Actual393 v2 pins are fixtures for future394 rendering; clean predecessor capture must run later after root closure.','Current393 closure uses its separately reviewed closure5 override; future394 uses ordinary closure4 with its initial corrected v1 config.'])
p=D/'review-v1.json';raw=(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode();require(not p.exists()or p.read_bytes()==raw,'Immutable review differs');p.write_bytes(raw);print(json.dumps(dict(status='PASS',checks=len(checks),review=pin(p)),indent=2))

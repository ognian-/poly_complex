"""Bounded actual-packet and hostile adapter checks; no publication/capture."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast, importlib.util, json, sys
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent;E=OUT.parent;R=E.parents[2];P=R/'campaign-code/theory393/publication-prep'
checks=[]
def require(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):require(ok,name);checks.append(dict(name=name,status='PASS'))
def pin(path):
 p=Path(path);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((R/path).read_bytes())
def raw_bytes(path):return (R/path).read_bytes()
def check_refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():require(pin(x['path'])=={k:x[k]for k in ('path','bytes','sha256')},'Changed nested reference')
  for v in x.values():check_refs(v)
 elif isinstance(x,list):
  for v in x:check_refs(v)
def extract(path):
 node=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='qualify_trajectory_display')
 env=dict(require=require,pin=pin,read=read,raw_bytes=raw_bytes,check_refs=check_refs)
 exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),env)
 return env,env['qualify_trajectory_display']
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
protected=[p for d in ('campaign-code/theory393/review-runtime','campaign-code/theory392/review-runtime/trajectory')for p in (R/d).rglob('*')if p.is_file()]
protected+=[P/'assemble_records_v7.py',P/'run_publication_v10.py',P/'finalize_continuity_v4.py',R/'campaign-code/theory393/root/question-addenda-v1.json',E/'transition_v8.py',E/'engine-sources-v9.json',E/'opening-support/prepare_opening_v3.py']
original={str(p.relative_to(R)):pin(p)for p in protected}
env,fn=extract(P/'assemble_records_v8.py');_,oldfn=extract(P/'assemble_records_v7.py')
cases={}
for n in (392,393):
 d=f'campaign-code/theory{n}/review-runtime/trajectory/';qr=pin(d+'publication-qualification-v1.json');q=read(qr['path']);rr=pin(d+'evaluation-v1.json');t=read(rr['path']);before=deepcopy((t,q))
 result=fn(t,rr,q,qr);cases[n]=(t,rr,q,qr)
 check(f'Actual {n} evidence qualifies exact support25/33 Source427/439 router430/440', [result[1][k]for k in ('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')]==[25,33,427,439,430,440])
 check(f'Actual {n} input dictionaries unchanged',(t,q)==before)
 check(f'Actual {n} partial display derives frozen terminal counts',result[0]['useful_partial_constructions']['counts_by_policy']=={k:v['terminal_classes']['useful-partial']for k,v in t['policy_results'].items()})
 if n==392:check('Legacy392 adapter output byte-value compatible',oldfn(t,rr,q,qr)==result)
 else:check('Current393 explanation comes from pinned scope evidence',result[1]['raw_field_qualification']==read(q['scope_qualification']['path'])['current_receiver_scope'])
def hostile(name,change,legacy=False):
 t,rr,q,qr=deepcopy(cases[392 if legacy else 393]);sr=q['scope_qualification'];scope=read(sr['path']);router_path=scope['native_api_review']['path'];router=read(router_path)
 fixture=dict(trajectory=t,raw=rr,qualification=q,qualification_ref=qr,scope=scope,router=router)
 change(fixture)
 oldread=env['read'];env['read']=lambda path:scope if path==sr['path']else router if path==router_path else oldread(path)
 try:
  try:fn(t,rr,q,qr)
  except(ValueError,KeyError,FileNotFoundError):checks.append(dict(name=name,status='PASS',hostile='REJECTED'));return
  raise ValueError('Hostile accepted: '+name)
 finally:env['read']=oldread
hostile('Missing scope native evidence rejected',lambda f:f['scope'].pop('native_api_review'))
hostile('Missing publication runtime count rejected',lambda f:f['qualification'].pop('current_entrypoint_rule_union'))
hostile('Missing scope runtime count rejected',lambda f:f['scope'].pop('local_supporting_engine_rules'))
hostile('Missing router runtime count rejected',lambda f:f['router'].pop('inherited_Source_interfaces'))
hostile('Wrong publication current count rejected',lambda f:f['qualification'].update(current_entrypoint_rule_union=431))
hostile('Wrong scope supporting count rejected',lambda f:f['scope'].update(local_supporting_engine_rules=430))
hostile('Wrong router inherited count rejected',lambda f:f['router'].update(inherited_Source_rules=428))
hostile('Boolean router count rejected',lambda f:f['router'].update(local_supporting_engine_rules=True))
hostile('Raw supporting/dispatcher substitution rejected',lambda f:f['trajectory'].update(native_runtime_union=dict(rules=430,interfaces=440)))
hostile('Raw current count mismatch rejected',lambda f:f['trajectory'].update(current_entrypoint_rule_union=431))
hostile('Raw inherited count mismatch rejected',lambda f:f['trajectory'].update(inherited_Source_rules=426))
hostile('Changed native evidence digest rejected',lambda f:f['scope']['native_api_review'].update(sha256='0'*64))
hostile('Changed qualification digest rejected',lambda f:f['qualification_ref'].update(sha256='0'*64))
hostile('Changed raw evidence digest rejected',lambda f:f['raw'].update(sha256='0'*64))
hostile('Changed scope evidence digest rejected',lambda f:f['qualification']['scope_qualification'].update(sha256='0'*64))
hostile('New shape missing execution link rejected',lambda f:f['scope'].pop('execution'))
hostile('New shape missing display link rejected',lambda f:f['scope'].pop('display'))
hostile('Different execution link rejected',lambda f:f['scope'].update(execution=f['scope']['display']))
hostile('Different display link rejected',lambda f:f['scope'].update(display=f['scope']['execution']))
hostile('Different source field rejected',lambda f:f['scope'].update(affected_field='current_router'))
hostile('Empty scope explanation rejected',lambda f:f['scope'].update(current_receiver_scope=''))
hostile('Native promotion rejected',lambda f:f['router'].update(new_native_rules=1))
hostile('Wrong partial counts rejected',lambda f:f['qualification']['useful_partials_by_policy'].update({'current-whole-json-formula':3}))
hostile('Legacy conflicting router alias rejected',lambda f:f['qualification'].update(current_router_review=f['qualification']['scope_qualification']),legacy=True)
hostile('Legacy conflicting raw original value rejected',lambda f:f['scope'].update(original_value=dict(rules=430,interfaces=440)),legacy=True)
hostile('Legacy blank explicit explanation rejected',lambda f:f['qualification'].update(raw_field_qualification=''),legacy=True)
# No executable changes outside the one display adapter.
a=ast.parse((P/'assemble_records_v7.py').read_text());b=ast.parse((P/'assemble_records_v8.py').read_text())
def stripped(tree):return ast.dump(ast.Module(body=[n for n in tree.body if not(isinstance(n,ast.FunctionDef)and n.name=='qualify_trajectory_display')],type_ignores=[]),include_attributes=False)
check('Assembler changes only trajectory display qualification function',stripped(a)==stripped(b))
old=load('previous_transition',E/'transition_v8.py');new=load('current_transition',E/'transition_v9.py');files=new.engine(394);oldfiles=old.engine(394)
check('Future394 twelve-role render syntax passes',len(files)==12 and all(ast.parse(v.decode())for v in files.values()))
for path,raw in files.items():
 if Path(path).name not in ('run_publication_v11.py','assemble_records_v8.py'):check('Future unchanged engine role '+Path(path).name,raw==oldfiles[path])
check('Future394 runner includes current assembler and collision fix',"'assemble':'assemble_records_v8.py'"in files['campaign-code/theory394/publication-prep/run_publication_v11.py'].decode() and "'continuity':'finalize_continuity_v4.py'"in files['campaign-code/theory394/publication-prep/run_publication_v11.py'].decode())
check('Future394 continuity output collision fix retained','root/question-continuity-addenda-v1.json'in files['campaign-code/theory394/publication-prep/finalize_continuity_v4.py'].decode())
check('Frozen runtime and old engineering evidence unchanged',all(pin(p)==v for p,v in original.items()))
newpaths=[P/'assemble_records_v8.py',P/'run_publication_v11.py',E/'engine-sources-v10.json',E/'transition_v9.py',E/'opening-support/prepare_opening_v4.py']
receipt=dict(schema='Theory393TrajectoryQualificationEngineeringReview-v1',status='PASS',checks=checks,count=len(checks),implementation=pin(__file__),new_files=[pin(p)for p in newpaths],actual_packets=[dict(campaign=n,raw=cases[n][1],qualification=cases[n][3])for n in cases],protected_file_count=len(original),protected_files_digest=sha256(json.dumps(original,sort_keys=True).encode()).hexdigest(),rendered394=[dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())for p,raw in sorted(files.items())],automatic_promotions=0,root_review_required=True,publication_executed=False,successor_opened=False,limitations=['Hostile packet bodies are isolated in-memory fixtures; no evidence file was edited.','Only the qualification function and future engine rendering ran; root must run actual publication dry run and public/closure validation.'])
p=OUT/'review-v1.json';raw=(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode();require(not p.exists()or p.read_bytes()==raw,'Immutable receipt differs');p.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p)),indent=2))

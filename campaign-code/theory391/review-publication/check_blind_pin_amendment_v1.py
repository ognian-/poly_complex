"""Independent contained-reference and final engine-amendment review."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast,importlib.util,json,re,sys,tempfile
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,call):
 try:call()
 except(ValueError,KeyError,FileNotFoundError,IsADirectoryError)as e:
  checks.append(dict(name=name,status='PASS',hostile='REJECTED',reason=re.sub(r'blind-pin-fixture-[A-Za-z0-9_-]+','blind-pin-fixture-<temporary>',str(e))));return
 raise ValueError('Hostile accepted: '+name)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
prepath=OUT/'proposed-publication-v7/preflight_v2.py';source=prepath.read_text();tree=ast.parse(source)
functions=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in('reference_path','check_refs')]
ns=dict(Path=Path,ROOT=ROOT,require=need,pin=lambda p,prefix=None:pin(p),LEDGER='discovery-frontier/commitments-v1.jsonl')
exec(compile(ast.Module(body=functions,type_ignores=[]),str(prepath),'exec'),ns)
blindpath='campaign-code/theory391/blind/advisory-v1.json';blindref=pin(blindpath);blind=json.loads((ROOT/blindpath).read_bytes())
seen=ns['check_refs'](blind,reference_base='campaign-code/theory391/blind')
check('all8 actual blind pins verify using one explicit base',len(seen)==8)
check('exact four local names resolve solely under explicit blind base',all(('campaign-code/theory391/blind/'+name,blind[key]['bytes'],blind[key]['sha256'])in seen for name,key in [('baseline-v1.json','baseline'),('exact-guards-v1.json','exact_guards'),('policy-view-binding-v1.json','policy_view'),('blind-questions-v1.json','question_packet')]))
check('four repository-qualified benchmark paths retain repository meaning',all(any(key[0]==c['baseline_client_spec']['path']for key in seen)for c in blind['clients']))
reject('generic no-base checker does not infer blind directory',lambda:ns['check_refs'](blind))
changed=deepcopy(blind);changed['baseline']['sha256']='0'*64
reject('stale local pin rejected',lambda:ns['check_refs'](changed,reference_base='campaign-code/theory391/blind'))
changed=deepcopy(blind);changed['clients'][0]['baseline_client_spec']['sha256']='0'*64
reject('stale repository-qualified pin still rejected',lambda:ns['check_refs'](changed,reference_base='campaign-code/theory391/blind'))
check('frozen blind artifact bytes unchanged',pin(blindpath)==blindref)
# Temporary independent root for traversal, ambiguity and symlink controls.
with tempfile.TemporaryDirectory(prefix='blind-pin-fixture-',dir=OUT)as temp:
 root=Path(temp);base=root/'declared';base.mkdir();f=base/'local.json';f.write_text('{}\n');b=f.read_bytes();ref=dict(path='local.json',bytes=len(b),sha256=sha256(b).hexdigest())
 def fixture_pin(path,prefix=None):
  p=root/path;raw=p.read_bytes();raw=raw if prefix is None else raw[:prefix];return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
 oldroot=ns['ROOT'];oldpin=ns['pin'];ns['ROOT']=root;ns['pin']=fixture_pin
 check('explicit contained fixture resolves with identical digest',len(ns['check_refs'](ref,reference_base='declared'))==1)
 reject('no fallback to local directory without explicit base',lambda:ns['check_refs'](ref))
 (root/'local.json').write_bytes(b)
 reject('ambiguous same-byte repository-root basename rejected',lambda:ns['check_refs'](ref,reference_base='declared'))
 (root/'local.json').unlink()
 reject('parent traversal in input reference rejected',lambda:ns['check_refs'](dict(ref,path='../local.json'),reference_base='declared'))
 reject('parent traversal in explicit base rejected',lambda:ns['check_refs'](ref,reference_base='../outside'))
 reject('absolute explicit base rejected',lambda:ns['check_refs'](ref,reference_base=str(base)))
 reject('absolute based input path rejected',lambda:ns['check_refs'](dict(ref,path=str(f)),reference_base='declared'))
 f.unlink();f.symlink_to(root/'missing.json')
 reject('local symlink rejected even before following target',lambda:ns['check_refs'](ref,reference_base='declared'))
 f.unlink();f.write_bytes(b);(root/'base-link').symlink_to(base,target_is_directory=True)
 reject('symlink explicit base rejected',lambda:ns['check_refs'](ref,reference_base='base-link'))
 ns['ROOT']=oldroot;ns['pin']=oldpin
check('only blind required-document call supplies explicit reference base',"check_refs(read(path), seen, reference_base=D+'blind' if path==D+'blind/advisory-v1.json' else None)"in source and source.count("reference_base=D+'blind'")==1)
# Consumer changes are imports/selected script paths only, plus previously reviewed changes.
rows=[('publish_scoped_math_v6.py',OUT/'proposed-publication-v6/publish_scoped_math_v5.py'),('assemble_records_v6.py',OUT/'proposed-publication-v5/assemble_records_v5.py'),('finalize_continuity_v2.py',ROOT/'campaign-code/theory391/publication-prep/finalize_continuity_v1.py')]
for name,previous in rows:
 current=OUT/'proposed-publication-v7'/name
 check(name+' changes only preflight import',current.read_text()==previous.read_text().replace('from preflight_v1 import','from preflight_v2 import'))
run=OUT/'proposed-publication-v7/run_publication_v7.py';previous=(OUT/'proposed-publication-v6/run_publication_v6.py').read_text()
expected=previous.replace('from preflight_v1 import','from preflight_v2 import').replace("'publish':'publish_scoped_math_v5.py','assemble':'assemble_records_v5.py'","'publish':'publish_scoped_math_v6.py','assemble':'assemble_records_v6.py'").replace("'continuity':'finalize_continuity_v1.py'","'continuity':'finalize_continuity_v2.py'")
check('runner changes only coherent preflight and stage versions',run.read_text()==expected)
tpath=OUT/'proposed-transition-v5/transition_v5.py';mpath=OUT/'proposed-transition-v5/engine-sources-v6.json'
spec=importlib.util.spec_from_file_location('amended_transition',tpath);engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
manifest=json.loads(mpath.read_bytes());lookup={p.name:p for p in(OUT/'proposed-publication-v7').glob('*.py')};rendered=[]
check('final manifest has12 distinct complete engine roles',len(manifest['sources'])==len({r['destination_role']for r in manifest['sources']})==12 and {r['destination_role']for r in manifest['sources']}==set(engine.ENGINE_FILES))
for campaign in (392,393,394):
 bodies={};files=[]
 for row in manifest['sources']:
  p=ROOT/row['source']['path'];p=p if p.exists()else lookup[p.name];ref=pin(p)
  need((ref['bytes'],ref['sha256'])==(row['source']['bytes'],row['source']['sha256']),'Manifest source digest mismatch')
  original=p.read_text();body=engine.translate(original,campaign,row['source_campaign']);ast.parse(body);bodies[row['destination_role']]=body
  for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',original):need(body.count(runtime)==original.count(runtime),'Historical runtime changed')
  files.append(dict(path=f'campaign-code/theory{campaign}/'+row['destination_role'],bytes=len(body.encode()),sha256=sha256(body.encode()).hexdigest()))
 check(f'{campaign} all staged consumers use new preflight2',all('from preflight_v2 import'in bodies['publication-prep/'+p]for p in ('publish_scoped_math_v6.py','assemble_records_v6.py','finalize_continuity_v2.py','run_publication_v7.py')))
 check(f'{campaign} exact blind path remains caller-scoped',f"D = 'campaign-code/theory{campaign}/'"in bodies['publication-prep/preflight_v2.py'] and "reference_base=D+'blind' if path==D+'blind/advisory-v1.json' else None"in bodies['publication-prep/preflight_v2.py'])
 check(f'{campaign} all documentary labels and qualified trajectory advance',f'Theory{campaign} publishes 'in bodies['publication-prep/publish_scoped_math_v6.py'] and f'evidence/Theory{campaign}-work-'in bodies['publication-prep/assemble_records_v6.py'] and 'qualified_runtime_scope=qualified_runtime'in bodies['publication-prep/assemble_records_v6.py'])
 check(f'{campaign} zero-promotion closure and source-growth logic retained','eligible_for_tool_goal_completion=False'in bodies['closure-prep/finish_campaign_v4.py'] and 'def source_growth_contract'in bodies['closure-prep/finish_campaign_v4.py'])
 rendered.append(dict(campaign=campaign,files=files))
proposals=[dict(source=pin(p),destination='campaign-code/theory391/publication-prep/'+p.name)for p in sorted((OUT/'proposed-publication-v7').glob('*.py'))]+[dict(source=pin(tpath),destination='campaign-code/theory390-394/engineering/transition_v5.py'),dict(source=pin(mpath),destination='campaign-code/theory390-394/engineering/engine-sources-v6.json')]
report=dict(schema='Theory391BlindPinPublicationAmendmentReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,count=len(checks),checks=checks,proposals=proposals,implementation=pin(__file__),frozen_blind_advisory=blindref,previous_trajectory_display_review=pin(OUT/'publication-v5-proposal-review-v1.json'),previous_fstring_review=pin(OUT/'transition-v3-proposal-review-v1.json'),rendered=rendered,authority_writes=0,real_successor_opened=False,limitations=['Only the caller reading the blind advisory supplies reference_base. All generic repository pin checking retains its original semantics.','The four basename pins are qualified without editing frozen evidence; no basename fallback, root alias or ambiguous alternate file is accepted.','Root must install these seven exact files and run the full actual publication plan.'])
b=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();p=OUT/'blind-pin-amendment-review-v1.json';need(not p.exists()or p.read_bytes()==b,'Immutable review differs');p.write_bytes(b)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p),proposals=proposals),indent=2))

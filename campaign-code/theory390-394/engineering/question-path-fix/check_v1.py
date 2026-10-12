"""Read-only current/future output-route checks; no publication or capture."""
from pathlib import Path
from hashlib import sha256
from contextlib import contextmanager
from copy import deepcopy
import ast, importlib.util, json, sys
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent; ENG=OUT.parent; ROOT=ENG.parents[2]
PUB=ROOT/'campaign-code/theory393/publication-prep'
checks=[]
def check(name,condition):
 if not condition: raise ValueError(name)
 checks.append(dict(name=name,status='PASS'))
def pin(path):
 p=Path(path);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
@contextmanager
def patched(obj,**changes):
 old={k:getattr(obj,k)for k in changes}
 try:
  for k,v in changes.items():setattr(obj,k,v)
  yield
 finally:
  for k,v in old.items():setattr(obj,k,v)
def reject(name,fn):
 try:fn()
 except (ValueError,KeyError,FileNotFoundError):checks.append(dict(name=name,status='PASS',hostile='REJECTED'));return
 raise ValueError('Accepted hostile: '+name)
old=load('old_transition',ENG/'transition_v7.py');new=load('new_transition',ENG/'transition_v8.py')
protected=[PUB/'finalize_continuity_v3.py',PUB/'run_publication_v9.py',ROOT/'campaign-code/theory393/root/question-addenda-v1.json',ENG/'engine-sources-v8.json',ENG/'transition_v7.py',ENG/'opening-support/prepare_opening_v2.py']
protected += [p for d in ('captures-v7/theory393','staging-v7/theory393') for p in (ENG/d).rglob('*') if p.is_file()]
before=[pin(p)for p in protected]
f3=(PUB/'finalize_continuity_v3.py').read_text();f4=(PUB/'finalize_continuity_v4.py').read_text()
check('Current finalizer changes only the colliding output path',f4==f3.replace('root/question-addenda-v1.json','root/question-continuity-addenda-v1.json') and f3.count('root/question-addenda-v1.json')==1)
r9=(PUB/'run_publication_v9.py').read_text();r10=(PUB/'run_publication_v10.py').read_text()
check('Current runner changes only finalizer version',r10==r9.replace('finalize_continuity_v3.py','finalize_continuity_v4.py'))
expected=(ENG/'transition_v7.py').read_text()
for a,b in [('run_publication_v9.py','run_publication_v10.py'),('finalize_continuity_v3.py','finalize_continuity_v4.py'),('source_campaign in(390,391,392)','source_campaign in(390,391,392,393)'),('engine-sources-v8.json','engine-sources-v9.json'),('staging-v7/','staging-v8/'),('captures-v7/','captures-v8/')]:expected=expected.replace(a,b)
check('Transition changes only two roles source-base support and versioned inventory/staging',expected==(ENG/'transition_v8.py').read_text())
h2=(ENG/'opening-support/prepare_opening_v2.py').read_text();h3=(ENG/'opening-support/prepare_opening_v3.py').read_text()
for a,b in [('transition_v7','transition_v8'),('captures-v7/','captures-v8/'),('previews-v2/','previews-v3/')]:h2=h2.replace(a,b)
check('Opening helper changes only versioned transition/capture/preview routes',h2==h3)
m8=json.loads((ENG/'engine-sources-v8.json').read_bytes());m9=json.loads((ENG/'engine-sources-v9.json').read_bytes());changed={'run_publication_v10.py','finalize_continuity_v4.py'}
for a,b in zip(m8['sources'],m9['sources']):
 if Path(b['destination_role']).name in changed:check('Pinned current source '+b['destination_role'],b['source_campaign']==393 and b['source']==pin(ROOT/'campaign-code/theory393'/b['destination_role']))
 else:check('Unrelated source unchanged '+b['destination_role'],a==b)
rendered=[]
for n in (393,394):
 oldfiles=old.engine(n);files=new.engine(n)
 check(f'{n} complete twelve-role engine syntax',len(files)==12 and all(ast.parse(b.decode())for b in files.values()))
 for p,b in files.items():
  if Path(p).name not in changed:check(f'{n} unchanged role '+Path(p).name,b==oldfiles[p])
 finalizer=files[f'campaign-code/theory{n}/publication-prep/finalize_continuity_v4.py'].decode()
 runner=files[f'campaign-code/theory{n}/publication-prep/run_publication_v10.py'].decode()
 # Extract only the immutable output route; never run the finalizer.
 tree=ast.parse(finalizer);assign=[x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='addon' for t in x.targets)]
 check(f'{n} finalizer routes continuity annotations to distinct immutable path',len(assign)==1 and ast.literal_eval(assign[0].value.args[0])==f'campaign-code/theory{n}/root/question-continuity-addenda-v1.json')
 check(f'{n} runner invokes finalizer v4',"'continuity':'finalize_continuity_v4.py'"in runner)
 check(f'{n} current marker and historical runtime retained',f'root_theory{n}_result' in finalizer and 'apoly/current_atlas_search_389.py' in new.translate("p='apoly/current_atlas_search_389.py'\n",n,393))
 rendered.append(dict(campaign=n,files=[dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())for p,b in sorted(files.items())]))
realread=new.read
for name,mutate in [('stale source pin',lambda m:m['sources'][7]['source'].update(sha256='0'*64)),('duplicate engine role',lambda m:m['sources'][8].update(destination_role=m['sources'][7]['destination_role']))]:
 bad=deepcopy(m9);mutate(bad)
 with patched(new,read=lambda p,bad=bad:bad if isinstance(p,str)and p.endswith('engine-sources-v9.json')else realread(p)):reject(name,lambda:new.engine(394))
for base in (True,389,394):reject('unsupported source base '+repr(base),lambda base=base:new.translate('x=393',394,base))
old_ast={n.name:n for n in ast.parse((ENG/'transition_v7.py').read_text()).body if isinstance(n,ast.FunctionDef)};new_ast={n.name:n for n in ast.parse((ENG/'transition_v8.py').read_text()).body if isinstance(n,ast.FunctionDef)}
for name in ('pin','read','campaign','predecessor_verifier','state_gate','compact_successor','dynamic_counts'):check('Unchanged authority/provenance guard '+name,ast.dump(old_ast[name],include_attributes=False)==ast.dump(new_ast[name],include_attributes=False))
check('Protected scripts source23 diagnostic and opening evidence unchanged',[pin(p)for p in protected]==before)
files=[PUB/'finalize_continuity_v4.py',PUB/'run_publication_v10.py',ENG/'engine-sources-v9.json',ENG/'transition_v8.py',ENG/'opening-support/prepare_opening_v3.py']
receipt=dict(schema='Theory393QuestionPathEngineeringCheck-v1',status='PASS',checks=checks,count=len(checks),implementation=pin(__file__),new_files=[pin(p)for p in files],protected_files=before,rendered=rendered,automatic_promotions=0,publication_executed=False,successor_opened=False,root_review_required=True,dependencies='No existing root mathematical or service admission pin changes. Current publication uses runner v10. Future capture/preview uses transition v8 and helper v3 with inventory v9.',limitations=['This is bounded serialization/routing verification, not an actual publication dry run or mathematical admission.','Root must run the current publication and current public/continuity checks before campaign closure.'])
p=OUT/'check-v1.json';raw=(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode();check('Receipt destination fresh or identical',not p.exists()or p.read_bytes()==raw);p.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p)),indent=2))

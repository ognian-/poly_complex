"""Bounded future blind-routing engine review; no capture or activation."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from contextlib import contextmanager
import ast,importlib.util,json,sys
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent;ENG=OUT.parent;ROOT=OUT.parents[3]
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok,detail=None):need(ok,name);checks.append(dict(name=name,status='PASS',**({}if detail is None else dict(detail=detail))))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,FileNotFoundError):checks.append(dict(name=name,status='PASS',hostile='REJECTED'));return
 raise ValueError('Hostile accepted: '+name)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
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
old=load('blind_route_previous_transition',ENG/'transition_v6.py');new=load('blind_route_future_transition',OUT/'transition_v7.py');new.ROOT=ROOT;new.OUT=OUT
oldmanifest=json.loads((ENG/'engine-sources-v7.json').read_bytes());manifest=json.loads((OUT/'engine-sources-v8.json').read_bytes())
# Snapshot actual captured/staged/current opening392 bytes. No step below writes there.
paths=[]
for directory in(ENG/'captures-v6/theory392',ENG/'staging-v6/theory392'):
 paths.extend(p for p in directory.rglob('*')if p.is_file())
paths.extend(ROOT/p for p in('campaign-code/theory392/prep/predecessor-capture-v1.json','campaign-code/theory392/execution-scope-v1.json','theory392-baseline.json','campaign-code/theory392/root/blind-adjudication-v1.json','campaign-code/theory392/blind-strict/packet-v1.json'))
originals={str(p.relative_to(ROOT)):pin(p)for p in paths}
expected=(ENG/'transition_v6.py').read_text()
for a,b in [('run_publication_v8.py','run_publication_v9.py'),('publish_scoped_math_v6.py','publish_scoped_math_v7.py'),('assemble_records_v6.py','assemble_records_v7.py'),('source_campaign in(390,391)','source_campaign in(390,391,392)'),('engine-sources-v7.json','engine-sources-v8.json'),('staging-v6/','staging-v7/'),('captures-v6/','captures-v7/')]:expected=expected.replace(a,b)
check('transition changes only three roles explicit392 source support and new staging/inventory versions',(OUT/'transition_v7.py').read_text()==expected)
changed={'run_publication_v9.py','publish_scoped_math_v7.py','assemble_records_v7.py'}
for before,after in zip(oldmanifest['sources'],manifest['sources']):
 if after['destination_role'].rsplit('/',1)[1]in changed:
  check('exact pinned392 source provenance '+after['destination_role'],after['source_campaign']==392 and after['source']['path']=='campaign-code/theory392/'+after['destination_role']and pin(after['source']['path'])==after['source'])
 else:need(after==before,'Unrelated source row changed')
check('all nine unrelated engine source rows preserved byte-for-byte',sum(row['source_campaign']==392 for row in manifest['sources'])==3 and len(manifest['sources'])==12)
# Metadata guard history remains literally the same Python AST.
a={n.name:n for n in ast.parse((ENG/'transition_v6.py').read_text()).body if isinstance(n,ast.FunctionDef)};b={n.name:n for n in ast.parse((OUT/'transition_v7.py').read_text()).body if isinstance(n,ast.FunctionDef)}
for name in('pin','read','campaign','predecessor_verifier','state_gate','compact_successor','dynamic_counts'):
 check('unchanged provenance/capture guard '+name,ast.dump(a[name],include_attributes=False)==ast.dump(b[name],include_attributes=False))
rendered=[]
for campaign in(393,394):
 files=new.engine(campaign);oldfiles=old.engine(campaign)
 check(f'{campaign} all12 roles render and parse',len(files)==12 and all(ast.parse(v.decode())for v in files.values()))
 for path,raw in files.items():
  name=Path(path).name
  if name not in changed:need(raw==oldfiles[path],'Unrelated rendered bytes changed')
 check(f'{campaign} nine retained roles render exact old bytes',True)
 pub=files[f'campaign-code/theory{campaign}/publication-prep/publish_scoped_math_v7.py'].decode();asm=files[f'campaign-code/theory{campaign}/publication-prep/assemble_records_v7.py'].decode();run=files[f'campaign-code/theory{campaign}/publication-prep/run_publication_v9.py'].decode()
 def expression(source):
  found=[n.value for n in ast.walk(ast.parse(source))if isinstance(n,ast.keyword)and n.arg=='blind'];need(len(found)==1,'Blind expression count differs');return compile(ast.Expression(found[0]),'<future-blind-route>','eval')
 ref=dict(path=f'campaign-code/theory{campaign}/blind-strict/packet-v1.json',bytes=123,sha256='a'*64)
 def read(path):need(path==f'campaign-code/theory{campaign}/root/blind-adjudication-v1.json','Wrong campaign root adjudication');return dict(advisory=ref)
 env=dict(read=read,D=f'campaign-code/theory{campaign}/')
 check(f'{campaign} publisher routes arbitrary root-pinned strict packet path',eval(expression(pub),env)==ref['path'])
 check(f'{campaign} halo retains exact full root-pinned strict packet',eval(expression(asm),env)==ref)
 check(f'{campaign} runner uses publisher7 assembler7 and unchanged finalizer3',"'publish':'publish_scoped_math_v7.py','assemble':'assemble_records_v7.py'"in run and "'continuity':'finalize_continuity_v3.py'"in run)
 check(f'{campaign} documentary strings NAME keys and raw runtime identity remain correct',f'Theory{campaign} publishes 'in pub and f'evidence/Theory{campaign}-work-'in asm and f'root_theory{campaign}_result'in files[f'campaign-code/theory{campaign}/publication-prep/finalize_continuity_v3.py'].decode() and 'apoly/current_atlas_search_389.py'in new.translate("p='apoly/current_atlas_search_389.py'\n",campaign,392))
 rendered.append(dict(campaign=campaign,files=[dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())for p,raw in sorted(files.items())]))
# Adversarial source inventory changes must fail before any staged output.
realread=new.read
for name,mut in [('stale392 source digest',lambda m:m['sources'][7]['source'].update(sha256='0'*64)),('wrong392 source path',lambda m:m['sources'][7]['source'].update(path='../outside.py')),('duplicate role',lambda m:m['sources'][8].update(destination_role=m['sources'][7]['destination_role']))]:
 hostile=deepcopy(manifest);mut(hostile)
 with patched(new,read=lambda p,h=hostile:h if isinstance(p,str)and p.endswith('engine-sources-v8.json')else realread(p)):
  reject(name,lambda:new.engine(393))
for base in(True,389,393):reject('unsupported source base '+repr(base),lambda base=base:new.translate('x=392',393,base))
# Pinned actual391 verifier is still selected from closure validation, no hardcoded v3.
pointer=json.loads((ENG/'captures-v6/theory392/predecessor-pointer-v1.json').read_bytes())
check('actual pinned predecessor391 selects closurev4',new.predecessor_verifier(392,pointer)=='campaign-code/theory391/closure-prep/finish_campaign_v4.py')
good=dict(status='PASS',campaign=392,successor_campaign=393,clean_tree=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,automatic_promotions=0)
closed=dict(active_campaign=392,active_campaign_status='actual-clean-closed',next_campaign_opened=False,pending_discussion_supplements=[],goal_complete=False,enclosing_goal_still_active=True)
new.state_gate(393,good,closed);check('synthetic clean pushed predecessor guard accepted',True)
for name,key,value in [('dirty predecessor','clean_tree',False),('unpushed predecessor','remote_head','b'*40),('unverified documentary receipt','documentary_receipt_committed',False)]:reject(name,lambda key=key,value=value:new.state_gate(393,dict(good,**{key:value}),closed))
reject('active392 cannot be treated as actually closed',lambda:new.state_gate(393,good,dict(closed,active_campaign_status='active')))
writes=[]
with patched(new,git=lambda *a:' M changed'if a==('status','--porcelain')else'unknown',store=lambda *a:writes.append(a)):
 reject('capture stops on dirty state before a write',lambda:new.capture(393))
check('failed dirty capture has zero writes',writes==[])
check('all captured/staged/current392 opening and strict packet bytes retained',all(pin(path)==ref for path,ref in originals.items()),dict(files=len(originals)))
proposals=[dict(source=pin(OUT/'transition_v7.py'),destination='campaign-code/theory390-394/engineering/transition_v7.py'),dict(source=pin(OUT/'engine-sources-v8.json'),destination='campaign-code/theory390-394/engineering/engine-sources-v8.json')]
report=dict(schema='Theory392BlindRouteSuccessorEngineeringReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,authority_writes=0,real_capture_or_successor_opened=False,checks=checks,count=len(checks),implementation=pin(__file__),proposals=proposals,previous_transition=pin(ENG/'transition_v6.py'),previous_manifest=pin(ENG/'engine-sources-v7.json'),current_routing_review=pin('campaign-code/theory392/publication-prep/blind-route-review/review-v1.json'),current392_evidence_unchanged=list(originals.values()),rendered=rendered,limitations=['Only future393/394 engine bytes were rendered; no actual capture, preview, opening, alias change or goal mutation occurred.','Clean/pushed capture predicates were tested with explicit hostile/synthetic states; current392 is not asserted closed.','Root must install the two exact reviewed proposals after current392 opening.'])
raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();p=OUT/'review-v1.json';need(not p.exists()or p.read_bytes()==raw,'Immutable review differs');p.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p),proposals=proposals),indent=2))

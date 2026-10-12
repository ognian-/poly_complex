"""Independent bounded transition review. No real capture or authority mutation.

Uses the frozen actual Theory390 predecessor packet for a simulated capture
ordering test; it does not certify that the current Theory391 tree is clean.
"""
from pathlib import Path
from hashlib import sha256
from contextlib import contextmanager
from copy import deepcopy
import ast, importlib.util, json, re, sys, tempfile, types
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
ENG=ROOT/'campaign-code/theory390-394/engineering'
checks=[]
def need(ok,why):
    if not ok: raise ValueError(why)
def check(name,ok,detail=None):
    need(ok,name)
    checks.append(dict(name=name,status='PASS',**({} if detail is None else dict(detail=detail))))
def reject(name,call,exceptions=(ValueError,KeyError,FileNotFoundError)):
    try: call()
    except exceptions as exc:
        checks.append(dict(name=name,status='PASS',hostile='REJECTED',reason=re.sub(r'transition-audit-[A-Za-z0-9_-]+','transition-audit-<temporary>',str(exc)))); return
    raise ValueError('Hostile accepted: '+name)
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def jsonread(path):return json.loads((ROOT/path).read_bytes())
@contextmanager
def patched(obj,**changes):
    old={key:getattr(obj,key) for key in changes}
    try:
        for key,value in changes.items():setattr(obj,key,value)
        yield
    finally:
        for key,value in old.items():setattr(obj,key,value)
t1=load('audited_transition_v1',ENG/'transition_v1.py')
t2=load('audited_transition_v2',ENG/'transition_v2.py')
manifest=jsonread(str((ENG/'engine-sources-v3.json').relative_to(ROOT)))
check('exact mixed-base source inventory has 11 publication roles and one v4 closure',len(manifest['sources'])==12 and sum(r['source_campaign']==390 for r in manifest['sources'])==11 and sum(r['source_campaign']==391 for r in manifest['sources'])==1)
for row in manifest['sources']:
    role=row['destination_role'];base=391 if role.startswith('closure-') else 390
    check('source base agrees with literal path: '+role,row['source_campaign']==base and row['source']['path']==f'campaign-code/theory{base}/'+role and pin(row['source']['path'])==row['source'])
old_opening_paths=[p for p in ENG.rglob('*') if p.is_file() and ('/staging/theory391/' in str(p) or '/captures/theory391/' in str(p))]
old_opening_before={str(p.relative_to(ROOT)):pin(p) for p in old_opening_paths}
rendered=[]
for campaign in (392,393,394):
    new=t2.engine(campaign);old=t1.engine(campaign)
    check(f'all {campaign} engine roles render and parse',len(new)==12 and all(ast.parse(raw.decode()) for raw in new.values()))
    pubs=[k for k in new if '/publication-prep/' in k]
    check(f'all 11 {campaign} publication bytes match old renderer',len(pubs)==11 and all(new[k]==old[k] for k in pubs))
    closure=new[f'campaign-code/theory{campaign}/closure-prep/finish_campaign_v4.py'].decode()
    source=(ROOT/'campaign-code/theory391/closure-prep/finish_campaign_v4.py').read_text()
    expected=t2.translate(source,campaign,391)
    check(f'{campaign} closure uses explicit Theory391 source base',closure==expected and f'C={campaign};NEXT={campaign+1}' in closure)
    check(f'{campaign} source-growth path advances',f"path='campaign-code/theory{campaign}/root/source-growth-admission-v1.json'" in closure)
    check(f'{campaign} clean inventory implementation retained',"artifact_sizes(read(BASELINE)['repository_commit'],clean=True)" in closure and "['git','diff-tree','--no-commit-id','--no-renames','--name-only','-r','-z',base,head]" in closure)
    check(f'{campaign} cannot complete enclosing goal','eligible_for_tool_goal_completion=False' in closure and 'goal_complete=False' in closure)
    rendered.append(dict(campaign=campaign,files=[dict(path=k,bytes=len(v),sha256=sha256(v).hexdigest()) for k,v in sorted(new.items())]))
for base in (390,391):
    sample=f"C={base};NEXT={base+1};PREVIOUS={base-1}\np='apoly/current_atlas_search_389.py'\nq='theory{base-1} theory{base} theory{base+1} t{base}-example theory{base}0'\n"
    actual=t2.translate(sample,394,base)
    check(f'simultaneous non-cascading token substitution from {base}',"C=394;NEXT=395;PREVIOUS=393" in actual and f"theory393 theory394 theory395 t394-example theory{base}0" in actual)
    check(f'historical runtime identity retained from {base}',"apoly/current_atlas_search_389.py" in actual)
for bad in (389,392,True,'391'):reject('unsupported source base '+repr(bad),lambda bad=bad:t2.translate('C=391',392,bad))
for bad in (390,395,True):reject('campaign boundary '+repr(bad),lambda bad=bad:t2.engine(bad))
# Rendering should reject malformed inventories before any staging action.
realread=t2.read
for name,change in [
    ('changed source digest',lambda d:d['sources'][0]['source'].update(sha256='0'*64)),
    ('changed source byte length',lambda d:d['sources'][0]['source'].update(bytes=1)),
    ('unknown destination role',lambda d:d['sources'][0].update(destination_role='../../outside.py')),
    ('duplicate destination role',lambda d:d['sources'][1].update(destination_role=d['sources'][0]['destination_role'])),
    ('missing destination role',lambda d:d['sources'].pop()),
    ('escaped source path',lambda d:d['sources'][0]['source'].update(path='../outside.py'))]:
    hostile=deepcopy(manifest);change(hostile)
    with patched(t2,read=lambda arg,h=hostile:h if isinstance(arg,str) and arg.endswith('engine-sources-v3.json') else realread(arg)):
        reject(name,lambda:t2.engine(392))
# Check actual evidence-selected predecessor implementation, without invoking it.
oldpointer=jsonread('campaign-code/theory390-394/engineering/captures/theory391/predecessor-pointer-v1.json')
check('frozen actual Theory390 closure selects pinned v3 verifier',t2.predecessor_verifier(391,oldpointer)=='campaign-code/theory390/closure-prep/finish_campaign_v3.py')
with tempfile.TemporaryDirectory(prefix='transition-audit-',dir=OUT) as temp:
    temp=Path(temp)
    def fixture(name,value):
        path=temp/name;path.write_text(json.dumps(value));return pin(path)
    realv4=pin('campaign-code/theory391/closure-prep/finish_campaign_v4.py')
    validation=fixture('validation.json',dict(closure_implementation=realv4))
    receipt=fixture('receipt.json',dict(validation=validation))
    check('Theory391 receipt selects pinned v4 verifier',t2.predecessor_verifier(392,dict(actual_clean_closure=receipt))==realv4['path'])
    altered=deepcopy(receipt);altered['sha256']='0'*64
    reject('changed actual closure receipt pin',lambda:t2.predecessor_verifier(392,dict(actual_clean_closure=altered)))
    badvalidation=fixture('bad-validation.json',dict(closure_implementation=dict(realv4,sha256='0'*64)))
    badreceipt=fixture('bad-receipt.json',dict(validation=badvalidation))
    reject('changed selected verifier pin',lambda:t2.predecessor_verifier(392,dict(actual_clean_closure=badreceipt)))
    reject('verifier from wrong predecessor campaign',lambda:t2.predecessor_verifier(393,dict(actual_clean_closure=receipt)))
    invalid=fixture('valid-pinned-non-verifier.json',dict(closure_implementation=pin('campaign-code/theory390-394/engineering/transition_v2.py')))
    wrong=fixture('wrong-path-receipt.json',dict(validation=invalid))
    reject('contained but wrong verifier path',lambda:t2.predecessor_verifier(392,dict(actual_clean_closure=wrong)))
    link=temp/'symlink.json';link.symlink_to(temp/'validation.json')
    reject('symlink evidence path',lambda:t2.pin(link))
# Enclosing-goal and actual-clean predicates.
state=jsonread('campaign-code/theory390-394/engineering/captures/theory391/predecessor-final-verification-v1.json')
t2.state_gate(391,state,oldpointer);check('frozen actual-clean state accepted',True)
for name,key,value in [('dirty predecessor','clean_tree',False),('unpushed predecessor','remote_head','0'*40),('wrong predecessor campaign','campaign',389),('missing clean receipt','actual_clean_receipt_verified',False),('missing documentary commit','documentary_receipt_committed',False),('unverified full successor','complete_successor_verified',False),('promoted claim','automatic_promotions',1)]:
    reject(name,lambda key=key,value=value:t2.state_gate(391,dict(state,**{key:value}),oldpointer))
for name,key,value in [('opened successor','next_campaign_opened',True),('unresolved discussion','pending_discussion_supplements',['x']),('premature goal completion','goal_complete',True),('wrong closure phase','active_campaign_status','active')]:
    reject(name,lambda key=key,value=value:t2.state_gate(391,state,dict(oldpointer,**{key:value})))
# Capture ordering. All subprocess/state responses here are explicitly synthetic.
class FirstWrite(Exception):pass
calls=[]
realengine=t2.engine
realpredecessor=t2.predecessor_verifier

def fake_git(*args):
    calls.append(['git',*args])
    if args==('status','--porcelain'):return ''
    if args==('rev-parse','HEAD'):return state['head']
    raise ValueError('Unexpected simulated git invocation')
def fake_run(*args,**kwargs):
    calls.append(['verifier',*args[0]])
    need(args[0]==[sys.executable,'campaign-code/theory390/closure-prep/finish_campaign_v3.py','verify-final'],'Wrong pinned verifier invocation')
    return types.SimpleNamespace(stdout=json.dumps(state))
def fake_read(arg):return oldpointer if arg=='research-frontier-current.json' else realread(arg)
def fake_store(*args):calls.append(['first-write',args[0]]);raise FirstWrite()
# Alias bytes and ledger may have advanced by the time this check is repeated.
# Capture's final ordering is audited with actual frozen predecessor inputs and
# temporary hooks only for live alias reads/pins; no repository files are changed.
with patched(t2,git=fake_git,read=fake_read,store=fake_store),patched(t2.subprocess,run=fake_run):
    try:t2.capture(391)
    except FirstWrite:pass
    except ValueError as exc:
        # A legitimate changed live alias/ledger should reject before any write.
        need(not any(c[0]=='first-write' for c in calls),'Unexpected earlier write')
        check('capture rejects changed current state before writes',True,str(exc))
    check('capture invokes pinned final verifier before any possible write',any(c[0]=='verifier' for c in calls) and (not any(c[0]=='first-write' for c in calls) or next(i for i,c in enumerate(calls) if c[0]=='verifier')<next(i for i,c in enumerate(calls) if c[0]=='first-write')))
for name,git_status,verifier_result in [('dirty capture',' M x',state),('unpushed capture','',dict(state,remote_head='0'*40))]:
    calls=[]
    with patched(t2,git=lambda *args,status=git_status:status if args==('status','--porcelain') else state['head'],read=fake_read,store=fake_store),patched(t2.subprocess,run=lambda *a, s=verifier_result,**kw:types.SimpleNamespace(stdout=json.dumps(s))):
        reject(name,lambda:t2.capture(391));check(name+' writes nothing',calls==[])
# Preserve exact opening objects and historical references (no JSON translation).
previous=dict(question_storage='pinned-complete-records-with-exact-core-projection',questions=[dict(commitment_id='p',question='theory390 literal historical text',completion_test='whole')],inherited_complete_scope={'path':'original','sha256':'literal'},question_addenda=[{'path':'earlier','sha256':'literal'}],complete_inputs={'portfolio':'old'},complete_current_inputs={'root_input_versions':'roles391','portfolio':'portfolio391'},successor_campaign=392,successor_opened=False)
request=dict(goal={'path':'same-goal'},mathematical_scope={'path':'new-scope'},assignments={'lane':'full'},routing='root')
current=dict(portfolio='portfolio391',current_root_roles='roles391')
before=t2.encode(previous);result=t2.compact_successor(previous,392,request,current,dict(path='scope391',sha256='literal'))
check('literal old question and addendum objects preserved without rewriting',t2.encode(previous)==before and result['questions'] is previous['questions'] and result['question_addenda']==previous['question_addenda'] and 'theory390' in result['questions'][0]['question'])
check('current full role and portfolio retained while previous full input remains pinned',result['complete_inputs']==current and result['complete_current_inputs']==previous['complete_current_inputs'] and result['historical_predecessor_complete_inputs']['json_pointer']=='/complete_inputs')
reject('stale inherited portfolio',lambda:t2.compact_successor(previous,392,request,dict(current,portfolio='old'),{}))
reject('stale root roles',lambda:t2.compact_successor(previous,392,request,dict(current,current_root_roles='old'),{}))
check('historical opening/staging bytes remain exact',all(pin(path)==p for path,p in old_opening_before.items()),dict(files=len(old_opening_before)))
# Pure source-growth contract from the exact reviewed closure implementation.
closure_path=ROOT/'campaign-code/theory391/closure-prep/finish_campaign_v4.py'
parsed=ast.parse(closure_path.read_text());wanted={'need','zero','source_growth_contract'}
ns={};exec(compile(ast.Module(body=[x for x in parsed.body if isinstance(x,ast.FunctionDef) and x.name in wanted],type_ignores=[]),str(closure_path),'exec'),ns)
contract=ns['source_growth_contract']
old=dict(source_actions=[dict(id='literal',text='exact')],additional_source_followups=[dict(id='retained',text='exact')])
new=deepcopy(old);new['additional_source_followups'].append(dict(id='qprocess',text='new source'))
oldref=dict(path='old',bytes=1,sha256='a'*64);newref=dict(path='new',bytes=2,sha256='b'*64)
admission=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldref,new_sources=newref,accepted=[dict(id='qprocess',record_id='r70',successor_test_id='t70',evidence=[dict(path='proof',bytes=3,sha256='c'*64)])])
tests=[dict(id='t70',consumes_record_ids=['r70'])]
check('source growth allows retained exact prefix plus admitted new consumer',contract(old,new,admission,oldref,newref,['r70'],tests)==admission['accepted'])
for name,mut in [('changed literal action',lambda x:x['source_actions'][0].update(text='changed')),('changed supplemental prefix',lambda x:x['additional_source_followups'][0].update(text='changed')),('duplicate new source identity',lambda x:x['additional_source_followups'].append(x['additional_source_followups'][-1]))]:
    changed=deepcopy(new);mut(changed);reject(name,lambda changed=changed:contract(old,changed,admission,oldref,newref,['r70'],tests))
reject('source growth without root adjudication',lambda:contract(old,new,dict(admission,root_adjudicated=False),oldref,newref,['r70'],tests))
reject('source growth with stale admission source pin',lambda:contract(old,new,dict(admission,new_sources=oldref),oldref,newref,['r70'],tests))
reject('source growth missing record',lambda:contract(old,new,admission,oldref,newref,[],tests))
reject('source growth missing actual consuming test',lambda:contract(old,new,admission,oldref,newref,['r70'],[dict(id='t70',consumes_record_ids=[])]))
report=dict(schema='Theory391IndependentTransitionV2Review-v2',status='PASS',automatic_promotions=0,root_adjudicated=False,reviewed_helper=pin(ENG/'transition_v2.py'),reviewed_source_inventory=pin(ENG/'engine-sources-v3.json'),closure_v4=pin(closure_path),historical_closure_v3=pin('campaign-code/theory391/closure-prep/finish_campaign_v3.py'),implementation=pin(__file__),checks=checks,count=len(checks),rendered_engine_digests=rendered,real_successor_opened=False,real_baseline_captured=False,authority_writes=0,limitations=['Capture ordering uses explicitly simulated current state around the actual frozen Theory390 predecessor evidence. It is not a current clean-state receipt.','No real successor opening or remote mutation was performed.','Source-growth evidence pins are checked by the full closure validator; the pure contract test checks exact prefixes, root admission and actual result consumption.','Mathematical authority and local-binding publication review remain separate.'])
raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();path=OUT/'transition-review-v2.json'
need(not path.exists() or path.read_bytes()==raw,'Immutable advisory differs');path.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(path)),indent=2))

"""Exact artifact-inventory equivalence in small isolated Git repositories."""
from pathlib import Path
import ast,json,subprocess,tempfile
import transition_v1 as t
from render_engine_v2 import render

checks=[]
def need(ok,why):
    if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
    try:fn()
    except ValueError:check(name,True);return
    raise ValueError('Hostile accepted: '+name)
def load_function(path,root):
    tree=ast.parse(path.read_text());node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='artifact_sizes')
    ns=dict(R=root,subprocess=subprocess,CAP=100_000_000,need=need)
    ns['git']=lambda *args:subprocess.check_output(['git',*args],cwd=root,text=True).strip()
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
    return ns

original=t.ROOT/'campaign-code/theory390/closure-prep/finish_campaign_v3.py'
proposed=t.OUT/'future-engine-v2/closure-prep/finish_campaign_v3.py'
with tempfile.TemporaryDirectory(prefix='campaign-inventory-equivalence-') as directory:
    root=Path(directory)
    def git(*args):return subprocess.check_output(['git',*args],cwd=root,stderr=subprocess.DEVNULL,text=True).strip()
    git('init','-q');git('config','user.email','fixture@example.invalid');git('config','user.name','Fixture')
    (root/'keep.txt').write_text('before\n');(root/'remove.txt').write_text('remove\n')
    git('add','.');git('commit','-qm','baseline');base=git('rev-parse','HEAD')
    (root/'keep.txt').write_text('after\n');(root/'remove.txt').unlink()
    (root/'space and λ\nname.txt').write_text('added\n')
    (root/'temporary-blob').write_bytes(b'z'*513)
    git('add','.');git('commit','-qm','changed plus transient blob')
    (root/'temporary-blob').unlink();git('add','-A');git('commit','-qm','delete transient blob')
    old=load_function(original,root);new=load_function(proposed,root)
    before=old['artifact_sizes'](base);after=new['artifact_sizes'](base,clean=True)
    check('clean complete reports are exactly equal',before==after)
    check('deleted new blob remains in complete committed scan',any(x['bytes']==513 for x in after['largest_committed']))
    check('space unicode newline filename preserved',any(x['path']=='space and λ\nname.txt' for x in after['largest_current']))
    for label,change in [('unstaged',lambda:(root/'keep.txt').write_text('dirty\n')),('untracked',lambda:(root/'untracked').write_text('untracked\n'))]:
        change();reject(label+' rejected by clean inventory',lambda:new['artifact_sizes'](base,clean=True))
        check(label+' default dirty inventory unchanged',old['artifact_sizes'](base)==new['artifact_sizes'](base))
        git('reset','--hard','-q');git('clean','-fdq')
    (root/'keep.txt').write_text('staged\n');git('add','keep.txt')
    reject('staged change rejected by clean inventory',lambda:new['artifact_sizes'](base,clean=True))
    check('staged default inventory unchanged',old['artifact_sizes'](base)==new['artifact_sizes'](base))
    git('reset','--hard','-q')
    old['CAP']=new['CAP']=500
    reject('old rejects oversize blob later deleted',lambda:old['artifact_sizes'](base))
    reject('new rejects identical oversize blob later deleted',lambda:new['artifact_sizes'](base,clean=True))
    new['CAP']=100_000_000;realgit=new['git'];calls=[]
    def moving_head(*args):
        if args==('rev-parse','HEAD'):
            calls.append(1)
            if len(calls)>1:return 'f'*40
        return realgit(*args)
    new['git']=moving_head
    reject('moving HEAD invalidates clean enumeration',lambda:new['artifact_sizes'](base,clean=True))

for n in range(391,395):
    outputs=render(n);check('future engine parses '+str(n),len(outputs)==12)
    closure=outputs[f'campaign-code/theory{n}/closure-prep/finish_campaign_v3.py'].decode()
    check('only final verifier selects clean path '+str(n),closure.count("artifact_sizes(read(BASELINE)['repository_commit'],clean=True)")==1 and "artifact_sizes(b['repository_commit'])" in closure)

# Inspect the real already-frozen capture; do not prepare or write an opening.
manifest=t.read('campaign-code/theory390-394/engineering/captures/theory391/capture-manifest-v1.json')
item=manifest['outputs']['campaign-code/theory391/prep/predecessor-capture-v1.json'];capture=t.read(item['preview'])
previous=t.read(capture['complete_predecessor_scope']);portfolio=t.read(capture['inputs']['portfolio'])
check('actual391 capture opening portfolio count',len(portfolio['tests'])==capture['counts']['mandatory_tests'])
check('actual391 capture current role-map pin',capture['inputs']['current_root_roles']==previous['complete_current_inputs']['root_input_versions'])
check('actual391 capture current portfolio pin',capture['inputs']['portfolio']==previous['complete_current_inputs']['portfolio'])
request=dict(goal={'advisory':'not-an-opening-request'},mathematical_scope={},assignments={},routing={})
simulated=t.compact_successor(previous,391,request,capture['inputs'],capture['complete_predecessor_scope'])
check('actual391 original compact question anchor preserved',simulated['inherited_complete_scope']==previous['inherited_complete_scope'] and simulated['questions']==previous['questions'])
check('actual391 full prior addendum prefix preserved',simulated['question_addenda']==previous['question_addenda'])
check('actual391 current portfolio reaches closure lookup',simulated['complete_inputs']['portfolio']==capture['inputs']['portfolio'])
for destination,raw in t.engine(391).items():
    check('captured engine bytes unchanged '+destination.split('/')[-1],t.pin(manifest['outputs'][destination]['preview']['path'])==manifest['outputs'][destination]['preview'] and (t.ROOT/manifest['outputs'][destination]['preview']['path']).read_bytes()==raw)
report=dict(schema='SequentialCampaignCleanInventoryChecks-v2',status='PASS',checks=checks,count=len(checks),original=t.pin(original),proposal=t.pin(proposed),real_capture=t.pin('campaign-code/theory390-394/engineering/captures/theory391/capture-manifest-v1.json'),observed_capture_counts=capture['counts'],observed_first_work=capture['first_work_number'],observed_service_prefix=capture['previous_checked_service_count'],successor_opened=False,authoritative_writes=0,automatic_promotions=0)
ref=t.store('selfcheck-inventory-v2.json',t.encode(report));print(json.dumps(dict(status='PASS',checks=len(checks),receipt=ref),indent=2))

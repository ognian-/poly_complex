"""Bounded, preview-only Theory395–398 successor adapter.

Reuses the hash-pinned transition's compact conservation and opening renderer.
Initial395 consumes the root's genuine pre-write clean observation; subsequent
captures still invoke the actual predecessor verifier from an actually clean
tree. No installation, authority mutation, commit, push or goal API is present.
"""
from pathlib import Path
from hashlib import sha256
import argparse, ast, importlib.util, inspect, io, json, re, subprocess, sys, tokenize

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
AUTHORIZED=[395,396,397,398]
INITIAL_BASELINE='85c642d686c19d411b3c3d464a3ed0ca7cc70ce0'
ALLOWED_INITIAL_PREFIXES=('campaign-code/theory395/','campaign-code/theory395-398/')
ALLOWED_INITIAL_FILES={'theory395-398-goal-v1.json'}

def need(ok,why):
    if not ok: raise ValueError(why)

def pin(path):
    p=Path(path); p=p if p.is_absolute() else ROOT/p
    need(not p.is_symlink() and p.resolve().is_relative_to(ROOT),'Contained literal file required')
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def read(ref):
    if isinstance(ref,dict):
        need(pin(ref['path'])==ref,'Changed exact input pin: '+ref['path']);ref=ref['path']
    return json.loads((ROOT/ref).read_bytes())

def campaign(n):
    need(type(n)is int and n in AUTHORIZED,'Only authorized Theory395–398 supported')

def translate(source,n,source_campaign=394):
    """Only Python campaign tokens change. Historical runtime and sort IDs stay."""
    campaign(n);need(source_campaign==394,'Only actual reviewed394 engine supported')
    mapping={393:n-1,394:n,395:n+1};result=[]
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text=token.string
        if token.type==tokenize.NUMBER and text in map(str,mapping):text=str(mapping[int(text)])
        elif token.type in(tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1)):
            text=re.sub(r'(?i)(theory)(393|394|395)(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
            text=re.sub(r'\bt394(?=[-_])','t'+str(n),text)
            text=text.replace('five-campaign','four-campaign')
        result.append(token._replace(string=text))
    output=tokenize.untokenize(result);ast.parse(output)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):
        need(output.count(runtime)==source.count(runtime),'Historical runtime changed: '+runtime)
    return output

def engine(n):
    campaign(n);manifest=read('campaign-code/theory395-398/engineering/engine-sources-v1.json');result={}
    for row in manifest['sources']:
        ref=row['source'];need(pin(ref['path'])==ref,'Reviewed engine source changed')
        role=row['destination_role']
        need(role in ENGINE_FILES,'Unknown engine role')
        path=f'campaign-code/theory{n}/'+role;need(path not in result,'Duplicate engine role')
        result[path]=translate((ROOT/ref['path']).read_text(),n,row['source_campaign']).encode()
    need(len(result)==len(ENGINE_FILES),'Incomplete engine inventory')
    return result

def goal_gate(n,goal,oldgoal,request,old):
    campaign(n)
    need(goal['status']=='active','New enclosing goal is not active')
    need(request['requested_campaign_count']==4 and request['authorized_campaigns']==AUTHORIZED,'Wrong four-campaign authorization')
    if n==395:
        need(goal['threadId']==oldgoal['threadId'] and goal['objective']!=oldgoal['objective'],'Initial395 requires the new goal in the same thread')
        need(old.get('goal_scope_achieved')is True and 'five_campaign_goal_ready'in old,'Initial395 predecessor five-campaign scope not ready')
    else:
        need(all(goal[k]==oldgoal[k] for k in ('threadId','objective')),'Later successor changed the enclosing goal')
    return True

def initial_state_gate(observation,final,pointer,goal_final,head,upstream,remote,tracked,untracked):
    """Pure guard; explicitly does not assert the current tree is clean."""
    need(observation.get('root_adjudicated')is True and observation.get('automatic_promotions')==0,'Root baseline adjudication required')
    need(observation.get('clean_tree_observed_before_campaign_writes')is True and observation.get('initial_status_porcelain')=='','Missing genuine pre-write clean observation')
    keys=('baseline_commit','initial_head','upstream_head','remote_head')
    need(all(observation.get(k)==INITIAL_BASELINE for k in keys),'Initial observation names another baseline')
    need(head==upstream==remote==INITIAL_BASELINE,'Initial HEAD/upstream/live remote changed')
    need(not tracked,'Tracked predecessor bytes changed after initial observation')
    need(all(p in ALLOWED_INITIAL_FILES or p.startswith(ALLOWED_INITIAL_PREFIXES) for p in untracked),'Untracked path outside named initial preparation')
    need(final.get('head')==INITIAL_BASELINE,'Historical final observation is not this baseline')
    need(goal_final.get('status')=='PASS' and goal_final.get('eligible_for_tool_goal_completion')is True,'Previous enclosing goal readiness failed')
    need(goal_final.get('state',{}).get('clean_tree')is True and goal_final['state'].get('head')==INITIAL_BASELINE,'Previous final baseline was not actually clean')
    need(goal_final['evidence']['goal_ready_receipt']==pointer.get('five_campaign_goal_ready'),'Old completed-goal receipt differs')
    need(goal_final['evidence']['complete_unopened_successor']==pointer['commitment_scope'],'Old complete successor differs')
    need(pointer.get('goal_scope_achieved')is True,'Old five-campaign scope was not achieved')
    need(final.get('complete_successor')==pointer['commitment_scope'] and final.get('actual_clean_receipt')==pointer['actual_clean_closure'],'Predecessor evidence differs')
    return True

def initial_observed_state(observation_path,n):
    need(n==395,'Pre-write observation route only supports initial395')
    observation=read(observation_path);pointer=read('research-frontier-current.json')
    goal_final=read(observation['predecessor_goal_final_verification'])
    final=goal_final['evidence']['current_campaign_verification']
    for ref in [pointer['five_campaign_goal_ready'],pointer['commitment_scope'],pointer['actual_clean_closure'],final['validation'],final['final_check_implementation']]:read_if_json_or_pin(ref)
    branch=base.git('symbolic-ref','--quiet','--short','HEAD')
    remote_name=base.git('config','--get','branch.'+branch+'.remote');remote_ref=base.git('config','--get','branch.'+branch+'.merge')
    need(remote_name and remote_name!='.' and remote_ref.startswith('refs/heads/'),'Actual tracked remote required')
    rows=base.git('ls-remote','--exit-code',remote_name,remote_ref).splitlines()
    need(len(rows)==1 and rows[0].split()[1]==remote_ref,'Actual remote ref differs')
    tracked=base.git('diff','--name-only','HEAD')
    untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    initial_state_gate(observation,final,pointer,goal_final,base.git('rev-parse','HEAD'),base.git('rev-parse','@{upstream}'),rows[0].split()[0],tracked,[p for p in untracked if p])
    need(subprocess.check_output(['git','show','HEAD:research-frontier-current.json'],cwd=ROOT)==(ROOT/'research-frontier-current.json').read_bytes(),'Current predecessor pointer differs from committed baseline')
    base.state_gate(n,final,pointer)
    return observation,final,pointer

def read_if_json_or_pin(ref):
    need(pin(ref['path'])==ref,'Changed predecessor evidence: '+ref['path'])

def replace_once(source,old,new):
    need(source.count(old)==1,'Reviewed adapter anchor changed: '+old[:90])
    return source.replace(old,new)

def load_base():
    inventory=read('campaign-code/theory395-398/engineering/engine-sources-v1.json')
    ref=inventory['reviewed_transition'];need(pin(ref['path'])==ref,'Reviewed transition implementation changed')
    spec=importlib.util.spec_from_file_location('four_campaign_pinned_transition',ROOT/ref['path'])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    # Path-only names for this owned staging area; no predecessor bytes change.
    for name in ('capture','preview','stage'):
        source=inspect.getsource(getattr(module,name)).replace('captures-v10/','captures-v1/').replace('staging-v10/','staging-v1/')
        if name=='preview':
            source=replace_once(source,"need(goal['status']=='active' and all(goal[k]==oldgoal[k] for k in ('threadId','objective')),'Actual same active enclosing goal required')","goal_gate(n,goal,oldgoal,request,old)")
            source=replace_once(source,'enclosing_five_campaign_goal=request[\'goal\']','enclosing_four_campaign_goal=request[\'goal\']')
        exec(compile(source,str(Path(__file__).resolve())+':reviewed-'+name,'exec'),module.__dict__)
    module.ROOT=ROOT;module.OUT=OUT;module.AUTHORIZED=AUTHORIZED
    module.campaign=campaign;module.translate=translate;module.engine=engine;module.goal_gate=goal_gate
    old_compact=module.compact_successor
    def compact(previous,n,request,current_inputs,predecessor_scope):
        result=old_compact(previous,n,request,current_inputs,predecessor_scope)
        result['campaign_goal']=request['goal']
        result['campaign_goal_status']='active-under-enclosing-four-campaign-goal'
        return result
    module.compact_successor=compact
    original_gate=module.state_gate
    def state_gate(n,state,pointer):
        original_gate(n,state,pointer)
        if n>395:
            need(pointer['requested_campaign_count']==4 and pointer['authorized_campaigns']==AUTHORIZED,'Later predecessor is outside current four-campaign goal')
            need(pointer.get('goal_scope_achieved')is False,'Later predecessor prematurely achieved whole goal')
    module.state_gate=state_gate
    return module

ENGINE_FILES=[row['destination_role']for row in read('campaign-code/theory395-398/engineering/engine-sources-v1.json')['sources']]
base=load_base()

def capture_initial(observation_path):
    """Same reviewed capture renderer after the distinct initial observation gate."""
    # Keep every original count, source, lifecycle, work and alias predicate.
    source=inspect.getsource(imported_original_capture())
    source=source.replace('captures-v10/','captures-v1/')
    source=replace_once(source,'def capture(n):','def capture_initial_render(n,observation_path):')
    source=replace_once(source,"campaign(n);need(not git('status','--porcelain'),'Capture requires actual clean predecessor; commit/push authorized work first')","campaign(n);observation,final,pointer=initial_observed_state(observation_path,n)")
    source=replace_once(source,"pointer=read('research-frontier-current.json');verifier=predecessor_verifier(n,pointer)\n    result=subprocess.run([sys.executable,verifier,'verify-final'],cwd=ROOT,capture_output=True,text=True,check=True)\n    final=json.loads(result.stdout);pointer=read('research-frontier-current.json');state_gate(n,final,pointer)","state_gate(n,final,pointer)")
    source=replace_once(source,"need(not git('status','--porcelain') and git('rev-parse','HEAD')==final['head'],'Predecessor changed during capture')","need(not git('diff','--name-only','HEAD') and git('rev-parse','HEAD')==final['head'],'Tracked predecessor changed during initial capture')")
    source=replace_once(source,"outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)","captured['initial_goal_transition']=dict(baseline_observation=pin(observation_path),predecessor_goal_final_verification=observation['predecessor_goal_final_verification'],cleanliness_authority='Actual clean baseline observed before named untracked preparation; current tree is not asserted clean.',new_enclosing_goal_required=True,automatic_promotions=0)\n    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)")
    namespace=dict(base.__dict__,initial_observed_state=initial_observed_state)
    exec(compile(source,str(Path(__file__).resolve())+':reviewed-initial-capture','exec'),namespace)
    return namespace['capture_initial_render'](395,observation_path)

def imported_original_capture():
    ref=read('campaign-code/theory395-398/engineering/engine-sources-v1.json')['reviewed_transition']
    spec=importlib.util.spec_from_file_location('original_capture_source',ROOT/ref['path'])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module.capture

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage',choices=['plan','capture-initial','capture','preview'])
    p.add_argument('--campaign',type=int,required=True);p.add_argument('--request');p.add_argument('--baseline-observation')
    a=p.parse_args();campaign(a.campaign)
    if a.stage=='plan':
        result=dict(status='ENGINE-PLAN-ONLY',campaign=a.campaign,requested_campaign_count=4,authorized_campaigns=AUTHORIZED,goal_successor=399,generated_paths=list(engine(a.campaign)),repository_writes=0,automatic_promotions=0)
    elif a.stage=='capture-initial':
        need(a.campaign==395 and a.baseline_observation,'Initial395 baseline observation required');result=capture_initial(a.baseline_observation)
    elif a.stage=='capture':
        need(a.campaign>395,'Initial395 needs explicit observed-baseline route');result=base.capture(a.campaign)
    else:
        need(a.request,'Root opening request required');result=base.preview(a.campaign,a.request)
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=='__main__':main()

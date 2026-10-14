"""Additive corrected v2, preview-only Theory399–402 successor adapter.

Corrected predecessor mapping is397/current398/successor399. The historical
v1 wrong-predecessor engine remains withdrawn evidence and is never installed.

Reuses the hash-pinned transition's compact conservation and opening renderer.
Initial399 consumes the root's genuine pre-write clean observation; subsequent
captures still invoke the actual predecessor verifier from an actually clean
tree. No installation, authority mutation, commit, push or goal API is present.
"""
from pathlib import Path
from hashlib import sha256
import argparse, gzip, os, tempfile, ast, importlib.util, inspect, io, json, re, subprocess, sys, tokenize

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
from successor_search_adapter_v1 import adapt_generated_source
from successor_capture_adapter_v1 import replace_generated_publication_roles,select_frontier_qualified_coverage,opening_artifact_cap
AUTHORIZED=[399,400,401,402]
INITIAL_BASELINE='84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd'
ALLOWED_INITIAL_PREFIXES=('campaign-code/theory399/','campaign-code/theory399-402/')
ALLOWED_INITIAL_FILES={'theory399-402-goal-v1.json'}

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
    raw=(ROOT/ref).read_bytes()
    return json.loads(gzip.decompress(raw) if str(ref).endswith('.gz') else raw)

def campaign(n):
    need(type(n)is int and n==402,'This additive adapter supports only the last authorized campaign402')

def translate(source,n,source_campaign=398):
    """Only Python campaign tokens change. Historical runtime and sort IDs stay."""
    campaign(n);need(source_campaign==398,'Only actual reviewed398 engine supported')
    mapping={397:n-1,398:n,399:n+1};result=[]
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text=token.string
        if token.type==tokenize.NUMBER and text in map(str,mapping):text=str(mapping[int(text)])
        elif token.type in(tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1)):
            text=re.sub(r'(?i)(theory)(397|398|399)(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
            text=re.sub(r'\bt398(?=[-_])','t'+str(n),text)
            text=text.replace('five-campaign','four-campaign')
        result.append(token._replace(string=text))
    output=tokenize.untokenize(result);ast.parse(output)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):
        need(output.count(runtime)==source.count(runtime),'Historical runtime changed: '+runtime)
    return output

def engine(n):
    campaign(n);manifest=read('campaign-code/theory399-402/engineering/engine-sources-v2.json');result={}
    for row in manifest['sources']:
        ref=row['source'];need(pin(ref['path'])==ref,'Reviewed engine source changed')
        role=row['destination_role']
        need(role in ENGINE_FILES,'Unknown engine role')
        path=f'campaign-code/theory{n}/'+role;need(path not in result,'Duplicate engine role')
        result[path]=adapt_generated_source(adapt_storage(translate((ROOT/ref['path']).read_text(),n,row['source_campaign']),role,n),role,n).encode()
    need(len(result)==len(ENGINE_FILES),'Incomplete inherited engine inventory')
    overrides={}
    for row in manifest['reviewed_current_overrides']:
        need(row['source_campaign']==401 and row['already_storage_and_search_adapted']is True,'Unreviewed current source base')
        ref=row['source'];need(pin(ref['path'])==ref,'Current401 engine source changed')
        role=row['destination_role'];need(role not in overrides,'Duplicate current role')
        overrides[role]=(ROOT/ref['path']).read_text()
    return replace_generated_publication_roles(result,overrides)

def goal_gate(n,goal,oldgoal,request,old):
    campaign(n)
    need(goal['status']=='active','New enclosing goal is not active')
    need(request['requested_campaign_count']==4 and request['authorized_campaigns']==AUTHORIZED,'Wrong four-campaign authorization')
    if n==399:
        need(goal['threadId']==oldgoal['threadId'] and goal['objective']!=oldgoal['objective'],'Initial399 requires the new goal in the same thread')
        need(old.get('goal_scope_achieved')is True and 'four_campaign_goal_ready'in old,'Initial399 predecessor four-campaign scope not ready')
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
    need(goal_final['evidence']['goal_ready_receipt']==pointer.get('four_campaign_goal_ready'),'Old completed-goal receipt differs')
    need(goal_final['evidence']['complete_unopened_successor']==pointer['commitment_scope'],'Old complete successor differs')
    need(pointer.get('goal_scope_achieved')is True,'Old four-campaign scope was not achieved')
    need(final.get('complete_successor')==pointer['commitment_scope'] and final.get('actual_clean_receipt')==pointer['actual_clean_closure'],'Predecessor evidence differs')
    return True

def initial_observed_state(observation_path,n):
    need(n==399,'Pre-write observation route only supports initial399')
    observation=read(observation_path);pointer=read('research-frontier-current.json')
    goal_final=read(observation['predecessor_goal_final_verification'])
    final=goal_final['evidence']['current_campaign_verification']
    for ref in [pointer['four_campaign_goal_ready'],pointer['commitment_scope'],pointer['actual_clean_closure'],final['validation'],final['final_check_implementation']]:read_if_json_or_pin(ref)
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

def adapt_storage(source,role,n):
    """Additive codec boundary only: same JSON values, hashes pin stored bytes."""
    count=source.count('complete-receiver-coverage-v1.json')
    expected={'publication-prep/preflight_v6.py':1,'publication-prep/publish_scoped_math_v11.py':2,'publication-prep/finalize_continuity_v8.py':1,'publication-engineering/finish_campaign_v7.py':3,'publication-engineering/assemble_authorized_inputs_v1.py':3}
    need(count==expected.get(role,0),'Changed coverage routing source: '+role)
    source=source.replace('complete-receiver-coverage-v1.json','complete-receiver-coverage-v1.json.gz')
    if role=='publication-prep/publication_io_v1.py':
        source=replace_once(source,'import json\n','import json,gzip\n')
        source=replace_once(source,'return json.loads(raw_bytes(path))',"raw=raw_bytes(path)\n    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)")
    elif role=='publication-prep/campaign_context_v1.py':
        source=replace_once(source,'import json,re','import json,re,gzip')
        source=replace_once(source,'return json.loads(raw)',"return json.loads(gzip.decompress(raw) if ref['path'].endswith('.gz') else raw)")
    elif role=='publication-engineering/assemble_authorized_inputs_v1.py':
        source=replace_once(source,"CAPTURE_MANIFEST='campaign-code/theory395-398/engineering/captures-v1/", "CAPTURE_MANIFEST='campaign-code/theory399-402/engineering/captures-v4/")
        source=replace_once(source,"bounded_json(v,compact=p==H+'complete-receiver-coverage-v1.json.gz')", "bounded_json(v,compact=p==H+'complete-receiver-coverage-v1.json.gz',compress=p.endswith('.gz'))")
        old="""def bounded_json(value,compact=False,cap=CAP):
 raw=(canonical(value)+b'\\n')if compact else encode(value)
 need(len(raw)<cap,'Output must be strictly below the individual decimal 100 MB cap')
 need(json.loads(raw)==value,'JSON codec changed parsed values')
 return raw,dict(codec='compact-json'if compact else'pretty-json',bytes=len(raw),parsed_value_equality=True,decimal_byte_cap=cap)"""
        new="""def bounded_json(value,compact=False,cap=CAP,compress=False):
 decoded=(canonical(value)+b'\\n')if compact else encode(value)
 need(len(decoded)<512_000_000,'Decoded JSON cap exceeded; use a separately reviewed lossless sharded representation')
 need(json.loads(decoded)==value,'JSON codec changed parsed values')
 raw=gzip.compress(decoded,compresslevel=9,mtime=0)if compress else decoded
 need(len(raw)<cap,'Stored output must be strictly below the individual decimal 100 MB cap')
 need(not compress or gzip.decompress(raw)==decoded,'Gzip changed exact decoded bytes')
 return raw,dict(codec='gzip-canonical-json'if compress else('compact-json'if compact else'pretty-json'),bytes=len(raw),decoded_bytes=len(decoded),decoded_sha256=sha256(decoded).hexdigest(),parsed_value_equality=True,exact_decoded_bytes_preserved=True,decimal_byte_cap=cap)"""
        source=replace_once(source,old,new)
    ast.parse(source)
    return source

def predecessor_verifier(n,pointer):
    receipt=read(pointer['actual_clean_closure']);validation=read(receipt['validation'])
    implementation=validation['closure_implementation'];read_if_json_or_pin(implementation)
    version=8 if n in (400,402) else 7
    expected=f'campaign-code/theory{n-1}/publication-engineering/finish_campaign_v{version}.py'
    need(implementation['path']==expected,'Unexpected actual predecessor verifier; additive reviewed adaptation required')
    for key in ('closure_receipt_helper','exact_binding_closure_helper'):read_if_json_or_pin(validation[key])
    return expected

def exact_pairs(rows,records=False):
    need(type(rows)is list,'Pair rows must be a list')
    pairs=[(r['commitment_id'],r['facet_id'])if records else tuple(r)for r in rows]
    need(all(len(p)==2 and all(type(v)is str and v for v in p)for p in pairs),'Malformed binding pair')
    need(len(pairs)==len(set(pairs)),'Repeated binding identity')
    return set(pairs)

def operative_coverage(n,scope,view,coverage,life):
    """Exact v3 conservation; all original pending row data/order retained."""
    campaign(n)
    live=exact_pairs(view['operative_pairs']);done=exact_pairs(view['completed_local_pairs']);historical=exact_pairs(view['all_historical_pairs'])
    need(not live&done and live|done==historical,'Closing partition is not exact')
    need(exact_pairs(life['completed_bindings'],True)==done,'Closing lifecycle differs')
    freeze=scope[f'actual_theory{n-1}_successor_freeze'];count=freeze['new_whole_binding_closures']
    need(type(count)is int and 0<=count<=len(life['completed_bindings']),'Invalid newly completed count')
    additions=life['completed_bindings'][-count:]if count else[];new=exact_pairs(additions,True)
    observed=exact_pairs(coverage['rows'],True)
    need(new<=done and observed==live|new and not live&new,'Investigations do not equal pending plus exactly admitted closures')
    need(all(r['facet_closed']is((r['commitment_id'],r['facet_id'])in new)and r['broader_parent_closed']is False for r in coverage['rows']),'Coverage authority differs')
    need((freeze['operative_facets'],freeze['operative_bindings'],freeze['completed_local_bindings'])==(len({f for p,f in live}),len(live),len(done)),'Successor counts differ')
    rows=[r for r in coverage['rows']if(r['commitment_id'],r['facet_id'])in live]
    active=sum(len(r['all_context_indices'])for r in rows)
    need(active==freeze['active_context_occurrences'],'Pending context references differ')
    need(coverage['historical_contexts']==freeze['full_context_occurrences'] and coverage['active_contexts']+coverage['completed_input_contexts']==coverage['historical_contexts'],'Historical context partition differs')
    need(sum(len(r['all_context_indices'])for r in coverage['rows'])==coverage['active_contexts'],'Investigation context count differs')
    return dict(coverage,rows=rows,schema=f'Theory{n-1}SuccessorOperativeReceiverCoverage-v1',bindings=len(live),facets=len({f for p,f in live}),active_contexts=active,completed_input_contexts=coverage['historical_contexts']-active,opening_binding_investigations=len(observed),projection_omitted_completed_bindings=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],literal_reference=r['literal_reference'])for r in additions],projection_authority='Exact pending projection; unchanged literal row values, order, nonconsecutive historical indices, and context references. No mathematical admission or promotion.')

def store_projection(n,projection):
    campaign(n)
    decoded=(json.dumps(projection,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
    need(len(decoded)<512_000_000,'Projection decoded cap exceeded: reviewed sharding needed')
    raw=gzip.compress(decoded,compresslevel=9,mtime=0)
    need(len(raw)<100_000_000 and gzip.decompress(raw)==decoded,'Projection storage cap or exact codec failure')
    need(json.loads(decoded)==projection,'Projection JSON roundtrip differs')
    path=f'captures-v4/theory{n}/operative-receiver-coverage-v1.json.gz'
    target=OUT/path
    need(target.resolve()==target and target.resolve().is_relative_to(OUT)and not target.is_symlink(),'Contained literal projection required')
    if target.exists():need(target.is_file()and target.read_bytes()==raw,'Immutable projection differs')
    else:
        target.parent.mkdir(parents=True,exist_ok=True)
        need(target.parent.resolve()==target.parent,'Symlink projection directory')
        fd,tmp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
        try:
            with os.fdopen(fd,'wb')as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
            try:os.link(tmp,target)
            except FileExistsError:need(not target.is_symlink()and target.read_bytes()==raw,'Concurrent projection differs')
        finally:os.unlink(tmp)
    ref=pin(target);need(ref==dict(path=str(target.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest()),'Stored projection changed')
    codec=dict(schema='ExactGzipJsonStorage-v1',stored=ref,codec='gzip',mtime=0,decoded_bytes=len(decoded),decoded_sha256=sha256(decoded).hexdigest(),parsed_value_equality=True,exact_decoded_bytes_preserved=True,automatic_promotions=0)
    base.store(f'captures-v4/theory{n}/operative-coverage-codec-v1.json',base.encode(codec))
    return ref

def project_capture_source(source):
    source=replace_once(source,'counts=dynamic_counts(scope,view,coverage,portfolio,sources,life,records)','qualified_coverage,count_qualification=select_frontier_qualified_coverage(n,pointer,view,read,pin)\n    need(qualified_coverage["rows"]==coverage["rows"],"Qualified literal rows differ")\n    coverage=qualified_coverage\n    projection=operative_coverage(n,scope,view,coverage,life)\n    counts=dynamic_counts(scope,view,projection,portfolio,sources,life,records)')
    source=replace_once(source,"pointer_ref=store(f'captures-v4/theory{n}/predecessor-pointer-v1.json',encode(pointer))","projection['opening_investigation_coverage']=pointer['current_receiver_coverage']\n    projection['qualified_count_provenance']=count_qualification\n    projection['exact_completed_lifecycle']=inputs['local_debt_lifecycle']\n    projection_ref=store_projection(n,projection)\n    pointer_ref=store(f'captures-v4/theory{n}/predecessor-pointer-v1.json',encode(pointer))")
    source=replace_once(source,"outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)","captured['opening_investigation_coverage']=pointer['current_receiver_coverage']\n    captured['successor_coverage_projection']=projection_ref\n    captured['coverage_codec']=pin(OUT/f'captures-v4/theory{n}/operative-coverage-codec-v1.json')\n    captured['inputs']['current_coverage']=projection_ref\n    captured['predecessor_count_qualification']=count_qualification\n    captured['inputs']['coverage_count_qualification']=pointer['coverage_count_qualification']\n    captured['inputs']['coverage_count_qualification_admission']=pointer['coverage_count_qualification_admission']\n    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)")
    return source

def configure_capture():
    base.operative_coverage=operative_coverage;base.store_projection=store_projection
    base.select_frontier_qualified_coverage=select_frontier_qualified_coverage
    source=inspect.getsource(imported_original_capture()).replace('captures-v10/','captures-v4/')
    source=project_capture_source(source)
    exec(compile(source,str(Path(__file__).resolve())+':exact-gzip-capture','exec'),base.__dict__)

def current_budget(n,request):
    """Explicit current root allocation; predecessor portfolio stays historical."""
    campaign(n)
    ref=request['prospective_effort_budget'];budget=read(ref)
    need(budget.get('root_adjudicated')is True and type(budget.get('automatic_promotions'))is int and budget['automatic_promotions']==0,'Current budget root authority absent')
    need(budget.get('campaign')==n and type(budget.get('campaign'))is int,'Current budget names another campaign')
    total=budget['total_substantive_units'];protected=budget['protected_implementation_units']
    need(type(total)is int and type(protected)is int and total>0 and 0<=protected<=total and 4*protected>=total,'Current paper implementation allocation is below one quarter or malformed')
    need(type(budget.get('unit'))is str and budget['unit'].strip(),'Current budget effort unit absent')
    need(budget.get('minimum',budget.get('minimum_fraction'))=='1/4','Current budget minimum differs')
    if 'minimum'in budget and 'minimum_fraction'in budget:need(budget['minimum']==budget['minimum_fraction'],'Current budget minimum aliases differ')
    rows=budget.get('rows',[])
    need(type(rows)is list and rows and len({r['role']for r in rows})==len(rows),'Budget must name distinct substantive roles')
    need(all(type(r.get('total'))is int and type(r.get('protected'))is int and 0<=r['protected']<=r['total']for r in rows),'Malformed role budget')
    need(sum(r['total']for r in rows)==total and sum(r['protected']for r in rows)==protected,'Budget row totals differ')
    if 'planned_total_units'in budget:need(budget['planned_total_units']==total,'Total budget aliases differ')
    if 'planned_source_implementation_units'in budget:need(budget['planned_source_implementation_units']==protected,'Protected budget aliases differ')
    return dict(budget,root_budget_evidence=ref,planned_total_units=total,planned_source_implementation_units=protected,minimum_fraction=0.25,effort_unit=budget['unit'],promotion_quota=0)

def load_base():
    inventory=read('campaign-code/theory399-402/engineering/engine-sources-v2.json')
    ref=inventory['reviewed_transition'];need(pin(ref['path'])==ref,'Reviewed transition implementation changed')
    spec=importlib.util.spec_from_file_location('four_campaign_pinned_transition',ROOT/ref['path'])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    # Path-only names for this owned staging area; no predecessor bytes change.
    for name in ('capture','preview','stage'):
        source=inspect.getsource(getattr(module,name)).replace('captures-v10/','captures-v4/').replace('staging-v10/','staging-v4/')
        if name=='preview':
            source=replace_once(source,"need(goal['status']=='active' and all(goal[k]==oldgoal[k] for k in ('threadId','objective')),'Actual same active enclosing goal required')","goal_gate(n,goal,oldgoal,request,old)")
            source=replace_once(source,'enclosing_five_campaign_goal=request[\'goal\']','enclosing_four_campaign_goal=request[\'goal\']')
            pointer_anchor="current={k:old[k] for k in ('active_publication','checked_source_services','current_manual','operational_search','current_validation','current_trajectory','current_receiver_coverage','current_local_debt_lifecycle','current_residual_handoff','root_input_versions')}"
            source=replace_once(source,pointer_anchor,pointer_anchor+"\n    current.update({key:old[key]for key in ('current_scope_qualification','current_search_deployment_repair','coverage_count_qualification','coverage_count_qualification_admission')if key in old})")
            budget_anchor="scope.update(actual_clean_baseline_commit=c['repository_commit'],counts=c['counts'],paper_to_execution_allocation=portfolio['protected_paper_implementation_budget'],required_lanes=portfolio['mandatory_recurrent_lanes'])"
            source=replace_once(source,budget_anchor,budget_anchor+"\n    scope['historical_predecessor_paper_allocation']=scope['paper_to_execution_allocation']\n    scope['paper_to_execution_allocation']=current_budget(n,request)")
        exec(compile(source,str(Path(__file__).resolve())+':reviewed-'+name,'exec'),module.__dict__)
    module.ROOT=ROOT;module.OUT=OUT;module.AUTHORIZED=AUTHORIZED
    module.opening_artifact_cap=opening_artifact_cap
    compact_store=module.store
    def store_with_assignment_cap(path,raw):
        pattern=r'opening-support/(?:root-reviewed|advisory)-v4/theory402/(campaign-code/theory402/root/assignment-[a-z0-9-]+-v1\.json)'
        match=re.fullmatch(pattern,path)
        if match is None:return compact_store(path,raw)
        need(type(raw)is bytes and len(raw)<opening_artifact_cap(match[1]),'Complete assignment must be strictly below100MB')
        target=module.OUT/path
        need(not target.is_symlink() and target.resolve()==target and target.resolve().is_relative_to(module.OUT),'Contained literal assignment staging required')
        need(not target.exists()or target.read_bytes()==raw,'Immutable complete assignment differs')
        target.parent.mkdir(parents=True,exist_ok=True)
        need(target.parent.resolve()==target.parent,'Symlink assignment staging directory')
        target.write_bytes(raw)
        return pin(target)
    module.store=store_with_assignment_cap

    module.campaign=campaign;module.translate=translate;module.engine=engine;module.goal_gate=goal_gate
    module.read=read
    module.current_budget=current_budget
    module.predecessor_verifier=predecessor_verifier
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
        if n>399:
            need(pointer['requested_campaign_count']==4 and pointer['authorized_campaigns']==AUTHORIZED,'Later predecessor is outside current four-campaign goal')
            need(pointer.get('goal_scope_achieved')is False,'Later predecessor prematurely achieved whole goal')
    module.state_gate=state_gate
    return module

ENGINE_FILES=[row['destination_role']for row in read('campaign-code/theory399-402/engineering/engine-sources-v2.json')['sources']]
base=load_base()

def capture_initial(observation_path):
    """Same reviewed capture renderer after the distinct initial observation gate."""
    # Keep every original count, source, lifecycle, work and alias predicate.
    source=inspect.getsource(imported_original_capture())
    source=source.replace('captures-v10/','captures-v4/')
    source=project_capture_source(source)
    source=replace_once(source,'def capture(n):','def capture_initial_render(n,observation_path):')
    source=replace_once(source,"campaign(n);need(not git('status','--porcelain'),'Capture requires actual clean predecessor; commit/push authorized work first')","campaign(n);observation,final,pointer=initial_observed_state(observation_path,n)")
    source=replace_once(source,"pointer=read('research-frontier-current.json');verifier=predecessor_verifier(n,pointer)\n    result=subprocess.run([sys.executable,verifier,'verify-final'],cwd=ROOT,capture_output=True,text=True,check=True)\n    final=json.loads(result.stdout);pointer=read('research-frontier-current.json');state_gate(n,final,pointer)","state_gate(n,final,pointer)")
    source=replace_once(source,"need(not git('status','--porcelain') and git('rev-parse','HEAD')==final['head'],'Predecessor changed during capture')","need(not git('diff','--name-only','HEAD') and git('rev-parse','HEAD')==final['head'],'Tracked predecessor changed during initial capture')")
    source=replace_once(source,"outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)","captured['initial_goal_transition']=dict(baseline_observation=pin(observation_path),predecessor_goal_final_verification=observation['predecessor_goal_final_verification'],cleanliness_authority='Actual clean baseline observed before named untracked preparation; current tree is not asserted clean.',new_enclosing_goal_required=True,automatic_promotions=0)\n    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)")
    namespace=dict(base.__dict__,initial_observed_state=initial_observed_state)
    exec(compile(source,str(Path(__file__).resolve())+':reviewed-initial-capture','exec'),namespace)
    return namespace['capture_initial_render'](399,observation_path)

def imported_original_capture():
    ref=read('campaign-code/theory399-402/engineering/engine-sources-v2.json')['reviewed_transition']
    spec=importlib.util.spec_from_file_location('original_capture_source',ROOT/ref['path'])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module.capture

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage',choices=['plan','capture-initial','capture','preview'])
    p.add_argument('--campaign',type=int,required=True);p.add_argument('--request');p.add_argument('--baseline-observation')
    a=p.parse_args();campaign(a.campaign)
    if a.stage=='plan':
        result=dict(status='ENGINE-PLAN-ONLY',campaign=a.campaign,requested_campaign_count=4,authorized_campaigns=AUTHORIZED,goal_successor=403,generated_paths=list(engine(a.campaign)),repository_writes=0,automatic_promotions=0)
    elif a.stage=='capture-initial':
        need(a.campaign==399 and a.baseline_observation,'Initial399 baseline observation required');result=capture_initial(a.baseline_observation)
    elif a.stage=='capture':
        need(a.campaign>399,'Initial399 needs explicit observed-baseline route');result=base.capture(a.campaign)
    else:
        need(a.request,'Root opening request required');result=base.preview(a.campaign,a.request)
    print(json.dumps(result,sort_keys=True,indent=2))

configure_capture()

if __name__=='__main__':main()

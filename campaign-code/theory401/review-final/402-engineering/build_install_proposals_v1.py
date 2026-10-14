"""Write installable proposals only under this review folder, never activate."""
from pathlib import Path
from hashlib import sha256
import ast,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3];OUT=HERE/'install-v2'
OUT.mkdir(exist_ok=True)
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def once(s,a,b):
 assert s.count(a)==1,(a[:100],s.count(a));return s.replace(a,b)
def put(name,text):
 p=OUT/name;b=text.encode();assert not p.exists()or p.read_bytes()==b,(name,'immutable proposal differs');p.write_bytes(b)
def strip_function(s,name):
 tree=ast.parse(s);n=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name==name)
 lines=s.splitlines(True);return ''.join(lines[:n.lineno-1]+lines[n.end_lineno:])
helper=(HERE/'successor_adapter_proposal_v1.py').read_text()
helper=strip_function(helper,'normalize_qualified_investigation_header')
helper+='\n'+(HERE/'successor_adapter_proposal_v2.py').read_text().replace('from successor_adapter_proposal_v1 import context_counts,need\n','')
helper+='\n'+(HERE/'frontier_gate_proposal_v1.py').read_text()
ast.parse(helper);put('successor_capture_adapter_v1.py',helper)
src=ROOT/'campaign-code/theory399-402/engineering'
manifest=json.loads((src/'engine-sources-v1.json').read_text())
manifest.update(schema='Theory399402EngineSources-v2',supersedes_manifest=pin('campaign-code/theory399-402/engineering/engine-sources-v1.json'),
 reviewed_current_overrides=[dict(destination_role=role,source_campaign=401,already_storage_and_search_adapted=True,source=pin('campaign-code/theory401/'+role))for role in ['publication-prep/publish_scoped_math_v12.py','publication-prep/run_publication_v18.py','publication-prep/finalize_continuity_v9.py','publication-prep/optional_search_admission_v1.py','publication-engineering/finish_campaign_v8.py','review-publication/derive_context_counts_v1.py']],
 override_scope='Only authorized402. Replace generated publisher11/runner16/finalizer8/finish7 by exact401-current publisher12/runner18/finalizer9/finish8. Add optional search and exact context count helpers; generated402 count helper alone allows absent admission as zero closures, checked by exact lifecycle partition; all original398 engines remain pinned historical inputs.')
put('engine-sources-v2.json',json.dumps(manifest,indent=2,sort_keys=True)+'\n')
t=(src/'transition_v3.py').read_text()
t=t.replace('engine-sources-v1.json','engine-sources-v2.json').replace('captures-v3/','captures-v4/').replace('staging-v3/','staging-v4/')
t=once(t,'from successor_search_adapter_v1 import adapt_generated_source','from successor_search_adapter_v1 import adapt_generated_source\nfrom successor_capture_adapter_v1 import replace_generated_publication_roles,select_frontier_qualified_coverage,opening_artifact_cap')
t=once(t,"need(type(n)is int and n in AUTHORIZED,'Only authorized Theory399–402 supported')","need(type(n)is int and n==402,'This additive adapter supports only the last authorized campaign402')")
t=once(t,"need(len(result)==len(ENGINE_FILES),'Incomplete engine inventory')\n    return result","""need(len(result)==len(ENGINE_FILES),'Incomplete inherited engine inventory')
    overrides={}
    for row in manifest['reviewed_current_overrides']:
        need(row['source_campaign']==401 and row['already_storage_and_search_adapted']is True,'Unreviewed current source base')
        ref=row['source'];need(pin(ref['path'])==ref,'Current401 engine source changed')
        role=row['destination_role'];need(role not in overrides,'Duplicate current role')
        overrides[role]=(ROOT/ref['path']).read_text()
    return replace_generated_publication_roles(result,overrides)""")
old="projection=operative_coverage(n,scope,view,coverage,life)\\n    counts=dynamic_counts(scope,view,projection,portfolio,sources,life,records)"
new='qualified_coverage,count_qualification=select_frontier_qualified_coverage(n,pointer,view,read,pin)\\n    need(qualified_coverage["rows"]==coverage["rows"],"Qualified literal rows differ")\\n    coverage=qualified_coverage\\n    projection=operative_coverage(n,scope,view,coverage,life)\\n    counts=dynamic_counts(scope,view,projection,portfolio,sources,life,records)'
t=once(t,old,new)
t=once(t,"projection['opening_investigation_coverage']=pointer['current_receiver_coverage']\\n    projection['exact_completed_lifecycle']", "projection['opening_investigation_coverage']=pointer['current_receiver_coverage']\\n    projection['qualified_count_provenance']=count_qualification\\n    projection['exact_completed_lifecycle']")
t=once(t,"captured['inputs']['current_coverage']=projection_ref\\n    outputs", "captured['inputs']['current_coverage']=projection_ref\\n    captured['predecessor_count_qualification']=count_qualification\\n    captured['inputs']['coverage_count_qualification']=pointer['coverage_count_qualification']\\n    captured['inputs']['coverage_count_qualification_admission']=pointer['coverage_count_qualification_admission']\\n    outputs")
t=once(t,'base.operative_coverage=operative_coverage;base.store_projection=store_projection','base.operative_coverage=operative_coverage;base.store_projection=store_projection\n    base.select_frontier_qualified_coverage=select_frontier_qualified_coverage')
t=once(t,"('current_scope_qualification','current_search_deployment_repair')if key in old", "('current_scope_qualification','current_search_deployment_repair','coverage_count_qualification','coverage_count_qualification_admission')if key in old")
t=once(t,'version=8 if n==400 else 7','version=8 if n in (400,402) else 7')
anchor='    module.ROOT=ROOT;module.OUT=OUT;module.AUTHORIZED=AUTHORIZED'
addition='''    module.opening_artifact_cap=opening_artifact_cap
    compact_store=module.store
    def store_with_assignment_cap(path,raw):
        pattern=r'opening-support/(?:root-reviewed|advisory)-v4/theory402/(campaign-code/theory402/root/assignment-[a-z0-9-]+-v1\\.json)'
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
'''
t=once(t,anchor,anchor+'\n'+addition)
ast.parse(t);put('transition_v4.py',t)
p=(src/'prepare_opening_v3.py').read_text().replace('transition_v3.py','transition_v4.py').replace('captures-v3/','captures-v4/').replace("'root-reviewed-v3'","'root-reviewed-v4'").replace("'advisory-v3'","'advisory-v4'")
anchor="    source=one(source,'outputs = {}',\"mode = 'root-reviewed-v4' if args.root_adjudicated else 'advisory-v4'\\n    outputs = {}\")"
p=once(p,anchor,anchor+'\n    source=one(source,"need(len(raw) < 1_000_000, \'Compact artifact cap exceeded\')","need(len(raw) < engine.opening_artifact_cap(destination), \'Explicit opening artifact cap exceeded\')")')
ast.parse(p);put('prepare_opening_v4.py',p)
for name in ['transition_v4.py','prepare_opening_v4.py','successor_capture_adapter_v1.py']:
 ast.parse((OUT/name).read_text())
print(json.dumps(dict(status='PROPOSALS-WRITTEN-ONLY',files=[str(p.relative_to(ROOT))for p in sorted(OUT.iterdir())],campaign402_files_created=False),indent=2))

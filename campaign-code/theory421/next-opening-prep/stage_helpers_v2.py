"""Stage reviewed opening code for 422; no opening, baseline, or global writes."""
from pathlib import Path
from hashlib import sha256
import ast, difflib, json, re

R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
HERE=Path(__file__).resolve().parent
SOURCE=R/'campaign-code/theory421/publication-engineering'
STAGE=HERE/'proposed-helpers-v2'
TARGET='campaign-code/theory422/publication-engineering/'
STAGE.mkdir(exist_ok=True)
rows=[]
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,b):
    assert not p.exists() or p.read_bytes()==b, str(p)
    if not p.exists():p.write_bytes(b)
def campaign_literal(value):
    # Only complete AST string literals are edited, with every old/new value
    # recorded below. Numeric batch membership and historical 397/415/417
    # routes are untouched. The active 418–422 goal remains unchanged.
    if value in ('418','422'):return value
    value=re.sub(r'(?<![0-9])(420|421)(?![0-9])',lambda m:str(int(m[0])+1),value)
    value=value.replace('Campaign four continues','Campaign five continues').replace('campaign four of','campaign five of').replace('campaign three of this batch','campaign four of this batch')
    return value
def adapt_strings(source):
    lines=source.splitlines(keepends=True);offsets=[0]
    for line in lines:offsets.append(offsets[-1]+len(line))
    edits=[];changes={}
    for n in ast.walk(ast.parse(source)):
        if isinstance(n,ast.Constant) and type(n.value)is str:
            new=campaign_literal(n.value)
            if new!=n.value:
                start=offsets[n.lineno-1]+len(lines[n.lineno-1].encode()[:n.col_offset].decode())
                end=offsets[n.end_lineno-1]+len(lines[n.end_lineno-1].encode()[:n.end_col_offset].decode())
                edits.append((start,end,repr(new)));changes[n.value]=new
    for start,end,value in sorted(edits,reverse=True):source=source[:start]+value+source[end:]
    return source,changes
def stage(name,blocks=(),source=None,target=None):
    source=source or SOURCE/name;target=target or TARGET+name
    old=source.read_text();new,literals=adapt_strings(old)
    for before,after,count in blocks:
        assert new.count(before)==count,(name,before,new.count(before),count)
        new=new.replace(before,after)
    ast.parse(new)
    proposed=STAGE/name
    freeze(proposed,new.encode())
    diff=''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=str(source.relative_to(R)),tofile=target))
    freeze(STAGE/(name+'.patch'),diff.encode())
    rows.append(dict(source=pin(source),proposed=pin(proposed),target=target,whole_literal_edits=literals,explicit_block_edits=[dict(before=a,after=b,occurrences=n)for a,b,n in blocks],byte_identical=old==new))

stage('opening_completeness_v1.py')
stage('opening_count_partition_v1.py')
stage('prepare_baseline_advisory_v1.py',[
    ("pointer['campaign_index']==3","pointer['campaign_index']==4",1),
    ('campaign_index=4,requested_campaign_count=5','campaign_index=5,requested_campaign_count=5',1),
])
stage('verify_predecessor_v2.py')
stage('predecessor_invariants_v1.py',[
    ('# Actual420 has zero newly closed bindings','# Actual421 has zero newly closed bindings',1),
    (' from finish_campaign_v7 import qualified_coverage_counts',""" import importlib.util
 helper=role['actual_final_closure_implementation']
 need(q['qualified_helper']==helper,'Actual final closure helper identity differs')
 spec=importlib.util.spec_from_file_location('exact421_final_closure',R/helper['path'])
 actual_helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(actual_helper)
 qualified_coverage_counts=actual_helper.qualified_coverage_counts""",1),
])
stage('capture_predecessor_v1.py',[
    ("readiness['campaign']==420 and readiness['successor_campaign']==421","readiness['campaign']==421 and readiness['successor_campaign']==422",1),
    ("checked(pointer['actual_clean_closure'])['campaign']==420","checked(pointer['actual_clean_closure'])['campaign']==421",1),
    ("pointer['campaign_index']==3","pointer['campaign_index']==4",1),
    ('campaign_index=4,requested_campaign_count=5','campaign_index=5,requested_campaign_count=5',1),
    ("'actual_final_closure_implementation':pin('campaign-code/theory421/publication-engineering/finish_campaign_v7.py')","'actual_final_closure_implementation':readiness['final_check_implementation']",1),
])
stage('prepare_opening_scope_v3.py',[
    ('([418,419,420,421,422],5,4)','([418,419,420,421,422],5,5)',2),
    ("predecessor['campaign_index']==3","predecessor['campaign_index']==4",1),
    ("contract['campaign']==421","contract['campaign']==422",1),
    ('campaign=421,','campaign=422,',1),
    ('campaign_index=4,','campaign_index=5,',2),
    ('successor_campaign=422,','successor_campaign=423,',1),
    ('complete_theory421_opening_inventory=','complete_theory422_opening_inventory=',1),
    ('# Preserve inherited schema questions; actual420 adoption','# Preserve inherited schema questions; actual421 adoption',1),
    ('if 420 not in completed:completed.append(420)','if 421 not in completed:completed.append(421)',1),
    ('assert completed==[418,419,420] and len(clean_receipts)==3','assert completed==[418,419,420,421] and len(clean_receipts)==4',1),
    ('last_published_campaign=420,','last_published_campaign=421,',1),
    ('theory421_current_execution_scope=scope_ref, theory421_opening_qualification=qualification,','theory422_current_execution_scope=scope_ref, theory422_opening_qualification=qualification,',1),
])
stage('prepare_successor_opening_v1.py',[
    ("E=R/'campaign-code/theory422/opening-engineering/proposed-helpers-v1'","E=Path(__file__).resolve().parent",1),
    ("pointer.get('campaign_index')==3","pointer.get('campaign_index')==4",1),
    ("==(420,421)","==(421,422)",1),
    ("closure['campaign']==420","closure['campaign']==421",1),
    ("portfolio['successor_campaign']==421","portfolio['successor_campaign']==422",1),
    ("contract['campaign']==421 and contract['campaign_index']==4","contract['campaign']==422 and contract['campaign_index']==5",1),
    ('campaign=421,previous_campaign=420,campaign_index=4','campaign=422,previous_campaign=421,campaign_index=5',1),
    ('# Reject before subprocess or input generation if420 has not closed.','# Reject before subprocess or input generation if421 has not closed.',1),
    (" tests=portfolio['tests'];need([t['ordinal']for t in tests]==list(range(1,90)),'Complete ordered89 required')"," need(portfolio==check(portfolio_ref),'Exact complete portfolio payload differs, including inherited full views')\n tests=portfolio['tests'];need([t['ordinal']for t in tests]==list(range(1,90)),'Complete ordered89 required')",1),
    (" closure_helper='campaign-code/theory421/publication-engineering/finish_campaign_v7.py'",""" qualification=checked(pointer['current_count_semantics_qualification'])
 closure_helper_ref=qualification['qualified_helper']
 need(re.fullmatch(r'campaign-code/theory421/publication-engineering/finish_campaign_v[1-9][0-9]*\\.py',closure_helper_ref['path'])is not None and pin(closure_helper_ref['path'])==closure_helper_ref,'Exact published421 closure implementation required')
 closure_adoption_ref=pin('campaign-code/theory421/root/closure-helper-adoption-v1.json')
 closure_adoption=checked(closure_adoption_ref)
 need(closure_adoption['root_adjudicated']is True and closure_adoption['automatic_promotions']==0 and closure_helper_ref in closure_adoption['implementations'],'Closure helper lacks exact root adoption')
 closure_helper=closure_helper_ref['path']""",1),
    ('\n validate_ready(pointer,ready,head)',"\n validate_ready(pointer,ready,head)\n need(ready['final_check_implementation']==closure_helper_ref,'Readiness implementation differs from actual published helper')",1),
    (" refs.update(views['complete_inputs'])"," refs.update(views['complete_inputs'])\n refs['actual_closure_helper_adoption']=closure_adoption_ref",1),
    (" return dict(counts=counts,roles=result,complete_inputs=refs)",""" anomaly=[(i,x)for i,x in enumerate(source_rows)if x['source_kind']=='literal'and str(x['source_id'])=='4'and x['consumer_test_ordinal']==87]
 need(len(anomaly)==1,'Inherited literal-source4/runtime87 anomaly must be retained exactly')
 i,row=anomaly[0]
 need(row['independent_execution_credit']==0 and row['original_source_predicate_closed']is False,'Metadata anomaly cannot earn execution or closure credit')
 anomaly_guard=dict(source_kind='literal',source_id=4,consumer_test_ordinal=87,full_record=dict(manifest=refs['source_consumer_probes'],json_pointer='/rows/'+str(i),full_record_preserved=True),qualification='Preserve this inherited service-count metadata consumer and its exact provenance; do not reinterpret it as an application of literal paper4 to runtime87.',independent_execution_credit=0,source_execution_credit=0,original_source_predicate_closed=False)
 return dict(counts=counts,roles=result,complete_inputs=refs,source4_runtime87_anomaly_guard=anomaly_guard)""",1),
    ("inherited_counts=views['counts'],role_views=views['roles']","inherited_counts=views['counts'],source4_runtime87_anomaly_guard=views['source4_runtime87_anomaly_guard'],role_views=views['roles']",1),
],source=R/'campaign-code/theory421/opening-engineering/prepare_successor_opening_v1.py')

manifest=dict(schema='Theory422OpeningHelperStage-v1',status='ADVISORY-ONLY',campaign=422,previous_campaign=421,successor_campaign=423,campaign_index=5,authorized_campaigns=[418,419,420,421,422],requested_campaign_count=5,helpers=rows,root_adjudicated=False,automatic_promotions=0,baseline_captured=False,actual421_clean_closure_observed=False,actual422_opening_performed=False,mathematical_execution_credit=0,source_execution_credit=0,authority_boundary='Preparation only. Install only after the clean421 observation; derive counts from the actually published final421 successor. Keep423 unopened and retain the same active enclosing goal until aggregate audit.')
manifest['qualifies_prior_stage']=pin(HERE/'opening-helper-stage-map-v1.json')
manifest['current_stage_revision']=2
manifest['qualification']='Current dynamic421 closure implementation and root adoption replace a frozen v7 filename; complete portfolio payload equality strengthens historical-view conservation beyond identity-union equality.'
freeze(HERE/'opening-helper-stage-map-v2.json',(json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode())
print(json.dumps(dict(status='ADVISORY-STAGED',helpers=len(rows),map=pin(HERE/'opening-helper-stage-map-v2.json'),campaign_opened=False,baseline_captured=False)))

#!/usr/bin/env python3
"""No-authority engineering check of operative successor conservation.

The32 attachment check consumes actual draft questions and parent contexts,
strictly as an isolated unadjudicated planning projection. Synthetic root
seals in the publication fixture are never actual root evidence. No Source,
owner, atlas/ledger/global/Git writes or mathematical promotion occurs.
"""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
from contextlib import redirect_stdout
import ast
import importlib.util
import io
import json
import runpy
import sys

sys.dont_write_bytecode=True
OWN=Path(__file__).resolve().parent
ROOT=OWN.parents[2]
C=runpy.run_path(str(OWN/'current-watch-draft-common-v3.py'))
require=C['require']
def write_receipt(name,value):
    require(name == 'publication-supplement-engineering-receipt-v3.json', 'Unexpected engineering output route')
    with (OWN/name).open('xb') as stream:
        stream.write((json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode())
    return C['pin'](OWN/name)
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
old=load('supplement_v2_unchanged',OWN/'publication-supplement-extension-v2.py')
new=load('supplement_v3_reviewable',OWN/'publication-supplement-extension-v3.py')
oldtree=ast.parse((OWN/'publication-supplement-extension-v2.py').read_text())
newtree=ast.parse((OWN/'publication-supplement-extension-v3.py').read_text())
oldnodes={n.name:ast.dump(n,include_attributes=False) for n in oldtree.body if isinstance(n,ast.FunctionDef)}
newnodes={n.name:ast.dump(n,include_attributes=False) for n in newtree.body if isinstance(n,ast.FunctionDef)}
require(set(oldnodes)==set(newnodes),'Function inventory changed')
changed=[name for name in oldnodes if oldnodes[name]!=newnodes[name]]
require(changed==['extend_successor_questions'],'Unrelated v2 serializer behavior changed')
#Run the preserved v2 synthetic publication checks against the enhanced module.
#Only the module filename changes; all original fixture expectations remain.
suite=(OWN/'publication-supplement-engineering-test-v2.py').read_text().replace('publication-supplement-extension-v2.py','publication-supplement-extension-v3.py')
namespace={'__file__':str(OWN/'publication-supplement-engineering-test-v3.py'),'__name__':'engineering_preserved_v2_fixture'}
stdout=io.StringIO()
with redirect_stdout(stdout):exec(compile(suite,'preserved-v2-engineering-fixture','exec'),namespace)
prior_result=json.loads(stdout.getvalue())
require(prior_result['status']=='PASS-synthetic-engineering-only','Preserved synthetic tests failed')
fixture=namespace['fixture'];bind=namespace['bind']
store,descriptor,owners,out,report,current,target,context=fixture()
dp,review,rp,op=bind(store,descriptor,owners)
args=(out,report,current,target,descriptor,dp,review,rp,owners,op,store.__getitem__,lambda p:False)
v2=old.extend_unpublished_plan(*args);v3=new.extend_unpublished_plan(*args)
require(v2==v3,'v2 atlas plan bytes/behavior changed')
#Freeze actual generic inventory function without calling its build or CLI.
sys.path.insert(0,str(ROOT/'campaign-code/theory368/scope-design'))
prepare=load('actual_generic_scope_inventory',ROOT/'campaign-code/theory368/scope-design/prepare_scope_v1.py')
recipe=load('actual_lossless_successor_recipe',ROOT/'campaign-code/theory368/scope-design/successor_recipe_v1.py')
recipe_path=OWN/'continuity-draft-lossless-recipe-v3.json'
base=recipe.materialize(json.loads(recipe_path.read_text()))
base_inventory=prepare.full_inventory(base)
baseparents,basefacets,baseoperative,_,_=base_inventory
proposal_path=OWN/'publication-supplement-descriptor-draft-v3.json'
proposal=json.loads(proposal_path.read_text())
#Contract simulation only. Its explicit synthetic root wrapper is not persisted
#as a root/publication/admission artifact. All candidate fields remain unchanged.
projection={'schema':'Theory368RootSourceReopeningSupplement-v2','adjudicated_by':'root',
    'automatic_promotions':0,'root_review':{'path':'SYNTHETIC-NOT-ACTUAL/root-review.json','bytes':0,'sha256':'0'*64},
    'questions':deepcopy(proposal['questions']),'engineering_fixture_only':True}
projection_bytes=new.data(projection)
projection_pin=new.byte_pin('SYNTHETIC-NOT-ACTUAL/draft-supplement-projection.json',projection_bytes)
before=deepcopy(base)
extended=new.extend_successor_questions(base,projection,projection_pin)
require(before==base,'Input scope mutated')
parents,facets,operative,_,_=prepare.full_inventory(extended)
expected={(q['id'],b['commitment_id']) for q in proposal['questions'] for b in q['parent_bindings']}
require(len(expected)==sum(len(q['parent_bindings']) for q in proposal['questions']),'Duplicate actual proposed bindings')
observed={(fid,cid) for fid,f in operative.items() if fid in {q['id'] for q in proposal['questions']} for cid in f['parents']}
require(observed==expected,'Generic inventory omitted supplemental operative binding')
oldpairs={(fid,cid) for fid,f in baseoperative.items() for cid in f['parents']}
allpairs={(fid,cid) for fid,f in operative.items() for cid in f['parents']}
require(allpairs==oldpairs|expected,'Old operative incidence conservation failed')
new_base_facets=C['read']('campaign-code/theory368/postchange/continuity-draft-all-new-facets-v3.json')['facets']
require(all(f['facet_id'] in operative for f in new_base_facets),'Base42 current facet omitted')
appended=0;canonical_refs=0;unicode_controls=0
oldby={q['commitment_id']:q for q in base['questions']}
for q in extended['questions']:
    oldq=oldby[q['commitment_id']]
    oldrows=oldq.get('current_facet_receiver_interpretations',[])
    rows=q.get('current_facet_receiver_interpretations',[])
    require(rows[:len(oldrows)]==oldrows,'Old current rows were rewritten')
    for row in rows[len(oldrows):]:
        appended+=1
        require(set(new.GUARD_KEYS)<=set(row['guards']) and row['current_remaining_operand'],'Guard/current operand omitted')
        require(row['parent_closed'] is False and row['full_parent_closed'] is False and row['actual_current_watch_execution_claimed'] is False and row['actual_current_watch_refs'] is None,'Unexecuted/broader closure claimed')
        require(row['original_parent_completion_test']==oldq['completion_test'],'Broader completion changed')
        for key in ('full_supplement_question','full_supplement_parent_binding','full_supplement_local_result'):
            ref=row[key]
            if ref is None:continue
            value=C['pointer'](projection,ref['json_pointer'])
            require(ref['canonical_sha256']==C['digest'](value),'Continuity Unicode canonical mismatch')
            if C['digest'](value)!=new.digest(value):unicode_controls+=1
            canonical_refs+=1
    allowed={'current_facet_receiver_interpretations','source_reopening_facets_from_theory368'}
    require({k:v for k,v in q.items() if k not in allowed}=={k:v for k,v in oldq.items() if k not in allowed},'Other parent field changed')
require(appended==len(expected),'Not exactly one operative append per binding')
#Explicit Unicode control independent of which actual proposal text is nonASCII.
question=deepcopy(projection['questions'][0]);question['guards']['variance']='chi → chi^m; Γ and π; strict arrows'
question['parent_bindings']=question['parent_bindings'][:1]
unicode_projection={**projection,'questions':[question]}
unicode_pin=new.byte_pin('SYNTHETIC-NOT-ACTUAL/unicode-projection.json',new.data(unicode_projection))
unicode_scope=new.extend_successor_questions(base,unicode_projection,unicode_pin)
cid=question['parent_bindings'][0]['commitment_id']
row=next(q for q in unicode_scope['questions'] if q['commitment_id']==cid)['current_facet_receiver_interpretations'][-1]
require(row['full_supplement_question']['canonical_sha256']==C['digest'](question) and C['digest'](question)!=new.digest(question),'Explicit Unicode guard control failed')
#Bounded hostile input checks.
negative=[]
def reject(label, fn):
    try:fn()
    except ValueError as exc:negative.append(dict(name=label,status='PASS-REJECTED',reason=str(exc)))
    else:raise AssertionError('Invalid successor input accepted: '+label)
reject('Repeated successor application',lambda:new.extend_successor_questions(extended,projection,projection_pin))
missing=deepcopy(projection);missing['questions'][0]['guards'].pop('variance')
reject('Missing variance guard',lambda:new.extend_successor_questions(base,missing,projection_pin))
wrong=deepcopy(projection);wrong['questions'][0]['parent_bindings'][0]['original_completion_test']='changed'
reject('Changed original parent completion',lambda:new.extend_successor_questions(base,wrong,projection_pin))
duplicate=deepcopy(projection);duplicate['questions'][0]['parent_bindings'].append(deepcopy(duplicate['questions'][0]['parent_bindings'][0]))
reject('Duplicate facet/parent binding',lambda:new.extend_successor_questions(base,duplicate,projection_pin))
counts={'base_parents':len(baseparents),'base_current_facets':len(baseoperative),'base_current_incidences':len(oldpairs),
    'supplement_directions':len(proposal['questions']),'supplement_parent_bindings':len(expected),
    'appended_current_interpretations':appended,'future_current_facets':len(operative),'future_current_incidences':len(allpairs),
    'preserved_base_new_facets':len(new_base_facets),'primary_plus_supplement_new_facets':len(new_base_facets)+len(proposal['questions']),
    'source_reopening_bindings':sum(len(q['parent_bindings']) for q in proposal['questions'] if q['origin_kind']=='source-reopening'),
    'receiver_local_bindings':sum(len(q['parent_bindings']) for q in proposal['questions'] if q['origin_kind']=='receiver-local-reopening')}
receipt=write_receipt('publication-supplement-engineering-receipt-v3.json',dict(schema='Theory368SuccessorOperativeSupplementEngineering-v3',status='PASS-ENGINEERING-ONLY',automatic_promotions=0,
    changed_functions=changed,all_other_v2_AST_definitions_unchanged=True,v2_atlas_plan_bytes_exact=True,
    preserved_v2_synthetic_suite=prior_result,counts=counts,exact_expected_binding_pairs=sorted(expected),exact_observed_operative_pairs=sorted(observed),
    generic_full_inventory_used=True,base42_plus_all4_pending_directions_preserved=True,
    canonical_reference_checks=canonical_refs,actual_nonASCII_reference_controls=unicode_controls,explicitUnicodeControlPassed=True,
    continuity_canonical_ensure_ascii=False,atlas_plan_canonical_ensure_ascii=True,
    negative_controls=negative,actual_draft_context_projection_only=True,synthetic_root_wrapper_is_not_actual_adjudication=True,
    actual_math_promotions=0,actual_Source_instances=0,actual_native_calls=0,actual_global_or_ledger_writes=0,
    all_original_fields_exact_or_append_prefix=True,all_current_watch_receipts_pending=True,
    helper=C['pin'](OWN/'publication-supplement-extension-v3.py'),preserved_v2_helper=C['pin'](OWN/'publication-supplement-extension-v2.py'),
    actual_draft_descriptor=C['pin'](proposal_path),actual_advisory_base_recipe=C['pin'](recipe_path),
    actual_generic_full_inventory_code=C['pin'](ROOT/'campaign-code/theory368/scope-design/prepare_scope_v1.py'),
    engineering_code=C['pin'](__file__),authoritative_successor_and_root_coverage_still_required=True))
print(json.dumps(dict(status='PASS-ENGINEERING-ONLY',counts=counts,receipt=receipt),indent=2))

#!/usr/bin/env python3
"""Read-only/static plus synthetic integrity test; never an actual publication.

Use frozen real question context bytes and paths inside synthetic collection
records. Synthetic owner/root/source capsules are engineering fixtures only.
No build_plan, actual atlas materialization, Source import, install or CLI apply.
"""
import ast
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
P = Path(__file__).resolve().parent
ROOT = P.parents[2]
CONTEXT = 'theory368-question-context-v1.json'
IMMUTABLE = 'theory368-question-context-v1-primary.json'
checks = []

def load_module(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

M = load_module('candidate_supplement4', P/'publication-supplement-extension-v4.py')
OLD = load_module('old_supplement3', P/'publication-supplement-extension-v3.py')
fixture_tree = ast.parse((P/'publication-supplement-engineering-test-v2.py').read_text())
fixture_ns = {'M': M, 'copy': copy}
exec(compile(ast.Module(body=[n for n in fixture_tree.body if isinstance(n, ast.FunctionDef) and n.name in {'fixture','bind'}], type_ignores=[]), '<synthetic-fixture-functions-only>', 'exec'), fixture_ns)
serializer_tree = ast.parse((P/'publication-draft-publisher-serialize-v2.py').read_text())
build = next(n for n in serializer_tree.body if isinstance(n, ast.FunctionDef) and n.name == 'build_plan')
start = next(i for i,n in enumerate(build.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='context_path' for t in n.targets))
end = next(i for i,n in enumerate(build.body) if isinstance(n,ast.FunctionDef) and n.name=='evidence')
assert start < end
routing = compile(ast.Module(body=build.body[start:end],type_ignores=[]), '<actual-candidate-alias-block-only>', 'exec')
actual_spec = json.loads((P/'publication-draft-publisher-spec-v2.json').read_text())
input_pin = actual_spec['artifact_copies'][CONTEXT]
input_raw = (ROOT/input_pin['path']).read_bytes()
assert M.byte_pin(input_pin['path'],input_raw) == input_pin
context = json.loads(input_raw)
adj_pin = actual_spec['required_root_scientific_adjudication']
assert M.byte_pin(adj_pin['path'], (ROOT/adj_pin['path']).read_bytes()) == adj_pin
context.update(adjudicated_by='root', authoritative=True, root_publication_adoption=adj_pin,
    inactive_proposal=input_pin, automatic_promotions=0)
for flag in ['activation_review_pending','requires_root_publication_adoption']:
    if flag in context: context[flag]=False
real_context_bytes = M.data(context)
assert len(context['rows']) == 63 and context['counts']['total_contexts'] == 987
checks.append('actual frozen input pin verified; exact base context adoption bytes reconstructed without build_plan')

def make_fixture(fixed=True):
    store,d,owners,out,report,current,target,_ = fixture_ns['fixture']()
    rows=context['rows']
    out[CONTEXT]=real_context_bytes
    template=copy.deepcopy(d['questions'][0]); card_template=copy.deepcopy(d['source_cards'][0])
    d['questions']=[]; d['source_cards']=[]
    for i,paper in enumerate(sorted(M.PAPERS)):
        card=copy.deepcopy(card_template)
        card.update(id='synthetic-card-'+str(i),paper_id=paper)
        for field in ['source_ref']:
            pp='SYNTHETIC/new-source-'+str(i)
            store[pp]=M.data({'synthetic':str(i)})
            card[field]=M.byte_pin(pp,store[pp])
        d['source_cards'].append(card)
    for i in range(4):
        q=copy.deepcopy(template)
        q.update(id='synthetic-question-'+str(i),family_id='synthetic-family-'+str(i),
            origin_kind='source-reopening' if i<3 else 'receiver-local-reopening',
            source_card_ids=['synthetic-card-'+str(i)] if i<3 else ['old-card-0'])
        q['parent_bindings']=[]
        for row in rows[i*8:(i+1)*8]:
            q['parent_bindings'].append({'commitment_id':row['commitment_id'],'original_parent':row['original_parent'],
                'original_question':row['question'],'original_completion_test':row['completion_test'],
                'receiver_interpretation':'synthetic retained receiver interpretation',
                'next_probe':'synthetic pending probe','parent_closed':False})
        q['scoped_local_result']={'id':'synthetic-local-'+str(i),'title':'Synthetic local capsule',
            'statement':'Synthetic engineering result; no mathematical assertion',
            'receiver_scope':'synthetic scope','output_sort':'SyntheticOutput','debt':'synthetic debt',
            'family_id':q['family_id'],'typed_inputs':['SyntheticInput'],'guards':copy.deepcopy(q['guards']),
            'nonclaims':['No actual mathematics/source theorem'],'authority_class':'computational',
            'proof':copy.deepcopy(q['bounded_evidence'][0]['pin']),'additional_evidence':[],
            'automatic_promotions':0,'semantic_executable':False,'executor':None,'new_native_ports':0,
            'source_theorem_imported':False,'full_parent_closed':False}
        d['questions'].append(q)
    final_spec=copy.deepcopy(actual_spec)
    frozen_science=[copy.deepcopy(c) for c in final_spec['components'] if not c['slug'].startswith('question-')]
    frozen_schema_coord=copy.deepcopy((final_spec['schemas'],final_spec['coordinates']))
    if fixed:
        exec(routing,{'out':out,'final_spec':final_spec})
    assert [c for c in final_spec['components'] if not c['slug'].startswith('question-')]==frozen_science
    assert (final_spec['schemas'],final_spec['coordinates'])==frozen_schema_coord
    question_components=[c for c in final_spec['components'] if c['slug'].startswith('question-')]
    assert len(question_components)==63
    out['theory368-publication-spec.json']=M.data(final_spec)
    proof=IMMUTABLE if fixed else CONTEXT
    pin={'path':proof,'sha256':hashlib.sha256(out[proof]).hexdigest()}
    target={c:[] for c in M.COLS}
    target['nodes']=[{'id':'synthetic-base-node-'+str(i),'synthetic':True} for i in range(65)]+[
        {'id':'t368-'+c['slug'],'carrier':proof,'evidence':copy.deepcopy(pin),'synthetic':True} for c in question_components]
    target['edges']=[{'id':'synthetic-base-edge-'+str(i),'synthetic':True} for i in range(177)]+[
        {'id':'synthetic-question-component-edge-'+str(i),'evidence':copy.deepcopy(pin),'synthetic':True} for i in range(63)]
    target['proof_routes']=[{'id':'synthetic-base-route-'+str(i),'synthetic':True} for i in range(44)]+[
        {'id':'synthetic-question-route-'+str(i),'carrier':proof,'evidence':copy.deepcopy(pin),'synthetic':True} for i in range(63)]
    target['residual_signatures']=[{'id':'synthetic-base-residual-'+str(i),'synthetic':True} for i in range(107)]
    target.update(new_counts={'nodes':128,'edges':240,'higher_cells':0,'proof_routes':107,'residual_signatures':107},
        question_context=proof,global_frontiers=[],phase_grouped_work_records={'first':41872,'last':41895,'count':24,
        'records':[{'work':i} for i in range(41872,41896)]})
    out[M.FINAL]=M.data({'target_semantic_digest':M.digest(target),'top_level_overlay':{k:v for k,v in target.items() if k not in M.COLS},'collections':{c:{'target_length':len(target[c])} for c in M.COLS}})
    # Replace a padding output, keeping exact base inventory (64 or65).
    padding=next(p for p in out if p.startswith('SYNTHETIC/base-output-'))
    del out[padding]
    out['work-41895.md']=('\n'.join('[synthetic question '+str(i)+']('+c['proof']+')' for i,c in enumerate(question_components))+'\n').encode()
    assert len(out)==(65 if fixed else 64)
    dp,review,rp,op=fixture_ns['bind'](store,d,owners)
    return store,d,owners,out,report,current,target,dp,review,rp,op

def extend(f,m=M,exists=lambda p:False):
    store,d,owners,out,report,current,target,dp,review,rp,op=f
    return m.extend_unpublished_plan(out,report,current,target,d,dp,review,rp,owners,op,store.__getitem__,exists)

def bad_pins(target,out):
    result=[]
    for col in ['nodes','edges','proof_routes']:
        for row in target[col]:
            pin=row.get('evidence')
            if pin and pin['path'] in {CONTEXT,IMMUTABLE}:
                if hashlib.sha256(out[pin['path']]).hexdigest()!=pin['sha256']:
                    result.append((col,row['id']))
    return result

oldf=make_fixture(False)
oldcombined,_,_,oldtarget=extend(oldf,OLD)
assert len(bad_pins(oldtarget,oldcombined))==189
assert oldtarget['question_context']==CONTEXT
checks.append('hostile original v1/v3 defect reproduced: all189 physical question pins stale after current context replacement')
f=make_fixture(True)
before=copy.deepcopy(f)
combined,report,current,target=extend(f)
assert f==before
base=f[6]; baseout=f[3]
assert len(combined)==78 and report['planned_outputs']==78
assert {c:len(target[c]) for c in M.COLS}=={'nodes':136,'edges':276,'higher_cells':0,'proof_routes':115,'residual_signatures':115}
assert not bad_pins(target,combined)
actual_question_pins=[r['evidence'] for c in ['nodes','edges','proof_routes'] for r in base[c] if r.get('evidence',{}).get('path')==IMMUTABLE]
assert len(actual_question_pins)==189
assert all(p['sha256']==hashlib.sha256(combined[p['path']]).hexdigest() for p in actual_question_pins)
assert combined['work-41895.md'].count((']('+IMMUTABLE+')').encode())==63
assert combined[IMMUTABLE]==real_context_bytes and combined[IMMUTABLE]==baseout[CONTEXT]
assert combined[CONTEXT]!=combined[IMMUTABLE]
assert base['question_context']==IMMUTABLE and target['question_context']==CONTEXT
assert json.loads(combined[CONTEXT])['counts']['total_contexts']==1019
assert len(json.loads(combined['theory368-external-sourcecards-v1.json'])['cards'])==38
assert json.loads(combined['theory368-publication.json'])['written_contracts']==76
assert report['source_reopening_counts']['parent_bindings']==32
assert report['source_reopening_counts']['scoped_local_results']==4
assert all(target[c][:len(base[c])]==base[c] for c in M.COLS)
manifest=json.loads(combined[M.FINAL])
assert manifest['parent_manifest_sha256']==hashlib.sha256(combined[M.PRIMARY]).hexdigest()
assert manifest['top_level_overlay']['question_context']==CONTEXT
assert json.loads(combined[M.PRIMARY])['top_level_overlay']['question_context']==IMMUTABLE
assert json.loads(combined[M.PRIMARY])['target_semantic_digest']==M.digest(base)
new_nodes=target['nodes'][len(base['nodes']):]
assert len(new_nodes)==8 and all(r['semantic_executable'] is False and r['automatic_promotions']==0 for r in new_nodes)
assert sum(r['authority_class']=='pending-research-question' for r in new_nodes)==4
assert sum(r['authority_class']=='computational' for r in new_nodes)==4
assert all(r.get('executor') is None and not r.get('source_theorem_imported',False) and not r.get('full_parent_closed',False) for r in new_nodes)
assert manifest['target_semantic_digest']==M.digest(target)
for c in M.COLS:
    segment=manifest['deltas'][c]
    raw=combined[segment['path']]
    assert hashlib.sha256(raw).hexdigest()==segment['file_sha256']
    delta=[json.loads(row) for row in raw.splitlines()]
    assert [r['ordinal'] for r in delta]==list(range(len(base[c]),len(target[c])))
    assert manifest['collections'][c]['target_collection_digest']==M.digest(target[c])
    assert len({r['id'] for r in target[c]})==len(target[c])
assert report['global_writes']==0 and report['Source_owner_instances']==0 and report['native_constructor_calls']==0
assert report['authoritative_publication'] is False and report['explicit_apply_still_required'] is True
checks.append('fixed actual context bytes: all189 SHA pins +63 work links resolve immutable primary; current overlay routes1019 contexts')
checks.append('exact final136/276/0/115 counts,4pending+4local,32bindings,38cards,76contracts,78outputs; append-only prefixes/ordinals/digests')
checks.append('actual alias AST preserves44 scientific components,44schemas,20coordinates; input plan immutable; no Source/native/write gates')

def rejection(label, mutate, exists=lambda p:False):
    ff=make_fixture(True)
    mutate(ff)
    try: extend(ff,exists=exists)
    except ValueError as e:
        checks.append(label+': rejected ('+str(e)+')')
    else: raise AssertionError('Hostile control passed: '+label)

rejection('unequal prebuilt primary',lambda ff:ff[3].__setitem__(IMMUTABLE,b'collision\n'))
rejection('missing prebuilt primary',lambda ff:ff[3].pop(IMMUTABLE))
rejection('changed root review payload',lambda ff:ff[8].__setitem__('automatic_promotions',1))
rejection('active Source owner',lambda ff:ff[2].__setitem__('active_source_owner_count',1))
rejection('already installed final manifest',lambda ff:None,lambda p:p==M.FINAL)
def duplicate(ff):
    t=ff[6];t['nodes'][0]['id']='t368-source-reopening-synthetic-question-0'
    ff[3][M.FINAL]=M.data({'target_semantic_digest':M.digest(t),'collections':{c:{'target_length':len(t[c])} for c in M.COLS}})
rejection('duplicate new/base semantic ID',duplicate)
def noncontext_alias(ff):
    out=ff[3]; padding=next(p for p in out if p.startswith('SYNTHETIC/base-output-'))
    del out[padding]
    out['theory368-external-sourcecards-v1-primary.json']=out['theory368-external-sourcecards-v1.json']
rejection('noncontext primary stage collision',noncontext_alias)
oldtree=ast.parse((P/'publication-supplement-extension-v3.py').read_text())
newtree=ast.parse((P/'publication-supplement-extension-v4.py').read_text())
function=lambda tree,name:ast.dump(next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name),include_attributes=False)
assert function(oldtree,'extend_successor_questions')==function(newtree,'extend_successor_questions')
checks.append('successor extend_successor_questions AST unchanged from v3 operative implementation')
print(json.dumps({'schema':'Theory368PrimaryContextIntegrityFixSyntheticReceipt-v1','status':'PASS-engineering-only',
    'automatic_promotions':0,'actual_context_input_pin':input_pin,'actual_adopted_primary_context_pin':M.byte_pin(IMMUTABLE,real_context_bytes),
    'checks':checks,'physical_question_pins_verified':189,'work_links_verified':63,'historical_stale_pins_reproduced':189,
    'planned_combined_outputs':len(combined),'final_new_counts':report['planned_new_counts'],
    'context_incidents':1019,'global_writes':0,'Source_owner_instances':0,'native_constructor_calls':0,
    'actual_build_plan_calls':0,'actual_atlas_materialization_calls':0,'root_adoption_still_required':True,
    'non_claim':'Synthetic engineering collections/root seals/source capsules only; frozen real context bytes used solely for physical-path/hash integrity.'},indent=2,sort_keys=True))

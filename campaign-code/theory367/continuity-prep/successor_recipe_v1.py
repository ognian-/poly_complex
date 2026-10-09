"""Lossless compact successor recipes; no global, ledger or atlas writes.

Every old question is referenced once. New parent/facet local input is appended.
materialize() returns a standard ResearchCommitmentScope-v1 in memory for root
to publish or pass to the existing commitment checker. Original evidence fields
are never silently overwritten to fit the newer current ontology.
"""
from copy import deepcopy
from pathlib import Path
import argparse
import json
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT, Resolver, digest, pin, read, write_new

OPENING='campaign-code/theory367/execution-scope-v1.json'
ASSIGNMENT='campaign-code/theory367/scope-design/assignment-view-v1.json'
FORBIDDEN_PARENT_FIELDS={'commitment_id','question','completion_test','original_registered_next_action','lines','dependencies','watch_lines','watch_inputs'}
METADATA_OVERRIDES={'scope_id','opening_event_count','opening_prefix','execution_status','carried_commitment_ids','must_attempt_commitment_ids','execution_batches','current_search_configuration','current_manual','frozen_completed_watch_configuration','prospective_complete_predecessor_scope','prospective_complete_successor','parent_complete_scope','parent_scope','documentation_parent_scope'}

def build_recipe(additions=None):
    a=read(ASSIGNMENT)
    rows=[dict(commitment_id=cid,full_original_parent=parent['full_parent'],
               full_original_question=parent['question'],completion_test=parent['completion_test'],
               append_fields={},pending=True) for cid,parent in a['parents'].items()]
    out=dict(schema='Theory367LosslessSuccessorRecipe-v1',automatic_promotions=0,
        authority='advisory construction recipe; no successor commitment registered automatically',
        original_scope=pin(OPENING),assignment=pin(ASSIGNMENT),scope_registry=a['scopes'],
        inherited_nonparent_fields='Every original top-level field is inherited once from original_scope; listed root metadata overrides remain explicitly distinct.',
        scope_metadata_overrides={},parents=rows,new_discovered_facets=[],
        conservation_counts=a['counts'],root_adjudication=None,all_original_broader_parents_pending=True,
        rule='Immutable original whole scope plus typed append-only parent/top-level additions; root-adjudicated new facets attach only to original parents.')
    if additions:
        d=read(additions)
        if d.get('schema')!='Theory367SuccessorAdditions-v1' or d.get('adjudicated_by')!='root' or d.get('automatic_promotions')!=0:
            raise ValueError('explicit root-adjudicated successor additions required')
        parents={r['commitment_id']:r for r in rows}
        for change in d.get('parents',[]):
            cid=change['commitment_id']
            if cid not in parents:raise ValueError('new child/parent requires explicit separate root registry adjudication')
            if FORBIDDEN_PARENT_FIELDS & set(change['append_fields']):raise ValueError('original question/action/guards/promises cannot be replaced')
            parents[cid]['append_fields']=deepcopy(change['append_fields'])
        metadata=d.get('scope_metadata_overrides',{})
        if set(metadata)-METADATA_OVERRIDES:raise ValueError('unsupported scope metadata replacement')
        out['scope_metadata_overrides']=metadata
        out['new_discovered_facets']=deepcopy(d.get('new_discovered_facets',[]))
        if len({f['facet_id']for f in out['new_discovered_facets']})!=len(out['new_discovered_facets']):raise ValueError('duplicate new discovered facets')
        for facet in out['new_discovered_facets']:
            if not facet.get('question') or not facet.get('remaining_operand') or not facet.get('guards') or not facet.get('evidence') or not facet.get('parents'):
                raise ValueError('new facet missing question/operand/guards/proof/original parent binding')
            if set(facet['parents'])-set(parents):raise ValueError('new facet invents parent commitment')
            if facet.get('automatic_promotions')!=0:raise ValueError('new facet authority invariant')
        out['root_adjudication']=pin(additions)
    return out

def materialize(recipe):
    if recipe.get('schema')!='Theory367LosslessSuccessorRecipe-v1' or recipe.get('automatic_promotions')!=0:
        raise ValueError('lossless successor recipe required')
    resolver=Resolver(recipe['scope_registry']);resolver.verify_pin(recipe['original_scope']);scope=deepcopy(read(recipe['original_scope']['path']))
    by_id={q['commitment_id']:q for q in scope['questions']}
    if set(by_id)!={r['commitment_id']for r in recipe['parents']}:raise ValueError('recipe dropped or invented parents')
    for row in recipe['parents']:
        old=resolver.resolve(row['full_original_parent']);q=by_id[row['commitment_id']]
        if q!=old or q['question']!=row['full_original_question'] or q['completion_test']!=row['completion_test']:
            raise ValueError('original parent question/completion/record changed')
        for key,value in row['append_fields'].items():
            if key in FORBIDDEN_PARENT_FIELDS:raise ValueError('cannot replace original authority/action/watch fields')
            if key not in q:q[key]=deepcopy(value)
            elif isinstance(q[key],list) and isinstance(value,list):q[key]+=deepcopy(value)
            elif isinstance(q[key],dict) and isinstance(value,dict):
                if set(q[key])&set(value):raise ValueError('existing dictionary keys cannot be overwritten')
                q[key].update(deepcopy(value))
            else:raise ValueError('scalar field replacement forbidden: '+key)
    if set(recipe['scope_metadata_overrides'])-METADATA_OVERRIDES:raise ValueError('unsupported metadata replacement')
    scope.update(deepcopy(recipe['scope_metadata_overrides']))
    scope['theory367_lossless_recipe']=dict(original_scope=recipe['original_scope'],root_adjudication=recipe['root_adjudication'],automatic_promotions=0)
    scope['new_discoveries_from_theory367']=dict(facets=deepcopy(recipe['new_discovered_facets']),automatic_promotions=0)
    for facet in recipe['new_discovered_facets']:
        for cid in facet['parents']:
            q=by_id[cid]
            q.setdefault('accepted_actual_math_facets_from_theory367',[]).append(deepcopy(facet))
    return scope

def conservation_check(recipe):
    scope=materialize(recipe);opening=read(recipe['original_scope']['path']);counts=recipe['conservation_counts']
    base={q['commitment_id']:q for q in opening['questions']};current={q['commitment_id']:q for q in scope['questions']}
    lost=[]
    for cid,old in base.items():
        new=current[cid]
        for key,value in old.items():
            if isinstance(value,list):
                if new.get(key,[])[:len(value)]!=value:lost.append([cid,key])
            elif isinstance(value,dict):
                if any(new.get(key,{}).get(k)!=v for k,v in value.items()):lost.append([cid,key])
            elif new.get(key)!=value:lost.append([cid,key])
    if lost:raise ValueError('lossy successor: '+str(lost))
    return dict(schema='Theory367SuccessorRecipeConservation-v1',automatic_promotions=0,status='PASS',
        original_scope=recipe['original_scope'],original_parent_count=len(base),
        opening_counts=counts,original_questions_actions_guards_proofs_watches_preserved=True,
        old_fields_lost=lost,new_root_adjudicated_facets=len(recipe['new_discovered_facets']),
        materialized_bytes=len(json.dumps(scope,sort_keys=True,ensure_ascii=False).encode()),
        serialization_note='The compact recipe contains one whole opening pin, whole-parent references and local additions; full scope materialized once in memory.',
        authority='conservation only; substantive campaign attempts and ledger closure remain separate',
        full_scope_closed=False)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--additions')
    parser.add_argument('--recipe-output',required=True)
    parser.add_argument('--receipt-output',required=True)
    args=parser.parse_args()
    recipe=build_recipe(args.additions);receipt=conservation_check(recipe)
    recipe_ref=write_new(ROOT/args.recipe_output,recipe);receipt['recipe']=recipe_ref
    write_new(ROOT/args.receipt_output,receipt)
    print({k:receipt[k]for k in ['status','original_parent_count','new_root_adjudicated_facets','old_fields_lost']})

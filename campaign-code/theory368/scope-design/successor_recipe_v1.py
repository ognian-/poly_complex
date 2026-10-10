"""Portable append-only successor construction, without global writes.

The whole opening is pinned once. materialize() produces one standard scope in
memory for root to publish; older questions, variants, proofs and obligations
are never silently edited to fit a newer ontology.
"""
from copy import deepcopy
from pathlib import Path
import argparse

from common_v1 import ROOT, OWN, pin, read, reference, Resolver, write_new, zero_invariant

OPENING = 'planning/after-theory367/scope-v1.json'
VIEW = 'campaign-code/theory368/scope-design/assignment-view-v1.json'
FORBIDDEN = {'commitment_id','question','completion_test','original_registered_next_action',
             'lines','dependencies','watch_lines','watch_inputs'}
OVERRIDES = {'scope_id','opening_event_count','opening_prefix','execution_status',
    'carried_commitment_ids','must_attempt_commitment_ids','execution_batches',
    'baseline','clean_campaign_baseline','campaign_baseline_requirement',
    'current_search_configuration','current_manual','frozen_completed_watch_configuration',
    'prospective_complete_predecessor_scope','prospective_complete_successor',
    'parent_complete_scope','parent_scope','documentation_parent_scope',
    'closure_evidence'}


def build_recipe(additions=None, scope_path=OPENING, view_path=VIEW):
    scope, view = read(scope_path), read(view_path)
    if view['scopes']['opening'] != pin(scope_path):
        raise ValueError('Assignment must bind the exact whole opening')
    rows = [dict(commitment_id=cid, full_original_parent=p['full_parent'],
        full_original_question=p['question'], completion_test=p['completion_test'],
        append_fields={}, original_broader_parent_pending=True)
        for cid,p in view['parents'].items()]
    out = dict(schema='Theory368LosslessSuccessorRecipe-v1', automatic_promotions=0,
        authority='Advisory lossless publication recipe; only root adjudication admits additions.',
        original_scope=pin(scope_path), assignment=pin(view_path),
        scope_registry=view['scopes'], original_scope_id=scope['scope_id'],
        parents=rows, scope_metadata_overrides={}, new_discovered_facets=[],
        root_adjudication=None, opening_conservation_counts=view['counts'],
        all_nonparent_historical_fields_inherited_once=True,
        full_original_questions_guards_proofs_watches_and_variants_preserved=True)
    if additions is not None:
        d = read(additions)
        if d.get('schema') != 'Theory368RootSuccessorAdditions-v1' or d.get('adjudicated_by') != 'root':
            raise ValueError('Explicit root-reviewed typed additions required')
        zero_invariant(d)
        by_id = {r['commitment_id']:r for r in rows}
        for change in d.get('parents', []):
            cid = change['commitment_id']
            if cid not in by_id or FORBIDDEN & set(change['append_fields']):
                raise ValueError('Cannot invent/narrow an original parent or replace original watches')
            by_id[cid]['append_fields'] = deepcopy(change['append_fields'])
        metadata = d.get('scope_metadata_overrides', {})
        if set(metadata) - OVERRIDES:
            raise ValueError('Unsupported execution metadata replacement')
        out['scope_metadata_overrides'] = deepcopy(metadata)
        out['new_discovered_facets'] = deepcopy(d.get('new_discovered_facets', []))
        if len({f['facet_id'] for f in out['new_discovered_facets']}) != len(out['new_discovered_facets']):
            raise ValueError('Duplicate accepted new facet')
        for f in out['new_discovered_facets']:
            for field in ('question','remaining_operand','guards','evidence','parents'):
                if not f.get(field):
                    raise ValueError('Accepted facet lacks ' + field)
            if set(f['parents']) - set(by_id) or f.get('full_parent_closed') is not False:
                raise ValueError('New facet cannot invent/close a broader original parent')
        out['root_adjudication'] = pin(additions)
    return out


def materialize(recipe):
    if recipe.get('schema') != 'Theory368LosslessSuccessorRecipe-v1':
        raise ValueError('Wrong recipe schema')
    zero_invariant(recipe)
    resolver = Resolver(recipe['scope_registry'])
    resolver.verify_pin(recipe['original_scope'])
    scope = deepcopy(read(recipe['original_scope']['path']))
    by_id = {q['commitment_id']:q for q in scope['questions']}
    if set(by_id) != {r['commitment_id'] for r in recipe['parents']}:
        raise ValueError('Original parent lost/invented')
    for row in recipe['parents']:
        q = by_id[row['commitment_id']]
        if resolver.resolve(row['full_original_parent']) != q or q['question'] != row['full_original_question'] or q['completion_test'] != row['completion_test']:
            raise ValueError('Original whole parent changed')
        for key, value in row['append_fields'].items():
            if key in FORBIDDEN:
                raise ValueError('Forbidden original-question/watch replacement')
            if key not in q:
                q[key] = deepcopy(value)
            elif isinstance(q[key], list) and isinstance(value, list):
                q[key] += deepcopy(value)
            elif isinstance(q[key], dict) and isinstance(value, dict) and not set(q[key]) & set(value):
                q[key].update(deepcopy(value))
            else:
                raise ValueError('Existing scalar or dictionary replacement forbidden: ' + key)
    if set(recipe['scope_metadata_overrides']) - OVERRIDES:
        raise ValueError('Unsupported metadata override')
    scope.update(deepcopy(recipe['scope_metadata_overrides']))
    if recipe['root_adjudication'] is not None:
        resolver.verify_pin(recipe['root_adjudication'])
        scope['theory368_lossless_recipe'] = dict(original_scope=recipe['original_scope'],
            root_adjudication=recipe['root_adjudication'], automatic_promotions=0)
        scope['new_discoveries_from_theory368'] = dict(facets=deepcopy(recipe['new_discovered_facets']), automatic_promotions=0)
        for facet in recipe['new_discovered_facets']:
            for cid in facet['parents']:
                by_id[cid].setdefault('accepted_actual_math_facets_from_theory368', []).append(deepcopy(facet))
    return scope


def conservation_check(recipe):
    opening = read(recipe['original_scope']['path'])
    current = materialize(recipe)
    by_id = {q['commitment_id']:q for q in current['questions']}
    lost = []
    for old in opening['questions']:
        new = by_id[old['commitment_id']]
        for key,value in old.items():
            actual = new.get(key)
            retained = (actual[:len(value)] == value if isinstance(value,list) and isinstance(actual,list)
                        else all(k in actual and actual[k] == v for k,v in value.items()) if isinstance(value,dict) and isinstance(actual,dict)
                        else actual == value)
            if not retained:
                lost.append([old['commitment_id'],key])
    if lost:
        raise ValueError('Lossy successor: ' + str(lost))
    return dict(schema='Theory368LosslessSuccessorConservation-v1', status='PASS',
        automatic_promotions=0, original_scope=recipe['original_scope'],
        original_parent_count=len(by_id), opening_counts=recipe['opening_conservation_counts'],
        original_fields_lost=lost, new_root_accepted_facets=len(recipe['new_discovered_facets']),
        no_addition_recipe_roundtrip_equal=(current == opening if recipe['root_adjudication'] is None else None),
        closure_claimed=False, authority='Conservation only; actual attempt/closure/atlas evidence remains separate.')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--additions')
    p.add_argument('--recipe-output', required=True)
    p.add_argument('--receipt-output', required=True)
    a = p.parse_args()
    recipe = build_recipe(a.additions)
    receipt = conservation_check(recipe)
    receipt['recipe'] = write_new(a.recipe_output, recipe)
    write_new(a.receipt_output, receipt)
    print({k:receipt[k] for k in ('status','original_parent_count','new_root_accepted_facets','no_addition_recipe_roundtrip_equal')})

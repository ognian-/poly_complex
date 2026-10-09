"""Independent read-only conservation and discovery-action review, no Source."""
from copy import deepcopy
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREP = HERE.parent
sys.path.insert(0, str(PREP))
from successor_recipe_v1 import materialize


def read(path):
    p = ROOT / path
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)


def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    v1_path = 'campaign-code/theory367/continuity-prep/root-selected-successor-facets-v1.json'
    v2_path = 'campaign-code/theory367/continuity-prep/root-selected-successor-facets-v2.json'
    reading_path = 'campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json'
    opening_path = 'campaign-code/theory367/execution-scope-v1.json'
    template_path = 'campaign-code/theory367/continuity-prep/successor-recipe-template-v1.json'
    old, new, reading, opening, recipe = map(read, [v1_path,v2_path,reading_path,opening_path,template_path])
    assert len(new['facets']) == 38 and len(old['facets']) == 37
    assert new['facets'][:37] == old['facets']
    assert new['append_only_predecessor'] == pin(v1_path)
    parents = {q['commitment_id']:q for q in opening['questions']}
    assert len(parents) == 63
    fids = [f['facet_id'] for f in new['facets']]
    assert len(set(fids)) == len(fids)
    verified = {}
    for facet in new['facets']:
        assert type(facet['automatic_promotions']) is int and facet['automatic_promotions'] == 0
        assert facet['full_parent_closed'] is False
        assert facet['question'] and facet['remaining_operand'] and facet['guards'] and facet['evidence']
        assert set(facet['parents']) <= set(parents)
        assert len(set(facet['parents'])) == len(facet['parents'])
        for ref in facet['evidence']:
            actual = pin(ref['path'])
            assert actual['sha256'] == ref['sha256'], ref['path']
            if 'bytes' in ref: assert actual['bytes'] == ref['bytes']
            verified[ref['path']] = actual
    assert sum(len(f['parents'])for f in new['facets']) == 88

    # Materialize only in memory, preserving every inherited parent and
    # top-level test/route/candidate field. This does not install a successor.
    augmented = deepcopy(recipe)
    augmented['new_discovered_facets'] = deepcopy(new['facets'])
    prospective = materialize(augmented)
    actual_parents = {q['commitment_id']:q for q in prospective['questions']}
    assert set(actual_parents) == set(parents)
    for cid, old_parent in parents.items():
        for key, value in old_parent.items():
            assert actual_parents[cid][key] == value, (cid,key)
        assert actual_parents[cid]['question'] == old_parent['question']
        assert actual_parents[cid]['completion_test'] == old_parent['completion_test']
        assert actual_parents[cid]['status'] == old_parent['status']
    for key,value in opening.items():
        if key != 'questions': assert prospective[key] == value, key
    attachments = 0
    for facet in new['facets']:
        for cid in facet['parents']:
            matches = [f for f in actual_parents[cid]['accepted_actual_math_facets_from_theory367'] if f['facet_id'] == facet['facet_id']]
            assert matches == [facet]
            attachments += 1

    # Verify the actual manual display observations, without reexecuting
    # historical constructions or relabeling the observation as training.
    assert reading['training_ESS'] == reading['independently_useful_training_examples'] == 0
    assert len(reading['manual_rows']) == 6 and len(reading['residual_crowding_rows']) == 4
    actions = []
    manual_observations = []
    for row in reading['manual_rows']:
        assert row['parent'] in parents
        for flag in ('first_origin_claimed','native_execution_claimed','new_theorem_from_ranking'):
            assert row[flag] is False
        assert type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0
        assert row['display_visibility_label'] in ('useful-existing-partial','guarded-candidate')
        assert row['receiver_local_argument'] and row['next_action']
        watch = row['actual_watch'];actual = pin(watch['path'])
        assert actual['sha256'] == watch['sha256'];verified[watch['path']] = actual
        result = read(watch['path'])['actual_query']
        identifier = row['source_record']['id']
        after = [r['source_record']for r in result['reviewed_metadata_families']['discovery_portfolio']]
        assert sum(r == row['source_record'] for r in after) == 1
        before = [r['id'] for r in result['raw_source_result']['metadata']['portfolio']]
        assert identifier not in before
        assert result['reviewed_metadata_families']['native_checker_calls'] == 0
        manual_observations.append(dict(parent=row['parent'],source_id=identifier,
                                       absent_from_original_four_metadata_slots=True,
                                       visible_in_current_family_slots=True,
                                       display_label=row['display_visibility_label']))
        # Proposed root-local append only: preserve the actual source/action,
        # rather than relying on an unrelated broad facet or a search-parent
        # evidence pointer to remember this accepted cross-lineage connection.
        actions.append(dict(commitment_id=row['parent'],append_fields={
            'accepted_current_search_actions_from_theory367':[deepcopy(row)]}))
    for row in reading['residual_crowding_rows']:
        assert row['parent'] in parents and row['bound'] and row['reopening']
        watch = row['actual_watch'];actual = pin(watch['path'])
        assert actual['sha256'] == watch['sha256'];verified[watch['path']] = actual
        result = read(watch['path'])['actual_query']
        ids = [r['source_record']['id']for r in result['reviewed_metadata_families']['discovery_portfolio']]
        assert ids == row['visible_ids'] and len(ids) == 4
        assert all('RESIDUAL-question-'+row['parent'] in ident for ident in ids[1:])
    receipt = dict(schema='Theory367IndependentSuccessorActionReview-v1',status='PASS',
        authority='read-only conservation/actionability review; no mathematical promotion or installed closure',
        automatic_promotions=0,source_instances_opened=0,global_mutations=False,
        facets=38,parent_attachments=88,original_parents=63,
        original_parent_fields_preserved=True,original_nonparent_tests_routes_candidates_preserved=True,
        old37_facets_preserved_exactly=True,broad_parent_closures=0,
        actual_installed_successor_reviewed=False,
        manual_historical_observations=manual_observations,bounded_residual_display_observations=4,
        training_ESS=0,independently_useful_training_examples=0,
        actionable_refinement='Attach all six selected historical source/action rows to their exact original parents in the final successor; this does not require new parents or a new campaign.',
        pending_atlas_representation='A typed pending record linked to search-prospective-cross-lineage is appropriate for the four-query residual-display diagnosis. Preserve current config/data hashes while Sources are open; do not call the new pending record indexed or executable before actual publication.',
        pins=[pin(p)for p in [v1_path,v2_path,reading_path,opening_path,template_path,
            'campaign-code/theory367/continuity-prep/root_successor_additions_v1.py',
            'campaign-code/theory367/continuity-prep/root_partial_ranking_review_v1.py',
            'campaign-code/theory367/continuity-prep/successor_recipe_v1.py']]+list(verified.values()))
    proposal=dict(schema='Theory367IndependentProposedParentSearchActionAppend-v1',
                  authoritative=False,adjudication='root approval and final integration required',
                  automatic_promotions=0,parents=actions,
                  evidence=pin(reading_path),broader_parent_closures=0)
    for name,value in [('review-receipt-v1.json',receipt),('proposed-six-parent-actions-v1.json',proposal)]:
        with (HERE/name).open('x')as stream:
            json.dump(value,stream,sort_keys=True,indent=2);stream.write('\n')
    print(json.dumps(dict(status='PASS',facets=38,attachments=88,original_parents=63,
                          source_instances=0,proposed_parent_action_rows=6),sort_keys=True))


if __name__ == '__main__':main()

"""Offline comparison of the complete merged actual CURRENT367 watch.

The receipt supplies both original and continuation raw paths. This module
does not import the live backend or create a Source owner.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'recurrent'))
from common_v1 import ROOT, Resolver, digest, pin, read, walk, write_new
from evaluate_current_pool_v1 import evaluate


def evaluate_merged(receipt_path, readiness_path, manual_labels_path):
    receipt = read(receipt_path)
    if receipt.get('status') != 'PASS' or any(type(receipt.get(key)) is not int or receipt[key] != 0 for key in ('native_checker_calls', 'automatic_promotions')):
        raise ValueError('complete actual native-zero PASS receipt required')
    if not receipt.get('all_actual_owners_closed') or not receipt.get('actual_instance_closed'):
        raise ValueError('all actual owners must be closed before offline final evaluation')
    resolver = Resolver({})
    for key in ('configuration', 'backend', 'immutable_requests', 'previous_intentional_failed_closed_receipt', 'execution_refinement'):
        resolver.verify_pin(receipt[key])
    for ref in receipt['worker_receipts']:
        resolver.verify_pin(ref)
        owner = read(ref['path'])
        if owner.get('status') != 'PASS' or not owner.get('actual_instance_closed'):
            raise ValueError('worker failure or open owner preserved; final evaluation withheld')
    requests = read(receipt['immutable_requests']['path'])
    if isinstance(requests, dict):
        requests = requests['requests']
    rows = receipt['requests']
    expected_ids = [row['request_id'] for row in requests]
    actual_ids = [row['request_id'] for row in rows]
    if len(expected_ids) != 277 or len(set(expected_ids)) != 277 or actual_ids != expected_ids:
        raise ValueError('merged receipt must cover every immutable request exactly once in frozen order')
    if receipt.get('captured_branches') != 277 or receipt.get('uncaptured_branches') != 0 or receipt.get('unexpected_error_branches'):
        raise ValueError('merged current capture is incomplete')
    paths = []
    raw_paths = set()
    request_lookup = {}
    for expected, row in zip(requests, rows):
        resolver.verify_pin(row['raw'])
        path = row['raw']['path']
        if path in raw_paths:
            raise ValueError('same raw capture used for two requests')
        raw_paths.add(path)
        capture = read(path)
        if capture.get('status') != 'PASS' or capture.get('request_id') != expected['request_id']:
            raise ValueError('raw capture is not a complete actual PASS for this request')
        if capture['frozen_proposal'] != expected:
            raise ValueError('frozen request changed in actual raw capture')
        if any(row.get(key) != expected[key] for key in ('kind', 'identity', 'query')) or row.get('parents') != expected['target_parent_ids']:
            raise ValueError('merged row changed immutable request metadata')
        if capture['actual_query']['question'] != expected['query']:
            raise ValueError('actual query differs from immutable request')
        for _, branch in walk(capture['actual_query']):
            for key in ('automatic_promotions', 'native_checker_calls', 'native_constructor_calls'):
                if key in branch and (type(branch[key]) is not int or branch[key] != 0):
                    raise ValueError('raw current branch has a changed typed native/promotion boundary')
        paths.append(path)
        request_lookup[path] = row
    kinds = Counter(row['kind'] for row in rows)
    if kinds['parent'] != 63 or kinds['new-science'] != 32:
        raise ValueError('complete original parent and frozen science coverage required')
    old_receipt = read(receipt['previous_intentional_failed_closed_receipt']['path'])
    old_rows = old_receipt['requests']
    actual_by_id = {row['request_id']: row for row in rows}
    if len(old_rows) != 14 or any(actual_by_id[row['request_id']]['raw'] != row['raw'] for row in old_rows):
        raise ValueError('original fourteen completed actual raw branches must remain unchanged')
    result = evaluate(paths, readiness_path)
    family_map_ref = dict(path='theory367-metadata-family-map-v1.json', sha256=pin('theory367-metadata-family-map-v1.json')['sha256'])
    resolver.verify_pin(family_map_ref)
    family_map = read(family_map_ref['path'])
    if family_map.get('adjudicated_by') != 'root' or family_map.get('automatic_promotions') != 0:
        raise ValueError('root-reviewed exact metadata family map required')
    exact_families = {}
    for family in family_map['families']:
        for ident in family['exact_metadata_ids']:
            if ident in exact_families:
                raise ValueError('duplicate exact family metadata ID')
            exact_families[ident] = family
    def api_digest(value):
        return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode()).hexdigest()
    for record in result['records']:
        actual = read(record['payload']['path'])['actual_query']
        arm = actual['reviewed_metadata_families']
        if arm['family_map'] != family_map_ref or arm['policy'].get('lineage_quota') is not False:
            raise ValueError('changed exact-family binding or unplanned lineage quota')
        if arm['pool_digest'] != api_digest(arm['full_scored_metadata']) or arm['query_digest'] != api_digest(actual['question']):
            raise ValueError('actual Source API pool/query export digest changed')
        groups = {}
        for scored in arm['full_scored_metadata']:
            ident = scored['source_record']['id']
            family = exact_families.get(ident)
            if scored['reviewed_family_reference'] != family or scored['display_family_id'] != (family['family'] if family else 'occurrence:'+ident):
                raise ValueError('metadata grouping is not the frozen exact root-reviewed family binding')
            if scored.get('family_is_mathematical_equivalence') is not False:
                raise ValueError('metadata display family cannot assert mathematical equivalence')
            groups.setdefault(scored['display_family_id'], []).append(ident)
        if groups != arm['display_groups'] or len(arm['selection_trace']) != len(arm['full_scored_metadata']):
            raise ValueError('full sibling groups or selection trace missing')
        record['source_api_exported_pool_digest'] = arm['pool_digest']
        record['source_api_exported_query_digest'] = arm['query_digest']
        record['canonical_digest_convention'] = 'Sorted compact JSON, UTF-8, ensure_ascii=False, allow_nan=False; commitment/reference canonicalization.'
        record['source_api_digest_convention'] = 'Sorted compact JSON, UTF-8, ensure_ascii=True, allow_nan=False; unchanged Source API export convention.'
    result['reviewed_exact_family_binding_verified'] = True
    result['source_api_export_helper'] = pin('apoly/theory367_source.py')
    result['merged_actual_watch'] = pin(receipt_path)
    result['previous_failed_closed_watch'] = receipt['previous_intentional_failed_closed_receipt']
    result['complete_watch_coverage'] = dict(total=277, original_parents=63, new_science=32,
        original_branches_reused_without_replay=14, fresh_disjoint_branches=263,
        request_kind_counts=dict(sorted(kinds.items())), raw_capture_paths_unique=True,
        immutable_request_identity_preserved=True, all_actual_owners_closed=True)
    labels = read(manual_labels_path)
    if labels.get('adjudicated_by') != 'root' or type(labels.get('automatic_promotions')) is not int or labels['automatic_promotions'] != 0:
        raise ValueError('manual labels require explicit root adjudication')
    if len(labels['manual_rows']) != 6 or len({row['parent'] for row in labels['manual_rows']}) != 6:
        raise ValueError('six distinct bounded root manual parent labels required')
    if any(row['display_visibility_label'] not in ('useful-existing-partial', 'guarded-candidate') for row in labels['manual_rows']):
        raise ValueError('manual visibility label is outside the frozen allowed enum')
    if len(labels['residual_crowding_rows']) != 4 or len({row['parent'] for row in labels['residual_crowding_rows']}) != 4:
        raise ValueError('four distinct bounded residual-crowding readings required')
    resolver.verify_document(labels)
    result['manual_label_packet'] = pin(manual_labels_path)
    records_by_path = {r['payload']['path']: r for r in result['records']}
    manual_records = []
    for label in labels['manual_rows']:
        watch_path = label['actual_watch']['path']
        record = records_by_path[watch_path]
        if request_lookup[watch_path]['kind'] != 'parent' or request_lookup[watch_path]['identity'] != label['parent']:
            raise ValueError('manual label parent does not match actual request')
        ident = label['source_record']['id']
        if label.get('first_origin_claimed') or label.get('native_execution_claimed') or label.get('new_theorem_from_ranking'):
            raise ValueError('visibility labels cannot become mathematical or first-origin claims')
        actual = read(watch_path)['actual_query']
        matching = [r for r in actual['reviewed_metadata_families']['full_scored_metadata'] if r['source_record']['id'] == ident]
        if len(matching) != 1 or matching[0]['source_record'] != label['source_record']:
            raise ValueError('manual label is not the unchanged actual source record')
        manual_records.append(dict(parent=label['parent'], actual_watch=label['actual_watch'], source_record=label['source_record'],
            display_visibility_label=label['display_visibility_label'], in_raw_score_top4=ident in record['raw_top4_ids'],
            in_reviewed_family_top4=ident in record['family_top4_ids'], raw_rank=matching[0]['lexical']['raw_rank'],
            receiver_local_argument=label['receiver_local_argument'], next_action=label['next_action'],
            authority='root manual reading of historical partial or candidate visibility',
            held_out=False, first_origin_claimed=False, native_execution_claimed=False, automatic_promotions=0))
    crowding_records = []
    for label in labels['residual_crowding_rows']:
        watch_path = label['actual_watch']['path']
        record = records_by_path[watch_path]
        if record['family_top4_ids'] != label['visible_ids']:
            raise ValueError('bounded residual-crowding label differs from actual display')
        crowding_records.append(dict(label, held_out=False, automatic_promotions=0))
    counts = Counter(row['display_visibility_label'] for row in manual_records)
    result['manual_labels'] = dict(useful_existing_partial=counts['useful-existing-partial'], guarded_candidate=counts['guarded-candidate'],
        residual_crowding=len(crowding_records), records=manual_records, residual_crowding_records=crowding_records,
        held_out=False, temporal_holdout_evaluated=False, whole_lineage_holdout_evaluated=False,
        independently_useful_training_examples=0, training_ESS=0,
        label_scope='Post-freeze root readings of historical visibility; separate from held-out usefulness or training examples.')
    result['retained_failure_boundary'] = dict(original_closed_status=old_receipt['status'],
        original_unexpected_error_branches=old_receipt['unexpected_error_branches'],
        intentional_interruption=receipt['original_interruption'], failed_receipt_rewritten=False)
    result['native_checker_calls'] = 0
    result['automatic_promotions'] = 0
    result['training_ESS'] = 0
    result['metrics']['empty_eligible_pools'] = sum(row['eligible_raw_count'] == 0 for row in result['records'])
    result['leakage_audit'] = dict(learned_policy_evaluated=False, held_out_usefulness_claimed=False,
        root_manual_labels_post_freeze=True, repeated_query_facet_and_history_companions_are_independent_samples=False,
        question_metadata_matches_are_mathematical_evidence=False,
        temporal_and_whole_lineage_splits='Frozen in evaluation-plan-v1; disabled because no independently adjudicated training export or learned policy exists.',
        mathematical_family_sample_count=0, training_effective_sample_size=0)
    result['training_readiness_gate'] = dict(supervised_ranking=False, return_conditioning=False, reinforcement_learning=False,
        reason='Post-freeze visibility labels do not supply independent downstream construction outcomes or a held-out gain under equal native checker budget.',
        reopening='Obtain independently adjudicated receiver-local construction labels across independent source/adapter lineages, group every proof/check/guard/atlas companion by whole mathematical origin, and validate temporal and whole-lineage holdouts against the symbolic baseline under an equal checker budget.')
    result['current_family_crowding_guard'] = 'Exact reviewed family grouping preserves top1 and all source guards, but four inspected literal queries still expose three distinct residual-history IDs. Further family bindings need separate review; no current grouping/default changes follow from this evaluation.'
    result['evaluator'] = pin(__file__)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--receipt', required=True)
    parser.add_argument('--ready', required=True)
    parser.add_argument('--manual-labels', default='campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = evaluate_merged(args.receipt, args.ready, args.manual_labels)
    write_new(ROOT / args.output, result)
    print(dict(metrics=result['metrics'], complete_watch_coverage=result['complete_watch_coverage'],
        manual_labels={k: result['manual_labels'][k] for k in ('useful_existing_partial', 'guarded_candidate', 'residual_crowding', 'training_ESS')}))

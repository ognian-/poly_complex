"""Equal-limit, model-free visibility comparison; zero native checker calls."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import theory358_adjudication as old
import theory359_binding_search as new


def ref(path):
    p = ROOT / path
    return dict(path=path, sha256=sha256(p.read_bytes()).hexdigest(), bytes=p.stat().st_size)


def compact(result):
    # Sort/interface/evidence fields resolve through the pinned 46-row registry.
    return [dict(id=r['id'], lexical_overlap=r['lexical_overlap']) for r in result['matches']]


def rank(matches, identity):
    return next((i for i, r in enumerate(matches, 1) if r['id'] == identity), None)


def main():
    frozen = json.loads((OUT / 'query-freeze.json').read_text())
    assert sha256((OUT / 'query-freeze.json').read_bytes()).hexdigest() == (OUT / 'query-freeze.sha256').read_text().split()[0]
    historical_resolutions = []
    for pin in frozen['pins']:
        if ref(pin['path']) == pin:
            continue
        if pin['path'] in ('search-current.json', 'search-manual.md'):
            historical = subprocess.run(['git', 'show', frozen['baseline_commit'] + ':' + pin['path']],
                                        cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
            if sha256(historical).hexdigest() == pin['sha256'] and len(historical) == pin['bytes']:
                historical_resolutions.append(dict(path=pin['path'], commit=frozen['baseline_commit'], sha256=pin['sha256']))
                continue
        raise ValueError('changed frozen input: ' + pin['path'])
    rows, _ = old.records()
    byid = {r['id']: r for r in rows}
    def family(identity):
        return byid[identity]['native_binding']['interface']
    packets = []
    cases = [(name, c) for name in ('literal_questions', 'known_port_contexts', 'known_port_declared_intents') for c in frozen[name]]
    for group, case in cases:
        case_packet = dict(case_id=case['case_id'], group=group, query_ref='query-freeze.json#' + group + '/' + case['case_id'], comparisons=[])
        if 'commitment_id' in case:
            case_packet['commitment_id'] = case['commitment_id']
        for limit in frozen['evaluation_limits']:
            baseline = old.query(case['question'], limit=limit)
            repaired = new.query(case['question'], limit=limit, **case.get('declared_intent', {}))
            old_matches, new_matches = compact(baseline), compact(repaired)
            if limit == max(frozen['evaluation_limits']):
                case_packet.update(old_at_max_limit=old_matches, new_at_max_limit=new_matches)
            item = dict(limit=limit, old_profile_count=len(old_matches), new_profile_count=len(new_matches),
                        profile_order_changed=[x['id'] for x in old_matches] != [x['id'] for x in new_matches],
                        new_status=repaired['status'], new_declared_intent=repaired['declared_intent'],
                        old_selected_families=len({family(x['id']) for x in old_matches}),
                        new_selected_families=len({family(x['id']) for x in new_matches}),
                        new_candidate_rows=repaired['candidate_record_count'],
                        new_candidate_families=repaired['candidate_family_count'],
                        new_retained_profile_refs=sum(len(f['profiles']) for f in repaired['retained_family_profiles']),
                        selected_id_overlap=len({x['id'] for x in old_matches} & {x['id'] for x in new_matches}),
                        native_checker_calls_per_arm=0)
            expected = case.get('expected_binding_id')
            if expected:
                interface = byid[expected]['native_binding']['interface']
                item.update(expected_binding_id=expected, old_profile_rank=rank(old_matches, expected),
                            new_profile_rank=rank(new_matches, expected),
                            old_family_rank=next((i for i, m in enumerate(old_matches, 1) if family(m['id']) == interface), None),
                            new_family_rank=next((i for i, m in enumerate(new_matches, 1) if family(m['id']) == interface), None),
                            expected_sibling_reference_retained=any(p['id'] == expected for f in repaired['retained_family_profiles'] for p in f['profiles']))
            case_packet['comparisons'].append(item)
        packets.append(case_packet)
    controls = []
    for case in frozen['controls']:
        try:
            result = new.query(case['question'], limit=case.get('limit', 4), **case.get('declared_intent', {}))
            observed = result['status']
            count = len(result['matches'])
        except ValueError:
            observed, count = 'ValueError', 0
        controls.append(dict(case_id=case['case_id'], expected=case['expected'], observed=observed,
                             passed=observed == case['expected'] and count == 0,
                             matches=count, native_checker_calls=0))
    assert all(c['passed'] for c in controls)
    aggregates = []
    for limit in frozen['evaluation_limits']:
        literal = [next(x for x in p['comparisons'] if x['limit'] == limit) for p in packets if p['group'] == 'literal_questions']
        contexts = [next(x for x in p['comparisons'] if x['limit'] == limit) for p in packets if p['group'] == 'known_port_contexts']
        aggregates.append(dict(limit=limit, literal_question_count=len(literal),
                               literal_profile_order_changed=sum(x['profile_order_changed'] for x in literal),
                               old_literal_family_slots=sum(x['old_selected_families'] for x in literal),
                               new_literal_family_slots=sum(x['new_selected_families'] for x in literal),
                               old_context_known_profiles_visible=sum(x['old_profile_rank'] is not None for x in contexts),
                               new_context_known_profiles_visible=sum(x['new_profile_rank'] is not None for x in contexts),
                               old_context_known_families_visible=sum(x['old_family_rank'] is not None for x in contexts),
                               new_context_known_families_visible=sum(x['new_family_rank'] is not None for x in contexts)))
    common_pins = [ref('campaign-code/theory359/search/query-freeze.json'), ref('apoly/theory359_binding_search.py'), ref('tests/test_theory359_binding_search.py'), ref('campaign-code/theory359/search/evaluate.py')]
    receipt = dict(schema='Theory359BindingVisibilityComparison-v1', automatic_promotions=0,
                   baseline_commit=frozen['baseline_commit'], input_freeze=common_pins[0],
                   historical_baseline_pin_resolutions=historical_resolutions,
                   pins=common_pins[1:], old_registry=frozen['pins'][3],
                   code_arms=['apoly/theory358_adjudication.py:query', 'apoly/theory359_binding_search.py:query'],
                   registry_rows_before=46, registry_rows_after=46, constructors_replayed=0,
                   source_corpus_reading=False, source_federation_runtime_replay=False,
                   source_federation_preservation='Adapter tests preserve exact question/limit, every source field and disagreement; inherited code is unchanged.',
                   checker_budget_per_arm=0, source_reading_budget_per_arm=0,
                   manual_adjudication_budget_per_arm=0, row_scan_budget_per_arm=46,
                   retained_references_are_selected_profile_successes=False,
                   limits=frozen['evaluation_limits'], aggregates=aggregates,
                   profile_address_encoding='Store each ordering once at maximum16; smaller limits are exact prefixes. Other row fields resolve through pinned registry.',
                   comparisons=packets, controls=controls,
                   authority='computational advisory retrieval checks; root integration pending',
                   broad_semantic_gain=False, first_origin_discovery_claimed=False,
                   benchmark_conclusions=False,
                   reopening_conditions=['New exact declaration or receiver', 'New independently adjudicated producer', 'Changed index schema or fixed retrieval budget'])
    (OUT / 'comparison.json').write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    trajectory = dict(schema='Theory359ModelFreeVisibilityPolicyReceipt-v1', automatic_promotions=0,
                      experiment='rank unchanged reviewed binding references, not native construction actions',
                      comparison=ref('campaign-code/theory359/search/comparison.json'), pins=common_pins,
                      arms=receipt['code_arms'], checker_budget_per_arm=0,
                      source_reading_budget_per_arm=0, manual_adjudication_budget_per_arm=0,
                      row_scan_budget_per_arm=46,
                      deterministic_actions=['freeze literal question', 'tokenize declared visible fields', 'reject conflicting or unavailable exact declaration', 'rank interface families', 'retain bounded profiles and complete sibling references', 'emit typed feedback'],
                      raw_query_records=71, equal_limit_episodes=213, hostile_controls=15,
                      independent_commitment_groups=63, execution_interface_groups=len({new._family(r) for r in rows}),
                      independent_mathematical_families='not established by execution-interface proxy',
                      companion_quotient='Four contexts and four declared-intent cases are diagnostics of four inherited commitment groups; three limits are budget repetitions, not independent samples.',
                      effective_sample_size_claimed=False, fitted_model=None, learned_training=False,
                      return_conditioned_or_reinforcement_gate='closed; no stable reward or prospective holdout evidence',
                      leakage_audit=dict(expected_ids_used_for_scoring=False, source_cards_used_for_scoring=False,
                                         authority_or_benchmark_verdict_used_for_scoring=False,
                                         feature_fields=list(new.INDEX_FIELDS),
                                         row_id_role='deterministic final tie-break only',
                                         source_freeze='all63 literal questions predate repair; known-port contexts are retrospective and labelled',
                                         companion_receipts_count_as_independent=False),
                      temporal_holdout=dict(evaluated=False, advantage_claimed=False, reason='Current known-port visibility regression; prospective labels absent'),
                      whole_lineage_holdout=dict(evaluated=False, advantage_claimed=False, reason='No trained policy; interface groups do not certify independent mathematical lineages'),
                      hostile_abstention=dict(passed=sum(c['passed'] for c in controls), total=len(controls), native_calls=0),
                      useful_partial_constructions='No constructions executed; references expose previously adjudicated partial ports only.',
                      scope='representation and deterministic cheap-baseline improvement under recurring trajectory protocol item3',
                      nonclaims=frozen['nonclaims'])
    (OUT / 'policy-receipt.json').write_text(json.dumps(trajectory, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(aggregates=aggregates, controls_passed=sum(c['passed'] for c in controls), comparison=ref('campaign-code/theory359/search/comparison.json'), policy=ref('campaign-code/theory359/search/policy-receipt.json')), indent=2))


if __name__ == '__main__':
    main()

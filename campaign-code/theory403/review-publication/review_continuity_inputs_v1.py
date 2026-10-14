#!/usr/bin/env python3
"""Independently reconstruct discussion and cross-lane preservation requirements."""
from pathlib import Path
from hashlib import sha256
import collections, gzip, json

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory403/'

def read(path):
    raw=(ROOT/path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def write(path,obj):
    raw=(json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    target=ROOT/path
    if target.exists(): assert target.read_bytes()==raw, 'Refuse changed immutable review'
    else: target.write_bytes(raw)

def main():
    addendum_path=D+'root/discussion-context-addenda-v1.json'
    proposal_path=D+'continuity-opening/discussion-integration-proposal-v1.json'
    opening_path=D+'root/operative-opening-view-v1.json'
    handoff_path=D+'integral-history/literal-facet-handoff-v1.json.gz'
    addendum,proposal,opening,handoff=map(read,[addendum_path,proposal_path,opening_path,handoff_path])
    proposed={t['id']:t for t in proposal['tests']}
    seen=[];samples=[]
    for row in addendum['rows']:
        for context in row['additions']['root_theory403_discussion_contexts']:
            test=proposed[context['facet_id']]
            pair=[row['commitment_id'],context['facet_id']]
            assert pair in test['proposed_new_binding_pairs']
            assert pair in opening['operative_pairs']
            assert pair not in opening['completed_local_pairs']
            assert context['explicit_prospective_request']==test['question']
            assert context['next_exact_test']==test['next_exact_test']
            assert context['bounded_completion_predicate']==test['bounded_completion_predicate']
            assert context['hostile_controls']==test['hostile_controls']
            assert context['reopening_inputs']==test['reopening_inputs']
            assert context['current_remaining_operand']==test['missing_registered_producer']
            assert context['request_origin']==test['source_question']
            assert context['automatic_promotions']==0 and context['full_raw_facet_preserved'] is True
            seen.append(pair)
    expected=[pair for test in proposed.values() for pair in test['proposed_new_binding_pairs']]
    assert sorted(seen)==sorted(expected) and len(set(map(tuple,seen)))==37
    assert len({facet for _,facet in seen})==12
    for ordinal,aspect in [
        (76,'A fixed marked class solver does not establish arbitrary geometric marking certification or uniform inverse bounds.'),
        (78,'A complete abstract 40-class basis does not supply the missing 16 projective divisor-product equations.'),
        (79,'Signed octic alternatives and wrong-K-class rejection establish the bounded example; general composition, saturation, exceptional corrections and descent remain required.'),
        (80,'The same-object algebraic translation family is not full semiregularity or all Hodge-preserving directions.'),
        (83,'Compact normalized de Rham cup data and punctured native carriers require an actual geometric comparison before identifying Hodge filtrations.'),
        (84,'Exact rational-recognition uniqueness with a denominator bound does not prove that an approximated number is rational.'),
        (85,'Certified dyadic quadrature of the genuine geometric period does not identify the original Cantor generator with a geometric period operator.'),
        (87,'Retrieval success must be checked after actual publication; historical miss counts are bounded by the exact frozen queries.')]:
        test=next(t for t in proposed.values() if t['ordinal']==ordinal)
        samples.append(dict(ordinal=ordinal,id=test['id'],parents=test['parent_ids'],
                            full_next_exact_test=test['next_exact_test'],independent_scope_guard=aspect))
    cross=[r for r in handoff['rows'] if r['crosslane_original_producer_pass_still_required']]
    assert len(cross)==52
    groups=collections.defaultdict(list)
    for row in cross:
        assert row['literal_predicate_fully_executed'] is False
        assert row['full_parent_closed'] is False
        assert set(row['changed_test_ordinals']).isdisjoint(row['original_changed_producer_test_ordinals'])
        groups[tuple(row['original_changed_producer_test_ordinals'])].append(row)
    assert sorted(map(len,groups.values()))==[1,21,30]
    cross_groups=[]
    for ordinals,rows in sorted(groups.items()):
        sample=rows[0]
        cross_groups.append(dict(count=len(rows),required_current_producer_ordinals=list(ordinals),
          exact_pairs=[[r['commitment_id'],r['facet_id']] for r in rows],
          representative=dict(commitment_id=sample['commitment_id'],facet_id=sample['facet_id'],
             integral_changed_test_ordinals=sample['changed_test_ordinals'],
             exact_historical_variant=sample['exact_historical_variant'],
             original_qualified_binding=sample['current_root_qualified_binding'],
             written_remaining_operands=sample['specific_remaining_operands']),
          root_integration_requirement='Consume current results from the required original producer ordinals and preserve their actual receiver guards; the nearby integral construction alone cannot count as the literal original pass.'))
    old={tuple(p) for p in opening['completed_local_pairs']};pending={tuple(p) for p in opening['operative_pairs']}
    historical={tuple(p) for p in opening['all_historical_pairs']}
    assert len(old)==128 and len(pending)==2293 and len(historical)==2421
    assert not old&pending and old|pending==historical
    assert len({c for c,f in pending})==63
    out=dict(schema='Theory403IndependentContinuityInputReview-v1',status='PASS-ADVISORY',
      automatic_promotions=0,independent_of_primary=True,
      sources=[pin(p) for p in [addendum_path,proposal_path,opening_path,handoff_path]],
      exact_discussion_bindings=37,exact_discussion_facets=12,all_literal_tests_and_guards_preserved=True,
      inherited_completed_inputs=128,opening_pending_bindings=2293,broad_parents_pending=63,
      discussion_scope_samples=samples,crosslane_rows=52,crosslane_groups=cross_groups,
      final_root_selection_and_continuity_review_pending=True,
      conclusion='The opening and primary handoffs conserve the literal questions. Final closure requires a separate exact review of root selection, root continuity, and successor bytes.')
    write(D+'review-publication/continuity-input-review-v1.json',out)
    print(json.dumps(dict(status=out['status'],discussion_bindings=37,crosslane_rows=52,crosslane_groups=[g['count'] for g in cross_groups])))

if __name__=='__main__':main()

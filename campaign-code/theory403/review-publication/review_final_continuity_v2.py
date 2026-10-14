#!/usr/bin/env python3
"""Final independent literal-preservation review; no authority installation."""
from pathlib import Path
from hashlib import sha256
import argparse, collections, gzip, json, sys

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory403/'
sys.path[:0]=[str(ROOT/D/'publication-prep'),str(ROOT/D/'publication-engineering')]
from review_count_view_v1 import review_count_view
from derive_context_counts_v1 import derive_counts

cache={};pincache={}
def read(path):
    if isinstance(path,dict):
        assert pin(path['path'])=={k:path[k]for k in ('path','bytes','sha256')}
        path=path['path']
    if path not in cache:
        raw=(ROOT/path).read_bytes()
        cache[path]=json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
    return cache[path]

def pin(path):
    target=ROOT/path;st=target.stat()
    identity=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    if path in pincache and pincache[path][0]==identity:return pincache[path][1]
    raw=target.read_bytes();after=target.stat()
    assert identity==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_ctime_ns),'Input changed while pinning'
    ref=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
    if path in pincache:cache.pop(path,None)
    pincache[path]=identity,ref
    return ref

def resolve(ref):
    value=read(ref['manifest'])
    for key in ref['json_pointer'].strip('/').split('/') if ref['json_pointer'] else []:
        value=value[int(key)]if isinstance(value,list)else value[key.replace('~1','/').replace('~0','~')]
    return value

def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def write(path,obj):
    raw=(json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
    target=ROOT/path
    if target.exists():assert target.read_bytes()==raw,'Refuse changed immutable review'
    else:target.write_bytes(raw)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--continuity',default=D+'review-continuity/advisory-packet-v2.json')
    parser.add_argument('--output',default=D+'review-publication/local-binding-review-v2.json')
    args=parser.parse_args()
    packet=read(args.continuity)
    scope=read(D+'execution-scope-v2.json')
    opening=read(scope['operative_binding_view'])
    selected_ref=packet['root_selected'];selected=read(selected_ref)['records'];byordinal={r['ordinal']:r for r in selected}
    assert set(byordinal)==set(range(1,88))
    assert all(not r['full_parent_closed'] and r['original_completion_tests_pending']for r in selected)
    assert packet['new_whole_binding_closures']==0
    coverage=read(packet['complete_binding_supplement'])
    lifecycle=read(packet['local_debt_lifecycle'])
    oldlife=read(scope['local_debt_lifecycle'])
    pending={tuple(p)for p in opening['operative_pairs']}
    oldcompleted={tuple(p)for p in opening['completed_local_pairs']}
    assert pairs(coverage['rows'])==pending and len(coverage['rows'])==2293
    assert lifecycle['completed_bindings']==oldlife['completed_bindings']
    assert pairs(lifecycle['completed_bindings'])==oldcompleted and len(oldcompleted)==128
    assert len({c for c,f in pending})==63
    assert all(not r['facet_closed']and not r['broader_parent_closed']for r in coverage['rows'])
    assert lifecycle['all_broad_original_parents_pending'] is True
    # Shared literal variants must be just as broad as their exact row, not a
    # nearby parent's shorter predicate with identical title/question text.
    for row in coverage['rows']:
        variant=resolve(row['receiver_local_argument']['literal_variant_adjudication'])
        assert variant['literal_question']==row['original_question'],row['commitment_id']
        assert variant['literal_completion_test']==row['original_completion_test'],(row['commitment_id'],row['facet_id'])
        assert variant['complete_literal_question_answered'] is False
        assert not row['receiver_local_argument']['full_original_predicate_supplied']
    # Every one of the 37 discussion occurrences retains every test clause.
    proposal=read(D+'continuity-opening/discussion-integration-proposal-v1.json')
    expected={tuple(pair):test for test in proposal['tests']for pair in test['proposed_new_binding_pairs']}
    actual={(r['commitment_id'],r['facet_id']):r for r in coverage['rows']if(r['commitment_id'],r['facet_id'])in expected}
    assert set(actual)==set(expected)and len(actual)==37
    for pair,row in actual.items():
        test=expected[pair]
        assert row['original_question']==test['question']
        assert row['original_completion_test']==test['bounded_completion_predicate']
        assert row['original_discussion_all_clauses']==test['next_exact_test']
        assert row['original_discussion_hostile_controls']==test['hostile_controls']
        assert row['current_residual']['exact_missing_original_operands']==test['next_exact_test']
    # The 52 delegated rows must actually consume their original producers,
    # with no promotion of the integral lane's unrelated changed arithmetic.
    integral=read(D+'integral-history/literal-facet-handoff-v1.json.gz')['rows']
    cross={ (r['commitment_id'],r['facet_id']):r for r in integral if r['crosslane_original_producer_pass_still_required']}
    crossrows=read(coverage['crosslane_interfaces'])['rows'];assert pairs(crossrows)==set(cross)and len(crossrows)==52
    samples=[]
    for row in crossrows:
        pair=row['commitment_id'],row['facet_id'];old=cross[pair]
        assert row['full_original_predicate_executed'] is False
        donors=[resolve(ref)for ref in row['current_qualified_crosslane_producers']]
        assert sorted(d['ordinal']for d in donors)==sorted(old['original_changed_producer_test_ordinals']),pair
        for donor in donors:
            record=resolve(donor['current_selected_record'])
            assert record==byordinal[donor['ordinal']]
            assert donor['guards']==record['guards']and donor['remaining_operand']==record['remaining_operand']
        if not any(s['original_required_ordinals']==old['original_changed_producer_test_ordinals']for s in samples):
            samples.append(dict(commitment_id=pair[0],facet_id=pair[1],original_required_ordinals=old['original_changed_producer_test_ordinals'],actual_qualified_donors=[d['record_id']for d in donors],remaining_interfaces=[d['remaining_operand']for d in donors]))
    # Source arrays are exact prefixes; source-scoped applications stay open.
    sources=read(packet['source_followups']);oldsources=read(scope['complete_current_inputs']['source_followups'])
    assert sources['source_actions']==oldsources['source_actions']and len(sources['source_actions'])==46
    assert sources['additional_source_followups'][:40]==oldsources['additional_source_followups']
    assert len(sources['additional_source_followups'])==50
    source_rows=read(packet['source_consumer_probes'])['rows']
    sourcekeys=[(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows]
    assert len(set(sourcekeys))==len(sourcekeys)
    sourceobligations=read(D+'continuity-opening/source-obligations-v1.json')
    expectedsource=read(sourceobligations['inherited_source_consumer_mapping'])['rows']
    expectedkeys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in expectedsource}
    assert set(sourcekeys[:255])==expectedkeys and len(expectedkeys)==255
    assert all(r['original_source_predicate_closed'] is False for r in source_rows)
    # New source families are retained even where execution remains a guarded
    # local application or a missing producer, not a promised native port.
    assert all(not r['source_action_closed'] and r['native_ports']==0 for r in sources['additional_source_followups'][40:])
    successor=read(packet['successor_test_portfolio'])
    tests=successor['tests'];assert len(tests)==87
    assert {n for t in tests for n in t['inherited_original_ordinals']}==set(range(1,88))
    assert not successor['successor_opened']and successor['successor_campaign']==404
    for test in tests:
        assert test['broader_parents_remain_open']and not test['whole_binding_coverage_from_this_test_alone']
        assert resolve(test['current_scoped_input_ref'])==byordinal[test['ordinal']]
    preservation=read(packet['successor_preservation'])
    inventory=read(preservation['all_historical_contexts'])
    oldinventory=read(scope['complete_inputs']['historical_contexts'])
    assert inventory['contexts'][:len(oldinventory['contexts'])]==oldinventory['contexts']
    assert len(oldinventory['contexts'])==5307 and len(inventory['contexts'])==5344
    assert sum((r['commitment_id'],r['facet_id'])in pending for r in inventory['contexts'])==5162
    # A frozen occurrence_index field is parent-local in historical packets.
    # Coverage indices are positions in this complete array. Reconstruct every
    # pair's index set from enumeration; totals alone cannot establish this.
    global_indices=collections.defaultdict(list)
    for position,context in enumerate(inventory['contexts']):
        global_indices[(context['commitment_id'],context['facet_id'])].append(position)
    for row in coverage['rows']:
        pair=row['commitment_id'],row['facet_id']
        assert row['all_context_indices']==global_indices[pair],('wrong global context indices',pair)
    active={i for row in coverage['rows']for i in row['all_context_indices']}
    completed_positions={i for pair in oldcompleted for i in global_indices[pair]}
    assert len(active)==5162 and len(completed_positions)==182
    assert not active&completed_positions and active|completed_positions==set(range(5344))
    global_index_samples=[dict(commitment_id=row['commitment_id'],facet_id=row['facet_id'],
       global_positions=row['all_context_indices'],
       retained_local_occurrence_indices=[inventory['contexts'][i]['occurrence_index']for i in row['all_context_indices']])
       for row in coverage['rows']if any(inventory['contexts'][i]['occurrence_index']!=i for i in row['all_context_indices'])][:3]
    assert global_index_samples,'Expected historical local/global distinction absent'
    derived_context_counts=derive_counts(inventory,coverage,opening,None,lifecycle)
    assert derived_context_counts['successor_active_contexts']==5162
    assert derived_context_counts['successor_completed_contexts']==182
    rejected_coverage=read(D+'review-continuity/complete-binding-supplement-v1.json.gz')
    try:derive_counts(inventory,rejected_coverage,opening,None,lifecycle)
    except AssertionError:rejected_bad_global_indices=True
    else:raise AssertionError('Historical bad global indices were accepted')
    discovery=read(packet['inherited_discovery_complete_consumers'])
    assert discovery['discoveries']==305 and len(discovery['rows'])==1663
    assert len({(r['discovery_id'],r['consumer_test_ordinal'])for r in discovery['rows']})==1663
    assert all(r['whole_parent_closed'] is False for r in discovery['rows'])
    # Root's final serialization is checked when present; prospective advisory
    # is never mislabeled installed. No review output rewrites these artifacts.
    root_checks=[]
    for filename,advisory,key in [('local-debt-lifecycle-v1.json',lifecycle,'completed_bindings'),('complete-receiver-coverage-v1.json.gz',coverage,'rows')]:
        path=D+'root/'+filename
        if (ROOT/path).exists():
            installed=read(path)
            assert installed['root_adjudicated']is True
            if key=='completed_bindings':assert installed[key]==advisory[key]
            else:
                assert pairs(installed[key])==pending
                for before,after in zip(advisory[key],installed[key]):
                    for field in ('original_question','original_completion_test','current_residual','receiver_local_argument'):
                        assert before[field]==after[field]
            root_checks.append(pin(path))
    review=dict(schema='Theory403IndependentExactBindingReview-v1',status='PASS-ADVISORY',
      automatic_promotions=0,independent_of_primary=True,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',
      opening_operative_view=scope['operative_binding_view'],selected_records=selected_ref,
      bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,
      old_completed_inputs=128,total_completed_inputs=128,broad_parents_pending=63,
      completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,
      preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
      continuity_advisory=pin(args.continuity),root_serialized_inputs_checked=root_checks,
      full_coverage=packet['complete_binding_supplement'],lifecycle=packet['local_debt_lifecycle'],successor_portfolio=packet['successor_test_portfolio'],
      exact_discussion_bindings_reviewed=37,crosslane_original_producer_rows_reviewed=52,crosslane_scope_samples=samples,
      all2293_literal_completion_variants_match_their_rows=True,
      all2293_global_context_index_sets_independently_reconstructed=True,
      global_context_index_examples=global_index_samples,
      actual_context_count_derivation=derived_context_counts,
      rejected_prior_draft_global_context_indices=rejected_bad_global_indices,
      prior_review=pin(D+'review-publication/local-binding-review-v1.json'),
      previous_review_superseded=True,
      correction='The first review verified preserved context bytes and totals but missed the distinction between historical parent-local occurrence_index fields and global positions in the complete context array. Continuity v2 and this review reconstruct every pair index from global enumeration and verify the disjoint exhaustive 5162/182 partition. Original frozen contexts, mathematical claims, 52 producer joins and 37 discussion predicates are unchanged.',
      source_actions_exact_prefix=46,supplemental_source_prefix=40,new_supplemental_sources=10,
      source_consumer_prefix=255,inherited_discovery_consumer_pairs=1663,
      pending_bindings=2293,all_historical_contexts=5344,active_contexts=5162,completed_contexts=182,
      review_evidence=[pin(D+'review-publication/'+name)for name in ('evidence-review-v1.json','continuity-input-review-v1.json','installation-review-v1.json','engineering-regression-review-v1.json','global-context-preinstallation-review-v1.json')],
      specific_scientific_qualification='Discussion79 supplies a genuine signed octic constructor with wrong-sign, ambient-term and K-class controls; its original composition, saturation, exceptional correction and descent clause remains pending. All other source and mathematical successes remain scoped inputs to the unchanged broader predicates.',
      review_scope='Exact preservation and skeptical scope review, with targeted donor mathematics already under fresh lane reviews. No independent proof is inferred from association counts, and this review does not certify final publication, public activation, or remote state.')
    write(args.output,review)
    derived,_=review_count_view(review,pin(args.output),scope['operative_binding_view'],selected_ref,read,pin)
    assert derived['old_completed_inputs']==derived['total_completed_inputs']==128
    print(json.dumps(dict(status=review['status'],review=args.output,root_inputs_checked=len(root_checks),new_whole_binding_closures=0,completed_prefix=128,discussion_bindings=37,crosslane_rows=52),indent=2))

if __name__=='__main__':main()

"""Independent exact publication-input audit of the fresh continuity packet."""
from collections import defaultdict
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from review_selection_v1 import R,D,O,S,read,pin,need,write,refs,pairset


def main():
    C=D+'review-continuity/'
    advisory=read(C+'advisory-packet-v1.json')
    selected=read(S)['records'];ids={r['id'] for r in selected}
    scope=read(D+'root/execution-scope-v1.json');opening=read(scope['operative_binding_view']['path']);pending=pairset(opening['operative_pairs'])
    coverage=read(C+'complete-binding-supplement-v1.json.gz');rows=coverage['rows'];by_pair={(r['commitment_id'],r['facet_id']):r for r in rows}
    need(len(rows)==len(by_pair)==2299 and set(by_pair)==pending,'Exact complete coverage pairs')
    old_contexts=read('campaign-code/theory408/review-continuity/complete-context-inventory-v1.json')['contexts']
    contexts=read(C+'complete-context-inventory-v1.json')['contexts']
    need(contexts==old_contexts,'Historical context payload changed')
    index=defaultdict(list)
    for i,r in enumerate(contexts):index[(r['commitment_id'],r['facet_id'])].append(i)
    producers=0;watched=0
    for pair,row in by_pair.items():
        need(row['all_context_indices']==index[pair],'Global context index mismatch: '+str(pair))
        need(row['broader_parent_closed'] is False and row['facet_closed'] is False and row['automatic_promotions']==0,'Unadmitted closure')
        need(row['independent_experiment_per_binding'] is False,'Companion experiment overcount')
        need(row['all_parent_level_new_producers'] and set(row['all_parent_level_new_producers'])<=ids,'Unknown selected producer')
        need(row['original_completion_test'] and row['current_residual'] and row['reopening_conditions'],'Missing exact residual')
        need(row['actual_primary_receiver_pass'] and row['current_primary_qualification_refs'],'Missing receiver qualification')
        producers+=len(row['all_parent_level_new_producers']);watched+=len(row['current_watched_producer_passes'])
    decisions=read(C+'local-binding-review-v1.json')['rows']
    need({(r['commitment_id'],r['facet_id']) for r in decisions}==pending and len(decisions)==2299,'Literal local decisions differ')
    need(all(r['whole_binding_closed'] is False and r['broader_parent_closed'] is False for r in decisions),'Whole binding closure introduced')
    lifecycle=read(C+'local-debt-lifecycle-advisory-v1.json');oldlife=read(scope['local_debt_lifecycle']['path'])
    need(lifecycle['completed_bindings']==oldlife['completed_bindings'],'Completed131 exact prefix changed')
    successor=read(C+'successor-test-portfolio-v1.json')
    need(len(successor['tests'])==89 and successor['successor_campaign']==410 and successor['successor_opened'] is False,'Successor state')
    need({r['ordinal'] for r in successor['tests']}==set(range(1,90)),'Successor ordinal coverage')
    need(all(set(r['consumes_record_ids'])<=ids and r['consumes_record_ids'] and r['broader_parents_remain_open'] for r in successor['tests']),'Successor current consumers')
    source=read(C+'source-followups-v1.json');oldsource=read('campaign-code/theory408/review-continuity/source-followups-v1.json')
    need(source['source_actions']==oldsource['source_actions'],'Literal46 source actions changed')
    need(source['additional_source_followups'][:len(oldsource['additional_source_followups'])]==oldsource['additional_source_followups'],'Supplemental source prefix changed')
    source_counts=dict(literal=len(source['source_actions']),inherited_supplemental=len(oldsource['additional_source_followups']),current_supplemental=len(source['additional_source_followups']))
    source_counts['new_supplemental']=source_counts['current_supplemental']-source_counts['inherited_supplemental']
    old_discovery=read('campaign-code/theory408/review-continuity/complete-discovery-handoff-v1.json')['questions']
    discoveries=read(C+'complete-discovery-handoff-v1.json')['questions']
    old_discovery_ref=pin('campaign-code/theory408/review-continuity/complete-discovery-handoff-v1.json')
    for i,(old,new) in enumerate(zip(old_discovery,discoveries)):
        need(new['historical_discovery']==dict(manifest=old_discovery_ref,json_pointer='/questions/'+str(i),full_record_preserved=True),'Original discovery reference changed')
        need(all(new[k]==old[k] for k in ('id','parents','tests')),'Original discovery identities/consumers changed')
        need(new['mandatory_successor_consumers'] is True and new['whole_parent_closed'] is False,'Inherited discovery closure or omission')
    qualification=read(C+'peer-proof-pin-qualification-v1.json')
    need(qualification['current_selected']==pin(S) and qualification['current_root_adjudication']==pin(D+'root/mathematical-adjudication-v1.md'),'Current peer qualification authority')
    need(qualification['current_verified_substitute']==pin(D+'analytic/primary-proofs-v1.md'),'Current analytic proof pin')
    need(qualification['historical_recorded_byte_count']==25052 and qualification['historical_recorded_sha256']=='b56c9a4b4118fc45ad8516e47f039a8753391f886c3d58bde9b9455686d1387d','Historical proof value changed')
    need(len(qualification['historical_packets'])==2 and all(pin(r['path'])==r for r in qualification['historical_packets']),'Frozen peer packets changed')
    checked={};occurrences=0
    inputs=[C+n for n in ('advisory-packet-v1.json','peer-proof-pin-qualification-v1.json','validation-v1.json','successor-preservation-v1.json','recorder-uniformity-qualification-v1.json','source-authority-qualification-v1.json')]
    for path in inputs:
        for _,ref in refs(read(path)):
            occurrences+=1;checked[tuple(ref[k] for k in ('path','bytes','sha256'))]=ref
    for ref in checked.values():need(pin(ref['path'])==ref,'Changed continuity pin: '+ref['path'])
    result=dict(schema='Theory409IndependentPublicationInputReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,selected_records=pin(S),initial_evidence_review=pin(O+'evidence-review-v1.json'),continuity_advisory=pin(C+'advisory-packet-v1.json'),coverage=pin(C+'complete-binding-supplement-v1.json.gz'),local_decisions=pin(C+'local-binding-review-v1.json'),successor_portfolio=pin(C+'successor-test-portfolio-v1.json'),historical_context_inventory=pin(C+'complete-context-inventory-v1.json'),peer_proof_pin_qualification=pin(C+'peer-proof-pin-qualification-v1.json'),bindings=len(rows),facets=len({f for _,f in pending}),parents=len({p for p,_ in pending}),completed_inputs=len(lifecycle['completed_bindings']),historical_contexts=len(contexts),all_global_context_index_sets_independently_reconstructed=True,selected_producer_associations_checked=producers,watched_associations_present=watched,whole_binding_closures=0,broad_parent_closures=0,successor_tests=len(successor['tests']),inherited_source_arrays_preserved_exactly=True,source_counts=source_counts,inherited_discovery_questions=len(old_discovery),current_discovery_questions=len(discoveries),new_discovery_questions=len(discoveries)-len(old_discovery),inherited_discovery_questions_preserved_exactly=True,unique_advisory_pins_checked=len(checked),advisory_pin_occurrences_checked=occurrences,historical_stale_pin_explicitly_qualified=True,frozen_peer_packets_unchanged=True,implementation=pin(O+'review_continuity_inputs_v1.py'),scope='Exact structural/context/producer association audit plus fresh qualification review. Shared evidence remains one family; this does not claim2299 independent experiments or replace receiver-local mathematical review. Actual root adoption, publication and official closure remain separate.')
    out=write('publication-input-review-v1.json',result)
    print(json.dumps(dict(status='PASS-ADVISORY',review=out)))


if __name__=='__main__':main()

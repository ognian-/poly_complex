"""Conserve literal source obligations and probe every exact current consumer."""
from common_v1 import *

def dereference(ref):
    x=read(ref['manifest'])
    for p in ref.get('json_pointer','').strip('/').split('/'):
        if p:x=x[int(p)]if isinstance(x,list)else x[p.replace('~1','/').replace('~0','~')]
    return x

def build_source_consumer_probes(records,current_pin,request):
    inventory=read('campaign-code/theory399/continuity-opening/source-obligations-v1.json')
    byord={r['ordinal']:r for r in records}
    specs=[('literal',r['source_action_ordinal']if 'source_action_ordinal'in r else r['id'],r)for r in inventory['literal_source_actions']]+[('supplemental',r['id'],r)for r in inventory['additional_sources']]
    auditpath=OUT/'source-audit/all-source-consumer-map-v1.json'
    audit=read(auditpath)
    supplemental={(r['source_kind'],r['source_id'],r['consumer_test_ordinal']):(j,r)for j,r in enumerate(audit['rows'])}
    assert len(supplemental)==204
    qualifications=pin(OUT/'source-audit/mandatory-review-qualifications-v1.json')
    latest_path=OUT/'source-audit/source-review-v4.json'
    latest={(r['source_kind'],r['source_id'],r['consumer_test_ordinal']):(i,r)for i,r in enumerate(read(latest_path)['rows'])}
    root_source_path='campaign-code/theory399/root/cantor-source-results-v1.json'
    root_source={(r['id'],x['consumer_test_ordinal']):ptr(root_source_path,'/rows/'+str(i)+'/source_consumer_comparisons/'+str(j))for i,r in enumerate(read(root_source_path)['rows'])for j,x in enumerate(r['source_consumer_comparisons'])}
    actual={}
    for key,(j,r) in supplemental.items():
        if r.get('primary_pass'):
            actual[key]=[dict(primary_pass=r['primary_pass'],specific_source_application=ptr(auditpath,'/rows/'+str(j)),independent_association_execution_credit=0,current_root_qualification_required=True)]
    rows=[]
    for kind,sid,spec in specs:
        original=dereference(spec['full_source_obligation_ref'])
        for n in spec['current_test_ordinals']:
            c=byord[n];key=kind,sid,n;additional=supplemental.get(key)
            assert key in actual or additional,key
            direct=actual.get(key,[])
            addendum=(dict(current_probe=ptr(auditpath,'/rows/'+str(additional[0])),**additional[1])if additional else None)
            literal_next=original.get('next_source_application',original.get('original_literal_next_action'))
            source_falsifier=original.get('cheapest_falsifiers',original.get('cheapest_falsifier',original.get('original_literal_falsifier')))
            assert literal_next and source_falsifier,(kind,sid)
            rows.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,full_original_source_obligation=spec['full_source_obligation_ref'],original_source_next_application=literal_next,original_source_falsifier=source_falsifier,source_completion_predicate_preserved=True,actual_current_receiver=c['actual_receiver'],current_result=c['statement'],current_remaining_operand=c['remaining_operand'],current_receiver_guard=c['guards'],current_receiver_next_exact_test=c['next_exact_test'],current_root_record=dict(manifest=current_pin,json_pointer='/records/'+str(n-1),full_record_preserved=True),explicit_primary_source_consumer_passes=direct,fresh_gap_source_receiver_comparison=addendum,operative_review_qualifications=qualifications,raw_primary_text_is_historical_until_root_qualified=True,completed_scoped_input=c['id'],current_root_remaining_operand_overrides_stale_producer_conjuncts=True,mandatory_next_source_specific_probe=(literal_next if kind=='literal'and sid==23 else c['next_exact_test']),specific_source_comparison_next_probe=additional[1]['next_exact_probe'],source_specific_question_remains_mandatory=True,current_runtime_watch=(request['runtime']if kind=='literal'and sid==23 else None),source23_heldout_equal_budget_action_preserved=(True if kind=='literal'and sid==23 else None),full_original_source_predicate_closed=False,new_implementation_claim_from_association=False,independent_association_execution_credit=0,automatic_promotions=0))
    for row in rows:
        key=row['source_kind'],row['source_id'],row['consumer_test_ordinal']
        row['original_source_next_application_is_literal_historical_predicate']=True
        row['source_current_completion_state']='Current qualified completed operands are inputs; no repeated execution requested merely because an original source question mentioned them as missing.'
        if key in latest:
            i,local=latest[key]
            row['latest_root_source_receiver_comparison']=ptr(latest_path,'/rows/'+str(i))
            row['source_specific_current_question']=local['source_specific_question']
            row['source_specific_current_missing_producer']=local['actual_missing_producer']
            row['source_specific_current_falsifier']=local['falsifier']
            row['mandatory_next_source_specific_probe']=local['source_specific_question']
            row['specific_source_comparison_next_probe']=local['next_exact_probe']
        else:
            row['source_specific_current_question']=row['specific_source_comparison_next_probe']
            row['source_specific_current_missing_producer']=row['current_remaining_operand']
            row['source_specific_current_falsifier']=row['original_source_falsifier']
        # Retain older source requests literally, but never replay completed
        # numerical/gauge/PB operands merely because their old wording asked for them.
        qualified_questions={
          ('literal',37,15):'Use the source actual cycle-span/polarization mechanism only on a new common-open class after the completed W5 support-restriction zero result; check its literal integral localization and original coefficient map.',
          ('literal',37,31):'Consume the completed unit2 Cech marking and finite-precision agreement, then supply a target-specific same-characteristic polarized correspondence or original derived coefficient/state map; do not infer all-precision transport from the current gauge.',
          ('literal',37,50):'Consume the full25-detector numerical rank5 input and test a source-compatible cycle beyond its numerical kernel or an original prescribed degree-one Chow pair, with exact characteristic/polarization guards.',
          ('literal',37,57):'Use the completed full25 numerical norm11C pairing as input, and test actual integral Chow norm equality or an invariant of its invisible kernel under a supplied same-characteristic correspondence.',
          ('literal',42,15):'Apply a genuinely supplied primitive polarized cyclotomic factor and arithmetic orbit to a new class surviving the original common-open restriction; the seven deleted-support classes are completed zero inputs.',
          ('literal',42,31):'Require the actual primitive polarized factor and arithmetic orbit for any new cyclotomic-norm use, while consuming the completed Cech gauge in the original coefficient/state and all-precision comparison.',
          ('literal',42,50):'Retain the cyclotomic primitive-factor/character guards and consume the complete rational numerical functional detector; construct a literal original higher-degree Chow or degree-one-pair target beyond numerical rank.',
          ('literal',42,57):'After the complete25 numerical norm pairing, test the cyclotomic norm on actual Chow-kernel data and original arithmetic character; a numerical11C identity does not prove integral Chow equality.',
          ('supplemental','qprocess-2609.22499v1',70):'Consume the exact ordered-field Q(sqrt1609) P-tail/PB form and adopted divergent-buffer O(e_n) estimate. For a changed continuation, quantify its uniform density/kernel errors and distinguish endpoint QSD, bulk QED and event flags; separately test original state, clock and maximal-domain transport.'}
        if key in qualified_questions:
            row['historical_source_specific_probe_before_completed_input_qualification']=row['source_specific_current_question']
            row['source_specific_current_question']=qualified_questions[key]
            row['mandatory_next_source_specific_probe']=qualified_questions[key]
            row['specific_source_comparison_next_probe']=qualified_questions[key]
            row['completed_operand_qualification_from_current_selected']=row['current_root_record']
        sk=row['source_id'],row['consumer_test_ordinal']
        if row['source_kind']=='supplemental'and sk in root_source:
            row['root_adopted_source_consumer_comparison']=root_source[sk]
    expected={(k,s,n)for k,s,r in specs for n in r['current_test_ordinals']}
    assert len(rows)==len(expected)==204
    assert {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}==expected
    appended=[]
    for proposal in request['accepted_new_source_proposals']:
        for n in proposal['candidate_successor_test_ordinals']:
            c=byord[n];appended.append(dict(source_id=proposal['id'],consumer_test_ordinal=n,exact_source_proposal=proposal,actual_current_receiver=c['actual_receiver'],current_root_record=dict(manifest=current_pin,json_pointer='/records/'+str(n-1),full_record_preserved=True),current_result=c['statement'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],original_source_next_application=proposal.get('next_source_application'),falsifier=proposal.get('cheapest_falsifier'),full_source_closed=False,independent_association_execution_credit=0,automatic_promotions=0))
    return save('source-consumer-probes-v1.json',dict(schema='Theory399CompleteSourceConsumerProbes-v1',rows=rows,new_appended_source_consumer_probes=appended,original_literal_sources=len(inventory['literal_source_actions']),original_supplemental_sources=len(inventory['additional_sources']),exact_frozen_consumer_pairs=len(rows),independent_source_audit=pin(auditpath),current_root_selected=current_pin,all_original_source_next_questions_preserved=True,all_source_specific_falsifiers_preserved=True,source_row_count_is_not_implementation_count=True,root_adoption_required=True,automatic_promotions=0))

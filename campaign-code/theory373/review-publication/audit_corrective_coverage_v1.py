"""Exact provenance and authority audit of the substantive repair packet.

The publication reviewer contributed 114 binding assessments. This checker is
independent structural verification, not independent reconstruction of those
114 mathematical assessments; root must adjudicate all advisory arguments.
"""
from pathlib import Path
import sys, json, collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT, OUT, read, pin, check_pin, digest, canonical, resolve

H='campaign-code/theory373/review-publication/source-role-helper/'
I='campaign-code/theory373/integral-history/'
DOCS={}; PINS={}; REFS={}; checked_refs=0; role_refs=0

def doc(p):
    path=p['path']; actual=PINS.get(path)
    if actual is None: actual=PINS[path]=check_pin(p)
    else: assert all(actual[k]==p[k] for k in ('bytes','sha256')),path
    if path not in DOCS:DOCS[path]=read(path)
    return DOCS[path]

def ref(r):
    global checked_refs
    d=doc(r['manifest']); pointer=r['json_pointer']; path=r['manifest']['path']
    k=(path,pointer); x=REFS.get(k)
    if x is None:x=REFS[k]=resolve(d,pointer)
    b=canonical(x)
    if 'canonical_sha256' in r: assert digest(b)==r['canonical_sha256'],(path,pointer)
    if 'canonical_bytes' in r:assert len(b)==r['canonical_bytes'],(path,pointer)
    if 'full_record_preserved' in r:assert r['full_record_preserved'] is True
    checked_refs+=1
    return x

def walk(x):
    global role_refs
    if isinstance(x,list):
        for r in x:walk(r)
    elif isinstance(x,dict):
        if 'manifest' in x and 'json_pointer' in x:
            a=ref(x)
            if 'question' in x and 'guards' in x and 'remaining_operands' in x:
                # These are original mathematical roles, not keyword labels.
                assert x['question']==a['question'] and x['guards']==a['guards']
                assert x['remaining_operands']==a.get('remaining_operands',a.get('remaining_operand'))
                role_refs+=1
        elif 'manifest' in x and 'one_based_line' in x:
            p=x['manifest']; actual=check_pin(p)
            line=(ROOT/p['path']).read_text().splitlines()[x['one_based_line']-1]
            assert digest(line.encode())==x['line_sha256']
        for k,v in x.items():
            if k!='manifest':walk(v)

def main():
    supplement=read(H+'all628-exact-binding-corrective-assessments-v1.json.gz')
    crosswalk=read(H+'all642-substantive-correction-crosswalk-v1.json')
    qualifications=read(H+'all2919-postfeedback-request-source-qualifications-v1.json.gz')
    spans=read(H+'later-selected-primary-reading-index-v1.json')
    inventory=read(I+'operative-inventory-v1.json.gz')
    existing=read('campaign-code/theory373/review-integral/corrective-affected-binding-classes-v1.json')
    prior={b['binding_ordinal'] for c in existing['classes'] for b in c['bindings']}
    rows=supplement['rows']; indexed={r['binding_ordinal']:r for r in rows}
    assert len(prior)==14 and len(rows)==len(indexed)==628
    assert set(indexed)==set(range(642))-prior
    assert crosswalk['prior_substantive14']==sorted(prior)
    assert crosswalk['new_supplement628']==sorted(indexed)
    assert [r['binding_ordinal'] for r in crosswalk['rows']]==list(range(642))
    assert supplement['automatic_promotions']==supplement['native_ports']==supplement['original_completions']==0
    for p in supplement['input_pins']:check_pin(p)
    for index in crosswalk['rows']:
        n=index['binding_ordinal']; original=inventory['incidences'][n]['original_operative_row']
        assert index['commitment_id']==original['commitment_id'] and index['facet_id']==original['facet_id']
        assert ref(index['full_original_binding_ref'])==inventory['incidences'][n]
        assert ref(index['full_original_guard_ref'])==original['guards']
        assert index['automatic_promotions']==0 and index['original_completion_inferred'] is False
        assessment=ref(index['substantive_assessment_ref'])
        assert assessment['binding_ordinal']==n
        if n in prior:assert index['substantive_assessment_origin']=='sealed_review_integral14'
        else:assert assessment==indexed[n]
    for r in rows:
        n=r['binding_ordinal']; incidence=inventory['incidences'][n]; original=incidence['original_operative_row']
        view=ref(r['exact_recovered_literal_question_view_ref']); b=ref(r['full_binding_question_operand_and_guards_ref'])
        payload=r['complete_question_current_operand_current_and_original_guards']
        assert payload==dict(literal_math_question=view['literal_math_question'],binding_current_guards=b['guards'],binding_current_operand=b['operand'],original_full_guards=original['guards'],original_full_operand=original['remaining_operand'])
        assert digest(canonical(payload))==r['complete_question_guard_payload_sha256']
        assert r['literal_mathematical_question']==view['literal_math_question']
        assert r['facet_index']==view['facet_index'] and b['ordinal']==n
        assert ref(r['contextual_parent_guard_test_ref'])==r['contextual_distinct_parent_guard_test']
        assert r['source_contracts_promoted']==r['native_ports']==r['automatic_promotions']==0
        assert r['original_completion_inferred'] is r['broad_parent_closed'] is False
        assert r['root_adjudication_required'] is True and r['same_guard_family_inferred_from_parent_or_keyword'] is False
        assessment=r['receiver_local_mathematical_assessment']; tr=assessment['text_ref']
        if 'json_pointer' in tr:
            text=ref(tr);assert assessment['receiver_assessment']==text.get('receiver_assessment',text.get('assessment'))
        else:
            p=tr['manifest'];check_pin(p)
            line=(ROOT/p['path']).read_text().splitlines()[tr['one_based_line']-1]
            assert assessment['receiver_assessment']==line.split('\t',1)[1]
        for c in r['literal_source_contracts_and_exposure_qualification']:
            card=ref(c['exact_literal_contract_operation_guards_anchors_ref'])
            assert c['literal_source_operation']==card['actual_source_operation']
            assert c['all_literal_source_guards']==card['all_literal_source_guards']
            assert c['literal_primary_anchors']==card['exact_source_anchors']
            assert c['source_theorem_imported'] is c['source_card_only_applicability_inferred'] is False
        actual_pairs=[ref(p) for p in r['later_selected_exact_request_source_qualifications']]
        expected_pairs=[q for q in qualifications['rows'] if q['request_id']==f'binding.{n}']
        assert actual_pairs==expected_pairs
    assert len(qualifications['rows'])==2919 and len(spans['spans'])==28 and spans['unavailable']==[]
    for i,q in enumerate(qualifications['rows']):
        absent=ref(q['exact_missing_pair_ref']); actual_proposal=ref(q['actual_post_feedback_request_proposals_ref']); card=ref(q['source_record_ref'])
        assert q['pair_ordinal']==i and q['request_id']==absent['request_id']==actual_proposal['request_id']
        assert q['physical_ordinal']==absent['physical_ordinal']==card['physical_ordinal']
        assert q['mechanism_id']==absent['mechanism_id']==card['source']['mechanism_id']
        assert [a['literal_proposed_anchor'] for a in q['anchor_reads']]==absent['missing_anchors']
        assert q['native_producer_inferred'] is False and q['automatic_promotions']==0
        for a in q['anchor_reads']:
            s=ref(a['reading_index_ref']);x=a['literal_proposed_anchor'];y=s['literal_anchor']
            assert all(x[k]==y[k] for k in ('path','sha256','start_line','end_line'))
            assert s['receiver_applicability_inferred'] is s['full_source_theorem_independently_certified'] is False
    for x in [supplement,crosswalk,qualifications,spans]:walk(x)
    result=dict(schema='Theory373IndependentCorrectiveProvenanceAudit-v1',status='PASS',
        exact_binding_rows=642,new_substantive_rows=628,prior_substantive_rows=14,
        exact_later_source_qualifications=2919,primary_spans=28,canonical_refs_verified=checked_refs,
        original_mathematical_role_occurrences_verified=role_refs,
        original_question_full_guards_and_operands_exact=True,
        source_theorems_imported=0,native_ports=0,automatic_promotions=0,original_completions=0,
        contributed_mathematical_rows=114,
        independence_qualification='Publication reviewer contributed manual assessments for facets150–221 (114 bindings). This receipt independently verifies provenance and conservation; root separately adjudicates all628 mathematical arguments. It does not claim independent mathematical reconstruction of the reviewer contribution.',
        inputs=[pin(H+n) for n in ['all628-exact-binding-corrective-assessments-v1.json.gz','all642-substantive-correction-crosswalk-v1.json','all2919-postfeedback-request-source-qualifications-v1.json.gz','later-selected-primary-reading-index-v1.json']])
    (OUT/'corrective-provenance-audit-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='inputs'},sort_keys=True))

if __name__=='__main__':main()

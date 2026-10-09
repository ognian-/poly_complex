#!/usr/bin/env python3
"""Independent read-only assignment/official-schema audit; no Source or corpus."""
import sys
from common_v1 import ROOT,OWN,read,pin,verify_pin,pointer,digest,walk,check_references,write

def main():
    viewpath='campaign-code/theory367/scope-design/assignment-view-v1.json';v=read(viewpath);vp=pin(viewpath)
    own=read('campaign-code/theory367/scope-design/owner-assignment-receipt-v1.json')
    parents=[];ids=[];incidences=0;refs=0
    for name,r in own['owners'].items():
        verify_pin(r['context']);doc=read(r['context']['path']);parents+=doc['primary_parents'];ids+=doc['primary_unique_operative_facet_ids'];incidences+=r['counts']['parent_facet_incidences']
        for _,row in walk(doc):
            if {'manifest','json_pointer','canonical_sha256'}<=set(row):
                assert row['manifest']==vp and digest(pointer(v,row['json_pointer']))==row['canonical_sha256'];refs+=1
    assert len(parents)==len(set(parents))==63 and set(parents)==set(v['parents'])
    assert len(ids)==len(set(ids))==137 and set(ids)==set(v['operative_facets'])and incidences==704
    portfolio=read('campaign-code/theory367/scope-design/prospective-portfolio-v1.json');used=set()
    for row in portfolio['requests']:
        assert row['query']not in used;used.add(row['query'])
        assert digest(pointer(v,row['full_context']['json_pointer']))==row['full_context']['canonical_sha256']
        if row['kind']=='parent':assert row['query']==v['parents'][row['identity']]['question']
        else:
            from common_v1 import lexical_bounds
            lexical_bounds(row['query'])
    assert len(used)==245
    for r in portfolio['code_pins']:verify_pin(r)
    fullrefs=check_references(v,v['scopes'],{})
    sys.path.insert(0,str(ROOT/'apoly'));import research_commitments as rc
    raw=(ROOT/rc.EVENTS).read_bytes();events=[__import__('json').loads(x)for x in raw.splitlines()];scope=read(v['scopes']['opening']['path'])
    opening=rc.validate_scope(events,scope,raw);current=rc.project(events)
    assert len(opening)==len(current)==78
    for q in scope['questions']:
        for key in ('question','completion_test'):assert q[key]==opening[q['commitment_id']][key]
    result=dict(schema='Theory367IndependentAssignmentSchemaAudit-v1',status='PASS',automatic_promotions=0,
        assignment_view=vp,ownership=pin('campaign-code/theory367/scope-design/owner-assignment-receipt-v1.json'),portfolio=pin('campaign-code/theory367/scope-design/prospective-portfolio-v1.json'),
        parents=63,primary_operative_ids=137,operative_parent_facet_incidences=704,owner_local_references_verified=refs,complete_scope_references_verified=fullrefs,
        prospective_requests=245,all_frozen_code_pins_unchanged=True,official_ledger_events=len(events),official_registered_items=len(current),historically_closed=sum(i['status']=='closed'for i in current.values()),pending=sum(i['status']!='closed'for i in current.values()),
        all_parent_questions_and_completion_tests_match_original_registration=True,mathematical_authority='Metadata conservation only; no proof or source-content validity inferred.',source_calls=0,corpus_calls=0,native_checker_calls=0,mathematical_attempts=0)
    ref=write('independent-audit-v1.json',result);print(dict(status='PASS',audit=ref),flush=True)

if __name__=='__main__':main()

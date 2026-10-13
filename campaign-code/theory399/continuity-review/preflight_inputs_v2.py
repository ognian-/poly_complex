"""Read-only final-input contract gate, before any append-only final output."""
from common_v1 import *

def check(request_path):
    request=read(request_path);S=read('campaign-code/theory399/execution-scope-v1.json')
    C=read(request['root_selected'])['records'];byord={c['ordinal']:c for c in C}
    assert len(C)>=75 and set(byord)==set(range(1,len(C)+1))
    for c in C:
        assert all(k in c and c[k]for k in ['id','actual_receiver','statement','guards','remaining_operand','next_exact_test','parents'])
    assert request['new_whole_binding_closures']==0
    assert request['root_selected']==pin('campaign-code/theory399/root/selected-records-input-v4.json')
    assert request['current_semantic_profiles']==pin(OUT/'manual-semantic-profiles-v4.json')
    for ref in request['operative_reviews']:
        if ref['path'].endswith('.json'):read(ref)
        else:assert pin(ref['path'])==ref
    read(request['runtime'])
    for k in ['expected_root_source_packet','expected_root_discovery_packet']:
        assert pin(request[k]['path'])==request[k]
    wanted={(r['discovery_id'],r['consumer_test_ordinal'])for r in read('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json')['consumer_pairs']}
    actual=[]
    for tail,key in [('analytic/discovery-consumer-results-v1.json','rows'),('geometry/discovery-consumer-passes-v1.json','records'),('integral-history/discovery-consumer-results-v1.json','rows'),('root/cantor-discovery-consumer-results-v1.json','rows')]:
        actual.extend((r['discovery_id'],r['consumer_test_ordinal'])for r in read('campaign-code/theory399/'+tail)[key])
    assert len(actual)==len(set(actual))==548 and set(actual)==wanted
    supp=[]
    for tail,key in [('analytic/supplemental-source-results-v1.json','rows'),('geometry/source-actions-v1.json','supplemental_sources'),('integral-history/supplemental-source-coverage-v1.json','sources'),('root/cantor-source-results-v1.json','rows')]:
        supp.extend(r['id']for r in read('campaign-code/theory399/'+tail)[key])
    old=read(S['complete_inputs']['literal_and_supplemental_sources'])
    assert len(supp)==len(set(supp))==27 and set(supp)=={r['id']for r in old['additional_source_followups']}
    primary=read(OUT/'primary-discovery-inventory-v1.json')['new_primary_discoveries']
    for d in primary:assert set(d['consumer_test_ordinals'])<=set(byord)
    ids={r['id']for r in request['additional_accepted_discoveries']}
    assert len(ids)==len(request['additional_accepted_discoveries'])
    for d in request['additional_accepted_discoveries']:
        assert d['tests']and set(d['tests'])<=set(byord)and d['next_exact_test']
    required=[r['id']for r in read(OUT/'independent-review-discovery-proposals-v1.json')['questions']]+[r['id']for r in read('campaign-code/theory399/af-source/advisory-v1.json')['successor_questions']]+[r['id']for r in read('campaign-code/theory399/surprise-integral-review/root-addendum/consumer-questions-v1.json')['questions']]
    aliases=request.get('accepted_finding_map',{})
    all_ids=ids|{d['id']for d in primary}
    assert all(aliases.get(d,d)in all_ids for d in required),('Unmapped accepted finding',[d for d in required if aliases.get(d,d)not in all_ids])
    for src in request['accepted_new_source_proposals']:
        assert src['id']not in set(supp)and src['candidate_successor_test_ordinals']and set(src['candidate_successor_test_ordinals'])<=set(byord)
    m=read(OUT/'source-audit/all-source-consumer-map-v1.json');assert len(m['rows'])==204
    return dict(status='PASS-INPUT-CONTRACT',records=len(C),inherited_discovery_pairs=548,inherited_source_pairs=204,automatic_promotions=0)

if __name__=='__main__':
    import sys
    print(json.dumps(check(sys.argv[1]if len(sys.argv)>1 else OUT/'final-inputs-v1.json')))

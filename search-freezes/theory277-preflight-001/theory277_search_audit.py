"""New immutable accounting of T277 output; no search or source usefulness labels."""
from collections import Counter
import json

from theory277_search import ROOT, DESIGN, FREEZE, occurrence_key
from theory274_search import sha, write_new
from atlas_search_driver_v2 import digest


def main():
    attempt_path = ROOT/'theory277-search-attempt-001.json'
    attempt = json.loads(attempt_path.read_text())
    assert attempt['status'] == 'completed'
    events_path = attempt_path.with_suffix('.jsonl')
    assert sha(events_path) == attempt['events_sha256']
    events = [json.loads(line) for line in events_path.read_text().splitlines()]
    design = json.loads(DESIGN.read_text())
    assert len(events) == 18
    for e in events:
        assert digest({k:v for k,v in e.items() if k!='event_sha256'}) == e['event_sha256']
        assert e['native_checker_calls'] == e['automatic_promotions'] == 0
        assert len(e['result']['portfolio']) <= 4
        if e['arm'] == 'canonical-unary':
            keys = [occurrence_key(r) for r in e['result']['portfolio']]
            assert len(keys)==len(set(keys))
        if e['arm'] != 'current-v3':
            for r in e['result']['join_trace']['attempted']:
                assert len(r['ids'])==len(set(r['ids']))
                assert r['arity']<=3
                assert all(a['id']==rid for a,rid in zip(r['ordered_roles'],r['ids']))
                assert not r['admissible'] or r['adapter_cost']<=e['request']['max_adapter_cost']
    outcomes,cards=[],[]
    for q in design['questions']:
        block=[e for e in events if e['question']['id']==q['id']]
        assert {e['arm'] for e in block}==set(design['arms'])
        assert len({digest(e['request']) for e in block})==1
        assert all(not e['overlay'] and not e['adapters'] for e in block)
        by_arm={e['arm']:e for e in block}
        new={rid for r in by_arm['canonical-unary']['result']['portfolio'] for rid in r['ids']}
        detail={}
        for arm,e in by_arm.items():
            r=e['result']; p=r['portfolio']
            old={rid for row in p for rid in row['ids']}
            all_ids={rid for section in ('strict','adapter_relaxed','multi_input','mixed_candidates')
                     for row in r.get(section,[]) for rid in row['ids']}
            unaries=Counter(tuple(row['ids']) for row in p if row['arity']==1)
            detail[arm]={'portfolio_ids':[row['ids'] for row in p],
                'portfolio_arities':[row['arity'] for row in p],
                'duplicate_unary_occurrences':[list(k) for k,n in unaries.items() if n>1],
                'all_baseline_section_ids':sorted(all_ids),
                'canonical_new_portfolio_ids':sorted(new-old),
                'canonical_lost_portfolio_ids':sorted(old-new),
                'canonical_new_vs_all_baseline_sections':sorted(new-all_ids),
                'canonical_lost_vs_all_baseline_sections':sorted(all_ids-new),
                'seconds':e['seconds'],'truncated_slices':r['stages']['coarse_selection']['truncated_slices']}
            cards.append({'question':q,'arm':arm,'selected':[a for a in e['annotations']
                         if a['section']=='portfolio'][:1], 'manual_budget':1,
                         'source_review_status':'pending-independent-reader',
                         'promotion':'main receiver-local adjudication only'})
        outcomes.append({'question':q['id'],'fresh':q['fresh'],'arms':detail})
    write_new(ROOT/'theory277-search-audit.json',{
        'schema':'Theory277SearchAudit-v1','automatic_promotions':0,
        'attempt':{'path':attempt_path.name,'sha256':sha(attempt_path)},
        'events':{'path':events_path.name,'sha256':sha(events_path)},
        'freeze':{'path':FREEZE.name,'sha256':sha(FREEZE)},
        'event_hash_checks':18,'same_request_triples':6,'manual_source_cards_reserved':18,
        'search_native_checker_calls':0,'outcomes':outcomes,
        'default_policy_changed':False,'mathematical_discovery_labels':'not assigned by audit',
        'limitations':['positive-field denials remain lexical matches','receiver annotations do not classify the atlas',
                       'equal declared budgets do not imply equal machine time','known calibration not discovery']})
    write_new(ROOT/'theory277-search-source-cards.json',{
        'schema':'Theory277FixedSourceReviewQueue-v1','automatic_promotions':0,
        'selection':'first displayed card in every arm/question, with repeats and failures retained',
        'events_sha256':sha(events_path),'cards':cards})
    print(json.dumps({'events':18,'questions':6,'fixed_cards':18,
                      'unique_pointed_ids':len({o['id'] for c in cards for a in c['selected'] for o in a['origins']})}))


if __name__=='__main__':
    main()

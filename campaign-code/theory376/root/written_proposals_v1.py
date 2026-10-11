"""Actual public reviewed queries for the full prospective request inventory.

Long requests use a lossless cover of the backend's lexical terms in legal
4096-character questions. This is a documented family of queries, not a bypass
of the public query bound. All guards stay in the original pinned inventory.
"""
from pathlib import Path
import gzip
import hashlib
import json
import re
import runpy
import sys
import time
sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[3]
OUT = R / 'campaign-code/theory376/root/written-proposals'
def read(p):
    return json.loads((R/p).read_bytes())
def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def save(name, value):
    p = OUT/name
    p.parent.mkdir(parents=True, exist_ok=True)
    b = (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)+'\n').encode()
    if p.suffix == '.gz':
        b = gzip.compress(b, mtime=0)
    assert len(b) < 100_000_000
    p.open('xb').write(b)
    return pin(str(p.relative_to(R)))
def terms(s):
    return set(re.findall(r'[a-z0-9]+', s.casefold()))
ip = 'campaign-code/theory376/root/prospective-requests-v1.json'
inv = read(ip)
assert len(inv['requests']) == 617
plan = []
for i, req in enumerate(inv['requests']):
    q = req['query']
    if len(q) <= 4096:
        windows, mode = [q], 'literal-original-question'
    else:
        windows, current = [], ''
        for word in sorted(terms(q)):
            assert len(word) <= 4096
            candidate = (current+' '+word).strip()
            if len(candidate) > 4096:
                windows.append(current)
                current = word
            else:
                current = candidate
        if current:
            windows.append(current)
        mode = 'complete-backend-lexical-term-cover'
    assert all(0 < len(w) <= 4096 for w in windows)
    assert set().union(*(terms(w) for w in windows)) == terms(q)
    plan.append(dict(request_index=i, request_id=req['request_id'], parent_ids=req['parent_ids'],
                     mode=mode, questions=windows, full_original_question_and_guards_in_inventory=True))
fp = save('freeze-v1.json', dict(schema='Theory376ActualReviewedQuestionFreeze-v1',
    inventory=pin(ip), guard_index=inv['guard_context_index'],
    configuration=pin('theory375-search-current-v1.json'),
    public_backend=pin('apoly/reviewed_frontier_search.py'),
    code=pin(str(Path(__file__).relative_to(R))), plan=plan,
    request_count=617, actual_query_count=sum(len(p['questions']) for p in plan),
    query_bound=4096, display_cap=4, automatic_promotions=0,
    authority='Candidate exposure only; no native bindings or proof inference.'))
api = runpy.run_path(str(R/'apoly/reviewed_frontier_search.py'))
owner = api['ReviewedFrontier'](read('theory375-search-current-v1.json'), root=R)
started = time.monotonic()
receipts = []
try:
    before = owner.info()
    assert before['records'] == 458
    for i, p in enumerate(plan, 1):
        results = [owner.query(q, limit=4) for q in p['questions']]
        assert all(r['library_records'] == 458 and r['automatic_promotions'] == 0 for r in results)
        ids = sorted({rid for r in results for rid in r['full_eligible_order']})
        path = save('queries/'+p['request_id'].replace(':','/',1)+'.json.gz',
            dict(schema='Theory376ActualReviewedProspectiveProposals-v1', question_plan=p,
                original_inventory=pin(ip), actual_public_query_results=results,
                complete_eligible_union_ids=ids, union_is_not_a_single_public_query_ranking=True,
                mathematical_adjudication=False, native_checker_calls=0, automatic_promotions=0))
        receipts.append(dict(request_id=p['request_id'], result=path,
            actual_queries=len(results), complete_eligible_union=len(ids),
            displayed_ids=sorted({m['id'] for r in results for m in r['matches']})))
        if i%50 == 0 or i == len(plan):
            print('Actual reviewed request families',i,'/617',flush=True)
    after = owner.info()
    assert before == after
    save('receipt-v1.json',dict(schema='Theory376ActualReviewedExposureReceipt-v1',
        status='PASS', freeze=fp, requests=receipts, request_count=617,
        actual_public_queries=sum(r['actual_queries'] for r in receipts),
        before=before, after=after, full_original_lexical_terms_preserved=True,
        actual_selected_records_are_proposals_not_adjudications=True,
        native_checker_calls=0, automatic_promotions=0,
        elapsed_seconds=time.monotonic()-started))
finally:
    owner.close()

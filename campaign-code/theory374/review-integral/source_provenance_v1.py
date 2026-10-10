"""Physical proposals remain provenance only; exact pinned primary span audit."""
from pathlib import Path
from collections import Counter
import json,gzip,hashlib,datetime
ROOT=Path('/home/ogi-agent/github/poly_complex');IN=ROOT/'campaign-code/theory374/integral-history';OUT=Path(__file__).resolve().parent
def read(p):
    p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def sha(b):return hashlib.sha256(b).hexdigest()
physical=read(IN/'physical-source-rows-v1.json.gz');N=len(physical['rows'])
assert N==19117 and all(r['physical_ordinal']==i for i,r in enumerate(physical['rows']))
before=read(IN/'all-source-first-proposals-v1.json.gz')['proposals']
after=read(IN/'all733-post-feedback-complete-proposal-exposure-v1.json.gz')['proposals']
assert len(before)==len(after)==733
bm={r['request_id']:r for r in before};am={r['request_id']:r for r in after};assert set(bm)==set(am)
for a in before:
    order=a['complete_eligible_physical_order'];assert len(order)==a['eligible_count']
    assert len({i for i,s in order})==len(order) and all(type(i)is int and 0<=i<N and s>0 for i,s in order)
    assert order==sorted(order,key=lambda t:(-t[1],t[0])) and a['bounded_reads']==[i for i,s in order[:3]]
for a in after:
    order=a['complete_positive_overlap_order'];assert len(order)==a['eligible_count']
    assert len({i for i,s in order})==len(order) and all(type(i)is int and 0<=i<N and s>0 for i,s in order)
    assert order==sorted(order,key=lambda t:(-t[1],t[0])) and a['bounded_read_ordinals']==[i for i,s in order[:3]]
    assert a['before_bounded_read_ordinals']==bm[a['request_id']]['bounded_reads'] and a['reordering_is_lexical_only']
changed=sum(bm[k]['bounded_reads']!=am[k]['bounded_read_ordinals']for k in bm)
assert changed==read(IN/'after-feedback-source-receipt-v1.json')['rank_changed_requests']
selected=read(IN/'all733-post-feedback-selected-primary-premises-v1.json.gz')
assert len(selected)==2199 and Counter(r['request_id']for r in selected)==Counter({k:3 for k in bm})
filecache={};spans=0;missing=0
for r in read(IN/'bounded-parent-frontier-primary-spans-v1.json.gz')+selected:
    ordinal=r['physical_ordinal'];assert 0<=ordinal<N
    if 'full_source_premise'in r:
        assert r['full_source_premise']==physical['rows'][ordinal]['source']
        assert ordinal in am[r['request_id']]['bounded_read_ordinals']
        assert not r['full_parent_closed'] and 'Candidate source proposal only'in r['application_authority']
    for s in r['physically_read_spans']:
        anchor=s.get('anchor')
        if not anchor or 'read_span'not in s:missing+=1;continue
        path=str(ROOT/anchor['path'])
        if path not in filecache:
            b=Path(path).read_bytes();filecache[path]=(sha(b),b.decode(errors='replace').splitlines())
        actual,lines=filecache[path]
        assert actual==anchor['sha256']==s['actual_sha256'],('primaryhash',path)
        text='\n'.join(lines[anchor['start_line']-1:anchor['end_line']])
        assert text==s['read_span'],('primaryspan',path,anchor['start_line'],anchor['end_line']);spans+=1
out=dict(schema='Theory374FreshIntegralPhysicalProposalProvenanceReview-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',physical_occurrences=N,before_requests=733,after_requests=733,complete_candidate_orders_checked=True,rank_changed_requests=changed,selected_primary_premise_occurrences=len(selected),bounded_frontier_proposals=105,exact_primary_spans_verified=spans,distinct_primary_files=len(filecache),unread_or_anchorless_occurrences=missing,source_application_proof_supplied_by_ranking=False,source_theorem_imports=0,authority='Pinned physical discovery provenance only; no lexical source theorem applicability or research closure.',automatic_promotions=0)
(OUT/'source-provenance-receipt-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(out))

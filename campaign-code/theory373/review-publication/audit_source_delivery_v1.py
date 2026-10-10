"""Independently reconstruct later selected anchor debt and verify genuine spans.

This verifies source delivery, never source applicability or mathematical truth.
"""
from pathlib import Path
import sys, json, collections
sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT, OUT, read, pin, check_pin, digest, canonical

I = 'campaign-code/theory373/integral-history/'
H = 'campaign-code/theory373/review-publication/source-role-helper/'

def key(a):
    return tuple(a[k] for k in ('path','sha256','start_line','end_line'))

def main():
    intake = read(I+'coverage-and-source-feedback-receipt-v2.json')
    proposals = read(check_pin(intake['post_feedback_complete_proposals'])['path'])['proposals']
    first = read(check_pin(intake['new_source_anchors'])['path'])
    physical = read(I+'all-physical-source-occurrences-v1.json.gz')['rows']
    first_keys = {key(a['original_anchor']) for a in first['anchors']}
    expected=[]
    for p in proposals:
        for ordinal,score in p['selected_actual_feedback_proposals']:
            row=physical[ordinal]; assert row['physical_ordinal']==ordinal
            absent=[a for a in row['source']['anchors'] if key(a) not in first_keys]
            if absent:
                expected.append(dict(request_id=p['request_id'],physical_ordinal=ordinal,
                    mechanism_id=row['source']['mechanism_id'],
                    source_record_ref=dict(path=I+'all-physical-source-occurrences-v1.json.gz',json_pointer=f'/rows/{ordinal}'),
                    missing_anchors=absent))
    pending=read(H+'remaining2919-request-source-pairs-v1.json')
    assert pending==expected, 'Later delivery debt differs from actual frozen selections and first delivered anchors'
    assert len(pending)==2919
    delivery=read(H+'later-selected-primary-span-delivery-v1.json.gz')
    assert delivery['automatic_promotions']==0 and delivery['mirror_mutations']==0
    counts=collections.Counter()
    for p in pending:
        # Different statement/proof purposes may share exactly the same bytes.
        for k in {key(a) for a in p['missing_anchors']}: counts[k]+=1
    bykey={key(a['original_anchor']):a for a in delivery['anchors']}
    assert len(bykey)==len(delivery['anchors'])==28
    assert set(bykey)==set(counts)
    normalized_newlines=[]
    span_pins=[]
    for k,a in bykey.items():
        q=a['original_anchor']; physical_pin=check_pin(a['physical_pin'])
        assert physical_pin['path']==q['path'] and physical_pin['sha256']==q['sha256']
        raw=(ROOT/q['path']).read_bytes(); lines=raw.decode('utf-8').splitlines(keepends=True)
        assert 1<=q['start_line']<=q['end_line']<=len(lines)
        text=''.join(lines[q['start_line']-1:q['end_line']])
        # Path.read_text uses universal newline translation; preserve a raw-span
        # digest here so delivered text is never represented as identical bytes.
        delivered=text.replace('\r\n','\n').replace('\r','\n')
        assert a['text']==delivered and digest(delivered.encode())==a['span_sha256']
        if delivered!=text: normalized_newlines.append(a['anchor_index'])
        span_pins.append(dict(anchor_index=a['anchor_index'],raw_span_sha256=digest(text.encode()),delivered_text_sha256=a['span_sha256']))
        assert a['pair_count']==counts[k] and a['status']=='primary_bytes_digest_and_range_verified'
    result=dict(schema='Theory373IndependentLaterSourceDeliveryAudit-v1',status='PASS',
        selected_occurrences=sum(len(p['selected_actual_feedback_proposals']) for p in proposals),
        exact_debt_pairs=len(pending),unique_new_primary_spans=len(bykey),
        all_requested_anchor_ranges_delivered=True, all_original_source_digests_match=True,
        universal_newline_normalization_indices=normalized_newlines, raw_and_delivered_span_digests=span_pins,
        pair_index=pin(H+'remaining2919-request-source-pairs-v1.json'),
        primary_delivery=pin(H+'later-selected-primary-span-delivery-v1.json.gz'),
        post_feedback_selection=intake['post_feedback_complete_proposals'],
        automatic_promotions=0,authority='Independent source-byte and exact selection delivery audit only; receiver applicability requires separate root-adjudicated question-specific tests')
    (OUT/'later-source-delivery-audit-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()

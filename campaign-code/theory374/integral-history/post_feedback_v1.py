"""Fresh complete physical source retrieval after actual constructor feedback."""
from pathlib import Path
import json,gzip,hashlib,re,datetime
from collections import Counter,defaultdict
R=Path.cwd();O=Path(__file__).resolve().parent
def read(p):
    p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
    p=O/n;b=can(x)+b'\n';p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
freeze=read(O/'source-first-question-freeze-v1.json.gz');qs=freeze['requests']
bindings={r['id']:r for r in read(O/'all676-literal-binding-investigations-v1.json.gz')['rows']}
parents={r['id']:r for r in read(O/'all30-parent-investigations-v1.json')}
actions={r['id']:r for r in read(O/'all22-original-literal-action-source-role-crosswalk-v1.json.gz')['rows']}
feedback=[]
for r in qs:
    rr=bindings.get(r['id'],parents.get(r['id'],actions.get(r['id'])))
    if rr:
        assessment=rr.get('authored_facet_probe',rr.get('authored374_probe_and_feedback',rr.get('new374_literal_role_probe_and_feedback')))
    else:
        assessment='Actual signed q0–q4 yields primitive nonzero all81ones Ext4class. Integral invariant compactcochain periods27Z4 prevent deterministic equivariant exactperiod/optimum0selector; explicit27distinctorbitJ/hatoms preserve85periods and average tof. Changeddense input globally certified4sectors; mixed8sectorcutoffpartial. General twistedPostnikovdescent/nativeports/history/state remain pending.'
    feedback.append(dict(request_id=r['id'],kind=r['kind'],literal_before_ref=pin(O/'source-first-question-freeze-v1.json.gz'),literal_before_question=r.get('literal_question',r.get('question',r.get('literal_action'))),actual374_feedback=assessment,all_literal_guards_still_in_before_ref=True))
ff=save('after-feedback-question-freeze-v1.json.gz',dict(schema='Theory374IntegralHistoryAfterActualFeedbackFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_first_freeze=pin(O/'source-first-question-freeze-v1.json.gz'),exact_receipts=[pin(O/n)for n in ('higher-extension-and-integral-selector-receipt-v1.json','new-work2-receipt-v1.json','independent-reconstruction-receipt-v1.json')],root_metadata_complete=pin(R/'campaign-code/theory374/root/metadata/receipt.json'),requests=feedback,automatic_promotions=0))
physical=read(O/'physical-source-rows-v1.json.gz')['rows'];index=defaultdict(list)
stop=set('the and or of to in for with actual native full retained source receiver original question guards mathematical pending automatic'.split())
def terms(x):return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x,ensure_ascii=False).lower())if w not in stop and len(w)<40 and not re.fullmatch('[a-f0-9]{20,}',w))
for i,r in enumerate(physical):
    s=r['source']
    for w in terms({k:s.get(k)for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual')}):index[w].append(i)
before={r['request_id']:r for r in read(O/'all-source-first-proposals-v1.json.gz')['proposals']};proposals=[];spans=[]
for q in feedback:
    scores=Counter()
    for w in terms(q):
        for i in index.get(w,[]):scores[i]+=max(1,100000//(1+len(index[w])))
    order=sorted(scores.items(),key=lambda p:(-p[1],p[0]));selected=[i for i,s in order[:3]]
    proposals.append(dict(request_id=q['request_id'],complete_positive_overlap_order=order,eligible_count=len(order),bounded_read_ordinals=selected,before_bounded_read_ordinals=before[q['request_id']]['bounded_reads'],reordering_is_lexical_only=True))
    for i in selected:
        r=physical[i];actual=[]
        for a in r['source'].get('anchors',[]):
            p=R/a['path']
            if p.is_file():
                ls=p.read_text(errors='replace').splitlines();actual.append(dict(anchor=a,actual_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),read_span='\n'.join(ls[a['start_line']-1:a['end_line']])))
            else:actual.append(dict(anchor=a,status='MISSING-PRODUCER-IN-READONLY-MIRROR'))
        spans.append(dict(request_id=q['request_id'],physical_ordinal=i,full_source_premise=r['source'],physically_read_spans=actual,application_authority='Candidate source proposal only; authored literal receiver-local guard test remains the adjudication boundary.',full_parent_closed=False))
pp=save('all733-post-feedback-complete-proposal-exposure-v1.json.gz',dict(schema='Theory374IntegralHistoryAfterFeedbackFullPhysicalExposure-v1',question_freeze=ff,physical_snapshot=pin(O/'physical-source-rows-v1.json.gz'),proposals=proposals,automatic_promotions=0))
sp=save('all733-post-feedback-selected-primary-premises-v1.json.gz',spans)
receipt=save('after-feedback-source-receipt-v1.json',dict(status='PASS-ADVISORY',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),requests=len(feedback),bindings=676,parents=30,actions=22,frontier=5,physical_occurrences=len(physical),freeze=ff,complete_exposure=pp,selected_primary_premises=sp,rank_changed_requests=sum(p['bounded_read_ordinals']!=p['before_bounded_read_ordinals']for p in proposals),source_theorems_imported=0,mirror_mutations=0,automatic_promotions=0,native_ports=0,original_endpoints_completed=0))
print(json.dumps(dict(receipt=receipt,requests=len(feedback),source_occurrences=len(physical),physically_read_proposal_rows=len(spans))))

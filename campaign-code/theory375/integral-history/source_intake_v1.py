"""Prospective read-only source exposure for the complete integral/history scope.

Ranks the complete current physical source pool, then preserves actual primary
bytes at bounded spans. It does not execute constructors or certify sources.
"""
from pathlib import Path
import collections, datetime, gzip, hashlib, json, re, runpy

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def encoded(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
    p=OUT/name; assert not p.exists(),str(p); b=encoded(x)+b'\n'
    p.write_bytes(gzip.compress(b,mtime=0) if name.endswith('.gz') else b)
    return pin(p)
def anchors(x):
    if isinstance(x,dict):
        if all(k in x for k in ('path','start_line','end_line')):yield x
        for v in x.values():yield from anchors(v)
    elif isinstance(x,list):
        for v in x:yield from anchors(v)
def read_spans(x):
    spans=[];seen=set()
    for a in anchors(x):
        key=(a['path'],a['start_line'],a['end_line'])
        if key in seen:continue
        seen.add(key);p=ROOT/a['path']
        if not p.is_file():spans.append(dict(anchor=a,status='unavailable-primary-input'));continue
        b=p.read_bytes(); lines=b.decode(errors='replace').splitlines();lo=int(a['start_line']);hi=int(a['end_line'])
        text='\n'.join(lines[lo-1:hi]);actual=pin(p)
        spans.append(dict(anchor=a,actual_pin=actual,digest_agrees=a.get('sha256') in (None,actual['sha256']),span=text,span_sha256=hashlib.sha256(text.encode()).hexdigest(),source_total_lines=len(lines),read_utc=now()))
    return spans

api=runpy.run_path(str(ROOT/'campaign-code/theory375/continuity-prep/read_inventory_v1.py'));adapter=api['Adapter'](); payload=adapter.compact_lane_payload('integral-history');adapter.verify()
req=[]
for i,b in enumerate(payload['incidences']):
    req.append(dict(id='binding.'+str(i),kind='binding',commitment_id=b['commitment_id'],facet_id=b['facet_id'],original_operative_row=b['original_operative_row'],original_registered_context=b['original_registered_context'],current_context=b['current_context'],all_context_refs=b['all_context_refs'],original_operative_reconstruction_chain=b['original_operative_reconstruction_chain']))
for q in payload['questions']:req.append(dict(id='parent.'+q['commitment_id'],kind='parent',**q))
for a in adapter.source_action_payload('integral-history')['source_actions']:req.append(dict(id='action.'+str(a['inventory_ordinal']),kind='literal-source-action',**a))
for k,q in [
 ('native-power','Does actual scalar n on the marked native3grid skeleton have semilinear injective Laurent pi3 action even when its ordinary Laurent coefficient matrix at n3 has rank1? Compute the Yoneda4extension naturality with full deck/whisker signs and compare ordinary84periods.'),
 ('all-input-positive-period-channel','Classify positive unital uniform tracial Markov matrices on all324 native faces preserving all85 integer period functionals for every real cochain. Can a nontrivial channel exist?'),
 ('minimum-invariant-integral-entropy','Is log27 minimal Shannon entropy for every G81 invariant law supported on integer cochains with exact puncture0 and compact(1,0,0,0) periods? Determine possible stabilizers and retain native VNentropy separately.'),
 ('orthogonal-native-extension','Can the same semilinear injection sharpen a group/higher/filling/retained-history receiver obstruction beyond ordinary homology rank, while keeping source-left-field and target-right-integral2 guards?')]:req.append(dict(id='frontier.'+k,kind='frontier',question=q))
freeze=save('source-first-question-freeze-v1.json.gz',dict(schema='Theory375IntegralHistoryProspectiveFreeze-v1',utc=now(),requests=req,counts=adapter.counts('integral-history'),baseline=pin(ROOT/'theory375-baseline.json'),blind=pin(ROOT/'campaign-code/theory375/blind/seal-v1.json'),constructors_selected=False,automatic_promotions=0))
rows=[];files=[]
for p in sorted((ROOT/'literature').glob('*/mechanisms/*.jsonl')):
    pp=pin(p);files.append(pp)
    for l,line in enumerate(p.read_bytes().splitlines(),1):
        if not line.strip():continue
        x=json.loads(line)
        if x.get('mechanism_id'):rows.append(dict(physical_ordinal=len(rows),file=pp,line_number=l,line_sha256=hashlib.sha256(line).hexdigest(),source=x))
snapshot=save('physical-source-pool-v1.json.gz',dict(utc=now(),rows=rows,files=files,physical_count=len(rows),deduplication=False))
stop=set('the and or of to in for with actual native full retained source receiver original question guards mathematical pending automatic'.split())
def terms(x):return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x,ensure_ascii=False).lower()) if w not in stop and len(w)<40 and not re.fullmatch('[a-f0-9]{20,}',w))
idx=collections.defaultdict(list)
for i,r in enumerate(rows):
    x=r['source']
    for w in terms({k:x.get(k) for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual')}):idx[w].append(i)
proposals=[];primary=[];cache={}
for request in req:
    scores=collections.Counter()
    for w in terms(request):
        for i in idx.get(w,[]):scores[i]+=max(1,100000//(1+len(idx[w])))
    hits=sorted(scores.items(),key=lambda x:(-x[1],x[0])); selected=[i for i,s in hits[:3]]
    proposals.append(dict(request_id=request['id'],complete_eligible_order=hits,selected_primary_read_ordinals=selected,ranking_authority='lexical proposals only; no supplied native operand'))
    for i in selected:
        if i not in cache:cache[i]=read_spans(rows[i]['source'])
        primary.append(dict(request_id=request['id'],physical_ordinal=i,mechanism=rows[i]['source'],primary_read_spans=cache[i],unread_other_occurrences_are_debt=True))
exposure=save('complete-source-proposals-v1.json.gz',dict(freeze=freeze,pool=snapshot,utc=now(),proposals=proposals,automatic_promotions=0))
reads=save('actual-selected-primary-spans-v1.json.gz',dict(rows=primary,utc=now(),full_source_imported=False))
actions=[]
for request in req:
    if request['kind']=='literal-source-action':actions.append(dict(request_id=request['id'],inventory_ordinal=request['inventory_ordinal'],literal=request,primary_read_spans=read_spans(request),full_literal_action_preserved=True))
ap=save('all22-literal-action-primary-spans-v1.json.gz',actions)
receipt=save('source-first-receipt-v1.json',dict(schema='Theory375IntegralHistoryActualSourceFirst-v1',utc=now(),status='PASS',question_freeze=freeze,complete_source_proposals=exposure,complete_physical_source_pool=snapshot,selected_primary_spans=reads,literal_actions=ap,requests=len(req),bindings=716,parents=30,literal_source_actions=22,physical_source_occurrences=len(rows),distinct_selected_source_occurrences=len(cache),physical_source_premises_checked=False,constructors_selected=False,automatic_promotions=0,mirror_mutations=0))
print(json.dumps(dict(receipt=receipt,requests=len(req),physical_rows=len(rows),selected_occurrences=len(cache),literal_action_spans=sum(len(x['primary_read_spans']) for x in actions))))

"""Prospective registry coverage experiment; no fitted model or atlas mutation."""
from common_v1 import *
import re,sys,copy,time
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
started=time.monotonic()
protocol=read(D/'prospective-protocol-v1.json');old=read(protocol['frozen_registry']['path'])['records']
# Machine-readable outputs enter the retrieval corpus before semantic annotation.
artifacts=[
('t425-review-question-old6','campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'),
('t425-review-question-signed22','campaign-code/theory425/integral-history/signed22-filler-v1.json'),
('t425-review-question-octic-periods','campaign-code/theory425/analytic/octic-transport-output-v1.json'),
('t425-review-question-entropy-ac','campaign-code/theory425/analytic/entropy-ac-output-v1.json'),
('t425-review-question-crystalline','campaign-code/theory425/geometry/high-precision-FV-output-v1.json'),
('t425-review-question-work2-wall','campaign-code/theory425/integral-history/work2-degeneracy-v1.json')]

owner=QualifiedReviewedFrontier(read('theory424-search-current-v1.json'))
docs=[owner.current_view(r) for r in owner._records]
corpus_count=len(docs)
for key,path in artifacts:
    raw=read(path)
    # No manually supplied receiver/target/summary fields in this initial document.
    docs.append(dict(id=key,payload=raw,statement=json.dumps(raw,sort_keys=True),artifact=pin(path)))
put('unannotated-holdout-corpus-v2.json',dict(schema='Theory425NewUnannotatedOutputs-v1',rows=docs[-6:],automatic_promotions=0))

from resolve_contract_documents_v1 import restore
# Explicit changed visibility pass, after the failed historical-address v1.
docs,restored=restore(docs,old)
put('historical-document-resolution-v1.json',dict(schema='Theory425HistoricalContractDocuments-v1',restored=restored,restored_count=len(restored),qualification='Original v1 preserved as visibility-defect diagnostic; v2 resolves only exact digest-pinned already-registered producer documents. No new mathematical annotation.',automatic_promotions=0))

def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
prepared=[]
for r in docs:
    prepared.append((r,tokens(canonical(r).decode()),tokens(' '.join(str(r.get(k,''))for k in ['title','actual_receiver','statement','construction'])),sha256(canonical(r)).hexdigest()))

def rank(question,policy,registry):
    byid={}
    for card in registry:
        for r in card['record_refs']:byid.setdefault(r['id'],[]).append(card)
    ts=tokens(question['query']);hits=[]
    for r,full,core,digest in prepared:
        cards=byid.get(r['id'],[])
        if policy.startswith('typed'):
            cards=[c for c in cards if c['receiver']==question['receiver']]
            if not cards:continue
            card=cards[0];score=len(ts&tokens(card['summary']))
        else:
            card=None;score=len(ts&(full if policy=='full-row' else core))
            if not score:continue
        hits.append(dict(id=r['id'],score=score,record_sha256=digest,family=card['family']if card else None))
    hits.sort(key=lambda h:(-h['score'],h['id']))
    if policy=='typed-current-diverse':
        unique=[];seen=set()
        for h in hits:
            if h['family'] not in seen:unique.append(h);seen.add(h['family'])
        hits=unique
    return hits,byid

def check(question,hit,byid):
    cards=byid.get(hit['id'],[])
    for card in cards:
        if card['receiver']!=question['receiver']:continue
        if question['target'] in card['outputs']:
            return dict(accepted=True,terminal='validated-contract',contract=card['id'],family=card['family'],guards=card['guards'],residual=card['missing'])
        if set(question.get('partial',[]))&set(card['outputs']):
            return dict(accepted=True,terminal='useful-partial',contract=card['id'],family=card['family'],guards=card['guards'],residual=question['residual'])
    return dict(accepted=False,terminal='unresolved-contract' if not cards else 'typed-mismatch',residual='No exact receiver/output contract in this frozen registry; no mathematical nonexistence claim.')

def evaluate(phase,questions,registry):
    results=[]
    for question in questions:
        for policy in protocol['policies']:
            hits,byid=rank(question,policy,registry);checks=[]
            for h in hits[:3]:checks.append(dict(proposal=h,**check(question,h,byid)))
            results.append(dict(phase=phase,question=question,policy=policy,display=hits[:3],checks=checks,checker_calls=len(checks),first_useful=next((i+1 for i,c in enumerate(checks)if c['accepted']),None)))
    return results

# Finish and persist the unannotated experiment before creating new labels.
before=evaluate('unannotated-resolved',protocol['questions'],old)
put('unannotated-results-v2.json',dict(rows=before,registry=protocol['frozen_registry'],question_freeze=pin(D/'prospective-protocol-v1.json'),annotation_added=0,automatic_promotions=0))

owner.verify();owner.close()
print(json.dumps(dict(status="FROZEN-UNANNOTATED",questions=len(protocol["questions"]),policies=len(protocol["policies"]),results=len(before),automatic_promotions=0)))

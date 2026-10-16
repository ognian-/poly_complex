from common_v1 import *
import sys,re,time
sys.path.insert(0,str(ROOT/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier
start=time.monotonic();owner=QualifiedReviewedFrontier(read('theory422-search-current-v1.json'));rows=[owner.current_view(r)for r in owner._records];historical=len(rows)
for lane in ['root','integral-history','geometry','analytic']:rows.extend(read(f'campaign-code/theory423/{lane}/proposed-records-v1.json')['records'])
registry=read(D/'producer-contracts-v1.json')['records'];byid={}
for c in registry:
 for r in c['record_refs']:byid.setdefault(r['id'],[]).append(c)
def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
prepared=[]
for r in rows:
 full=canonical(r);core=' '.join(str(r.get(k,''))for k in ['title','actual_receiver','statement','construction']);prepared.append((r,tokens(full.decode()),tokens(core),sha256(full).hexdigest(),sha256(canonical(r.get('guards',r.get('full_original_guards_ref',{})))).hexdigest()))
def rank(q,policy):
 terms=tokens(q['query']);hits=[]
 for r,full,core,h,g in prepared:
  exact=q['query']in[r['id'],*r.get('parents',[])];overlap=terms&(full if policy=='full-row'else core)
  if policy.startswith('typed'):
   cs=[c for c in byid.get(r['id'],[])if c['receiver']==q['receiver']]
   if not cs:continue
   c=cs[0];score=1000*exact+len(terms&tokens(c['summary']))
  else:
   if not exact and not overlap:continue
   c=None;score=1000*exact+len(overlap)
  hits.append(dict(id=r['id'],score=score,record_sha256=h,guards_sha256=g,contract=c['id']if c else None,family=c['family']if c else None,current_producer=c['campaign']if c else None))
 hits.sort(key=lambda x:(-x['score'],-(x['current_producer'] or 0),x['id']))
 if policy=='typed-current-diverse':
  unique=[];seen=set()
  for x in hits:
   if x['family']in seen:continue
   unique.append(x);seen.add(x['family'])
  hits=unique
 return hits
def guard(hit,q):
 cs=byid.get(hit['id'],[])
 if not cs:return dict(accepted=False,disposition='unresolved-contract',reason='No reviewed producer contract attached; not a false theorem label.')
 for c in cs:
  if c['receiver']==q['receiver'] and q['target']in c['outputs']:return dict(accepted=True,disposition='useful-local-producer',contract=c['id'],family=c['family'],guards=c['guards'],remaining=c['missing'])
 return dict(accepted=False,disposition='typed-mismatch',reason='Requested receiver/output is absent from the attached exact producer contracts.')
results=[];policies=read(D/'prospective-protocol-v1.json')['policies']
for q in read(D/'prospective-protocol-v1.json')['queries']:
 out=dict(question=q,policies={})
 for p in policies:
  hs=rank(q,p);shown=hs[:5];calls=[]
  for h in shown[:3]:calls.append(dict(candidate=h['id'],**guard(h,q)))
  out['policies'][p]=dict(eligible=len(hs),display=shown,checker_calls=len(calls),checks=calls,first_useful=next((i+1 for i,c in enumerate(calls)if c['accepted']),None),useful_unique_families=sorted({c['family']for c in calls if c['accepted']}))
 results.append(out)
# Independently compare our full-row reproduction against the actual frozen backend.
q=read(D/'prospective-protocol-v1.json')['queries'][2];actual=owner.query(q['query'],5);ours=[h['id']for h in rank(q,'full-row')if h['id'].startswith('t423-') is False];assert ours==actual['full_eligible_order'];owner.verify();owner.close()
metrics={p:dict(questions=len(results),useful_questions=sum(bool(x['policies'][p]['first_useful'])for x in results),checker_calls=sum(x['policies'][p]['checker_calls']for x in results),displayed=sum(len(x['policies'][p]['display'])for x in results),family_occurrences=sum(sum(c['accepted']for c in x['policies'][p]['checks'])for x in results))for p in policies}
put('search-experiment-v1.json',dict(schema='Theory423ReceiverFamilySearchDiagnostic-v1',protocol=pin(D/'prospective-protocol-v1.json'),registry=pin(D/'producer-contracts-v1.json'),configuration=pin('theory422-search-current-v1.json'),backend=pin('apoly/reviewed_frontier_qualified.py'),historical_records=historical,current_proposed_records=len(rows)-historical,actual_backend_full_order_control=True,results=results,metrics=metrics,guard_hashes_preserved=True,current_default_changed=False,automatic_promotions=0,native_checker_calls=0,seconds=time.monotonic()-start,limitation='Extra manually bounded producer annotation enables typed retrieval. Its unannotated candidates are unresolved, not false mathematical negatives; this is not an independent relevance benchmark or learned generalization.'))
print(json.dumps(metrics))

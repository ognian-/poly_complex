"""Every primary new question and exact late addendum remains in the successor."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;B=R/'campaign-code/theory419';cache={};pins={}
def pin(p):
 p=Path(p);p=(p if p.is_absolute() else R/p).resolve()
 if p not in pins:
  b=p.read_bytes();pins[p]=dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return pins[p]
def read(p):
 p=Path(p);p=(p if p.is_absolute() else R/p).resolve()
 if p not in cache:cache[p]=json.loads(p.read_bytes())
 return cache[p]
def resolve(r):
 a=pin(r['manifest']['path']);assert all(a[k]==r['manifest'][k]for k in ['bytes','sha256']);x=read(r['manifest']['path'])
 for t in r['json_pointer'].split('/')[1:]:t=t.replace('~1','/').replace('~0','~');x=x[int(t)]if isinstance(x,list)else x[t]
 return x
front=read(B/'review-continuity/complete-discovery-handoff-v1.json');by={q['id']:q for q in front['questions']};cases=[]
for path,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/new-discovery-questions-v1.json','questions'),('root/new-discovery-questions-v2.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 for row in read(B/path)[key]:
  current=by[row['id']];refs=[current['full_primary_discovery']]+current.get('current_question_addenda',[])
  assert any(resolve(r)==row for r in refs),(path,row['id'],'lost exact full question')
  ns=row.get('consumer_test_ordinals',row.get('tests',row.get('declared_primary_consumer_test_ordinals')))
  if ns is not None:assert set(ns)<=set(current['tests'])
  assert all(str(n)in current['declared_primary_next_questions_by_consumer'] for n in current['tests'])
  assert current['mandatory_successor_consumers'] and not current['whole_parent_closed']
  cases.append(dict(source=path,id=row['id'],preserved_consumers=current['tests']))
late=read(B/'review-continuity/late-source-application-v2.json');sources=read(B/'review-continuity/source-consumer-probes-v1.json')['rows'];sp={(r['source_id'],r['consumer_test_ordinal']):r for r in sources}
for n in late['consumer_test_ordinals']:
 row=sp[late['source_id'],n]; updates=[resolve(r) for r in row['current_source_mechanism_updates']];assert any(resolve(u['primary_application'])==late for u in updates)
q=by['t419-root-integral-gluing-Haar-isogeny'];assert 'current_operative_qualification'in q
out=dict(schema='Theory419IndependentNewFrontierConservation-v1',status='PASS-ADVISORY',automatic_promotions=0,primary_question_occurrences_checked=len(cases),distinct_new_questions_checked=len({r['id']for r in cases}),late_source17703_consumer_pairs=len(late['consumer_test_ordinals']),all_exact_primary_bodies_and_late_addenda_preserved=True,all_declared_consumers_preserved=True,all_current_consumer_questions_present=True,whole_parent_closures=0,scope='Documentary commitment completeness only; propagation and duplicated question versions earn0 execution credit.',cases=cases,evidence=[pin(B/p)for p in ['review-continuity/complete-discovery-handoff-v1.json','review-continuity/source-consumer-probes-v1.json','review-continuity/late-source-application-v2.json']])
assert not(D/'new-frontier-conservation-v1.json').exists();(D/'new-frontier-conservation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k]for k in ['status','primary_question_occurrences_checked','distinct_new_questions_checked','late_source17703_consumer_pairs']}))

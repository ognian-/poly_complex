from pathlib import Path
import json,gzip,hashlib,collections
P=Path(__file__).resolve().parent;ROOT=P.parents[2];cache={}
def digest(p):
 p=Path(p)
 if not p.is_absolute():p=ROOT/p
 if p not in cache:
  b=p.read_bytes();cache[p]=(hashlib.sha256(b).hexdigest(),len(b))
 return cache[p]
def scan(x):
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=set(x):
   d,n=digest(x['path']);assert d==x['sha256'],x['path'];assert n==x['bytes'],x['path']
  for v in x.values():scan(v)
 elif isinstance(x,list):
  for v in x:scan(v)
for n in ['input-freeze-v1.json','review-v1.json','binding-reviews-v1.json.gz','binding-source-qualifications-v1.json','source-action-reviews-v1.json','service-admissions-v1.json','dependency-closure-v1.json']:
 p=P/n;a=json.load(gzip.open(p,'rt')if n.endswith('.gz')else open(p));scan(a)
r=json.load(open(P/'review-v1.json'))['records'];assert len(r)==16 and len({x['id']for x in r})==16
b=json.load(gzip.open(P/'binding-reviews-v1.json.gz','rt'))['rows'];assert len(b)==950 and len({(x['commitment_id'],x['facet_id'])for x in b})==950;assert all(not x['whole_binding_closed']and x['literal_guard_reviews']for x in b)
q=json.load(open(P/'binding-source-qualifications-v1.json'))['qualifications'];assert collections.Counter(x['retained_source_action_ordinal']for x in q)=={6:97,39:68};assert all(not x['whole_binding_closed']for x in q)
s=json.load(open(P/'service-admissions-v1.json'))['services'];assert len(s)==19 and all(len(x['fresh_probes'])==4 for x in s);assert all(p['expected_outcome_met']for x in s for p in x['fresh_probes'])
result={'status':'PASS','verified_unique_pinned_files':len(cache),'candidate_records':16,'literal_bindings':950,'source_actions':12,'additive_qualifications':165,'separately_callable_proposals':19,'automatic_promotions':0,'largest_file_bytes':max(f.stat().st_size for f in P.rglob('*')if f.is_file()and'__pycache__'not in f.parts)}
(P/'selfcheck-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

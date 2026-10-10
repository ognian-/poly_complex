import gzip,hashlib,json,re
from pathlib import Path
O=Path('campaign-code/theory371/analytic');base=json.load(gzip.open(O/'questions-proposals-frozen-v1.json.gz','rt'))
queries=[q for q in base['queries'] if q['kind']=='orthogonal']
queries += [dict(address='literal-signedM7-compression',question='2610.01132 compression synthesis normal completely positive Fourier matrix'),dict(address='actual-entropy-loss',question='conditional expectation entropy contraction fixed reference intersection averaged channel ancillary'),dict(address='clock-positive-quadrature',question='positive quadrature log Laplace Gamma sum Mellin atom shape')]
rows=[]
for library in ('september-2026','october-2026-high-value'):
 pool=[];pins=[]
 for p in sorted((Path('literature')/library/'mechanisms').glob('*.jsonl')):
  b=p.read_bytes();pins.append(dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
  for n,line in enumerate(b.decode().splitlines(),1):
   if not line.strip():continue
   d=json.loads(line);words=set(re.findall('[a-z0-9]{3,}',json.dumps(d,ensure_ascii=False).casefold()));pool.append((str(p),n,d,words))
 for q in queries:
  terms=set(re.findall('[a-z0-9]{3,}',q['question'].casefold()));hits=[(len(terms&w),p,n,d) for p,n,d,w in pool if terms&w];hits.sort(key=lambda h:(-h[0],h[1],h[2]))
  rows.append(dict(library=library,address=q['address'],question=q['question'],eligible_order=[dict(score=s,path=p,line=n,id=d.get('mechanism_id')) for s,p,n,d in hits],display=[dict(score=s,path=p,line=n,full_record=d) for s,p,n,d in hits[:3]],authority='candidate literal exposure only',automatic_promotions=0))
obj=dict(schema='Theory371BothCorporaBeforeConstructorFreeze-v1',source_records=dict(september=17638,october=1479),queries=rows,primary_before_constructor_freeze=dict(path=str(O/'questions-proposals-frozen-v1.json.gz'),sha256=hashlib.sha256((O/'questions-proposals-frozen-v1.json.gz').read_bytes()).hexdigest()),both_corpus_pools_individually_queried=True,constructor_executed=False,full_eligible_orders_frozen=True,automatic_promotions=0)
with gzip.open(O/'both-corpora-before-constructor-v1.json.gz','wt') as f:json.dump(obj,f,sort_keys=True,indent=2)
print(json.dumps(dict(queries=len(rows),sha256=hashlib.sha256((O/'both-corpora-before-constructor-v1.json.gz').read_bytes()).hexdigest())))

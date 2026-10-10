"""Complete actual written queries with lossless <=4096char chunks for long actions."""
import json,pathlib,hashlib,datetime,gzip,sys
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
qs=json.loads((P/'questions-before-constructor-v1.json').read_bytes())['queries'];sys.path.insert(0,'apoly');from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.loads(pathlib.Path('search-current.json').read_bytes()));stream=P/'actual-written-queries-v1.jsonl';assert not stream.exists()
with stream.open('w')as f:
 for qi,q in enumerate(qs):
  s=q['question']if isinstance(q['question'],str)else json.dumps(q['question'],ensure_ascii=False,sort_keys=True,separators=(',',':'))
  chunks=[s[i:i+4000]for i in range(0,len(s),4000)];out=[owner.query(c,4)for c in chunks]
  f.write(json.dumps(dict(id=q['id'],question_sha256=hashlib.sha256(s.encode()).hexdigest(),lossless_chunks=chunks,query_results=out),ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n');f.flush()
  if qi%50==0:print('written query',qi,flush=True)
owner.verify();info=owner.info();owner.close()
pool=json.loads(gzip.decompress((P/'source-catalog-v1.json.gz').read_bytes()));reads=json.loads(gzip.decompress((P/'primary-source-reads-before-constructor-v1.json.gz').read_bytes()))
seal=dump('before-constructor-seal-v1.json',dict(schema='Theory373GeometryCompleteBeforeConstructorSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=pin(P/'questions-before-constructor-v1.json'),source_catalog=pin(P/'source-catalog-v1.json.gz'),source_orders=pin(P/'all-source-orders-before-constructor-v1.json.gz'),primary_reads=pin(P/'primary-source-reads-before-constructor-v1.json.gz'),current_written=pin(stream),current_info=info,bindings=496,parents=16,source_actions=12,unique_facets=len({q['facet_id']for q in qs if 'facet_id'in q}),source_pool_denominators=[p['total_records']for p in pool['pools']],primary_anchor_ranges=len(reads['reads']),source_unavailable=len(reads['unavailable']),constructors_selected=False,qualification='Initial written loop terminated prospectively to chunk literal source actions above backend4096char limit; completed source freeze retained byte-for-byte. No constructor run before seal.',automatic_promotions=0))
print(json.dumps(dict(status='SEALED',seal=seal)))

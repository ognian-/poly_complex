import sys,json,pathlib,gzip,datetime
sys.path.insert(0,'apoly');from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent;F=json.load(open(P/'before-search-v1.json'));cfg=json.load(open('search-current.json'));R=ReviewedFrontier(cfg);out=[]
queries=[('portfolio',q['id'],q['experiment'])for q in F['tests']]+[('source-to-receiver',str(i),q)for i,q in enumerate(F['source_reverse_questions'])]+[('facet',q['facet_id'],q['facet_id']+' '+q['question'])for q in F['facets']]
for i,(direction,key,q)in enumerate(queries):
 out.append(dict(direction=direction,key=key,question=q,result=R.query(q,3)))
 if i%25==0:print(i,flush=True)
R.close();(P/'discovery-receipt-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory384GeometryDiscovery-v1',configuration=cfg,completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=out,automatic_promotions=0),ensure_ascii=False,sort_keys=True).encode(),mtime=0));print('PASS',len(out),flush=True)

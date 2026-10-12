import sys,json,pathlib,gzip,datetime,subprocess,hashlib
sys.path.insert(0,'apoly');from reviewed_frontier_qualified import QualifiedReviewedFrontier
P=pathlib.Path(__file__).parent;F=json.load(open(P/'before-search-v1.json'));cfg=json.load(open('search-current.json'));R=QualifiedReviewedFrontier(cfg);out=[]
queries=[('portfolio',q['test_id'],q['experiment'])for q in F['tests']]+[('source-to-receiver',str(i),q)for i,q in enumerate(F['reverse_source_questions'])]+[('facet',q['facet_id'],q['facet_id']+' '+q['question'])for q in F['facets']]
for direction,key,q in queries:out.append(dict(direction=direction,key=key,question=q,result=R.query(q[:4000],3)))
R.verify();R.close();(P/'discovery-receipt-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory387GeometryDiscovery-v1',completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),configuration=cfg,rows=out,automatic_promotions=0),ensure_ascii=False,sort_keys=True).encode(),mtime=0));print('reviewed',len(out),flush=True)
rows=[]
for i,q in enumerate(F['reverse_source_questions']):
 cmd=['python3','apoly/corpus_card_search.py',q,'--limit','4'];r=subprocess.run(cmd,capture_output=True,text=True,timeout=60);p=P/f'corpus-query-{i+1:02d}-v1.json';p.write_text(r.stdout);rows.append(dict(query=q,command=cmd,returncode=r.returncode,stderr=r.stderr,output=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()));print('corpus',i,r.returncode,flush=True)
(P/'corpus-discovery-v1.json').write_text(json.dumps(dict(completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,automatic_promotions=0),indent=2))

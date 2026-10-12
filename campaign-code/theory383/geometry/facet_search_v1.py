import sys,json,pathlib,gzip,hashlib,datetime
sys.path.insert(0,'apoly')
from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent;D=json.loads(gzip.decompress((P/'full-assigned-inputs-v1.json.gz').read_bytes()));seen={}
for b in D['incidences']:seen.setdefault(b['facet_id'],b)
qs=[dict(facet_id=f,question=f+' '+b['literal_historical_question']+' actual marked map algebraic correspondence coefficient integral boundary receiver',original_receiver_ref=f'/incidences/{D["incidences"].index(b)}/original_operative_row')for f,b in seen.items()]
(P/'before-continuity-search-v1.json').write_text(json.dumps(dict(frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_prospective_continuity_probes=True,questions=qs,automatic_promotions=0),indent=2))
config=json.load(open('search-current.json'));owner=ReviewedFrontier(config);out=[]
for i,q in enumerate(qs):
 r=owner.query(q['question'],3);out.append(dict(**q,result=r))
 if i%25==0:print(i,flush=True)
owner.close()
with gzip.open(P/'200-prospective-facet-searches-v1.json.gz','wt')as f:json.dump(dict(configuration=config,rows=out,automatic_promotions=0),f,sort_keys=True)
print('PASS',len(out),flush=True)

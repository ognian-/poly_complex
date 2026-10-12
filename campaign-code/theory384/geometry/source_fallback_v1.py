"""Bounded read-only repaired-cache retrieval. Source candidates, no owner-service claim."""
import json,pathlib,sqlite3,hashlib,datetime,sys
sys.path.insert(0,'apoly');from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent
queries=[('theta-Weil-cup','theta AND (Weil OR cup)'),('K3-integral-special-locus','K3 AND (lattice OR Clifford)'),('proper-Rees-boundary','Rees AND boundary'),('character-harmonic','harmonic AND (cocycle OR character)'),('genus2-localization','Jacobian AND (boundary OR torsion)'),('cubic-Fano-incidence','cubic AND Fano AND (incidence OR divisor)'),('actual-brane-orientation','spin AND (orientation OR determinant)')]
rows=[];metas=[]
for lib in ['september-2026','october-2026-high-value']:
 p=pathlib.Path('../.poly-complex-theory383-search-view/literature')/lib/'search.sqlite';c=sqlite3.connect('file:'+str(p.resolve())+'?mode=ro',uri=True)
 meta=dict(c.execute('SELECT key,value FROM index_meta'));metas.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),metadata=meta,readonly_uri=True))
 for key,q in queries:
  raw=c.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts f JOIN cards c ON c.mechanism_id=f.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 30',(q,)).fetchall();hits=[];seen=set()
  for txt,score in raw:
   a=json.loads(txt)
   if a['paper_id']in seen:continue
   seen.add(a['paper_id']);hits.append(dict(score=score,card=a))
   if len(hits)==3:break
  rows.append(dict(direction='receiver-to-source',library=lib,key=key,query=q,hits=hits,bounded=True,no_absence_inference=True))
 c.close()
R=ReviewedFrontier(json.load(open('search-current.json')));rev=[]
for r in rows:
 if r['hits']:
  c=r['hits'][0]['card'];q=' '.join([str(c.get('source_claim','')),str(c.get('operation',''))])[:4000]
  rev.append(dict(direction='source-to-receiver',library=r['library'],key=r['key'],mechanism_id=c['mechanism_id'],question=q,reviewed_atlas_result=R.query(q,3),candidate_only=True))
R.close()
out=dict(schema='Theory384GeometryReadonlySourceFallback-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),mode='direct read-only verified SQLite mechanism-card retrieval, followed by actual ReviewedFrontier receiver queries',root_repair_receipt='campaign-code/theory384/root/source-view-index-repair-v1.json',original_owner_failures_retained=['source-discovery-receipt-v1.json','source-view-query-01-v1.json'],prospective_frozen_questions='before-search-v1.json',timing_qualification='Constructor questions and current atlas searches preceded constructions. Full owner source wrapper failed. This explicitly labelled source-candidate fallback ran after mathematical construction; it is not retrospectively a before-construction source success.',metadata=metas,receiver_to_source=rows,source_to_receiver=rev,automatic_promotions=0,native_ports=0)
(P/'source-fallback-receipt-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print('PASS',len(rows),'receiver-to-source',len(rev),'source-to-receiver',sum(len(r['hits'])for r in rows),'candidate cards')

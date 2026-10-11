"""Read-only actual library queries, preserving full source cards and issued pins."""
from pathlib import Path
import json,gzip,hashlib,sys,sqlite3,time
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory375/analytic';sys.path.insert(0,str(R/'apoly'))
import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
v=json.load(open(O/'inventory-read-v1.json'));byfacet={}
for row in v['incidences']:byfacet.setdefault(row['facet_id'],row)
conns=[];issued={};backend=[]
for name in ['september-2026','october-2026-high-value']:
    path=R/'literature'/name;db=path/'search.sqlite'
    co=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
    metadata={k:json.loads(val) for k,val in co.execute('SELECT key,value FROM index_meta')}
    manifests=intake.load_shard_manifests(path);census,assignments=intake.load_assignments(path)
    intake._check_index_metadata(metadata,manifests,census,path)
    conns.append((name,co,assignments));issued[name]={}
    backend.append(dict(library=name,database=pin(db),metadata=metadata,read_only=True))
def source_query(question):
    expression=intake._fts_expression(question);out=[]
    for name,co,assignments in conns:
        hits=[]
        for payload,score in co.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 2',(expression,)):
            card=json.loads(payload);issued[name][card['mechanism_id']]=card
            hits.append(dict(card=card,score=score,proof_authority=False,primary_read_inferred=False))
        out.append(dict(library=name,matches=hits,display_cap=2))
    return out
requests=[]
for parent in v['questions']:
    requests.append(dict(kind='parent',identity=parent['commitment_id'],query=parent['question']+' '+parent['next_action'],current_written_metadata=pin(R/'campaign-code/theory375/root/metadata/queries/parent'/(parent['commitment_id']+'.json.gz'))))
for fid,row in byfacet.items():
    ctx=row['current_context']
    text=json.dumps(ctx,ensure_ascii=False)
    requests.append(dict(kind='facet',identity=fid,query=fid.replace('-',' ')+' '+text[:4500],all_context_refs=row['all_context_refs'],current_written_metadata=pin(R/'campaign-code/theory375/root/metadata/queries/facet'/(fid+'.json.gz'))))
started=time.time();results=[]
for request in requests:
    request['source_libraries']=source_query(request['query']);request['automatic_promotions']=0;results.append(request)
for i,(name,co,assignments) in enumerate(conns):
    backend[i]['issued_distinct_cards']=len(issued[name])
    backend[i]['issued_primary_pin_checks']=intake.verify_issued_source_pins(list(issued[name].values()),assignments)
    co.close()
packet=dict(schema='Theory375AnalyticActualSourceExposure-v1',queries=results,backend=backend,elapsed_seconds=time.time()-started,phase='after initial mathematical portfolio, before literal receiver/source role choice; not wholly before all constructors',original_actions=pin(O/'literal-source-candidates-v1.json'),initial_primary_freeze=pin(O/'initial-source-portfolio-freeze-v1.json'),automatic_promotions=0,native_ports=0,primary_unread_occurrences_are_pending_debt=True)
with gzip.open(O/'actual-source-exposure-v1.json.gz','wt') as out:json.dump(packet,out,sort_keys=True,ensure_ascii=False)
print(json.dumps(dict(status='PASS',queries=len(results),elapsed=packet['elapsed_seconds'],backend=[dict(library=x['library'],issued=x['issued_distinct_cards'],checked=x['issued_primary_pin_checks']) for x in backend])))

"""Actual read-only searches after receiver-local feedback; guard roles remain manual."""
from pathlib import Path
import json,gzip,hashlib,sys,sqlite3,time
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory374/analytic';sys.path.insert(0,str(R/'apoly'))
import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
X=json.load(gzip.open(O/'receiver-passes-v1.json.gz','rt'));P=json.load(open(O/'parent-inputs-v1.json'));S=json.load(open(O/'source-passes-v1.json'));plans=json.load(open(O/'facet-source-role-plans-v1.json'))['plans'];plan={x['facet_id']:x for x in plans};conns=[];issued={};backend=[]
for name in ['september-2026','october-2026-high-value']:
 path=R/'literature'/name;db=path/'search.sqlite';co=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True);metadata={k:json.loads(v) for k,v in co.execute('SELECT key,value FROM index_meta')};man=intake.load_shard_manifests(path);cen,ass=intake.load_assignments(path);intake._check_index_metadata(metadata,man,cen,path);conns.append((name,co,ass));issued[name]={};backend.append(dict(library=name,database=pin(db),metadata=metadata,read_only=True,indexed_pool_distinct_from_full_physical_variants=True))
def source_query(q):
 expr=intake._fts_expression(q);out=[]
 for name,co,ass in conns:
  hits=[]
  for payload,score in co.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 2',(expr,)):
   c=json.loads(payload);issued[name][c['mechanism_id']]=c;hits.append(dict(card=c,score=score,source_theorem_transport=False))
  out.append(dict(library=name,matches=hits,display_cap=2))
 return out
requests=[]
for row in X['receivers']:
 b=row['binding'];pl=plan[b['facet_id']];q=b['facet_id'].replace('-',' ')+' '+str(row['literal_original_guard_projection'])[:1000]+' '+str(row['literal_original_remaining_operand'])[:1400]+' '+pl['NEW_source_premise']+' '+pl['NEW_mathematical_probe']
 requests.append(dict(kind='binding',address=str(b['lane_ordinal']),binding=b,literal_question=row['literal_parent_question'],query=q,manual_source_role=pl['manual_role'],mathematical_feedback=pl['NEW_mathematical_probe'],remaining_original_operand=row['literal_original_remaining_operand'],root_full_native_metadata_query=pin(R/'campaign-code/theory374/root/metadata/queries/facet'/ (b['facet_id']+'.json.gz'))))
for p in P:requests.append(dict(kind='parent',address=p['commitment_id'],query=p['question']+' literal torus radial closed form full coefficient Gamma Levy Poisson reset entropy cusp moving spectral state',literal_question=p['question'],remaining_original_operand=p['next_action']))
for s in S['source_passes']:requests.append(dict(kind='source-action',address=str(s['global_source_inventory_index']),query=s['commitment_id'].replace('-',' ')+' '+s['exact_new_receiver_source_pass']+' '+s['remaining_registered_producer'],literal_action_ref=s['literal_action_ref'],mathematical_feedback=s['exact_new_receiver_source_pass']))
for key,q in [('free-complete-LSI','free group word length complete logarithmic Sobolev finite ancilla Gamma subordination tree normal positive definite'),('Nielsen-marking','free group basis Nielsen length generator equivariant normal Fourier observer entropy'),('contact-full-two-sector','Heisenberg contact nilmanifold spectral Gibbs probability moving scaled toral central sector tightness'),('radial-intrinsic-v-ambient','Dirichlet form polyhedral skeleton Kirchhoff radial compression semigroup lumpability Gamma')]:requests.append(dict(kind='surprise',address=key,query=q,scope='Changed output producer or missing native operand, research question only'))
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));start=time.time();qs=[]
try:
 for q in requests:
  q['source_libraries']=source_query(q['query']);q['reviewed_atlas']=owner.query(q['query'][:4000],limit=1);q['automatic_promotions']=0;qs.append(q)
 owner.verify()
finally:owner.close()
for i,(name,co,ass) in enumerate(conns):
 backend[i]['issued_distinct_cards']=len(issued[name]);backend[i]['issued_source_file_pins_verified']=intake.verify_issued_source_pins(list(issued[name].values()),ass);co.close()
obj=dict(schema='Theory374AnalyticAfterActualFeedback-v1',queries=qs,counts=dict(binding_queries=645,parent_queries=17,literal_global_action_queries=12,surprise_queries=4,total_queries=len(qs)),feedback_inputs=[pin(O/'proofs-v1.md'),pin(O/'exact-controls-v1.json'),pin(O/'cusp-boundary-exact-grid-v1.json'),pin(O/'receiver-passes-v1.json.gz')],physical_source_variants=pin(O/'physical-source-variants-v1.json.gz'),root_native_metadata_receipt=pin(R/'campaign-code/theory374/root/metadata/receipt.json'),backend=backend,elapsed_seconds=time.time()-start,source_role_classification='Manual exact-facet plans, never inferred from retrieved top card or parent keyword.',automatic_promotions=0,native_ports=0)
with gzip.open(O/'afterfeedback-search-v1.json.gz','wt') as f:json.dump(obj,f,sort_keys=True,ensure_ascii=False,separators=(',',':'))
print(json.dumps(dict(status='afterfeedback-PASS',counts=obj['counts'],elapsed=obj['elapsed_seconds'],issued=[{k:v for k,v in b.items() if k not in ['metadata','database']} for b in backend])))

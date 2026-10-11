"""Read-only current and source searches after frozen receiver feedback."""
from pathlib import Path
import gzip,hashlib,json,sqlite3,sys,time
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory375/analytic';sys.path.insert(0,str(R/'apoly'))
import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
X=json.load(gzip.open(O/'receiver-passes-current-freeze-v1.json.gz','rt'));P=json.load(open(O/'parent-passes-current-freeze-v1.json'))['parents'];S=json.load(open(O/'source-passes-current-freeze-v1.json'))['source_passes'];conns=[];issued={};backend=[]
for name in ['september-2026','october-2026-high-value']:
 path=R/'literature'/name;db=path/'search.sqlite';co=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True);metadata={k:json.loads(v) for k,v in co.execute('SELECT key,value FROM index_meta')};man=intake.load_shard_manifests(path);cen,ass=intake.load_assignments(path);intake._check_index_metadata(metadata,man,cen,path);conns.append((name,co,ass));issued[name]={};backend.append(dict(library=name,database=pin(db),metadata=metadata,read_only=True,indexed_pool_distinct_from_full_physical_variants=True))
def source_query(q):
 expr=intake._fts_expression(q);out=[]
 for name,co,ass in conns:
  hits=[]
  for payload,score in co.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 2',(expr,)):
   c=json.loads(payload);issued[name][c['mechanism_id']]=c;hits.append(dict(card=c,score=score,source_theorem_transport=False,primary_read_inferred=False))
  out.append(dict(library=name,matches=hits,raw_mechanism_display_cap=2,canonical_paper_deduplication_performed=False))
 return out
requests=[]
for row in X['receivers']:
 b=row['binding'];q=b['facet_id'].replace('-',' ')+' '+row['NEW_own_proposal']+' '+row['NEW_own_source_pertinence']+' '+row['NEW_own_falsifier']
 requests.append(dict(kind='binding',address=str(b['lane_ordinal']),binding=b,literal_question=row['literal_parent_question'],query=q,mathematical_feedback=row['NEW_own_feedback'],remaining_original_operand=row['literal_original_remaining_operand'],root_full_current_written_metadata_query=row['root_current_written_metadata'],full_feedback_input=dict(manifest=pin(O/'receiver-passes-current-freeze-v1.json.gz'),json_pointer='/receivers/'+str(b['lane_ordinal']))))
for p in P:
 m=p['NEW_receiver_pass'];requests.append(dict(kind='parent',address=p['commitment_id'],query=p['question']+' '+m['proposal']+' '+m['falsifier_or_residual'],literal_question=p['question'],remaining_original_operand=p['next_action'],mathematical_feedback=m['falsifier_or_residual']))
for s in S:requests.append(dict(kind='source-action',address=str(s['global_source_inventory_index']),query=s['commitment_id'].replace('-',' ')+' '+s['exact_new_receiver_source_pass']+' '+s['own_receiver_source_guards']+' '+s['remaining_registered_producer'],literal_action_ref=s['literal_action_ref'],mathematical_feedback=s['own_falsifier']))
for key,q in [('critical-normality','free group radial resolvent critical endpoint normal L1 density unbounded L2 coefficient state reduced C star'),('whole-reset-optimum','Gamma joint subordinator free word torus optimal complete reset entropy ancillary marginal'),('cusp-continuum-density','continuous low Thorin corner positive law inverse Mellin density score total variation Fox H arctangent'),('contact-central-fine-law','contact nilmanifold full central signed copy oscillator conditioned spectral probability tightness heat coefficients a3 a4'),('Dirac-B-valued','Dirac spectral truncation common Lip approximate order B valued relative compact quantum metric'),('native-power-map','punctured torus native power map Jacobian fibre average n4 cohomology degree3 n3 Gamma rate'),('jump-full-entangled','nonlocal Gamma jump entropy balance unbounded normal entangled core approximation')]:requests.append(dict(kind='surprise',address=key,query=q,scope='Changed producer or missing native operand; persistent research question only'))

for a in json.load(open(O/'all-positive-floor-receiver-feedback-v1.json'))['applications']:
 requests.append(dict(kind='changed-floor-binding',address=str(a['binding']['lane_ordinal']),binding=a['binding'],query=a['question']+' '+a['proposal']+' '+a['probe']+' '+a['falsifier'],mathematical_feedback=a['feedback'],full_feedback=pin(O/'all-positive-floor-receiver-feedback-v1.json')))
for a in json.load(open(O/'cross-line-native-power-feedback-v1.json'))['applications']:
 requests.append(dict(kind='changed-native-power-binding',address=str(a['binding']['lane_ordinal']),binding=a['binding'],query=a['question']+' '+a['proposal']+' '+a['guards']+' '+a['falsifier'],mathematical_feedback=a['feedback'],full_feedback=pin(O/'cross-line-native-power-feedback-v1.json')))

owner=ReviewedFrontier(json.load(open(R/'search-current.json')));start=time.time();qs=[]
try:
 for q in requests:
  q['source_libraries']=source_query(q['query']);q['reviewed_atlas']=owner.query(q['query'][:4000],limit=1);q['automatic_promotions']=0;qs.append(q)
  if len(qs)%100==0:print(json.dumps(dict(progress=len(qs),total=len(requests),elapsed=time.time()-start)),flush=True)
 owner.verify()
finally:owner.close()
for i,(name,co,ass) in enumerate(conns):
 backend[i]['issued_distinct_cards']=len(issued[name]);backend[i]['issued_source_file_pins_verified']=intake.verify_issued_source_pins(list(issued[name].values()),ass);co.close()
obj=dict(schema='Theory375AnalyticAfterActualFeedback-v2',queries=qs,counts=dict(binding_queries=853,parent_queries=17,literal_global_action_queries=12,surprise_queries=7,changed_floor_binding_queries=118,changed_native_power_binding_queries=19,total_queries=len(qs)),feedback_inputs=[pin(O/n) for n in ['free-resolvent-proof-v1.md','seam-regularization-proof-v1.md','contact-complete-coefficients-proof-v1.md','cusp-positive-producer-proof-v1.md','dirac-power-comparisons-proof-v1.md','jump-entropy-stein-proof-v1.md','free-end-oriented-CP-floor-proof-v1.md','all-positive-floor-receiver-feedback-v1.json','cross-line-native-power-feedback-v1.json','receiver-passes-current-freeze-v1.json.gz','source-passes-current-freeze-v1.json']],root_current_metadata_receipt=pin(R/'campaign-code/theory375/root/metadata/receipt.json'),backend=backend,elapsed_seconds=time.time()-start,phase='AFTER frozen question/proposal/probe/feedback and exact mathematical controls; subsequent primary span checks recorded separately',source_role_classification='Individually authored facet and parent/source tests; never inferred from retrieved top card or keyword.',automatic_promotions=0,native_ports=0,primary_unread_occurrences_are_pending_debt=True)
with gzip.open(O/'afterfeedback-search-v2.json.gz','wt') as f:json.dump(obj,f,sort_keys=True,ensure_ascii=False,separators=(',',':'))
print(json.dumps(dict(status='afterfeedback-PASS',counts=obj['counts'],elapsed=obj['elapsed_seconds'],issued=[{k:v for k,v in b.items() if k not in ['metadata','database']} for b in backend])),flush=True)

"""Batch literal current-qualified retrieval, preserving complete receiver questions separately."""
from pathlib import Path
import json,gzip,hashlib,datetime,sys,re
D=Path(__file__).resolve().parent
bindings=json.load(gzip.open(D/'literal-binding-questions-v1.json.gz','rt'))
freeze=[]
for b in bindings:
 query=(b['facet_id']+' '+str(b['original_request'])+' '+str(b['original_operand']))[:4096]
 freeze.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],query=query,full_question=b['literal_question'],full_original_request=b['original_request'],full_remaining_operand=b['current_operand'],original_operand=b['original_operand'],guard_sha256=hashlib.sha256(json.dumps(b['original_guard_payload'],sort_keys=True).encode()).hexdigest(),frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),phase='Receiver-local adaptation search, after family construction. Initial19 constructor questions were separately frozen before constructor choice.',first_origin_claim=False))
(D/'all-binding-adaptation-questions-v1.json.gz').write_bytes(gzip.compress(json.dumps(freeze).encode(),mtime=0))
sys.path.insert(0,'apoly');from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
owner=QualifiedReviewedFrontier(json.loads(Path('search-current.json').read_text()));owner.verify()
records=[owner.current_view(r)for r in owner._records];terms=[set(re.findall('[a-z0-9]+',canonical(r).decode().casefold()))for r in records];results=[]
for q in freeze:
 words=set(re.findall('[a-z0-9]+',q['query'].casefold()));rank=[]
 for r,ts in zip(records,terms):
  exact=q['query'] in [r['id'],*r['parents']];overlap=sorted(words&ts)
  if exact or overlap:rank.append(dict(id=r['id'],score=1000*exact+len(overlap),shared_terms=overlap,qualified_record_sha256=hashlib.sha256(canonical(r)).hexdigest()))
 rank.sort(key=lambda r:(-r['score'],r['id']));results.append(dict(commitment_id=q['commitment_id'],facet_id=q['facet_id'],query=q['query'],top_matches=rank[:4],eligible_count=len(rank),all_order_sha256=hashlib.sha256(canonical([r['id']for r in rank])).hexdigest(),candidate_only=True,constructor_selected_by_rank=False))
owner.verify();owner.close()
(D/'all-binding-qualified-search-results-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory387LiteralBindingBatchRetrieval-v1',scope='Campaign-local batch implementation of the same literal ranking; complete qualified owner verified before and after. Not a newly installed public service.',records=len(records),bindings=len(results),results=results,automatic_promotions=0)).encode(),mtime=0));print('actual current-qualified retrieval',len(records),'records;',len(results),'binding requests')

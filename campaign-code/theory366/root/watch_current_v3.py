"""Frozen full watched queries; checkpoint every returned or guarded branch."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import importlib,json,gzip,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
OUT=R/'campaign-code/theory366/postchange/current-v3'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=OUT/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),str(q);q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
from continuation_search_extension import question_context
assert (R/'search-current.json').read_bytes()==(R/'theory366-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory366-search-manual-v1.md').read_bytes()
config=read('theory366-search-current-v1.json');scope=read('campaign-code/theory366/execution-scope-v1.json');portfolio=read('campaign-code/theory366/discovery-prep/prospective-portfolio-v1.json');book=read('theory366-discovery-candidates-v1.json');parents={q['commitment_id']:q for q in scope['questions']};qs=[]
for old in portfolio['requests']:
 q=dict(id=old['request_id'],kind=old['kind'],parents=old['target_parent_ids'],query=old['query'],full_context=old['full_context'],origin='Changed published inputs; no first-origin discovery claim')
 if old['kind']=='parent':q.update(query=parents[old['identity']]['question'],exact_original_question=True)
 qs.append(q)
for f in book['facets']:
 qs.append(dict(id='new-facet.'+f['facet_id'],kind='new-facet',parents=f['parents'],query=f['watch_query'],full_context=pin('theory366-discovery-candidates-v1.json'),origin='Actual newly admitted guarded local input watch'))
cards=read('theory366-external-sourcecards-v2.json');pids=sorted({c['paper_id']for c in cards['cards']})
for pid in pids:
 qs.append(dict(id='external.'+pid,kind='external-source',parents=[],query=pid,expected_external_cards=sum(c['paper_id']==pid for c in cards['cards']),full_context=pin('theory366-external-sourcecards-v2.json'),origin='Explicit version address; no native receiver inference'))
qualification=read('campaign-code/theory366/postchange/query-qualification-v1.json');original207=dict(qs[207]);assert qualification['original_request']==original207
qs[207]=dict(original207,query=qualification['qualified_semantic_query'],original_proposed_watch_query=original207['query'],watch_query_qualification=pin('campaign-code/theory366/postchange/query-qualification-v1.json'))
(OUT/'queries').mkdir(parents=True,exist_ok=True)
write('freeze.json',dict(schema='Theory366WatchedPostchangeFreeze-v1',created_utc=datetime.now(timezone.utc).isoformat(),configuration=pin('theory366-search-current-v1.json'),manual=pin('theory366-search-manual-v1.md'),publication=pin('theory366-publication-v2.json'),adjudication=pin('theory366-commitment-adjudication-v1.json'),scope=pin('campaign-code/theory366/execution-scope-v1.json'),runner=pin('campaign-code/theory366/root/watch_current_v3.py'),requests=qs,native_checker_budget=0,automatic_promotions=0,first_origin_claimed=False,per_query_checkpoints=True))
live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data']);rows=[]
try:
 live.verify()
 prior=read('campaign-code/theory366/postchange/current-v2/freeze.json')
 assert prior['requests']==[original207 if i==207 else q for i,q in enumerate(qs)]
 for i,q in enumerate(qs):
  oldpath=R/f'campaign-code/theory366/postchange/current-v2/queries/{i:03d}.receipt.json'
  if oldpath.exists():
   oldrow=json.loads(oldpath.read_text());oldraw=oldrow['raw'];assert pin(oldraw['path'])==oldraw
   assert all(oldrow[k]==v for k,v in q.items()) and oldrow['source_query_branch_captured'] is True and oldrow['status']=='returned-full-portfolio'
   actual=json.loads(gzip.decompress((R/oldraw['path']).read_bytes()));assert actual['request']==q and actual['result']['current_root_adjudication']=='theory366-commitment-adjudication-v1.json' and actual['result']['current_source_context_manifest']=='theory366-source-context-manifest-v2.json'
   oldrow['checkpoint_continuation']='Actual unchanged current366 result from closed v1/v2 instances, preserved verbatim raw; no Source replay'
   rows.append(oldrow);write(f'queries/{i:03d}.receipt.json',oldrow);print('CHECKPOINT reused '+q['id'],flush=True);continue
  direct=question_context('theory366-question-context-v1.json',q['query'])
  if q.get('exact_original_question'):assert len(direct['rows'])==1 and direct['rows'][0]['commitment_id']==q['id'][7:]
  result=None;error=None
  try:result=live.source.query(q['query'],limit=4)
  except ValueError as e:
   # Only the inherited literal intent gate is a bounded mathematical watch.
   if str(e) not in ('declared-intent-not-visible','conflicting-declared-intent'):
    write(f'queries/{i:03d}.unexpected-error.json',dict(request=q,error=dict(type=type(e).__name__,reason=str(e)),exact_context=direct,automatic_promotions=0))
    raise
   error=dict(type=type(e).__name__,reason=str(e),authority='Bounded current literal intent rejection; direct full original context retained, no no-path theorem')
  if result is not None:
   assert result['automatic_promotions']==0 and result['current_root_adjudication']=='theory366-commitment-adjudication-v1.json'
   assert result['literature_candidates']['native_checker_calls']==0
   assert result['current_source_context_manifest']=='theory366-source-context-manifest-v2.json'
   assert result['reviewed_receiver_mechanisms']['automatic_promotions']==0
   if q.get('exact_original_question'):assert len(result['retained_question_context']['rows'])==1
   if q['kind']=='external-source':assert len(result['reviewed_external_source_candidates']['portfolio'])==q['expected_external_cards']
  live.verify()
  name=f'queries/{i:03d}.json.gz';raw=json.dumps(dict(request=q,result=result,error=error,exact_context=direct if q.get('exact_original_question')else None,execution_origin='fresh-root-current-query',source_query_branch_captured=True),sort_keys=True,separators=(',',':')).encode();(OUT/name).write_bytes(gzip.compress(raw,mtime=0))
  row=dict(**q,raw=pin(str((OUT/name).relative_to(R))),native_checker_calls=0,automatic_promotions=0,status='returned-full-portfolio'if result is not None else'bounded-literal-intent-rejection',matched_exact_context=len(result['retained_question_context']['rows'])if result else None,exact_context_verified=len(direct['rows']),source_query_branch_captured=True)
  write(f'queries/{i:03d}.receipt.json',row);rows.append(row);print('CHECKPOINT current '+q['id']+' '+row['status'],flush=True)
 live.verify();statistics=dict(live._snapshot.statistics)if live._snapshot else dict(mode='full-sha')
finally:live.close()
write('receipt.json',dict(schema='Theory366ActualWatchedPostchangeReceipt-v1',status='PASS',freeze=pin('campaign-code/theory366/postchange/current-v3/freeze.json'),requests=rows,request_count=len(rows),fresh_root_query_calls=len(rows),consumed_actual_independent_queries=0,continued_same_version_checkpoint_queries=207, fresh_calls_this_instance=len(rows)-207, actual_current_Source_instances=3, prior_query_validation_rejections=[pin('campaign-code/theory366/postchange/failed-instance-v2.json')], repaired_new_facet_watch_query=pin('campaign-code/theory366/postchange/query-qualification-v1.json'), prior_preverification_guard_rejections=[pin('campaign-code/theory366/postchange/failed-instance-v1.json')], query_call_count_boundary='fresh_root_query_calls counts unique completed current retrieval calls; one prior owner-verification rejection and one query-grammar rejection returned no complete retrieval portfolio and are separately frozen', full_source_portfolios=sum(r['status']=='returned-full-portfolio'for r in rows),bounded_literal_rejections=sum(r['status']=='bounded-literal-intent-rejection'for r in rows),uncaptured_branches=0,exact_original_parent_count=63,new_local_facet_count=len(book['facets']),actual_backend=config['backend'],native_checker_calls=0,automatic_promotions=0,new_mathematical_discoveries_claimed=False,postchange_pass=True,verification_statistics=statistics))
print('PASS actual full current watch with every branch saved',len(rows),flush=True)

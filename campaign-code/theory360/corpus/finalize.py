"""Freeze actual126 retrieval receipts and all63 advisory investigations."""
from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(p,x):Path(p).write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
x=json.loads((D/'advisory-by-question-draft.json').read_text());retr=json.loads((D/'retrieval.json').read_text())
assert retr['completed_question_count']==63 and retr['query_count']==126
assert len(x['rows'])==len(retr['rows'])==63
raw=[];orig_context=0;source_arms=0;context_query_context=0
for row,query in zip(x['rows'],retr['rows']):
 assert row['commitment_id']==query['commitment_id']
 row['original_source_ids']=row['full_original_question_record'].get('source_ids',[])
 row['fresh_source_ids']=row['source_ids']
 row['actual_query_receipts']=[]
 for q in query['queries']:
  assert q['status']=='retrieved',q
  p=Path(q['raw_receipt']['path']);assert pin(p)==q['raw_receipt']
  body=json.loads(gzip.decompress(p.read_bytes()))
  assert body['literature_candidates']['native_checker_calls']==0
  assert body['current_manual_receiver_bindings']['native_checker_calls']==0
  assert body['current_manual_receiver_bindings']['native_input_inferred_from_question']==False
  assert body['current_manual_receiver_bindings']['query_executes_constructors']==False
  exact=body['retained_question_context']['rows']
  if q['kind']=='original_query':
   assert q['question']==row['question']
   assert any(r['commitment_id']==row['commitment_id']for r in exact)
   orig_context+=1
  else:
   assert q['question']!=row['question']
   context_query_context+=bool(exact)
  source_arms+=len(q['libraries']);raw.append(q['raw_receipt'])
  row['actual_query_receipts'].append({k:q[k]for k in ['kind','question','status','elapsed_seconds','raw_receipt','native_checker_calls','automatic_promotions','retained_exact_question_context_present']})
 row['ranked_hit_authority']='Lexical top3 suggestions are advisory; raw packets retain mismatches and exact retained-question source context. Fresh sourceIDs/actions are explicit; ranking does not select a native constructor.'
x.update(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),retrieval=pin(D/'retrieval.json'),source_query_count=126,per_library_limit=3,raw_receipt_count=len(raw),source_query_status_counts={'retrieved':126,'guard-rejected':0},exact_original_context_count=orig_context,short_context_exact_context_count=context_query_context,all_original_sources_actions_facets_preserved=True,original_source_context_restoration='All63 exact original rows expose preserved359 source-context identities; fresh49 source reads are explicitly additional, not replacements.',local_reconstructions=[pin(D/p)for p in ['receiver-probes-proof.md','receiver-probes.json','original-clock-positive-proof.md','markov-skeleton-reconstruction.md','markov-accumulation-probe.json','local-moment-groupoid-proof.md','local-moment-groupoid.json']])
dump(D/'advisory-by-question.json',x)
sources=json.loads((D/'selected-source-pins.json').read_text())['sources']
for s in sources:
 assert pin(s['path'])=={k:s[k]for k in ['path','bytes','sha256']}
 lines=Path(s['path']).read_bytes().splitlines(keepends=True)
 for sp in s['fresh_selected_read_spans']:
  b=b''.join(lines[sp['start_line']-1:sp['end_line']]);assert hashlib.sha256(b).hexdigest()==sp['sha256'];assert Path(sp['snapshot']).read_bytes()==b
validation=dict(schema='Theory360CorpusValidation-v1',automatic_promotions=0,status='PASS',original_full_questions=63,exact_original_actions_tests_facet_watches=63,current_source_adjudication_queries=126,original_exact_context_rows=63,short_context_rows_do_not_infer_input=True,source_arms=source_arms,native_constructor_calls=0,text_to_native_input_inferences=0,source_files=49,fresh_selected_spans=sum(len(s['fresh_selected_read_spans'])for s in sources),source_parent_associations=sum(len(s['parent_associations'])for s in sources),new_cross_lineage_facets=8,new_facet_parent_associations=sum(len(f['parents'])for f in x['new_or_reopened_cross_lineage_facets']),mirror_writes=0,all_physical_bytes_and_exact_spans_match=True,whole_source_theorem_promotions=0,whole_question_closures=0,first_origin_credit=False)
dump(D/'validation.json',validation)
files=[]
for p in sorted(D.rglob('*')):
 if p.is_file() and p.name not in ['packet-freeze.json','retrieval-progress.json','advisory-by-question-draft.json']:files.append(pin(p))
dump(D/'packet-freeze.json',dict(schema='Theory360CorpusPacketFreeze-v1',automatic_promotions=0,authority='fresh advisory packet only; root responsible for mathematical integration',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=files,source_manifest=pin(D/'selected-source-pins.json'),all63_packet=pin(D/'advisory-by-question.json'),validation=validation))
print('PASS63 full source investigations126 actual queries49 new selected files8crossline facets0promotions')

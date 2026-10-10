from pathlib import Path
import json,gzip,hashlib,runpy,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);b=canonical(x)+b'\n';p.open('xb').write(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
old=json.load(open(O/'before-constructor-question-freeze-v1.json'));requests=old['requests'];snap=pin(O/'source-mechanism-snapshot-v1.json.gz');snapshot=json.loads(gzip.decompress((O/'source-mechanism-snapshot-v1.json.gz').read_bytes()));rows=snapshot['rows']
import importlib.util
s=importlib.util.spec_from_file_location('inv',R/'campaign-code/theory372/continuity-prep/read_inventory_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);A=m.lane_payload('integral-history');parents={q['commitment_id']:q for q in A['questions']}
qual=[]
for req in requests:
 if req['kind']!='sourceaction':continue
 i=int(req['id'].split('.')[-1]);a=A['source_actions'][i];body=a['literal_action'].get('full_root_retained_source_action',{}).get('action',{})
 text=body.get('next_action',body.get('action',''));guard=body.get('receiver_specific_guard','')
 if isinstance(text,dict):text=json.dumps(text,ensure_ascii=False)
 query=parents[a['commitment_id']]['question']+' '+str(text)+' '+str(guard)
 if len(query)>4096:raise ValueError('Semantic question still exceeds documented receiver bound')
 qual.append(dict(request_id=req['id'],old_question_sha256=hashlib.sha256(req['query'].encode()).hexdigest(),old_question_characters=len(req['query']),new_question_characters=len(query),literal_action_ref=a['full_action_ref'],whole_literal_source_action_preserved=True))
 req['query']=query;req['whole_literal_action_ref']=a['full_action_ref']
freeze=save('before-constructor-question-freeze-v2.json',dict(schema='Theory372IntegralHistoryQuestionFreeze-v2',previous_freeze=pin(O/'before-constructor-question-freeze-v1.json'),before_constructor=True,requests=requests,qualifications=qual,automatic_promotions=0,first_origin=False))
save('intake-failure-qualification-v1.json',dict(status='REPAIRED-UNEXECUTED-SOURCE-ACTION-QUERIES',actual_error='ValueError: Supply a nonempty question of at most4096 characters',partial_successful_packets=236,failed_stage='First literal source action full-JSON question, before constructing source proposals',failed_request_not_a_no_path=True,earlier_packets_unchanged=True,semantic_queries_keep_complete_literal_action_refs=True,repair_freeze=freeze,automatic_promotions=0))
C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));public=C['activate_public_metadata'](C['definition_spec']());indices={}
for name,needle in [('september','september'),('october','october')]:
 rr=[dict(id=k,kind='literature-mechanism',name=v['source'].get('source_claim',k),text=json.dumps(v['source'],ensure_ascii=False))for k,v in rows.items()if needle in v['file']['path']];indices[name]=public['DeterministicTextIndex'](rr)
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));out=[]
try:
 ordered=sorted(requests,key=lambda r:(0 if r['kind']=='surprise'else 1,r['id']))
 for req in ordered:
  pp=O/'proposals'/(req['id']+'.json.gz')
  if not pp.exists():
   written=owner.query(req['query'],4);source={}
   for name,index in indices.items():
    result=index.search(req['query'],limit=len(index.rows));source[name]=dict(full_eligible_proposal=result,selected_full_sources=[rows[a['id']]for a in result['portfolio'][:3]])
   save('proposals/'+req['id']+'.json.gz',dict(request=req,current_written_proposal=written,corpus_proposals=source,snapshot=snap,freeze=freeze,automatic_promotions=0,native_calls=0,first_origin=False))
  d=json.loads(gzip.decompress(pp.read_bytes()));written=d['current_written_proposal'];out.append(dict(id=req['id'],pin=pin(pp),eligible_written=written['eligible_records'],selected_written=[x.get('record_id',x.get('id'))for x in written.get('matches',[])],corpus_counts={k:len(v['full_eligible_proposal']['portfolio'])for k,v in d['corpus_proposals'].items()}))
finally:owner.close()
save('before-constructor-intake-receipt-v2.json',dict(status='PASS',freeze=freeze,snapshot=snap,requests=out,request_count=len(out),corpus_rows={k:len(v.rows)for k,v in indices.items()},assignment_parents=len(A['questions']),unique_facets=len({r['original_operative_row']['facet_id']for r in A['incidences']}),full_bindings=len(A['incidences']),full_contexts=sum(len(r['complete_context_occurrences'])for r in A['incidences']),source_actions=len(A['source_actions']),automatic_promotions=0,Source_instances=0,native_calls=0,mirror_mutations=0))
print(json.dumps(dict(status='PASS',requests=len(out),corpus_rows={k:len(v.rows)for k,v in indices.items()})))

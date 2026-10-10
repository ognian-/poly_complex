"""Actual feedback-round current metadata queries; no Source owner/native calls."""
import pathlib,json,gzip,hashlib,runpy,sys,time
sys.dont_write_bytecode=True
ROOT=pathlib.Path(__file__).resolve().parents[3];P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_absolute() else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,value):
 b=(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode();p=P/name;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(gzip.compress(b,mtime=0) if p.suffix=='.gz' else b);return pin(p)
feedback=json.load(open(P/'individual-feedback-v1.json'));actions=json.load(open(P/'source-action-feedback-v1.json'));leads=json.load(open(P/'pending-leads-v1.json'))
queries=[dict(id='facet:'+r['facet_id'],question=r['facet_id']+'. '+r['concrete_remaining_original_operand'],feedback_pointer='/facets/'+str(i)) for i,r in enumerate(feedback['facets'])]
queries += [dict(id='sourceaction:'+r['parent'],question=r['parent']+'. '+r['prospective_original_receiver_probe'],feedback_pointer='/actions/'+str(i)) for i,r in enumerate(actions['actions'])]
queries += [dict(id='newlead:'+r['id'],question=r['id']+'. '+r['remaining'],feedback_pointer='/new_discussion_leads/'+str(i)) for i,r in enumerate(leads['new_discussion_leads'])]
receipt=json.load(open(ROOT/'campaign-code/theory370/root/metadata/receipt.json'));snapref=receipt['complete_row_snapshot'];snap_path=ROOT/snapref['path'];assert pin(snap_path)==snapref
C=runpy.run_path(str(ROOT/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));spec=C['definition_spec']();public=C['activate_public_metadata'](spec)
freeze=save('afterwatch-frozen-questions-v1.json',dict(schema='Theory370GeometryActualAfterFeedbackQuestionFreeze-v1',feedback=pin(P/'individual-feedback-v1.json'),actions=pin(P/'source-action-feedback-v1.json'),new_pending=pin(P/'pending-leads-v1.json'),current_snapshot=snapref,public_definition_spec=spec,queries=queries,automatic_promotions=0,Source_instances=0,native_calls=0,after_feedback_before_actual_queries=True))
snapshot=json.load(gzip.open(snap_path));index=public['DeterministicTextIndex'](snapshot['rows'].values());initial=public['seal'](index);assert initial==receipt['final_complete_index_digest']==snapshot['index_digest']
families=json.load(open(ROOT/'theory368-metadata-family-map-v1.json'));lookup={rid:family for family in families['families'] for rid in family['exact_metadata_ids'] if rid in index.rows}
rows=[];t=time.monotonic()
for i,q in enumerate(queries,1):
 result=public['metadata_query'](index,lookup,q['question'],4);pool=result['full_eligible_metadata'];assert len(pool)==result['eligible_pool_count'] and result['top1_preserved']
 packet=dict(schema='Theory370GeometryActualAfterFeedbackPool-v1',question=q,current_row_snapshot=snapref,complete_ordered_pool=[dict(id=r['source_record']['id'],shared_terms=r['source_record']['shared_terms'],display_family_id=r['display_family_id']) for r in pool],family_cap4=result['family_cap4'],raw_cap4=result['raw_cap4'],eligible_pool_count=len(pool),lossless_reconstruction='Join eachid to the exact root row-snapshot, add shared_terms; source/theorem/native guards remain unproved.',automatic_promotions=0,Source_instances=0,native_calls=0)
 ref=save('afterwatch-queries/'+str(i).zfill(3)+'.json.gz',packet);rows.append(dict(request_id=q['id'],actual_query=ref,eligible=len(pool),selected_ids=[r['source_record']['id'] for r in result['family_cap4']],result='candidate exposure only; no guard/native map inference'))
 if i%30==0:print(i,'/',len(queries),flush=True)
final=public['seal'](index);assert final==initial and pin(snap_path)==snapref
out=dict(schema='Theory370GeometryActualAfterFeedbackWatchReceipt-v1',status='PASS',freeze=freeze,complete_queries=len(rows),queries=rows,initial_complete_index_digest=initial,final_complete_index_digest=final,Source_instances=0,native_calls=0,model_calls=0,automatic_promotions=0,first_origin_claimed=False,elapsed_seconds=time.monotonic()-t)
ref=save('afterwatch-receipt-v1.json',out);print(json.dumps(dict(status='PASS',receipt=ref)))

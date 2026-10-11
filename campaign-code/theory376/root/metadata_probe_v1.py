"""ADVISORY DRAFT: adopt at root/metadata_probe_v1.py only after root review.

Read-only complete current-atlas proposals with lossless shared row storage.

This uses the already reviewed public lexical definitions. It starts no Source
owner, infers no guard, and makes no mathematical promotion.
"""
from pathlib import Path
import json,runpy,hashlib,gzip,sqlite3,fcntl,os,sys,time
from types import SimpleNamespace
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'campaign-code/theory376/root/metadata'
def pin(p):
 q=ROOT/p;b=q.read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,o):
 q=OUT/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();b=(json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode();payload=gzip.compress(b,mtime=0) if q.suffix=='.gz' else b
 if len(payload)>=100_000_000:raise ValueError('Individual metadata artifact exceeds repository file limit')
 with q.open('xb') as f:f.write(payload)
 return dict(path=str(q.relative_to(ROOT)),bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
def sha(q):
 h=hashlib.sha256()
 with q.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def main():
 if Path(__file__).resolve()!=ROOT/'campaign-code/theory376/root/metadata_probe_v1.py':raise ValueError('Advisory draft must be reviewed and adopted at the root script path before execution')
 if sys.version_info[:2]!=(3,14):raise ValueError('Use system Python3.14 for the pinned reviewed AST closure; do not bypass the definition hash check')
 C=runpy.run_path(str(ROOT/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'))
 planpath='campaign-code/theory368/postchange/current-watch-draft-execution-plan-root-actual-v1.json';old=C['read'](planpath);spec=C['pinned'](old['public_definition_spec']);assert C['definition_spec']()==spec
 inventory_path='campaign-code/theory376/root/prospective-requests-v1.json';inv=C['read'](inventory_path);assert len(inv['requests'])==617
 assert inv['parents']==63 and inv['facets']==554 and inv['receiver_bindings']==2259 and inv['complete_question_equality_checked'] is True
 guards=C['pinned'](inv['guard_context_index']);assert guards['binding_count']==len(guards['bindings'])==2259
 assert len({(r['commitment_id'],r['facet_id']) for r in guards['bindings']})==2259
 assert guards['completed_input_binding_count']==len(guards['completed_input_bindings'])==36
 assert sum(len(r['all_historical_context_refs']) for r in guards['bindings']+guards['completed_input_bindings'])==5218
 assert all(not r['operative_assignment_required'] and r['completed_local_input_only'] for r in guards['completed_input_bindings'])
 facet_indices=[i for req in inv['requests'] if req['kind']=='facet' for i in req['guard_context_binding_indices']]
 assert sorted(facet_indices)==list(range(2259))
 for req in inv['requests']:
  assert req['guard_context_index']==inv['guard_context_index']
  for i in req['guard_context_binding_indices']:
   binding=guards['bindings'][i]
   assert binding['commitment_id'] in req['parent_ids']
   if req['kind']=='facet':assert binding['facet_id']==req['identity']
   assert binding['complete_context_controls_receiver_and_guards'] and binding['null_projection_does_not_erase_inherited_guards']
 
 cfg=C['read']('theory368-search-current-v3.json');warm=old['existing_closed_warm_cache'];refs=[pin(inventory_path),pin('theory376-baseline.json'),pin('campaign-code/theory376/blind/advisory-v1.json'),pin('theory368-search-current-v3.json'),pin(str(Path(__file__).relative_to(ROOT))),pin('campaign-code/theory368/postchange/current-watch-draft-common-v3.py'),inv['guard_context_index'],inv['complete_scope'],inv['full_context_inventory'],*C['data_graph'](cfg),old['public_definition_spec']]
 for r in refs:C['verify'](r)
 for k in ('database','entry_owner','cache_owner','lease'):C['verify_external'](warm[k])
 freeze=save('freeze.json',dict(schema='Theory376RootMetadataProposalFreeze-v1',automatic_promotions=0,authorized_by='root',inventory=refs[0],pinned_inputs=refs,requests=617,logical_receivers=2259,full_Source_instances=0,native_checker_budget=0,actual_complete_pool_required=True,first_origin_claimed=False,scope='Current Source368 warm metadata projection, with complete Theory376 question and guard references; reader lanes retain their own before-constructor freezes',python_runtime=sys.version,root_adjudicated=False,mathematics_executed=False))
 started=time.monotonic();fd=os.open(warm['lease']['path'],os.O_RDONLY|os.O_NOFOLLOW);fcntl.flock(fd,fcntl.LOCK_SH|fcntl.LOCK_NB);conn=sqlite3.connect(Path(warm['database']['path']).as_uri()+'?mode=ro&immutable=1',uri=True);conn.execute('PRAGMA query_only=ON')
 try:
  assert dict(conn.execute('SELECT key,value FROM persistent_meta'))['root_digest']==warm['root_digest']
  public=C['activate_public_metadata'](spec);grammar,gh=public['grammar_chain'](ROOT,cfg['data']['grammar']);coords,ch=public['coordinate_chain'](ROOT,cfg['data']['coordinates']);assert not set(gh)&set(ch);handles={**gh,**ch}
  projection=SimpleNamespace(atlas=SimpleNamespace(connection=conn),grammar=grammar,coordinates=coords,handle=lambda x:handles[x]);index=public['DeterministicTextIndex'](public['metadata_rows'](projection));public['annotate'](SimpleNamespace(metadata=index,reviewed=SimpleNamespace(rows={})),C['read']('theory267-coordinate-bindings.json'),C['read']('theory269-source-clarifications.json'))
  initial=public['seal'](index);assert initial==old['expected_complete_metadata_index_digest'];families=C['read']('theory368-metadata-family-map-v1.json');lookup={}
  for family in families['families']:
   for rid in family['exact_metadata_ids']:
    assert rid not in lookup
    if rid in index.rows:lookup[rid]=family
  # Store each immutable metadata row once. Query-dependent shared terms and
  # exact complete score order reconstruct every full eligible proposal.
  snapshot=save('row-snapshot.json.gz',dict(schema='Theory376LosslessMetadataRowSnapshot-v1',index_digest=initial,rows=index.rows,authority='Lexical candidate memory only; no native guard'))
  receipts=[]
  for i,req in enumerate(inv['requests'],1):
   result=public['metadata_query'](index,lookup,req['query'],4)
   assert result['top1_preserved'] and len(result['full_eligible_metadata'])==result['eligible_pool_count']
   records=result['full_eligible_metadata'];compact=[dict(id=x['source_record']['id'],shared_terms=x['source_record']['shared_terms'],display_family_id=x['display_family_id']) for x in records]
   packet=dict(schema='Theory376ActualCompleteMetadataProposal-v1',automatic_promotions=0,request=req,metadata_row_snapshot=snapshot,complete_ordered_pool=compact,eligible_count=len(compact),exact_family_groups=result['exact_display_groups'],family_cap4=result['family_cap4'],raw_cap4=result['raw_cap4'],top1_preserved=True,Source_instances=0,native_calls=0,authority='No inferred native input, guard or mathematical result',lossless_pool_reconstruction='For each complete_ordered_pool item, join id to snapshot.rows and add shared_terms, executable=false,automatic_promotions=0; exact family lookup follows pinned family map.')
   rp=save('queries/'+req['kind']+'/'+req['identity']+'.json.gz',packet);receipts.append(dict(request_id=req['request_id'],parents=req['parent_ids'],raw=rp,eligible=len(compact),selected_ids=[x['source_record']['id'] for x in result['family_cap4']]))
   if i%50==0 or i==617:print('Current atlas proposals',i,'/617',flush=True)
  final=public['seal'](index);assert initial==final
  for r in refs:C['verify'](r)
  for k in ('database','entry_owner','cache_owner','lease'):C['verify_external'](warm[k])
  receipt=save('receipt.json',dict(schema='Theory376ActualRootMetadataReceipt-v1',status='PASS',automatic_promotions=0,freeze=freeze,complete_row_snapshot=snapshot,requests=receipts,completed=617,parents=63,facets=554,logical_incidences=2259,initial_complete_index_digest=initial,final_complete_index_digest=final,all_pool_orders_and_shared_terms_preserved=True,all_context_and_data_pins_reverified=True,guard_context_index=inv['guard_context_index'],candidate_query_guard_inference=False,python_runtime=sys.version,root_adjudicated=False,mathematics_executed=False,Source_instances=0,native_constructor_calls=0,model_calls=0,first_origin_claimed=False,elapsed_seconds=time.monotonic()-started))
  print(json.dumps(dict(status='PASS',receipt=receipt)))
 finally:conn.close();os.close(fd)


if __name__=='__main__':
 main()

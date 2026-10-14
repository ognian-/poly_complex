from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path('campaign-code/theory413/geometry')
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);assert not p.is_absolute();b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def save(n,o):(D/n).write_text(json.dumps(o,indent=2)+'\n')
P=read('campaign-code/theory413/opening-continuity/geometry-portfolio-v1.json');inputs=P['complete_inputs'];O=P['literal_binding_obligations'];ords=set(P['ordinal_list']);B=read(inputs['complete_binding_handoff']['path'])['rows'];T=read(inputs['complete_receiver_routing']['path'])['rows'];C=read(inputs['complete_context_inventory']['path'])['contexts'];assert len(C)==5353
records={};rp={}
for lane in ['geometry','analytic','integral-history','root/marking']:
 p=f'campaign-code/theory413/{lane}/proposed-records-v1.json'
 if Path(p).exists():
  for i,r in enumerate(read(p)['records']):records[r['ordinal']]=r;rp[r['ordinal']]=ref(p,f'/records/{i}')
 else:
  pp=str(D/'peer-actual-evidence-handles-v1.json')
  for i,r in enumerate(read(pp)['rows']):
   if r['owner']==lane:records[r['ordinal']]=r;rp[r['ordinal']]=ref(pp,f'/rows/{i}')
rows=[];peeronly=[]
F=read(D/'family-results-v1.json')['families']
for i in O['mandatory_literal_binding_indices']:
 b=B[i];t=T[i];assert b['current_array_index']==i
 for j in b['all_context_indices']:
  assert 0<=j<len(C);assert(C[j]['commitment_id'],C[j]['facet_id'])==(b['commitment_id'],b['facet_id'])
 os=t['current_changed_producer_test_ordinals'];own=[o for o in os if o in ords];peer=[o for o in os if o not in ords];assert set(os)<=set(records)
 fam=sorted({f for o in own for f in records[o]['family_ids']})
 if not own:
  comparison='Original literal completion predicate retained: '+str(b['original_completion_test'])+' Current exact peer producers: '+' '.join(str(records[o].get('statement',records[o].get('construction','')))+' Remaining: '+str(records[o].get('remaining_operand',records[o].get('next_exact_test','')))for o in peer)
 else:
  comparison=' '.join(F[k]['result']+' Guard: '+F[k]['falsifier'] for k in fam)
 row=dict(binding_index=b['binding_index'],current_array_index=b['current_array_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],all_context_indices=b['all_context_indices'],context_inventory=inputs['complete_context_inventory'],global_context_positions_verified=True,full_inherited_binding=ref(inputs['complete_binding_handoff']['path'],f'/rows/{i}'),exact_route=ref(inputs['complete_receiver_routing']['path'],f'/rows/{i}'),original_question=b['original_question'],original_completion_test=b['original_completion_test'],current_receiver_passes=[rp[o]for o in own],actual_current_peer_producers=[rp[o]for o in peer],receiver_local_predicate_comparison=comparison,remaining_clause_refs=[dict(record=rp[o],field='remaining_operand')for o in os],retained_reopening_conditions=b['reopening_conditions'],current_qualifications=inputs['mandatory_current_receiver_qualifications'],completed_clause_inputs_preserved=True,full_original_predicate_closed=False,independent_execution_credit=0,peer_only_historical_owner=not own,root_adjudicated=False,automatic_promotions=0)
 rows.append(row)
 if not own:peeronly.append(row)
assert len(rows)==1028 and len(peeronly)==25
save('complete-literal-passes-v1.json',dict(schema='Theory413GeometryCompleteLiteralPasses-v1',rows=rows,opening_selector=pin('campaign-code/theory413/opening-continuity/geometry-portfolio-v1.json'),context_count=5353,automatic_promotions=0));index={r['current_array_index']:j for j,r in enumerate(rows)}
for n,ks,schema in [('literal-binding-handoff-v1.json','owned_literal_binding_indices','Owned'),('watched-producer-passes-v1.json','watched_literal_binding_indices','Watched')]:
 save(n,dict(schema='Theory413Geometry'+schema+'LiteralPasses-v1',rows=[dict(binding_index=B[i]['binding_index'],current_array_index=i,commitment_id=B[i]['commitment_id'],facet_id=B[i]['facet_id'],full_current_pass=ref(D/'complete-literal-passes-v1.json',f'/rows/{index[i]}'))for i in O[ks]],automatic_promotions=0))
save('historical-peer-only-passes-v1.json',dict(schema='Theory413GeometryHistoricalPeerOnlyPasses-v1',rows=peeronly,independent_execution_credit=0,automatic_promotions=0))
facets={r['facet_id']for r in rows};V=read(inputs['complete_literal_variants']['path'])['rows'];vrows=[]
for i,v in enumerate(V):
 if v['facet_id']not in facets:continue
 matches=[j for j,r in enumerate(rows)if r['facet_id']==v['facet_id']]
 vrows.append(dict(variant_index=i,exact_original_variant=ref(inputs['complete_literal_variants']['path'],f'/rows/{i}'),literal_question=v['literal_question'],literal_completion_test=v['literal_completion_test'],exact_remaining_literal_clauses=v['exact_remaining_literal_clauses'],actual_receiver_comparisons=[ref(D/'complete-literal-passes-v1.json',f'/rows/{j}')for j in matches],all_variants_preserved=True,completed_clause_inputs_preserved=True,full_original_predicate_closed=False,independent_execution_credit=0))
save('literal-variant-handoff-v1.json',dict(schema='Theory413GeometryLiteralVariants-v1',rows=vrows,automatic_promotions=0))
save('literal-coverage-validation-v1.json',dict(schema='Theory413GeometryLiteralCoverage-v1',mandatory=1028,historical_owned=609,current_watched=419,peer_only_historical=25,literal_variants=len(vrows),complete_context_inventory=5353,represented_context_indices=len({j for r in rows for j in r['all_context_indices']}),all_context_positions_verified=True,exact_all_current_peer_records=True,no_fabricated_own_execution=True,automatic_promotions=0))
print(dict(literals=len(rows),peeronly=len(peeronly),variants=len(vrows),contexts=len({j for r in rows for j in r['all_context_indices']})))

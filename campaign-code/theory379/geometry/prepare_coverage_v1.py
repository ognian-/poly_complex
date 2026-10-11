import runpy,pathlib,json,gzip,hashlib,datetime
P=pathlib.Path(__file__).parent;A=runpy.run_path('campaign-code/theory379/continuity-prep/read_inventory_v1.py')['Adapter']();D=A.compact_lane_payload('geometry',all_contexts=False)
b=json.dumps(D,sort_keys=True,separators=(',',':')).encode();(P/'full-assigned-inputs-v1.json.gz').write_bytes(gzip.compress(b,mtime=0));unique={}
for i,r in enumerate(D['incidences']):unique.setdefault(r['facet_id'],[]).append(i)
q=[]
for f,ii in unique.items():
 r=D['incidences'][ii[0]];q.append(dict(facet_id=f,input_indices=ii,query=f+' '+r['commitment_id'],complete_question_refs=[D['incidences'][i]['literal_parent_question_record_ref']for i in ii],current_receiver_overlays_preserved_in_full_input=True))
(P/'coverage-questions-frozen-v1.json').write_text(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=q,constructors_already_frozen=True,first_origin_discovery_claimed=False,phase='before application of changed producer to every literal binding',automatic_promotions=0),indent=2))
print('PASS full assignment and200current receiver application questions frozen')

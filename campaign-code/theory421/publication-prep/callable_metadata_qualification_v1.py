"""Exact qualification of two retained direct-candidate declarations, not services."""
D='campaign-code/theory421/'
QUALIFICATION=D+'root/callable-metadata-qualification-v1.json'
CANDIDATE={'entrypoint':D+'root/octic_marked_recipe_v2.py:construct','native_composable':False,'status':'candidate-only; exact separate registry admission required'}
EXPECTED={77:'t421-root-octic-77',79:'t421-root-octic-79'}
def need(ok,why):
 if not ok:raise ValueError(why)
def validate(records,service_ids,selected_ref,read,pin):
 q=read(QUALIFICATION)
 need(q['schema']=='Theory421DirectCandidateMetadataQualification-v1'and q['root_adjudicated']is True and q['adjudicated_by']=='root'and type(q['automatic_promotions'])is int and q['automatic_promotions']==0,'Explicit root metadata qualification required')
 need(q['selected_records']==selected_ref==pin(selected_ref['path']),'Exact unchanged selected records required')
 need(q['metadata_is_registered_service']is False and q['metadata_is_native_constructor']is False and q['selected_records_modified']is False,'Candidate metadata cannot acquire execution authority')
 need(q['allowed_declarations']==[dict(ordinal=n,record_id=rid,declaration=CANDIDATE)for n,rid in EXPECTED.items()],'Only two exact declared candidate metadata values permitted')
 selected=read(selected_ref['path']);need(records==selected['records']and selected['root_adjudicated']is True,'Public record bytes/values differ from exact selected input')
 need(q['registered_octic_service_id']=='t421-octic-marked-recipe-checked-v1'and q['registered_octic_service_id']in service_ids,'Actual separately admitted octic registry service missing')
 seen=set();registered=[]
 for row in records:
  for declaration in row.get('callable_services',[]):
   if type(declaration)is str:sid=declaration
   elif type(declaration)is dict:sid=declaration.get('id',declaration.get('service_id'))
   else:raise ValueError('Malformed declared service metadata')
   if sid is not None:
    need(sid in service_ids,'Unknown callable service link: '+str(sid));registered.append(dict(record_id=row['id'],service_id=sid));continue
   n=row['ordinal'];need(n in EXPECTED and row['id']==EXPECTED[n]and type(declaration)is dict and declaration==CANDIDATE and declaration['native_composable']is False,'Unqualified nonregistered candidate declaration')
   need(n not in seen,'Duplicate candidate declaration');seen.add(n)
 need(seen==set(EXPECTED),'Exact two declared candidate occurrences required')
 need(dict(record_id='t421-discussion-source-execution-and-retrieval',service_id=q['registered_octic_service_id'])in registered,'Actual checked octic service must remain exposed through admitted record87')
 return dict(schema='Theory421DeclaredCallableMetadataCheck-v1',root_qualification=pin(QUALIFICATION),selected_records=selected_ref,unchanged_selected_records=True,nonregistered_candidate_declarations=2,registered_links=registered,automatic_promotions=0,new_native_ports=0,authority='The two direct entrypoint declarations remain unregistered candidate metadata. Checked service IDs are independently validated against the admitted registry; no metadata link creates execution authority.')

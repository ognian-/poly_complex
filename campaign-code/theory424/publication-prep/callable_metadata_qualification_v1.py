"""Require exact current root qualification for every nonregistered declaration.

Registered links are checked against the separately admitted service registry.
Candidate metadata remains nonnative and grants no callable service authority.
An explicit empty qualification is valid when the selected records contain none.
"""
D='campaign-code/theory424/'
QUALIFICATION=D+'root/callable-metadata-qualification-v1.json'


def need(ok,why):
    if not ok:
        raise ValueError(why)


def validate(records,service_ids,selected_ref,read,pin):
    q=read(QUALIFICATION)
    need(q['schema']=='Theory424DirectCandidateMetadataQualification-v2' and q['root_adjudicated']is True and q['adjudicated_by']=='root' and type(q['automatic_promotions'])is int and q['automatic_promotions']==0,'Explicit root metadata qualification required')
    need(q['selected_records']==selected_ref==pin(selected_ref['path']),'Exact unchanged selected records required')
    need(q['metadata_is_registered_service']is False and q['metadata_is_native_constructor']is False and q['selected_records_modified']is False,'Candidate metadata cannot acquire execution authority')
    selected=read(selected_ref['path'])
    need(records==selected['records'] and selected['root_adjudicated']is True,'Public record values differ from exact selected input')
    need(type(q['allowed_declarations'])is list,'Explicit finite candidate declaration list required')
    expected={}
    for item in q['allowed_declarations']:
        need(type(item)is dict and set(item)=={'ordinal','record_id','declaration_index','declaration'},'Exact candidate declaration identity required')
        key=(item['ordinal'],item['record_id'],item['declaration_index']);declaration=item['declaration']
        need(type(item['declaration_index'])is int and item['declaration_index']>=0,'Explicit nonnegative declaration occurrence required')
        need(type(item['ordinal'])is int and item['ordinal']>0 and type(item['record_id'])is str and key not in expected,'Invalid or duplicate candidate declaration identity')
        need(type(declaration)is dict and declaration.get('native_composable')is False and not declaration.get('id') and not declaration.get('service_id'),'Candidate declaration cannot be a registered or native service')
        expected[key]=declaration
    seen=set();registered=[]
    for row in records:
        for declaration_index,declaration in enumerate(row.get('callable_services',[])):
            if type(declaration)is str:
                sid=declaration
            elif type(declaration)is dict:
                sid=declaration.get('id',declaration.get('service_id'))
                need(not ('id'in declaration and 'service_id'in declaration and declaration['id']!=declaration['service_id']),'Conflicting service identity')
                need(declaration.get('native_composable')is not True,'Callable metadata cannot create native authority')
            else:
                raise ValueError('Malformed declared service metadata')
            if sid is not None:
                need(type(sid)is str and sid in service_ids,'Unknown callable service link: '+str(sid))
                registered.append(dict(record_id=row['id'],service_id=sid))
                continue
            key=(row['ordinal'],row['id'],declaration_index)
            need(key in expected and declaration==expected[key] and key not in seen,'Unqualified or duplicate nonregistered candidate declaration')
            seen.add(key)
    need(seen==set(expected),'Qualified candidate declarations differ from actual occurrences')
    need(type(q['registered_service_links'])is list and q['registered_service_links']==registered,'Exact registered service links differ from current root qualification')
    return dict(schema='Theory424DeclaredCallableMetadataCheck-v1',root_qualification=pin(QUALIFICATION),selected_records=selected_ref,unchanged_selected_records=True,nonregistered_candidate_declarations=len(seen),registered_links=registered,automatic_promotions=0,new_native_ports=0,authority='Candidate declarations remain unregistered metadata; actual service IDs require separate registry admission. Metadata grants no execution authority.')

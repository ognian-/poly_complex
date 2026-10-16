"""Prepare exact blind, encoder and callable metadata proposals; root adopts."""
from pathlib import Path
from hashlib import sha256
import copy,difflib,importlib.util,json,sys
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory422/';E=D+'publication-engineering/'
sys.path.insert(0,str(R/D/'publication-prep'))
sys.path.insert(0,str(R/D/'publication-engineering'))

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    raw=(R/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def encode(value):return (json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def put(name,value):
    p=E+name;raw=encode(value);target=R/p
    assert not target.exists() or target.read_bytes()==raw,'Immutable proposal differs: '+p
    if not target.exists():target.write_bytes(raw)
    return pin(p)
def proposed_pin(path,value):
    raw=encode(value);return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def wrapper(destination,payload,**metadata):
    return dict(schema='Theory422ExactRootPayloadProposal-v1',status='PREPARED-ADVISORY-ROOT-ADOPTION-REQUIRED',root_adjudicated=False,automatic_promotions=0,intended_root_destination=destination,expected_root_payload=proposed_pin(destination,payload),proposed_root_payload=payload,mathematical_execution_credit=0,source_execution_credit=0,**metadata)

def blind():
    import preflight_v3 as preflight
    original=D+'root/blind-adjudication-v1.json';authority=read(original)
    assert authority['root_adjudicated']is True and authority['automatic_promotions']==0
    packet=authority['blind_packet'];assert packet==pin(packet['path'])
    destination=D+'root/blind-publication-adjudication-v1.json'
    payload=dict(schema='Theory422BlindHaloRootAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,opening_adjudication=pin(original),packet=packet,authority=authority['basis'],exposure_qualification=authority['blindness'])
    pref=proposed_pin(destination,payload)
    occurrences=preflight.reference_inventory(read(packet['path']))
    declaration=dict(schema='ReferenceNamespaceDeclaration-v1',automatic_promotions=0,root_blind_adjudication=pref,packet=packet,namespace='repository-relative',reference_base=None,namespace_inferred_at_runtime=False,pin_occurrence_count=len(occurrences),pin_occurrences=occurrences,exact_external_provenance_projections=[],opening_alias_handling='Only capture-pinned immutable predecessor snapshots with exact matching bytes qualify opening search/manual alias references.')
    oldread,oldpin=preflight.read,preflight.pin
    try:
        preflight.read=lambda p:payload if p==destination else oldread(p)
        preflight.pin=lambda p,*args:pref if p==destination else oldpin(p,*args)
        preflight.check_declared_packet_refs(packet['path'],declaration=declaration)
    finally:preflight.read,preflight.pin=oldread,oldpin
    return put('blind-publication-adjudication-proposal-v1.json',wrapper(destination,payload)),put('blind-reference-namespace-proposal-v1.json',wrapper(preflight.BLIND_NAMESPACE,declaration,root_adoption_is_namespace_only=True)),len(occurrences)

def ledger():
    from ledger_encoding_admission_v1 import validate_ledger_encoding_admission,ADMISSION
    prior='campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py';current=D+'publication-engineering/compact_ledger_events_v1.py'
    assert all(pin(prior)[k]==pin(current)[k]for k in ('bytes','sha256'))
    scope=read(D+'root/execution-scope-v1.json');prefix=dict(path='discovery-frontier/commitments-v1.jsonl',**scope['opening_prefix'])
    payload=dict(schema='Theory422LedgerEncodingAdmission-v1',status='ADMITTED-FUTURE-ATTEMPT-ENCODING',root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,automatic_promotions=0,implementation=pin(current),reviewed_implementation=pin(prior),independent_review=pin('campaign-code/theory414/publication-engineering/independent-compact-ledger-review-v1.json'),previous_root_admission=pin('campaign-code/theory421/root/ledger-encoding-admission-v1.json'),official_checker=pin('apoly/research_commitments.py'),execution_scope=pin(D+'root/execution-scope-v1.json'),opening_prefix=prefix,old_prefix_rewritten=False,official_checker_changed=False,mathematical_authority_expansion=False,actual_append_validation_required=True,full_proposal_preserved=True,inherited_review_reason='Byte-identical414 encoder; actual422 suffix still requires fresh exact reconstruction. No historical mathematics replay credit.')
    pref=proposed_pin(ADMISSION,payload);raw=(R/prefix['path']).read_bytes()[:prefix['bytes']]
    assert validate_ledger_encoding_admission(lambda p:payload if p==ADMISSION else read(p),lambda p:pref if p==ADMISSION else pin(p),raw)==pref
    return put('ledger-encoding-admission-proposal-v1.json',wrapper(ADMISSION,payload,virtual_root_adoption_validation=True))

def callable_metadata():
    selected_path=D+'root/selected-records-input-v1.json';selected=read(selected_path);sref=pin(selected_path)
    assert selected['root_adjudicated']is True
    registry_path=D+'runtime/proposed-service-registry-v3.json';service_ids={r['id']for r in read(registry_path)['services']}
    declarations=[];links=[]
    for row in selected['records']:
        for index,value in enumerate(row.get('callable_services',[])):
            sid=value if type(value)is str else value.get('id',value.get('service_id'))
            if sid is None:
                assert type(value)is dict and value.get('native_composable')is False
                declarations.append(dict(ordinal=row['ordinal'],record_id=row['id'],declaration_index=index,declaration=value))
            else:
                assert sid in service_ids;links.append(dict(record_id=row['id'],service_id=sid))
    path=D+'publication-staging/callable-occurrences-v1/callable_metadata_qualification_v1.py'
    spec=importlib.util.spec_from_file_location('current_callable_occurrences',R/path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    payload=dict(schema='Theory422DirectCandidateMetadataQualification-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,selected_records=sref,selected_records_modified=False,metadata_is_registered_service=False,metadata_is_native_constructor=False,allowed_declarations=declarations,registered_service_links=links,candidate_service_registry_input=pin(registry_path),implementation=pin(path),authority='Only literal metadata occurrences are qualified. The publisher must independently validate each service ID against its actually root-admitted registry; candidate registry membership here does not register a service.')
    pref=proposed_pin(module.QUALIFICATION,payload)
    def vr(p):return payload if p==module.QUALIFICATION else read(p)
    def vp(p):return pref if p==module.QUALIFICATION else pin(p)
    result=module.validate(selected['records'],service_ids,sref,vr,vp)
    assert result['nonregistered_candidate_declarations']==len(declarations)
    assert len([x for x in declarations if x['ordinal']==88])==2
    attacks=[]
    for name,mutate in [
        ('duplicate-occurrence',lambda q:q['allowed_declarations'].append(copy.deepcopy(q['allowed_declarations'][0]))),
        ('missing-second-record88-occurrence',lambda q:q['allowed_declarations'].__delitem__(next(i for i,x in enumerate(q['allowed_declarations'])if x['ordinal']==88 and x['declaration_index']==1))),
        ('native-metadata-promotion',lambda q:q['allowed_declarations'][0]['declaration'].update(native_composable=True)),
        ('boolean-occurrence',lambda q:q['allowed_declarations'][0].update(declaration_index=False)),
        ('unadmitted-root',lambda q:q.update(root_adjudicated=False)),
        ('unknown-service-link',lambda q:q['registered_service_links'].append(dict(record_id='unknown',service_id='unknown'))),
    ]:
        bad=copy.deepcopy(payload);mutate(bad)
        try:module.validate(selected['records'],service_ids,sref,lambda p:bad if p==module.QUALIFICATION else read(p),vp)
        except ValueError:attacks.append(name)
        else:raise AssertionError('Hostile metadata accepted: '+name)
    source=D+'publication-prep/callable_metadata_qualification_v1.py'
    diff=''.join(difflib.unified_diff((R/source).read_text().splitlines(True),(R/path).read_text().splitlines(True),fromfile=source,tofile=source))
    diffpath=R/E/'callable-occurrence-adapter-diff-v1.patch'
    assert not diffpath.exists()or diffpath.read_text()==diff
    if not diffpath.exists():diffpath.write_text(diff)
    helper=put('callable-occurrence-adapter-proposal-v1.json',dict(schema='Theory422CallableOccurrenceAdapterProposal-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,source=pin(source),staged=pin(path),destination=source,diff=pin(str(diffpath.relative_to(R))),candidate_declarations=len(declarations),candidate_records=len({r['record_id']for r in declarations}),registered_links=len(links),hostile_rejections=attacks,root_installation_required=True,authority_changed=False,mathematical_execution_credit=0,source_execution_credit=0))
    qualification=put('callable-metadata-root-qualification-proposal-v1.json',wrapper(module.QUALIFICATION,payload,helper_adoption=helper,virtual_root_qualification_only=True))
    return helper,qualification

def main():
    b,n,count=blind();l=ledger();h,q=callable_metadata()
    result=dict(schema='Theory422SupportTemplatesValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,blind_adjudication=b,blind_namespace=n,blind_exact_pin_occurrences=count,ledger_admission=l,callable_helper=h,callable_qualification=q,all_authoritative_destinations_untouched=True,publication_commands_run=0,mathematical_execution_credit=0,source_execution_credit=0)
    print(json.dumps(dict(receipt=put('support-templates-validation-v1.json',result),status=result['status']),indent=2))

if __name__=='__main__':main()

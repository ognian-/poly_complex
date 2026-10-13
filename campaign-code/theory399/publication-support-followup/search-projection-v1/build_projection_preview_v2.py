"""Prepare exact root-install previews; never installs or activates them."""
from pathlib import Path
from hashlib import sha256
import ast,copy,difflib,json,sys
sys.dont_write_bytecode=True
from search_projection_validation_v2 import project_record,validate_records,row_hash
R=Path(__file__).resolve().parents[4];OUT=Path(__file__).parent/'previews-v2';OUT.mkdir(exist_ok=True)
H='campaign-code/theory399/root/'
FILES=[]
def raw_pin(path,raw):return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def pin(path):return raw_pin(path,(R/path).read_bytes())
def read(path):return json.loads((R/path).read_bytes())
def freeze(name,raw):
 p=OUT/name
 if p.exists():assert p.read_bytes()==raw,name
 else:p.write_bytes(raw)
 return pin(str(p.relative_to(R)))
def preview(destination,value,raw=False):
 data=value if raw else(json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 assert len(data)<100_000_000
 stored=freeze(Path(destination).name,data);target=raw_pin(destination,data)
 FILES.append(dict(preview=stored,destination=target));return target
source_records='atlas-deltas/theory399/reviewed-records-v1.json'
source_admission=H+'scoped-math-publication-admission-v1.json'
source_manifest='atlas-deltas/theory399/reviewed-frontier-manifest-v1.json'
source_qualification=H+'reviewed-record-receiver-qualifications-v1.json'
source_config='theory399-search-current-v1.json';source_manual='theory399-search-manual-v1.md'
original=read(source_records);selection=read(H+'selected-records-input-v4.json')
assert original['records']==selection['records']and len(original['records'])==75
assert all(type(r['native_ports'])is list and r['native_ports']==[]for r in original['records'])
projected=copy.deepcopy(original);projected['records']=[project_record(r)for r in original['records']]
associations=validate_records(original['records'],projected['records'])
records_ref=preview('atlas-deltas/theory399/reviewed-records-v2.json',projected)
certificate=dict(schema='Theory399SearchEncodingProjection-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,authority='Root admission of a search-only canonical encoding projection of already admitted mathematics; source admission and mathematical authority remain exact.',source_records=pin(source_records),source_admission=pin(source_admission),source_selection=pin(H+'selected-records-input-v4.json'),source_frontier_manifest=pin(source_manifest),source_qualifications=pin(source_qualification),source_configuration=pin(source_config),source_manual=pin(source_manual),projected_records=records_ref,record_hash_associations=associations,allowed_change=dict(field='native_ports',source_value=[],projected_value=0,source_type='list',projected_type='integer'),mathematical_authority_expansion=False,new_native_ports=0,new_mathematical_results=0,original_atlas_and_proofs_unchanged=True,original_evidence_preserved=True,prior_actual_public_failure=pin('campaign-code/theory399/publication-support-followup/public-check/failure-receipt-v1.json'))
certificate_ref=preview(H+'search-native-ports-projection-v1.json',certificate)
admission=read(source_admission)
for row,decision in zip(original['records'],admission['decisions']):assert decision['record_sha256']==row_hash(row)
for row,decision in zip(projected['records'],admission['decisions']):decision['record_sha256']=row_hash(row)
admission.update(original_admission=pin(source_admission),original_records=pin(source_records),search_encoding_admission=certificate_ref)
admission_ref=preview(H+'scoped-math-publication-admission-v2.json',admission)
manifest=read(source_manifest);assert manifest['libraries'][-1]['campaign']=='Theory399'
manifest['libraries'][-1]=dict(manifest['libraries'][-1],admission=admission_ref,records=records_ref)
manifest.update(previous_search_manifest=pin(source_manifest),search_encoding_admission=certificate_ref)
manifest_ref=preview('atlas-deltas/theory399/reviewed-frontier-manifest-v2.json',manifest)
qualification=read(source_qualification);assert len(qualification['qualifications'])==17
assert not({r['id']for r in projected['records']}&{q['record_id']for q in qualification['qualifications']})
qualification.update(original_qualifications=pin(source_qualification),search_encoding_admission=certificate_ref,source_projected_record_hash_associations=associations)
qualification_ref=preview(H+'reviewed-record-receiver-qualifications-v2.json',qualification)
cfg=read(source_config)
cfg.update(documentation_revision='theory399-v2',immutable_configuration='theory399-search-current-v2.json',immutable_manual='theory399-search-manual-v2.md',manual='theory399-search-manual-v2.md',previous_documentation_configuration=pin(source_config),documentation_change='Search-only canonical zero-port encoding repair:75 already admitted records retain every mathematical and authority field. Original records, atlas, grammar, proofs and admission remain frozen. Native router, policy, implementation dependencies and services remain exact.',current_documentation_ancestry=dict(configuration=pin(source_config),manual=pin(source_manual),publication_report='theory399-scoped-math-publication-v1.json',scope_closure_recorded_separately=True),search_encoding_admission=certificate_ref)
cfg['reviewed_frontier']['manifest']=manifest_ref;cfg['reviewed_frontier']['current_receiver_qualifications']=qualification_ref
cfg['policy_bound_native_search']['prepare']=cfg['policy_bound_native_search']['prepare'].replace(source_config,'theory399-search-current-v2.json')
cfgref=preview('theory399-search-current-v2.json',cfg)
manual=(R/source_manual).read_text().replace(source_config,'theory399-search-current-v2.json')
anchor='Written results, callable checks and native composition have distinct authority.'
assert manual.count(anchor)==1
manual=manual.replace(anchor,'The current search library uses a canonical zero-port encoding for the75 new\nwritten records. Their original admitted evidence remains frozen; the encoding\nrepair changes no mathematical statement, guard, native capability or authority.\n\n'+anchor)
manualref=preview('theory399-search-manual-v2.md',manual.encode(),True)
validation=Path(__file__).with_name('search_projection_validation_v2.py')
validationref=preview('campaign-code/theory399/publication-engineering/search_projection_validation_v2.py',validation.read_bytes(),True)
oldhelper='campaign-code/theory399/publication-engineering/finish_campaign_v7.py'
old=(R/oldhelper).read_text();new=old.replace('theory399-search-current-v1.json','theory399-search-current-v2.json').replace('theory399-search-manual-v1.md','theory399-search-manual-v2.md')
anchor=" sys.path.insert(0,str(R/'apoly'));from checked_source_service_qualified import load as load_checked"
assert new.count(anchor)==1
new=new.replace(anchor," from search_projection_validation_v2 import validate as validate_projection\n projection=validate_projection(R,cfg);need(projection['status']=='PASS','Current search encoding projection differs')\n"+anchor)
anchor="closure_implementation=str(Path(__file__).resolve().relative_to(R)),closure_receipt_helper="
assert new.count(anchor)==1
new=new.replace(anchor,"search_encoding_admission='campaign-code/theory399/root/search-native-ports-projection-v1.json',search_encoding_validator='campaign-code/theory399/publication-engineering/search_projection_validation_v2.py',closure_implementation=str(Path(__file__).resolve().relative_to(R)),closure_receipt_helper=")
anchor="'current_manual_validation':PUBLIC}"
assert new.count(anchor)==1
new=new.replace(anchor,"'current_manual_validation':PUBLIC,'current_search_deployment_repair':'campaign-code/theory399/root/search-native-ports-projection-v1.json'}")
old_pointer="  if key in pointer:pointer['inherited_theory398_'+key]=pointer.pop(key)"
new_pointer="  if key in pointer and not(key=='current_search_deployment_repair'and pointer[key]==pin('campaign-code/theory399/root/search-native-ports-projection-v1.json')):pointer['inherited_theory398_'+key]=pointer.pop(key)"
assert new.count(old_pointer)==1;new=new.replace(old_pointer,new_pointer)
ast.parse(new);helperref=preview('campaign-code/theory399/publication-engineering/finish_campaign_v8.py',new.encode(),True)
freeze('finish-v8.diff',''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=oldhelper,tofile=helperref['path'])).encode())
document=dict(schema='Theory399SearchProjectionInstallPreview-v1',status='PREPARED-ROOT-ADOPTION-REQUIRED',automatic_promotions=0,files=FILES,aliases_after_root_install_and_review=[dict(path='search-current.json',previous=pin(source_config),replacement=cfgref),dict(path='search-manual.md',previous=pin(source_manual),replacement=manualref)],root_admission_required=True,authoritative_writes_performed=False,activation_performed=False,implementation=pin(str(Path(__file__).relative_to(R))),native_code_changes=0,changed_record_fields=['native_ports'],unchanged_historical_qualification_rows=17,successor_handoff='After actual clean pushed399, use the captured current configuration reviewed_frontier.manifest as predecessor search library. The old400 publisher template hardcodes reviewed-frontier-manifest-v1 and must be additively adapted to this pin, or it will resurrect the unprojected399 encoding. Capture must accept actual pinned finish_campaign_v8 as399 verifier. Do not open400 before399 completes.')
ref=freeze('destination-map-v1.json',(json.dumps(document,indent=2,sort_keys=True)+'\n').encode());print(json.dumps(ref));print('Prepared exact75-record search projection,17 unchanged qualification rows and9 root-install files; not installed or activated')

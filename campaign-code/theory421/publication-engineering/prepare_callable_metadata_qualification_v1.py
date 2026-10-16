"""Prepare a narrow nonregistered-metadata qualification; root alone adopts."""
from pathlib import Path
from hashlib import sha256
import json,copy,sys,ast,difflib
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;S=E/'callable-metadata-proposal-v1/publication-prep';D='campaign-code/theory421/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def enc(x):return(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def save(n,x):
 p=E/n;b=enc(x);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(str(p.relative_to(R)))
sys.path.insert(0,str(S));from callable_metadata_qualification_v1 import validate,CANDIDATE,EXPECTED,QUALIFICATION
selected_path=D+'root/selected-records-input-v1.json';selected=read(selected_path);sref=pin(selected_path);registry=read('atlas-deltas/theory421/checked-source-services-v1.json');service_ids={s['id']for s in registry['services']}
q=dict(schema='Theory421DirectCandidateMetadataQualification-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',automatic_promotions=0,selected_records=sref,selected_records_modified=False,metadata_is_registered_service=False,metadata_is_native_constructor=False,allowed_declarations=[dict(ordinal=n,record_id=rid,declaration=CANDIDATE)for n,rid in EXPECTED.items()],registered_octic_service_id='t421-octic-marked-recipe-checked-v1',checked_service_registry=pin('atlas-deltas/theory421/checked-source-services-v1.json'),checked_service_admission=pin(D+'root/checked-service-admission-v1.json'),candidate_service_contracts=pin(D+'root/candidate-service-contracts-v1.json'),explanation='Records77 and79 retain an exact direct candidate-entrypoint declaration inherited from their sealed mathematical packet. It is metadata describing that candidate, not a registered service or native constructor. The actual separately checked octic service has its own registry ID and contract, exposed with the other four current checked services through record87. No selected record, historical evidence, continuity scope, service registry or mathematical authority is changed.')
qbytes=enc(q);qref=dict(path=QUALIFICATION,bytes=len(qbytes),sha256=sha256(qbytes).hexdigest())
def vr(p):return q if p==QUALIFICATION else read(p)
def vp(p):return qref if p==QUALIFICATION else pin(p)
result=validate(selected['records'],service_ids,sref,vr,vp);assert result['nonregistered_candidate_declarations']==2 and len(result['registered_links'])==5
attacks={}
for name,edit in [('changed-entrypoint',lambda rows:rows[76]['callable_services'][0].update(entrypoint='different:construct')),('metadata-promotion',lambda rows:rows[76]['callable_services'][0].update(status='registered')),('native-promotion',lambda rows:rows[76]['callable_services'][0].update(native_composable=True)),('boolean-type-alias',lambda rows:rows[76]['callable_services'][0].update(native_composable=0)),('unknown-service-id',lambda rows:rows[86]['callable_services'].append('unregistered-new-service')),('duplicate-candidate',lambda rows:rows[76]['callable_services'].append(copy.deepcopy(CANDIDATE))),('third-candidate-row',lambda rows:rows[0].update(callable_services=[copy.deepcopy(CANDIDATE)])),('missing-candidate',lambda rows:rows[78].update(callable_services=[]))]:
 packet=copy.deepcopy(selected);edit(packet['records'])
 def attackread(p):return packet if p==selected_path else vr(p)
 try:validate(packet['records'],service_ids,sref,attackread,vp)
 except ValueError:attacks[name]=True
 else:raise AssertionError('Hostile accepted: '+name)
old=q['root_adjudicated'];q['root_adjudicated']=False
try:validate(selected['records'],service_ids,sref,vr,vp)
except ValueError:attacks['unadmitted-root-qualification']=True
else:raise AssertionError('Unadmitted qualification accepted')
finally:q['root_adjudicated']=old
qout=save('callable-metadata-root-qualification-proposal-v1.json',dict(schema='Theory421CallableMetadataRootQualificationProposal-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,intended_root_destination=QUALIFICATION,expected_root_payload=qref,proposed_root_payload=q,authority='Prospective root-only payload. This engineering wrapper grants no root authority and writes no authoritative destination.'))
files=[];patch=[]
for name,oldname in [('callable_metadata_qualification_v1.py',None),('publish_scoped_math_v4.py','publish_scoped_math_v3.py'),('run_publication_v8.py','run_publication_v7.py')]:
 p=S/name;ast.parse(p.read_text());src=R/D/'publication-prep'/oldname if oldname else None;dest=D+'publication-prep/'+name;a=src.read_text()if src else'';b=p.read_text();files.append(dict(source=pin(str(src.relative_to(R)))if src else None,staged=pin(str(p.relative_to(R))),destination=dest));patch.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(src.relative_to(R))if src else'/dev/null',tofile=dest))
(E/'callable-metadata-helper-diff-v1.patch').write_text(''.join(patch))
validation=save('callable-metadata-validation-v1.json',dict(schema='Theory421CallableMetadataValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,actual_selected=sref,selected_bytes_unchanged=pin(selected_path)==sref,actual_registered_links=result['registered_links'],candidate_metadata_occurrences=2,hostile_rejections=attacks,virtual_root_qualification_only=True,public_or_global_execution_performed=False))
manifest=save('callable-metadata-helper-proposal-v1.json',dict(schema='Theory421CallableMetadataHelperProposal-v1',status='PASS-ADVISORY-ROOT-INSTALLATION-REQUIRED',root_adjudicated=False,automatic_promotions=0,files=files,root_qualification=qout,validation=validation,usage='Root installs/adopts these three new files and exact root qualification, then runs publication-prep/run_publication_v8.py all preview. Existingv3publisher/v7runner and selected89bytes remain unchanged. All regular actualserviceIDs still require admittedregistry membership; only the exact declarations on77/79 are accepted as nonregisteredmetadata. Publicationreport andwrittenadmission pin the qualification result.',global_writes_performed=False))
print(json.dumps(dict(helper_proposal=manifest,root_qualification=qout,validation=validation),indent=2))

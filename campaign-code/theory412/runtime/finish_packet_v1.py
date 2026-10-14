from pathlib import Path
from hashlib import sha256
import json,gzip,copy,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def dump(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
q=read(D/'proposed-records-v1.json');r=q['records'][0];r.update(schema='Theory412RuntimeProposedScopedRecord-v1',title='Three guarded services, symbolic trajectories and exact linear binary-recorder cost',independent_review_required=True,root_adjudication_required=True,reviewed_verdict='pending-independent-review-and-root-adjudication',independent_review_depth='Primary self-tests only:21malformed controls,9changed-digest controls,24policy calls,5additional adder cost calls,980independent phase/carry reconstructions and a fresh zero-budget native API call. A fresh reviewer independently adjudicates these records.',inherited_receiver_description='Historical411four-service receiver is retained only by current_receiver_ref; current412receiver has three new detached contracts.',original_candidate=dict(full_record_preserved=True,json_pointer='/records/0',manifest=pin(D/'proposed-records-v1.json')),original_candidate_next_exact_test=r['next_exact_test']);r['full_original_record_refs']=[r['current_receiver_ref'],r['original_candidate']];q.update(previous_revision=pin(D/'proposed-records-v1.json'),metadata_only_revision=True,arithmetic_or_execution_changed=False);dump('proposed-records-v2.json',q)
labels=[]
for s in read(D/'candidate-service-contract-proposals-v2.json')['services']:
 m=read(s['dependency_manifest']['path']);labels.append(dict(service=s['id'],historical_control_label=s['family']+'-proof-digest',actual_changed_dependency=m['dependencies'][-1],qualification='The name is a historical label: this control changes the final transitive dependency digest. For principal this is conic-map data; for normalizer and adder it is the proof document. No claim of exhaustive dependency mutation coverage.'))
dump('digest-control-label-qualification-v1.json',dict(schema='Theory412RuntimeDigestControlLabelQualification-v1',automatic_promotions=0,status='PASS-QUALIFIED',actual_control_evidence=pin(D/'additional-runtime-audit-v1.json'),rows=labels,arithmetic_or_execution_changed=False))
dump('record-metadata-qualification-v1.json',dict(schema='Theory412RuntimeRecordMetadataQualification-v1',automatic_promotions=0,status='PASS-QUALIFIED',previous=pin(D/'proposed-records-v1.json'),operative=pin(D/'proposed-records-v2.json'),reason='v1copied obsolete411title/schema/review metadata. v2corrects only those metadata to three candidate services and pending independent/root review. Current412math, actual commands, statement, evidence and residuals are unchanged.',arithmetic_or_execution_changed=False))
h=read(D/'consumer-handoff-v1.json');h.update(previous_revision=pin(D/'consumer-handoff-v1.json'),proposed_records=pin(D/'proposed-records-v2.json'));dump('consumer-handoff-v2.json',h)
a=read(D/'advisory-packet-v1.json');a.update(previous_revision=pin(D/'advisory-packet-v1.json'),proposed_records=pin(D/'proposed-records-v2.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'),record_metadata_qualification=pin(D/'record-metadata-qualification-v1.json'),digest_label_qualification=pin(D/'digest-control-label-qualification-v1.json'));dump('advisory-packet-v2.json',a)
m=read(D/'publication-role-map-v1.json');m.update(previous_revision=pin(D/'publication-role-map-v1.json'),advisory=pin(D/'advisory-packet-v2.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'),operative_proposed_records=pin(D/'proposed-records-v2.json'));dump('publication-role-map-v2.json',m)
# Exact semantic coverage and role-pin check. Expected hostile copied manifests
# are artifacts, not asserted dependency-pin documents.
role=read('campaign-code/theory412/opening-continuity/root-runtime-portfolio-v1.json');coverage=read(D/'runtime-literal-coverage-v1.json')['rows'];assert {r['current_array_index']for r in coverage}==set(role['literal_binding_obligations']['mandatory_literal_binding_indices']);assert len(coverage)==23
assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in read(D/'discovery-consumer-passes-v1.json')['rows']}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in role['complete_current_discovery_consumers']}
seen=set();bad=[];refs=0
def walk(x):
 global refs
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():
   if pin(x['path'])!={k:x[k]for k in ['path','bytes','sha256']}:bad.append(x['path'])
   seen.add(x['path'])
  if {'manifest','json_pointer'}<=x.keys()and type(x['manifest'])is dict:
   z=read(x['manifest']['path'])
   for k in x['json_pointer'].lstrip('/').split('/'):z=z[int(k)]if type(z)is list else z[k]
   refs+=1
  for v in x.values():walk(v)
 elif type(x)is list:
  for v in x:walk(v)
for p in list(D.glob('*.json'))+list((D/'trajectory').glob('*.json')):walk(read(p))
assert not bad,bad
# Validate fresh public-shape view against actual current helper without adoption.
mp=ROOT/'campaign-code/theory412/publication-prep/publication_evidence_v1.py';sp=importlib.util.spec_from_file_location('check412',mp);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);result=mod.trajectory_publication_view(read,pin,{'roles':m['roles']});dump('final-validation-v1.json',dict(schema='Theory412RuntimeFinalValidation-v1',status='PASS',automatic_promotions=0,unique_evidence_pins=len(seen),semantic_references_resolved=refs,complete_literal_bindings=23,complete_discovery_consumers=5,trajectory_bridge=result[2],metadata_qualification=pin(D/'record-metadata-qualification-v1.json'),runtime_no_authority_mutations=True))
artifacts=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json'];assert all(p['bytes']<100000000 for p in artifacts)
dump('seal-v1.json',dict(schema='Theory412RuntimeSeal-v1',automatic_promotions=0,root_adjudicated=False,operative_advisory=pin(D/'advisory-packet-v2.json'),operative_role_map=pin(D/'publication-role-map-v2.json'),operative_proposed_records=pin(D/'proposed-records-v2.json'),artifacts=artifacts,artifact_count=len(artifacts),validation=pin(D/'final-validation-v1.json')))
print('SEALED',len(artifacts),'artifacts',len(seen),'unique pins',refs,'semantic refs')
for n in ['advisory-packet-v2.json','publication-role-map-v2.json','proposed-records-v2.json','seal-v1.json']:print(pin(D/n))

from pathlib import Path
import hashlib,json,datetime,gzip
D=Path(__file__).resolve().parent
R=D.parents[2]
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p):
 p=Path(p)
 if not p.is_absolute():p=R/p
 return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':digest(p)}
def read(name):
 p=D/name
 return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def write(name,data): (D/name).write_text(json.dumps(data,indent=2)+'\n')
checked={}
def check_tree(obj):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str) and isinstance(obj.get('sha256'),str):
   p=(R/obj['path']).resolve();k=str(p)
   if k not in checked:
    assert p.is_file(),k
    checked[k]=(p.stat().st_size,digest(p))
   size,h=checked[k]
   assert h==obj['sha256'],('stale digest',obj['path'])
   if 'bytes' in obj:assert size==obj['bytes'],('stale size',obj['path'])
  for v in obj.values():check_tree(v)
 elif isinstance(obj,list):
  for v in obj:check_tree(v)
for name in ['mathematical-family-records-v1.json','source-to-execution-v1.json','service-pins-v1.json','public-service-checks-v1.json','peer-consumption-v1.json','mandatory-addenda-pass-v1.json','per-test-results-v1.json']:
 check_tree(read(name))
v=read('handoff-validation-v1.json');assert v['status']=='PASS' and v['tests']==32 and v['mathematical_families']==9
assert len(read('new-discoveries-v1.json')['questions'])==11
assert len(read('public-service-checks-v1.json')['calls'])==20
write('seal-validation-v1.json',{'schema':'Theory428IntegralSealValidation-v1','status':'PASS','distinct_exact_pin_checks':len(checked),'continuity_validation':pin(D/'handoff-validation-v1.json'),'public_service_validation':pin(D/'public-service-checks-v1.json'),'automatic_promotions':0})
files=sorted(p for p in D.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name not in {'artifact-integrity-v1.json','advisory-packet-v1.json'})
assert all(p.stat().st_size<100_000_000 for p in files)
write('artifact-integrity-v1.json',{'schema':'Theory428IntegralArtifactIntegrity-v1','scope':'All owned files except this manifest, the final advisory packet, and Python bytecode caches.','files':[pin(p) for p in files],'all_files_below_decimal100MB':True,'automatic_promotions':0})
refs=['derivations-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','public-service-checks-v1.json','trajectory-advisory-v1.json','effort-v1.json','handoff-validation-v1.json','seal-validation-v1.json','artifact-integrity-v1.json']
write('advisory-packet-v1.json',{'schema':'Theory428IntegralSealedAdvisoryPacket-v1','status':'READY-FOR-INDEPENDENT-REVIEW','sealed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'lane':'integral-history','campaign':'Theory428','baseline_commit':'83035efe3','opening_admission':pin('campaign-code/theory428/root/opening-admission-v1.json'),'scope':{'mathematical_families':9,'full_inherited_tests':32,'manual_interface_families':38,'literal_bindings':1815,'source_consumers':462,'discovery_consumers':2244,'assigned_discussion_consumers':0,'literal_source_comparisons':46,'supplemental_source_comparisons':60,'source_applications':8,'public_services':4,'actual_public_CLI_calls':20,'new_persistent_questions':11},'authority':'Advisory scoped written derivations, exact computations, qualified interval calculations and separately callable checkers; independent review and root adjudication required.','native_composition':False,'formal_kernel_proof':False,'root_adjudicated':False,'automatic_promotions':0,'all_original_parent_completions_pending':True,'mirror_read_only':True,'source_effort':{'retrospective_substantive_minutes':76,'retrospective_paper_execution_minutes':40,'fraction':40/76,'including_9_overhead_and_8_review_reserve':40/93,'not_instrumented_telemetry':True},'main_results':['Actual full 84-dimensional centered affine Q8 action with all residue blocks, deck seams and explicit polygonal tethers; equivariant H1-to-elliptic obstruction.','Signed strand 24 unit contractions and actual pair higher homotopies in bounded degrees.','Next Work2 chamber and exact robust rank-two region with all 81 sector certificates.','Full-domain cable trial preserving all 85 old readouts with strict energy improvement and explicitly changed norm.','Actual nonzero moving-profile coupling, building lattice-panel actions, mixed pi5 Whitehead classes, induced rank-sixteen connection and source-derived positive-Gram metric bounds.'],'honesty_guards':['The 84-dimensional action is H3; the elliptic obstruction concerns rank-four H1.','Actual U/native skeleton is distinct from the original arithmetic cells and singular V.','No original marked C49 comparison, global twisted k5 representative, full module-linear/cup coherence, physical clock or normal PF repair is supplied.','Prospective searches precede constructors; joined proposal summaries and effort estimates are retrospective.','Repeated receipts are not independent trajectory examples.','Peer snapshots have zero own execution credit.'], 'artifacts':[pin(D/name) for name in refs]})
print(json.dumps({'status':'SEALED','pin_checks':len(checked),'files':len(files),'packet':pin(D/'advisory-packet-v1.json')},indent=2))

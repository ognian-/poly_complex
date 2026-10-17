"""Validate this advisory lane's existing evidence and freeze its handoff."""
from pathlib import Path
import json,gzip,hashlib,datetime,os,collections
D=Path(__file__).resolve().parent;R=D.parents[2]
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=os.path.relpath(p,R),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def resolve(d,j):
 if j=='':return d
 assert j.startswith('/'),j
 for t in j[1:].split('/'):
  t=t.replace('~1','/').replace('~0','~');d=d[int(t)]if isinstance(d,list)else d[t]
 return d
role=read('campaign-code/theory429/opening-engineering/projection-v1/integral-history-view-v1.json')
tests=read(D/'per-test-results-v1.json')['rows'];interfaces=read(D/'interface-applications-v1.json')['families']
assert len(tests)==32 and sorted(r['ordinal']for r in tests)==sorted(role['ordinals'])
assert len(interfaces)==38 and all(not r['full_parent_closed']for r in tests+interfaces)
counts={}
for n,want,key in [('literal-bindings-v1.json.gz',1815,'literal_obligations'),('source-consumer-passes-v1.json.gz',499,'current_source_consumers'),('discovery-consumer-passes-v1.json.gz',2362,'current_discovery_consumers'),('discussion-consumer-passes-v1.json.gz',0,'current_discussion_consumers')]:
 rows=read(D/n)['rows'];assert len(rows)==want==len(role[key]);counts[n]=want
 for got,expected in zip(rows,role[key]):
  assert all(got[k]==v for k,v in expected.items()),(n,expected)
  assert not got['full_parent_closed']
assert len(read(D/'original46-source-comparisons-v1.json')['rows'])==46
assert len(read(D/'supplemental-source-comparisons-v1.json')['rows'])==63
assert len(read(D/'source-to-execution-v1.json')['rows'])==6
families=read(D/'mathematical-family-records-v1.json')['records'];assert len(families)==8
questions=read(D/'new-discoveries-v1.json')['questions'];assert len(questions)==14
assert all(q['consumer_test_ordinals']and set(q['consumer_test_ordinals'])<=set(role['ordinals'])for q in questions)
services=read(D/'public-service-checks-v1.json');assert services['status']=='PASS'and len(services['calls'])==24
assert all(c['response']['status']==c['expected']for c in services['calls'])
assert len(read(D/'candidate-contracts-v1.json')['contracts'])==4
literal=read(D/'literal-bindings-v1.json.gz')['rows'];bytarget=collections.defaultdict(list)
for row in literal:bytarget[row['current_binding']['manifest']['path']].append(row)
for path,rows in bytarget.items():
 target=read(path)
 for row in rows:
  current=resolve(target,row['current_binding']['json_pointer'])
  assert current['current_array_index']==row['current_array_index']
  assert (current['commitment_id'],current['facet_id'])==(row['commitment_id'],row['facet_id'])
# All direct pins and JSON pointers in this lane's JSON artifacts, including
# nested retained source comparisons, are checked. Referenced files are not
# recursively re-adjudicated as mathematics.
exclude={'advisory-packet-v1.json','artifact-integrity-v1.json','seal-validation-v1.json','handoff-validation-v1.json'}
pins={};pointers=collections.defaultdict(set);jsoncount=0
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys()and isinstance(x['path'],str):
   k=x['path'];v=(x['bytes'],x['sha256']);assert k not in pins or pins[k]==v,('conflicting pin',k);pins[k]=v
  if isinstance(x.get('manifest'),dict)and isinstance(x.get('json_pointer'),str)and 'path'in x['manifest']:pointers[x['manifest']['path']].add(x['json_pointer'])
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in sorted(D.rglob('*')):
 if p.name in exclude or not p.is_file()or'__pycache__'in p.parts:continue
 if p.name=='hostile-oversized.json'and p.parent==D/'requests':continue
 if p.name.endswith(('.json','.json.gz')):walk(read(p));jsoncount+=1
for path,(size,sha)in pins.items():
 actual=pin(path);assert (actual['bytes'],actual['sha256'])==(size,sha),('pin mismatch',path)
pointercount=0
for path,js in pointers.items():
 target=read(path)
 for j in js:resolve(target,j);pointercount+=1
 del target
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'];largest=max(files,key=lambda p:p.stat().st_size)
assert largest.stat().st_size<100_000_000
validation=dict(schema='Theory429IntegralHandoffValidation-v1',status='PASS',tests=32,interfaces=38,consumer_counts=counts,source_comparisons=dict(literal=46,supplemental=63),source_applications=6,mathematical_families=8,new_persistent_questions=14,public_CLI_calls=24,all_files_below_decimal100MB=True,largest_file=pin(largest),literal_current_array_and_historical_facet_comparisons=1815,json_artifacts_parsed=jsoncount,distinct_pins_checked=len(pins),distinct_json_pointers_resolved=pointercount,all_original_parent_completions_pending=True,automatic_promotions=0)
write('handoff-validation-v1.json',validation)
integrity=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and p.name not in {'artifact-integrity-v1.json','advisory-packet-v1.json','seal-validation-v1.json'}]
write('artifact-integrity-v1.json',dict(schema='Theory429IntegralArtifactIntegrity-v1',files=integrity,excluded_self_referential_seals=['artifact-integrity-v1.json','advisory-packet-v1.json','seal-validation-v1.json'],python_cache_excluded=True,automatic_promotions=0))
for x in integrity:assert pin(x['path'])==x
write('seal-validation-v1.json',dict(schema='Theory429IntegralSealValidation-v1',status='PASS',frozen_files=len(integrity),artifact_integrity=pin(D/'artifact-integrity-v1.json'),all_frozen_pins_match=True,ordinary_json_reference_validation_is_not_mathematical_adjudication=True,formal_proof_claimed=False,automatic_promotions=0))
artifactnames=['derivations-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','candidate-contracts-v1.json','public-service-checks-v1.json','trajectory-advisory-v1.json','effort-v1.json','root-shared-qualification-v1.json','peer-consumption-v1.json','handoff-validation-v1.json','seal-validation-v1.json','artifact-integrity-v1.json']
write('advisory-packet-v1.json',dict(schema='Theory429IntegralSealedAdvisoryPacket-v1',status='READY-FOR-INDEPENDENT-REVIEW',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),lane='integral-history',campaign='Theory429',baseline_commit='2cd006d615896edcc845d3fcf34dcb43f7769e0f',canonical_opening=pin('campaign-code/theory429/opening-engineering/scope-v1.json'),prospective_contract=pin('campaign-code/theory429/root/prospective-contract-v1.json'),chronology='Advisory mathematical work began under root-admitted prospective scope while canonical opening installation ran; canonical opening was then confirmed by root.',scope=dict(mathematical_families=8,full_inherited_tests=32,manual_interface_families=38,literal_bindings=1815,source_consumers=499,discovery_consumers=2362,assigned_discussion_consumers=0,literal_source_comparisons=46,supplemental_source_comparisons=63,source_applications=6,public_services=4,actual_public_CLI_calls=24,new_persistent_questions=14),authority='Advisory scoped written derivations, exact computations, qualified interval calculations and separately callable checkers; independent review and root adjudication required.',native_composition=False,formal_kernel_proof=False,root_adjudicated=False,automatic_promotions=0,all_original_parent_completions_pending=True,mirror_read_only=True,source_effort=dict(retrospective_substantive_minutes=76,retrospective_paper_execution_minutes=42,fraction=42/76,including9overhead_and8review_reserve=42/93,not_instrumented_telemetry=True),main_results=[r['statement']for r in families],honesty_guards=[
 'Integral Q8-module splitting is not the rational MHS section. Root geometric functoriality/strictness and sign qualification are shared candidate inputs, with zero own execution credit.',
 'Original H1rank4/H3rank84 and native U differ from arithmetic cells and singular V. C49/E0 is a separate non-CM geometric target.',
 'Ten successive certified Work2 chambers stop at a missing primary-sector dual; the following local branch is explicitly not globally certified.',
 'Source probability-chain transport fixes native periods but has negative edge coefficients, rational denominators and strict degree0 cup failure. The exact decoder is not a combined native411 program or physical clock.',
 'All eight finite triple-coherence probes have zero residual. No nonzero higher obstruction, full module/cup theorem or uniform PBW resolution is claimed.',
 'Complete native pi5 and rank8 induced curved connection do not supply global twisted k5, V/arithmetic maps, flatness or Floer realization.',
 'Boundary mass escape is actual; the original373 operator/core/normal PF clock remains a separate comparison.',
 'Prospective questions/retrieval precede constructors. Joined feedback and effort estimates are retrospective; repeated consumer rows are not research execution or independent trajectory examples.'
 ],artifacts=[pin(D/n)for n in artifactnames]))
print(json.dumps(dict(status='SEALED',files=len(integrity),pins=len(pins),pointers=pointercount,packet=pin(D/'advisory-packet-v1.json'))))

from common_v1 import *
import datetime,collections
role=read('campaign-code/theory430/opening-engineering/projection-v1/integral-history-view-v1.json')
tests=read(D/'per-test-results-v1.json')['rows'];ifs=read(D/'interface-applications-v1.json')['families'];assert len(tests)==32 and sorted(x['ordinal']for x in tests)==sorted(role['ordinals']);assert len(ifs)==38
assert all(not x['full_parent_closed']for x in tests+ifs)
counts={}
for name,n,key in [('literal-bindings-v1.json.gz',1815,'literal_obligations'),('source-consumer-passes-v1.json.gz',542,'current_source_consumers'),('discovery-consumer-passes-v1.json.gz',2519,'current_discovery_consumers'),('discussion-consumer-passes-v1.json.gz',0,'current_discussion_consumers')]:
 rows=read(D/name)['rows'];assert len(rows)==n==len(role[key]);counts[name]=n
 for a,b in zip(rows,role[key]):assert all(a[k]==v for k,v in b.items())and not a['full_parent_closed']
assert len(read(D/'original46-source-comparisons-v1.json')['rows'])==46
assert len(read(D/'supplemental-source-comparisons-v1.json')['rows'])==65
assert len(read(D/'source-to-execution-v1.json')['rows'])==4
families=read(D/'mathematical-family-records-v1.json')['records'];assert len(families)==9
questions=read(D/'new-discoveries-v1.json')['questions'];assert len(questions)==14 and all(not x['full_parent_closed']and set(x['consumer_test_ordinals'])<=set(role['ordinals'])for x in questions)
svc=read(D/'public-service-checks-v1.json');assert svc['status']=='PASS'and len(svc['rows'])==26 and svc['positive_changed']==8 and svc['hostile']==18
for row in svc['rows']:
 o=read(row['response']['path']);assert o['status']==('PASS'if row['exit_code']==0 else'GUARD_REJECTED')
assert len(read(D/'candidate-contracts-v1.json')['contracts'])==4
assert [x['consumer_test_ordinal']for x in read(D/'mandatory-addenda-pass-v1.json')['rows']]==[38,60]
v=read(D/'cm3-cup-variance-output-v1.json');assert v['changed_primitive_case']['H1_Smith']==v['changed_primitive_case']['exterior3_Smith']==[1,1,1,1]and v['residue80_image_zero']
for name in ['localization-cup','whitney-residue','cup-homotopy','joint-machine','twisted-cupi','boundary-clock','connection-transport','cm3-marked-transport','cm3-cup-variance','pbw-overlap']:
 assert read(D/(name+'-output-v1.json'))['status']=='PASS'
w=read(D/'work2-global-v2.json');assert w['status']=='PASS'and w['globally_certified_interval'][1]=='57/100'and len(w['all_sector_duals'])==81 and len(w['all80_secondary_gaps'])==80
# Validate all authoritative handoff references, including the exact inherited predicates.
# Frozen search outputs and opening read snapshots are evidence bytes, not claims that
# their historical mutable URLs/files still have their old content.
names=['derivations-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','source-body-verification-v1.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','candidate-contracts-v1.json','public-service-checks-v1.json','trajectory-advisory-v1.json','effort-v1.json','peer-consumption-v1.json','cm3-target-translation-qualification-v1.json']
pins={};pointers=collections.defaultdict(set)
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys()and isinstance(x['path'],str):
   p=x['path'];v=(x['bytes'],x['sha256']);assert p not in pins or pins[p]==v,('conflicting pin',p);pins[p]=v
  if isinstance(x.get('manifest'),dict)and isinstance(x.get('json_pointer'),str):pointers[x['manifest']['path']].add(x['json_pointer'])
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in names:
 if name.endswith(('.json','.json.gz')):walk(read(D/name))
for p,(n,h)in pins.items():
 got=pin(p);assert(got['bytes'],got['sha256'])==(n,h),('pin mismatch',p)
pc=0
for p,js in pointers.items():
 for j in js:resolve(dict(manifest=dict(path=p),json_pointer=j));pc+=1
for row in read(D/'literal-bindings-v1.json.gz')['rows']:
 cur=resolve(row['current_binding']);assert(cur['current_array_index'],cur['commitment_id'],cur['facet_id'])==(row['current_array_index'],row['commitment_id'],row['facet_id'])
assert pin(role['completed_scoped_operands']['path'])==role['completed_scoped_operands']
validation=dict(schema='Theory430IntegralHandoffValidation-v1',status='PASS',tests=32,interfaces=38,consumer_counts=counts,mandatory_CM15_discussion_consumers=[38,60],source_comparisons=dict(literal=46,supplemental=65),source_execution_families=4,unique_source_bodies=3,mathematical_families=9,new_persistent_questions=14,public_CLI_calls=26,distinct_pins_checked=len(pins),distinct_json_pointers_resolved=pc,all1815_literal_identity_checks=True,completed_operands_unchanged=role['completed_scoped_operands'],inherited_discovery_lifecycle=role['discovery_lifecycle_counts'],all_original_parent_completions_pending=True,automatic_promotions=0)
write('handoff-validation-v1.json',validation)
excluded={'artifact-integrity-v1.json','advisory-packet-v1.json','seal-validation-v1.json'}
files=[p for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and p.name not in excluded]
assert all(p.stat().st_size<100_000_000 for p in files)
integrity=[pin(p)for p in files];write('artifact-integrity-v1.json',dict(schema='Theory430IntegralArtifactIntegrity-v1',files=integrity,excluded_self_referential_seals=sorted(excluded),python_cache_excluded=True,automatic_promotions=0))
for p in integrity:assert pin(p['path'])==p
write('seal-validation-v1.json',dict(schema='Theory430IntegralSealValidation-v1',status='PASS',frozen_files=len(integrity),artifact_integrity=pin(D/'artifact-integrity-v1.json'),all_frozen_pins_match=True,reference_validation_is_not_mathematical_adjudication=True,formal_proof_claimed=False,automatic_promotions=0))
names+=['handoff-validation-v1.json','artifact-integrity-v1.json','seal-validation-v1.json']
write('advisory-packet-v1.json',dict(schema='Theory430IntegralSealedAdvisoryPacket-v1',status='READY-FOR-INDEPENDENT-REVIEW',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),lane='integral-history',campaign='Theory430',baseline=pin('campaign-code/theory430/root/baseline-observation-v1.json'),canonical_opening=pin('campaign-code/theory430/opening-engineering/scope-v1.json'),prospective_contract=pin('campaign-code/theory430/root/prospective-contract-v1.json'),accepted_discussion_extension=pin('campaign-code/theory430/root/accepted-prospective-extension-v1.json'),chronology='Root GO preceded mathematical/source execution. Initial receiver-first search frozen before constructors; new primary interval/cup-i papers read before their adapters.',scope=dict(mathematical_families=9,full_inherited_tests=32,manual_interface_families=38,literal_bindings=1815,source_consumers=542,discovery_consumers=2519,inherited_discussion_consumers=0,mandatory_CM15_discussion_consumers=2,literal_source_comparisons=46,supplemental_source_comparisons=65,source_execution_families=4,unique_source_bodies=3,public_services=4,public_CLI_calls=26,new_persistent_questions=14),authority='Advisory exact computations and written receiver-local arguments, primary-source adaptations and separately callable checked services. Independent review and root adjudication required.',native_composition=False,formal_kernel_proof=False,root_adjudicated=False,automatic_promotions=0,all_original_parent_completions_pending=True,mirror_read_only=True,main_results=[r['statement']for r in families],source_effort=pin(D/'effort-v1.json'),honesty_guards=['Full84 CM3 F_T target and root F0 target differ by literal tau_-T; comparison uses transported target cycles, not an unproved zero-puncture basis.','Each curve map killsH3; product target recovers compactH3 primitively for multiples1,1, with residue80 killed. Doubledtest index64 is a chosenmultiple effect.','MixedCM15 compact carrier is not a complex old UxU deletion.','Whitney forms are ordinary piecewise rational, not a filteredlogDGA. Arity2cup repair does not grant positivity/integrality/highercoherence.','Combined bounded finite machine executes both initialized histories but nativeSource admission and physical clock remain separate.','Twistedcup-i computes an actual coefficient obstruction on local simplices; globalk4/nullhomotopy/descent remain missing.','0.57 is a global certificate budget cut, not a wall; broader localKKT result and interrupted broad dual search are not promoted.','Rank8 transport is curved; thin-source whole-fibre sup metric needs a separate adapter.','Historical complete operands and question lifecycle are pinned unchanged; expanded consumer rows receive zero execution/training credit.'],artifacts=[pin(D/n)for n in names]))
print(json.dumps(dict(status='SEALED',files=len(integrity),pins=len(pins),pointers=pc,packet=pin(D/'advisory-packet-v1.json'))),flush=True)

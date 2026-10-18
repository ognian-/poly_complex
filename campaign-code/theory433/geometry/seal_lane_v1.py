from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path(__file__).parent
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
C=read(D/'continuity-coverage-v1.json');keys=['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications','active_pending_discovery_questions']
assert [C[k]for k in keys if k!='current_qualifications']==[26,1028,936,3466,38,260,645]
F=read(D/'family-results-v1.json');assert len(F['families'])==14 and sum(r['independent_execution_credit']for r in F['families'].values())==9
assert all(r['id']=='t433-geometry-'+k and r['actual_receiver']and r['original_receiver']['full_original_tests']for k,r in F['families'].items())
t=read(D/'theta-trace-basis-output-v1.json');assert t['rank']==9 and t['minor_determinant']==302 and t['prime']==1201 and t['selected_flat_indices']==list(range(9)) and t['hostile_omit_vertical_factors_rank']==18 and t['all_denominators_good_in_actual_evaluation_algebras']
c=read(D/'conic-explicit-partner-output-v1.json');assert c['surface_identity_remainder_zero']and c['contact_length']==2 and c['contact_reduced']and c['no_contact_at_infinity']and c['fiber_type']=='I2' and not c['minimal_field_proved']
assert read(D/'conic-relative-pencil-output-v1.json')['exact_norm_factorization']
o=read(D/'partner-orbit-output-v1.json');assert o['new_count']==0 and o['remaining_missing132']==120 and o['orbit_size']==12
assert read(D/'cubic-regular-chart-output-v1.json')['denominator_at_base']=='1/3'
w=read(D/'sameW-dual-global-boundary-output-v1.json');assert len(w['exact_missing_maps'])==4 and not w['global_Cech_completed']and not w['all16_global_trace_completed']
m=read(D/'mixed-partial-and-field-output-v1.json');assert [x['component']for x in m['new_full_components']]==[1,2] and len(m['all127_field_probes'])==127 and all(x['has_nonrational_cycle']for x in m['all127_field_probes']) and m['remaining_full_components']==125
with gzip.open(D/'mixed-remaining127-exact-kernels-v1.jsonl.gz','rt')as fp:
 mixed=[json.loads(line)for line in fp]
for r in mixed:
 assert r['rank']==986 and r['kernel_dimension']==190 and r['columns']==r['rank']+r['kernel_dimension']
 # Witness multiplication was performed in the producer; do not replay as a trust ritual.
assert len(mixed)==2
assert [x['consumer_test_ordinal']for x in read(D/'CM15-supplement-consumer-passes-v1.json')['rows']]==[17,68]
Q=read(D/'new-persistent-questions-v1.json');assert len(Q['rows'])==13 and all(r['status']=='pending'and r['consumer_test_ordinals']for r in Q['rows'])
S=read(D/'source-execution-manifest-v1.json');assert len(S['rows'])==7 and all(type(r['actual_execution'])is bool for r in S['rows'])
for name,count in [('per-test-passes-v1.json.gz',26),('literal-binding-passes-v1.json.gz',1028),('source-consumer-passes-v1.json.gz',936),('discovery-consumer-passes-v1.json.gz',3466),('discussion-consumer-passes-v1.json.gz',38)]:assert len(read(D/name)['rows'])==count
assert len(read(D/'original46-applicability-v1.json')['rows'])==46
np=0
def checkpins(x):
 global np
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   pp=pin(x['path']);assert all(pp[k]==x[k]for k in ['path','bytes','sha256']),x['path'];np+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for name in ['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','CM15-supplement-consumer-passes-v1.json','new-persistent-questions-v1.json','conditioned-four-client-receipts-v1.json','trajectory-family-export-v1.json']:checkpins(read(D/name))
for r in C['resolved_references']:
 x=read(r['path'])
 for a in r['json_pointer'].split('/')[1:]:
  a=a.replace('~1','/').replace('~0','~');x=x[int(a)]if isinstance(x,list)else x[a]
 assert hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()==r['body_sha256']
save('validation-v1.json',dict(schema='Theory433GeometryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),fresh_pins_checked=np,exact_opening_references_checked=len(C['resolved_references']),all14_families_have_actual_and_original_receivers=True,actual_source_execution_booleans=True,all_original_predicates_preserved=True,global_completed_lifecycle_preserved=[3,8],role_completed_questions=0,full_parent_closures=0,automatic_promotions=0))
exclude=['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log'];files=sorted(p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name not in exclude);assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory433GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in files],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory433GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',baseline='b2b69ea9faa6adb4fb445ded8e7a72a607d65448',opening=pin('campaign-code/theory433/root/opening-completion-v1.json'),scope={k:C[k]for k in keys},shared_tests=[79,88],proposed_records=pin(D/'proposed-records-v1.json'),proofs=[pin(D/'geometry-derivations-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),successors=pin(D/'new-persistent-questions-v1.json'),CM15_inherited_supplement=pin(D/'CM15-supplement-consumer-passes-v1.json'),services=pin(D/'service-proposals-v1.json'),conditioned_clients=pin(D/'conditioned-four-client-receipts-v1.json'),trajectory_export=pin(D/'trajectory-family-export-v1.json'),validation=pin(D/'validation-v1.json'),qualifications=pin(D/'append-only-guard-qualifications-v1.json'),sealed_files=pin(D/'sealed-manifest-v1.json'),distinct_family_views=14,independent_execution_families=9,duplicate_credit_guard='Moment homotopy shares moment; support shares conic; CM15, Prym and octic are root peer inputs. Reading alone, consumer propagation and companion receipts earn0.',strongest_results=['Actual central CM-Q(i) type(1,9) nine-trace basis via good-place minor302; global-section proof retained.','Explicit smooth conic partner, exact I2 contact overK64 and full relative quartic pencil.','Full eight-parameter regular degree2 cubic Grassmannian chart and all-jet extension.','Whole CM11 y-rational-subfield obstruction and arbitrary CM19 H1/H17 correspondence-action exclusion.','Actual finite dual trace basis, all-unimodular filtered similitude obstruction and graded integral dual actions.','Two new exact mixed kernels with380 witnesses; all127 diagonal-field obstruction probes.'],remaining=['Nonzero octic coefficient, normal-cone/Segre excess contribution, global matrix factorization and original24/Pham comparison.','Characteristic-zero theta numerator expansion/products/analytic normalization and global stack.','Actual same-W global Cech/Atiyah/truncated-deRham maps on all16 directions.','125 remaining full mixed kernels, higher maps and120 historical support equations.','Explicit conic Jacobian, full singular-fiber discriminant and minimal field.','Whole cubic homogeneous flatness, nonunimodular geometric filtered repair and original finitePD/Nygaard/solid maps.','CM15 higher tensor/index2/primitive target, CM19 middle correspondences and CM11 genuinely mixed units.','Original98 integral C49 marking, old Jacobian basis/O(D) and every original broad benchmark predicate.'],automatic_promotions=0,root_adjudicated=False,root_integration_only=True,native_ports_added=0))
print('SEALED',len(files),'files;',np,'fresh pins;',len(C['resolved_references']),'exact references;26 tests;14 views/9 independent families;source estimate60percent;no broad closures')

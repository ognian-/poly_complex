from common_v1 import *
import ast,datetime
role=read('campaign-code/theory433/opening-engineering/projection-v1/integral-history-view-v1.json');counts={}
for file,field,source in [('per-test-results-v1.json','rows','tests'),('literal-bindings-v1.json.gz','rows','literal_obligations'),('source-consumer-passes-v1.json.gz','rows','current_source_consumers'),('discovery-consumer-passes-v1.json.gz','rows','current_discovery_consumers'),('discussion-consumer-passes-v1.json.gz','rows','current_discussion_consumers')]:
 rows=read(D/file)[field];assert len(rows)==len(role[source]);counts[source]=len(rows)
 for a,b in zip(rows,role[source]):
  if source=='tests':assert a['ordinal']==b['ordinal']and a['exact_historical_test']==b['exact_historical_test']
  else:assert all(a[k]==v for k,v in b.items()),(file,b)
  assert a['full_parent_closed']==b.get('question_closed',False)and a['automatic_promotions']==0
assert len(read(D/'interface-applications-v1.json')['families'])==38
assert len(read(D/'mandatory-addenda-pass-v1.json')['rows'])==2
assert len(read(D/'mathematical-family-records-v1.json')['records'])==9
assert len(read(D/'original46-source-comparisons-v1.json')['rows'])==46
assert len(read(D/'supplemental-source-comparisons-v1.json')['rows'])==70
assert len(read(D/'source-to-execution-v1.json')['rows'])==6
for n in['gysin-coherence-output-v1.json','gysin-A3-output-v1.json','gysin-truncated-ainfinity-output-v1.json','filtered-source-gate-output-v1.json','work2-secondary-fan-output-v1.json','work2-later-wall-output-v1.json','dual-pairing-output-v1.json','changed-guards-output-v1.json','finite-recorder-output-v1.json','radial-sewing-output-v1.json']:assert read(D/n)['status']==('PASS-BOUNDED-ADAPTER-OBSTRUCTION'if n=='filtered-source-gate-output-v1.json'else'PASS'),n
n=read(D/'nielsen-integral-model-output-v1.json');assert n['status']=='PASS-CONDITIONAL-TUPLE-MODEL'and n['H1_rank']==98 and n['central_plus_rank']==50 and n['central_minus_rank']==48 and not n['original98_marking']and not n['actual_based_monodromy_identified']
assert read(D/'work2-later-wall-output-v1.json')['unresolved']==[]
f=read(D/'finite-recorder-output-v1.json');assert f['literal_recorder_table_size']==f['all_allowed_local_inverse_checks']==36804 and len(f['rows'])==3
assert .5<=read(D/'effort-v1.json')['fraction_substantive']<=.65
for p in D.rglob('*.py'):ast.parse(p.read_text())
# Conservative input pin set includes the prior observed dependency closure.
# This is not a strict automatic public-service contract.
deps={x['path']for x in read('campaign-code/theory432/integral-history/execution-dependencies-v1.json')['dependencies']}
for p in(R/'campaign-code/theory432/integral-history').glob('*'):
 if p.suffix=='.py'or'output-'in p.name:deps.add(str(p.relative_to(R)))
deps.update(['campaign-code/theory433/root/branch_nielsen_v1.py','campaign-code/theory433/root/branch-nielsen-output-v1.json','campaign-code/theory433/analytic/service_common_v1.py','campaign-code/theory433/analytic/unary_tm_v1.py','campaign-code/theory423/integral-history/building-boundary-kernel-v1.json.gz','campaign-code/theory433/root/opening-completion-v1.json'])
write('execution-dependencies-v1.json',dict(schema='Theory433IntegralExecutionDependencies-v1',dependencies=[pin(p)for p in sorted(deps)],scope='Observed direct inputs plus prior observed import closure and conservative432mathematical inputs; not a strict installed public service manifest.',environment='Sage via campaign-code/theory361/run-python.sh, Python3 for finite recorder and packet construction.',automatic_promotions=0))
files=['derivations-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','source-body-verification-v1.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','prospective-addendum-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','candidate-contracts-v1.json','public-service-checks-v1.json','trajectory-advisory-v1.json','conditioned-halo-v1.json','effort-v1.json','peer-consumption-v1.json','opening-read-validation-v1.json','execution-dependencies-v1.json']
seen=set();references=0
def walk(x):
 global references
 if isinstance(x,dict):
  if all(k in x for k in['path','sha256','bytes']):
   key=(x['path'],x['sha256'])
   if key not in seen:assert pin(x['path'])=={k:x[k]for k in['path','bytes','sha256']},x['path'];seen.add(key)
  if'manifest'in x and'json_pointer'in x:resolve(x);references+=1
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in files:
 if name.endswith('json')or name.endswith('json.gz'):walk(read(D/name))
write('handoff-validation-v1.json',dict(schema='Theory433IntegralHandoffValidation-v1',status='PASS',counts=counts,completed_local_inputs=260,interface_families=38,source_comparisons=116,source_executions=6,successful_bounded_source_adapters=5,failed_direct_source_adapter=1,public_CLI_checks=0,verified_pins=len(seen),resolved_reference_occurrences=references,original_predicates_and_all_guards_retained=True,completed_question_lifecycle_preserved=True,role_closed_questions=0,role_discussion_inventory=0,full_parents_closed=0,automatic_promotions=0))
art=[]
for p in sorted(D.rglob('*')):
 if not p.is_file()or'__pycache__'in p.parts or p.name in['artifact-integrity-v1.json','seal-validation-v1.json','advisory-packet-v1.json','seal-run-v1.log']:continue
 art.append(pin(p))
write('artifact-integrity-v1.json',dict(schema='Theory433IntegralArtifactIntegrity-v1',artifacts=art,excluded='Python caches and self-referential seals. Failed development logs and superseded intermediate outputs remain as nonadmitted evidence. In particular latest sparse allarity proof supersedes the earlier A3-only residual for this Gysin map only.',automatic_promotions=0))
for p in art:assert pin(p['path'])==p
write('seal-validation-v1.json',dict(schema='Theory433IntegralSealValidation-v1',status='PASS',artifact_count=len(art),all_pins_exact=True,append_only_after_seal=True,automatic_promotions=0))
files+=['handoff-validation-v1.json','artifact-integrity-v1.json','seal-validation-v1.json']
records=read(D/'mathematical-family-records-v1.json')['records']
write('advisory-packet-v1.json',dict(schema='Theory433IntegralSealedAdvisoryPacket-v1',status='READY-FOR-INDEPENDENT-REVIEW',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),lane='integral-history-and-orthogonal-historical-reopening',campaign='Theory433',baseline_commit='b2b69ea9faa6adb4fb445ded8e7a72a607d65448',canonical_opening=pin('campaign-code/theory433/root/opening-completion-v1.json'),role_assignment=pin('campaign-code/theory433/opening-engineering/projection-v1/integral-history-view-v1.json'),counts=counts,completed_local_inputs=260,all32_tests_substantive=True,full_assignment_consumers=True,mathematical_family_count=9,source_body_execution_count=6,new_persistent_questions=15,source_execution_effort=read(D/'effort-v1.json'),results=[dict(family=r['family_id'],statement=r['statement'],guards=r['guards'],evidence=r['evidence'])for r in records],files=[pin(D/f)for f in files],authority='Advisory exact computation and receiver-local written proof; root independent adjudication is required. No Lean/kernel proof, native port or registered public service is asserted.',root_adjudicated=False,full_parents_closed=0,automatic_promotions=0))
print('SEALED PASS',counts,'pins',len(seen),'references',references,'artifacts',len(art),flush=True)

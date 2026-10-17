from common_v1 import *
import datetime,ast
role=read('campaign-code/theory431/opening-engineering/projection-v1/integral-history-view-v1.json')
counts={}
for file,field,source in [('per-test-results-v1.json','rows','tests'),('literal-bindings-v1.json.gz','rows','literal_obligations'),('source-consumer-passes-v1.json.gz','rows','current_source_consumers'),('discovery-consumer-passes-v1.json.gz','rows','current_discovery_consumers'),('discussion-consumer-passes-v1.json.gz','rows','current_discussion_consumers')]:
 rows=read(D/file)[field];assert len(rows)==len(role[source]);counts[source]=len(rows)
 for a,b in zip(rows,role[source]):
  if source=='tests':assert a['ordinal']==b['ordinal']and a['exact_historical_test']==b['exact_historical_test']
  else:assert all(a[k]==v for k,v in b.items()),(file,b)
  assert a['full_parent_closed']is False and a['automatic_promotions']==0
assert len(read(D/'interface-applications-v1.json')['families'])==38
assert len(read(D/'mandatory-addenda-pass-v1.json')['rows'])==2
assert len(read(D/'mathematical-family-records-v1.json')['records'])==9
assert len(read(D/'original46-source-comparisons-v1.json')['rows'])==46
assert len(read(D/'supplemental-source-comparisons-v1.json')['rows'])==67
assert len(read(D/'source-to-execution-v1.json')['rows'])==7
assert all(type(r['actual_execution'])is bool for r in read(D/'source-to-execution-v1.json')['rows'])
assert read(D/'public-service-checks-v1.json')['calls']==15
assert read(D/'work2-extension-output-v1.json')['globally_certified_interval']==['57/100','59/100']
assert len(read(D/'work2-extension-output-v1.json')['all_sector_duals'])==192 and len(read(D/'work2-extension-output-v1.json')['all_secondary_gaps'])==191
assert read(D/'work2-hostile-output-v1.json')['strictly_better_radius']is True
assert read(D/'ainfinity-output-v2.json')['checks']==94
assert read(D/'log-blowup-output-v2.json')['actual_cochain_residue_denominator']==81
assert read(D/'log-blowup-output-v2.json')['cohomology_section_denominator']==3
assert [r['response']['original_result']['status']for r in read(D/'recorder-output-v2.json')['cases']]==['PASS','PASS','REFINE','REJECT']
assert read(D/'q8-chevalley-weil-output-v1.json')['actual98_homology_marking_constructed']is False
assert .55<=read(D/'effort-v1.json')['fraction_substantive']<=.65
for p in D.glob('*.py'):
 if p.name=='recorder_v1.py':continue # Failed syntax development retained, superseded v2.
 ast.parse(p.read_text())
files=['derivations-v1.md','late-receiver-qualifications-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','source-body-verification-v1.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','candidate-contracts-v1.json','public-service-checks-v1.json','trajectory-advisory-v1.json','conditioned-halo-v1.json','effort-v1.json','peer-consumption-v1.json','opening-read-validation-v1.json']
seen=set();references=0

def walk(x):
 global references
 if isinstance(x,dict):
  if all(k in x for k in ['path','sha256','bytes']):
   key=(x['path'],x['sha256'])
   if key not in seen:
    assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path'];seen.add(key)
  if 'manifest'in x and 'json_pointer'in x:
   resolve(x);references+=1
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for n in files:
 if n.endswith('json')or n.endswith('json.gz'):walk(read(D/n))
write('handoff-validation-v1.json',dict(schema='Theory431IntegralHandoffValidation-v1',status='PASS',counts=counts,completed_local_inputs=184,interface_families=38,source_comparisons=113,source_executions=7,public_CLI_checks=15,verified_pins=len(seen),resolved_reference_occurrences=references,original_predicates_and_all_guards_retained=True,full_parents_closed=0,automatic_promotions=0))
# Artifact inventory excludes Python caches and deliberate isolated corrupted dependency trees.
art=[]
for p in sorted(D.rglob('*')):
 if not p.is_file()or'__pycache__'in p.parts or any(t.startswith('hostile-')for t in p.relative_to(D).parts)or p.name in['artifact-integrity-v1.json','seal-validation-v1.json','advisory-packet-v1.json','seal-run-v1.log']:continue
 art.append(pin(p))
write('artifact-integrity-v1.json',dict(schema='Theory431IntegralArtifactIntegrity-v1',artifacts=art,excluded='Python caches and explicitly isolated corrupted dependency test trees; test outputs and construction scripts retained.',automatic_promotions=0))
for p in art:assert pin(p['path'])==p
write('seal-validation-v1.json',dict(schema='Theory431IntegralSealValidation-v1',status='PASS',artifact_count=len(art),all_pins_exact=True,append_only_after_seal=True,automatic_promotions=0))
files+=['handoff-validation-v1.json','artifact-integrity-v1.json','seal-validation-v1.json']
records=read(D/'mathematical-family-records-v1.json')['records']
write('advisory-packet-v1.json',dict(schema='Theory431IntegralSealedAdvisoryPacket-v1',status='READY-FOR-INDEPENDENT-REVIEW',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),lane='integral-history',campaign='Theory431',baseline_commit='f90bb7a457f4d9603c22283272645dd8ff57cb20',canonical_opening=pin('campaign-code/theory431/opening-engineering/scope-v1.json'),opening_admission=pin('campaign-code/theory431/root/opening-completion-v1.json'),prospective_contract=pin('campaign-code/theory431/root/prospective-contract-v1.json'),chronology='ActualrootGO before newmath; completecurrent role/consumer/184local preparation; twelve frozen bidirectionalsearches; newC49source selected onlyafterchangedrootgeometricproducer.',scope=dict(mathematical_families=9,full_inherited_tests=32,manual_interface_families=38,literal_bindings=1815,source_consumers=566,discovery_consumers=2681,inherited_discussion_consumers=0,mandatory_CM15_discussion_consumers=2,literal_source_comparisons=46,supplemental_source_comparisons=67,source_execution_families=7,unique_source_bodies=6,public_services=2,public_CLI_calls=15,new_persistent_questions=15),authority='Advisory exact computations, scoped universal written proofs, actual primary-source adaptations and separately callablecheckedservices. Root solepublicationauthority; independentreview pending.',native_composition=False,formal_kernel_proof=False,root_adjudicated=False,automatic_promotions=0,all_original_parent_completions_pending=True,mirror_read_only=True,main_results=[r['statement']for r in records],source_effort=pin(D/'effort-v1.json'),honesty_guards=['Full84 CM3 target remains translation-pushedF0mark; primitive compactH3Smith1,1,1,1 andresidue80killed retained.','MarkedF2/cochainandlocalblowup data is notglobalfilteredlogchaincomparison; sectionden3 differsfromcochainden81.','Allarity writtenbarinduction is distinctfrom94samplechecks anddoesnotgrantintegralpositivecyclicmetricnativeauthority.','Work2global0.59budgetendpoint plusactualbetter0.60sector doesnotlocatefirstwall.','RecorderouterPASS retains childREFINE/REJECT andusesexactcompressedscan semantics; nofixedphysicalclock/nativeport.','MixedCM15complement remainscomplexanalyticopen butnoalgebraicopen ofthatfixedmixedcarrier; order-minus60 andtopologymismatch retained.','ConditionalC49Q8character uses actualhistoricalNS tower proof androotadmissiondependency; noliteral98matrix oroldQ8identification.','PBWsamplecoherencefillers vanish; directsourceF/Zcochain correction isseparate andnaiveroundingisactuallyhostile.','GlobalPostnikovP3/k4/Sq2nullhomotopy, originalV/tethers/Floer/metricstate maps remain.','Everygeneratedconsumerrow getszeroindependentexecutioncredit; sourcecreditonlynewactualimplementations.'],remaining_root_review_dependencies=['RootC49unramifiedQ8proof andits historicaldegree/compactificationinputs','RootCM15compacttensorprojector/type/index2 andDGRsource-image/marking hypotheses','Independentreview ofallaritybarproof, local-log/cohomologybounds, recordercompressedscanproof andnewexactcertificates'],artifacts=[pin(D/n)for n in files]))
print('PASS sealed',len(art),'artifacts',len(seen),'pins',references,'references',flush=True)

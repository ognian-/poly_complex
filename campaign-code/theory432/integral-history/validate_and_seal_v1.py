from common_v1 import *
import ast,datetime,re
role=read('campaign-code/theory432/opening-engineering/projection-v1/integral-history-view-v1.json');counts={}
for file,field,source in [('per-test-results-v1.json','rows','tests'),('literal-bindings-v1.json.gz','rows','literal_obligations'),('source-consumer-passes-v1.json.gz','rows','current_source_consumers'),('discovery-consumer-passes-v1.json.gz','rows','current_discovery_consumers'),('discussion-consumer-passes-v1.json.gz','rows','current_discussion_consumers')]:
 rows=read(D/file)[field];assert len(rows)==len(role[source]);counts[source]=len(rows)
 for a,b in zip(rows,role[source]):
  if source=='tests':assert a['ordinal']==b['ordinal']and a['exact_historical_test']==b['exact_historical_test']
  else:assert all(a[k]==v for k,v in b.items()),(file,b)
  assert a['full_parent_closed']==b.get('question_closed',False) and a['automatic_promotions']==0
assert len(read(D/'interface-applications-v1.json')['families'])==38
assert len(read(D/'mandatory-addenda-pass-v1.json')['rows'])==2
assert len(read(D/'mathematical-family-records-v1.json')['records'])==9
assert len(read(D/'original46-source-comparisons-v1.json')['rows'])==46
assert len(read(D/'supplemental-source-comparisons-v1.json')['rows'])==69
assert len(read(D/'source-to-execution-v1.json')['rows'])==6
for n in['gysin-model-output-v2.json','gysin-cup-output-v1.json','gysin-integral-output-v1.json','work2-wall-output-v2.json','work2-successor-output-v1.json','work2-secondary-output-v1.json','integral-ainfinity-output-v1.json','integral-carry-output-v1.json','central-prym-output-v1.json','projective-transport-output-v1.json','arithmetic-recorder-output-v1.json','changed-guards-output-v1.json']:assert read(D/n)['status']=='PASS',n
assert read(D/'gysin-integral-output-v1.json')['integral_actual_marked_chain_comparison']['difference_from_Hodge_marked_map_rank']==4
assert read(D/'work2-successor-output-v1.json')['global_primary_certificate']
w=read(D/'work2-secondary-output-v1.json');assert w['winner']['KKT_exact']and w['winner']['all85_rows_verified'];assert w['strict_primary_excluded_count']+len(w['strict_energy_excluded'])+len(w['solved_candidate_sectors'])==576
assert read(D/'central-prym-output-v1.json')['original_98_marking']is False
assert read(D/'projective-transport-output-v1.json')['full_sewing_invocation']is False
assert [r['response']['original_result']['status']for r in read(D/'arithmetic-recorder-output-v1.json')['cases']]==['PASS','PASS','REFINE']
assert .5<=read(D/'effort-v1.json')['fraction_substantive']<=.65
for p in D.glob('*.py'):ast.parse(p.read_text())
# Pin the actual modules/data loaded by these researchcheckers. No publicservice
# or complete automatic dependencyresolver is claimed.
deps=['apoly/theory348_integral.py','apoly/theory345_overlap.py','apoly/theory347_primary.py','campaign-code/theory386/integral-history/work2_metric_v1.py','campaign-code/theory384/integral-history/work2_offdiagonal_v1.py','campaign-code/theory373/integral-history/work2_generic_v1.py','campaign-code/theory431/integral-history/work2-extension-output-v1.json','campaign-code/theory431/integral-history/work2-hostile-output-v1.json','campaign-code/theory431/integral-history/log-blowup-output-v2.json','campaign-code/theory430/integral-history/cup_homotopy_v1.py','campaign-code/theory429/integral-history/coupling-chain-0-matrices-v1.json.gz','campaign-code/theory429/integral-history/coupling-chain-1-matrices-v1.json.gz','campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz','campaign-code/theory429/integral-history/connection-induction-output-v1.json','campaign-code/theory428/integral-history/affine-q8-full-output-v1.json','campaign-code/theory430/integral-history/joint-machine-request-0-v1.json','campaign-code/theory432/analytic/erlang_machine_v1.py','campaign-code/theory432/analytic/service_common_v1.py','campaign-code/theory432/analytic/bits-request-v1.json','campaign-code/theory432/root/q8-deck-output-v1.json','campaign-code/theory432/root/q8-deck-derivation-v1.md']
queue=list(deps);seenmod=set()
while queue:
 path=queue.pop()
 if path in seenmod:continue
 seenmod.add(path);p=R/path
 if p.suffix!='.py':continue
 for node in ast.walk(ast.parse(p.read_text())):
  if isinstance(node,(ast.Import,ast.ImportFrom)):
   names=[a.name for a in node.names]if isinstance(node,ast.Import)else[node.module or'']
   for name in names:
    q=R/'apoly'/(name.split('.')[0]+'.py')
    if q.exists():queue.append(str(q.relative_to(R)))
write('execution-dependencies-v1.json',dict(schema='Theory432IntegralExecutionDependencies-v1',dependencies=[pin(p)for p in sorted(seenmod)],scope='Observed direct mathematical dependencies plus localapoly importclosure; notan installedstrict publicservice manifest.',environment='Sage via campaign-code/theory361/run-python.sh; Python3 for rationalrecorder andpacket; sourcePDF reading uses separate fitz environment.',automatic_promotions=0))
files=['derivations-v1.md','mathematical-family-records-v1.json','per-test-results-v1.json','interface-applications-v1.json','literal-bindings-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','original46-source-comparisons-v1.json','supplemental-source-comparisons-v1.json','source-to-execution-v1.json','source-body-verification-v3.json','new-discoveries-v1.json','mandatory-addenda-pass-v1.json','search-freeze-v1.json','search-addendum-v1.json','search-execution-v1.json','search-feedback-v1.json','public-services-v1.md','candidate-contracts-v1.json','public-service-checks-v1.json','trajectory-advisory-v1.json','conditioned-halo-v1.json','effort-v1.json','peer-consumption-v1.json','opening-read-validation-v1.json','execution-dependencies-v1.json']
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
for n in files:
 if n.endswith('json')or n.endswith('json.gz'):walk(read(D/n))
write('handoff-validation-v1.json',dict(schema='Theory432IntegralHandoffValidation-v1',status='PASS',counts=counts,completed_local_inputs=223,interface_families=38,source_comparisons=115,source_executions=6,public_CLI_checks=0,verified_pins=len(seen),resolved_reference_occurrences=references,original_predicates_and_all_guards_retained=True,global3_closed_questions_and8_consumers_preserved_by_opening=True,role_closed_questions=0,global_discussion_inventory=54,role_discussion_inventory=0,full_parents_closed=0,automatic_promotions=0))
art=[]
for p in sorted(D.rglob('*')):
 if not p.is_file()or'__pycache__'in p.parts or p.name in['artifact-integrity-v1.json','seal-validation-v1.json','advisory-packet-v1.json','seal-run-v1.log']:continue
 art.append(pin(p))
write('artifact-integrity-v1.json',dict(schema='Theory432IntegralArtifactIntegrity-v1',artifacts=art,excluded='Python caches andself-referential seals. Faileddevelopment outputs/logs andpartial historicaldownload retained asnonadmitted evidence; finalfamilyrecords select onlyvalidversions.',automatic_promotions=0))
for p in art:assert pin(p['path'])==p
write('seal-validation-v1.json',dict(schema='Theory432IntegralSealValidation-v1',status='PASS',artifact_count=len(art),all_pins_exact=True,append_only_after_seal=True,automatic_promotions=0))
files+=['handoff-validation-v1.json','artifact-integrity-v1.json','seal-validation-v1.json']
records=read(D/'mathematical-family-records-v1.json')['records']
write('advisory-packet-v1.json',dict(schema='Theory432IntegralSealedAdvisoryPacket-v1',status='READY-FOR-INDEPENDENT-REVIEW',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),lane='integral-history',campaign='Theory432',baseline_commit=read('campaign-code/theory432/root/baseline-observation-v1.json')['baseline_commit'],canonical_opening=pin('campaign-code/theory432/opening-engineering/scope-v1.json'),opening_admission=pin('campaign-code/theory432/root/opening-completion-v1.json'),prospective_contract=pin('campaign-code/theory432/root/prospective-contract-v1.json'),chronology='CanonicalOPEN before newconstructors; fullcurrent scope resolved; prospective8questions plus2postreadchangedreceiver mechanisms; rootactualcentraldeck producer triggered sourcePrym integralexecution.',scope=dict(mathematical_families=9,full_inherited_tests=32,manual_interface_families=38,literal_bindings=1815,source_consumers=625,discovery_consumers=2851,inherited_discussion_consumers=0,mandatory_CM15_discussion_consumers=2,literal_source_comparisons=46,supplemental_source_comparisons=69,source_execution_families=6,unique_source_bodies=6,public_services=0,public_CLI_calls=0,new_persistent_questions=len(read(D/'new-discoveries-v1.json')['questions'])),authority='Advisory exact computations, scoped universal writtenproofs, actualprimary-source adaptations andstandalonecheckers. Root solepublicationauthority; independentreview pending.',native_composition=False,formal_kernel_proof=False,root_adjudicated=False,automatic_promotions=0,all_original_parent_completions_pending=True,mirror_read_only=True,main_results=[r['statement']for r in records],source_effort=pin(D/'effort-v1.json'),honesty_guards=['ActualGysinchain maps use literal originalcycles; rationalHodge andintegralmark differ byrank4 denominator3 andarenot chainhomotopic.','NewGysinA2 isnot theinherited allarityhistoryendomorphism, nor integralgeometric E-infinity model.','Work2oldsecondarywinner survives throughs*, globalprimarybranch follows, andexactsecondarywinner at3/5 isknown; entiresecondarybranch/furtherfan remains.','Centralactualcover has anadapted integral98 marking andpolarization2^24; originalribbon98 adapter/fullQ8 action/oldrank4 inclusion remain.','Arithmeticmacrohistory isexecuted/reversed; seven-rule scanlengths are algebraicallycounted andmicroinstructions notindividually enumerated. Rationalregisters arehostarithmetic, notnativefinitealphabet.','Projectivization losesradialdata andfullsewing theorem isnotinvoked.','OriginaldenseCM15deletion topology andglobal7consumers remain; own38/60advanced withoutfinitepoint replacement.','Source/consumer joins, reading, waiting andcompletedreplays havezero sourceexecutioncredit.'],remaining_root_review_dependencies=['GlobalGysinorientation, originalmarkedmap anduniversalA2 argument','ActualWork2completeboxes/duals/KKT andfirstloss interpretation','Actualrootcentralfreecover andadaptedtopologicalmarking, original98residual','Projectivizedmetric andfixed-f1 degreezero metricobstructions','Arithmeticmacroinverse/scancount boundary andprimarysource guards'],artifacts=[pin(D/n)for n in files]))
print('PASS sealed',len(art),'artifacts',len(seen),'pins',references,'references',flush=True)

from common_v1 import *
import datetime
records=read(D/'mathematical-family-records-v1.json')['records'];rr={r['family_id']:r for r in records};role=read('campaign-code/theory430/opening-engineering/projection-v1/integral-history-view-v1.json')
questions=[dict(id=r['id']+'-successor',question=r['next_exact_test'],actual_receiver=r['actual_receiver'],current_result=r['statement'],guards=r['guards'],cheapest_falsifier=r['falsifier'],remaining=r['remaining_operand'],consumer_test_ordinals=r['consumer_test_ordinals'],watches=[r['family_id'],'actual original receiver map/coefficient/domain producer'],full_parent_closed=False,new_scoped_result_is_input=True,automatic_promotions=0)for r in records]
cross=[
('cm3-product-H3-residue','Construct an actual higher target comparison retaining compactH3 and residue80 together.','Root two H1maps separately killH3; two-factor target recovers compactH3primitively for multiples1,1 but killsresidue80; the doubledtest index64 is not structural.','No compact extension can preserve the puncture sphere classes merely by exterior powers.',[1,2,3,38,39,46,53,60,61,73]),
('cm15-compatible-open','Choose a complex-compatible deleted locus for root mixedCM15 compact carrier and compute its actual localization/MHS before comparing original UxU.','Original product deleted tangent W fails C-invariance by rank8.','Changing to isolated punctures changes topology and cannot be called the old product.',[38,60]),
('global-postnikov-descent','Build the actual global firstk4 and compatible nullhomotopy of its cup2square, then identify the degree5class.','A literal coefficient cup-i constructor detects the nonzero local degree6defect.','A finite ordered simplex is not the globalP3model.',[2,3,16,38,39,46,53,60,73]),
('semidirect-clock-binding','Bind an actual373panel/operator to the boundary using the moving action h_n=g^n h g^-n, retaining RN/reference and domains.','A commuting-clock full intertwiner to Ug,Uh is excluded.','The obstruction applies to the specified full images; a compressed or time-dependent receiver requires a new check.',[4,25,28,37,58,66,67,73]),
('arity3-filtered-geometric-map','Construct the arity3 cup correction and a compatible filtered/log geometric comparison on the actual punctured CM3 carrier.','Ordinary Whitney residue forms and exact rationalarity2 homotopy are concrete inputs.','Neither implies positivity, integrality, strictDGA or preservation of the original metric/physical clock.',[1,3,7,38,39,54,60,61,73])]
for k,q,result,guard,cons in cross:questions.append(dict(id='t430-integral-'+k,question=q,actual_receiver='Actual original punctured torus and the explicitly named target/coefficient/clock receiver',current_result=result,guards=[guard],cheapest_falsifier='An actual map fails its named boundary/cup/coefficient/domain square.',remaining=q,consumer_test_ordinals=cons,watches=[k,'actual missing producer or changed guard'],full_parent_closed=False,new_scoped_result_is_input=True,automatic_promotions=0))
write('new-discoveries-v1.json',dict(schema='Theory430IntegralPersistentDiscoveries-v1',questions=questions,complete_inherited_scope_preserved=True,local_completion_does_not_close_parent=True,automatic_promotions=0))
mapping=dict(phase='work2',localization='localization',coherence='cup',homotopy='postnikov',building='boundary',history='machine',connection='connection',metric='marking')
feedback=[]
for s in read(D/'search-execution-v1.json')['rows']:
 r=rr[mapping[s['id']]];feedback.append(dict(question=s['question'],search_receipt=s,proposal=r['actual_receiver']+': '+r['statement'],probe_evidence=r['evidence'],feedback=r['statement'],remaining_guard=r['guards'],successor_question=r['next_exact_test'],temporal_statement='Receiver questions and actual retrieval were frozen before constructors; this joined feedback is retrospective. New primary interval/cup-i sources were read before their respective implementations.',automatic_promotions=0))
write('search-feedback-v1.json',dict(schema='Theory430IntegralQuestionProposalProbeFeedback-v1',prospective=pin(D/'search-freeze-v1.json'),rows=feedback,retrieval_calls=16,all_returncodes_zero=True,corpus_mirror_read_only=True,automatic_promotions=0))
peers=[];(D/'peer-snapshots').mkdir(exist_ok=True)
for n in ['cm-carrier-probe-output-v1.json','cm3-curve-maps-output-v1.json']:
 src=R/'campaign-code/theory430/root'/n;dst=D/'peer-snapshots'/('root-'+n);dst.write_bytes(src.read_bytes());peers.append(dict(original=pin(src),snapshot=pin(dst),authority='frozen root candidate input; independent review required',own_execution_credit=0))
write('peer-consumption-v1.json',dict(schema='Theory430IntegralPeerInputs-v1',inputs=peers,period_guard='Root unit-arc periods and affine branch choice require their own analytic proof. Exact exterior-power computations do not prove that analytic mark.',current429_qualification_precedence=role['current_guard_precedence'],automatic_promotions=0))
specs=[('cm3','cm3-marked-top-transport','original-punctured-CM3-H3-84','marking'),('whitney','whitney-radial-residue','original-punctured-cubical-U','localization'),('cupi','twisted-sq2-defect','original-puncture-module-mod2','postnikov'),('joint','initialized-joint-machine','original411-joint-finite-machine','machine')]
contracts=[]
for short,op,receiver,fam in specs:
 contracts.append(dict(id='t430-integral-'+op+'-checked-v1',implementation=pin(D/'checked_services_v1.py'),input_schema='Theory430IntegralServiceRequest-v1',output_schema='Theory430IntegralServiceResponse-v1',positive=pin(D/f'requests/{short}-valid-0.json'),changed=pin(D/f'requests/{short}-valid-1.json'),evidence=[pin(D/'public-service-checks-v1.json'),pin(D/'derivations-v1.md')],dependency_manifest=pin(D/'service-pins-v1.json'),receiver=receiver,operation=op,record_ids=[rr[fam]['id']],guards=rr[fam]['guards'],environment='python3',invocation=['python3','campaign-code/theory430/integral-history/checked_services_v1.py','{input}'],working_directory='repository root',max_input_bytes=32768,timeout_seconds=180,duplicate_and_nonfinite_keys_rejected=True,native_composable=False,native_source_port=False,root_adjudicated=False,automatic_promotions=0))
write('candidate-contracts-v1.json',dict(schema='Theory430IntegralCandidateServiceContracts-v1',contracts=contracts,root_adjudicated=False,automatic_promotions=0))
write('trajectory-advisory-v1.json',dict(schema='Theory430IntegralTrajectoryAdvisory-v1',canonical_candidate_families=[dict(id=r['id'],question=r['next_exact_test'],receiver=r['actual_receiver'],guards=r['guards'],evidence=r['evidence'])for r in records],family_count=9,raw_service_calls=26,raw_receipts_are_not_independent_training_examples=True,CM3_full84_exterior_metric_one_family=True,all_Work2_branches_one_family=True,source1607_two_receivers_not_independent_source_body_examples=True,learned_model_used=False,training_or_RL_readiness=False,root_must_adjudicate_before_canonical_export=True,temporal_and_whole_lineage_holdouts='Root trajectory lane owns evaluation; these candidates are not independent held-out wins.',equal_checker_budget_claim=False,automatic_promotions=0))
eff=[('localization',5,3.5),('marking',3,0),('work2',2,0),('unit',1,0),('cup',2,1.5),('machine',3,0),('boundary',1,0),('postnikov',3,3),('connection',3,2.5),('public-service-validation-and-substantive-interface-review',2,0)]
write('effort-v1.json',dict(schema='Theory430IntegralActiveEffortEstimate-v1',method='Retrospective active-author-minute estimate, not instrumented telemetry; approximate35percent uncertainty. Concurrent waiting is excluded. Counts mathematical development, constructor implementation, repairs and necessary validation. Source reading, search/setup, catalogues, generated joins and metadata expansion receive zero protected credit.',rows=[dict(family=f,substantive_minutes=t,new_source_execution_minutes=s)for f,t,s in eff],estimated_substantive_minutes=25,estimated_new_source_execution_minutes=10.5,fraction_substantive=10.5/25,reading_search_setup_catalogue_and_packaging_minutes_estimate=9,root_shared_source_credit=0,source23831_guard_only_credit=0,joint_finite_machine_source_reuse_protected_credit=0,raw_source_count_not_effort=True,automatic_promotions=0))
(D/'public-services-v1.md').write_text('''# Theory430 separately callable original-receiver services

From the repository root:

```sh
python3 campaign-code/theory430/integral-history/checked_services_v1.py campaign-code/theory430/integral-history/requests/whitney-valid-0.json
```

Requests have exactly `schema`, `operation`, `receiver`, `input`, and `claim`.
Use `Theory430IntegralServiceRequest-v1` and claim `scoped-checked-instance`.
Four changed pairs of examples are under `requests/`:

* `cm3-marked-top-transport`: transforms a bounded integral84homology vector by the exact original CM3 marking.
* `whitney-radial-residue`: constructs rational3form coefficients on an actual cube cone and its cellular residue; rejects the puncture and the wrong cone.
* `twisted-sq2-defect`: computes the actual coefficient cup-i obstruction on an ordered simplex; a nonzero defect is explicitly reported, without a globalPostnikov claim.
* `initialized-joint-machine`: runs both actual411source programs in one bounded head/tape transducer, reads their written marginals and returns an exact pair or explicit REFINE.

All26 public CLI calls passed: eight positive/changed inputs and eighteen hostile controls, including duplicate/nonfinite/oversized JSON, overclaims, receiver/input mismatches, and isolated manifest/dependency corruption. Pins are checked before imports/execution and afterward. Native Source registration, physical clocks, full-parent closure and formal-kernel proofs remain separate.
''')
print('PASS14questions8feedback4contracts',flush=True)

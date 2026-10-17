"""Freeze the advisory mathematical handoff; no atlas/ledger mutation."""
from pathlib import Path
import json, gzip, hashlib, datetime, os
D=Path(__file__).resolve().parent; R=D.parents[2]
def read(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=os.path.relpath(p,R),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x): (D/n).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
records=read(D/'mathematical-family-records-v1.json')['records']
role=read('campaign-code/theory429/opening-engineering/projection-v1/integral-history-view-v1.json')
prospective=read('campaign-code/theory429/root/prospective-contract-v1.json')
shared=[]
for name in ['carrier-riemann-convention-qualification-v1.md','source-cache-observation-v2.json','polarized-degree-source-output-v1.json','polarized-degree-source-derivation-v1.md']:
 src=R/'campaign-code/theory429/root'/name;dst=D/'peer-snapshots'/('root-'+name)
 dst.write_bytes(src.read_bytes());shared.append(dict(original=pin(src),frozen_consumed_snapshot=pin(dst)))
write('root-shared-qualification-v1.json',dict(schema='Theory429IntegralRootSharedQualification-v1',required_with=pin(D/'peer-consumption-v1.json'),inputs=shared,qualifications=[
 'Stored E uses E(v,Jv)>0; invoke Milne AV with E_M=-E, whose convention is E_M(Jv,v)>0. Printed13-15 are PDF19-21. Prior draft bytes and source digest remain preserved.',
 'Root supplies geometric MHS functoriality and weight strictness for the actual abelian carrier. Our rational translation projector is computed on homology; cohomology uses its dual transpose. Integral Q8-module splitting is a different section.',
 'The new source2610.06518 polarized degree adapter is on the actual original lattice, including kernel components and even-n shear descent. Its Rosati metric is not the Work2 metric and its degree bound produces no C49 Hodge map.'
 ],consumer_test_ordinals=[1,2,3,38,39,42,46,53,54,55,60,61,73],peer_advisory=True,own_execution_credit=0,automatic_promotions=0))
questions=[]
for rec in records:
 questions.append(dict(id=rec['id']+'-successor',question=rec['next_exact_test'],actual_receiver=rec['actual_receiver'],current_result=rec['statement'],guards=rec['guards'],cheapest_falsifier=rec['falsifier'],remaining=rec['remaining_operand'],consumer_test_ordinals=rec['consumer_test_ordinals'],watches=[rec['family_id'],'actual original marking/coefficient/domain producer'],full_parent_closed=False,new_scoped_result_is_input=True,automatic_promotions=0))
cross=[
 ('translation-mhs-comparison','Construct an explicit original cochain and de Rham comparison preserving cup products and the order3 mixed-Hodge extension; distinguish the integral Q8 section from the unique rational translation section.','Original U with root algebraic quaternion carrier and literal compact/puncture homology marking','The denominator3 graph and root MHS uniqueness turn an abstract rational splitting into an explicit integral obstruction.','Do not transfer the module splitting to mixed Hodge structures or silently reverse homology/cohomology variance.',[1,2,3,38,39,42,46,53,60,61,73],['q8','root MHS order3','original de Rham/cup maps']),
 ('cm-higher-target-after-e0','Choose a genuinely different abelian or higher tensor target and construct a proper marked correspondence after the CM versus non-CM E0 H1 obstruction.','Actual projective Q8-compatible original carrier; C49/E0 remains a distinct target','Root applies Fujiki classification to all projective quaternion carriers and computes E0 non-CM; the root degree adapter supplies actual polarized endomorphisms on the source.','Reducing equivariance alone does not evade the CM/non-CM H1 obstruction. Higher-degree tensors or changed complex structure/receiver require new proofs.',[1,2,3,38,39,46,53,60,61,73],['root polarized degree','higher abelian target','geometric compiler']),
 ('probability-chain-higher-multiplicativity','Construct an explicit higher cup homotopy for the rational native probability-chain map and determine which coefficient/metric/positivity constraints can coexist.','Actual original cubical chains with two initialized Markov/DPP histories','The source probability transport gives F-I=dH+Hd and fixes all85 Work2 periods; strict vertex cups and edge positivity fail.','Cohomology-ring identity does not make the chain map a DGA map, integral map or algebraic correspondence.',[1,3,5,7,38,39,54,55,60,61,73],['choice','unit','metric','original cup diagonal']),
 ('joint-source-program-clock','Compile the actual two-register maximal-coupling/dyadic decoder into the admitted initialized411 instruction language, then separately compare its bit cost to the physical clock.','Actual original initialized machines and frozen exact rational joint laws','Two source-machine executions now feed exact retained pairs; refinement tail is at most min(1,(N-1)2^-b), and mean consumed bits is at most ceil(log2(N-1))+2.','Current decoder is a separate arithmetic adapter, not a native combined machine or physical-time identification.',[6,28,36,37,40,44,56,63,66,67,72,75],['choice','analytic rational log/power','T376','EML']),
 ('metric-rounding-polarization','Compare the actual original polarized Rosati norm and the Work2 phase Gram only through a displayed marking/tensor map, using hollow rounding as a controlled finite optimization test.','Separate original Q8 polarized carrier and actual324-dimensional Work2 phase Jacobian','New source31389 rounding is executable on both original finite Gram receivers; root source2610.06518 has explicit degree and even-shear controls on the polarized carrier.','Matching Gram dimensions, determinant identities or norm bounds is not a metric identification or Hodge map.',[1,3,39,42,54,55,60,61],['metric','root polarized degree','Cayley-Menger','object-per-dimension']),
 ('cable-chain-boundary-reference','Compare the exact native history-chain transport with the actual324-edge Schur memory and boundary RN reference through a stated operator/domain map.','Distinct original cubical chains, full cable operator and P2(Q2) boundary','Chain transport fixes periods but has negative edges; peer rejects every signed edge orthant and gives324-edge Galerkin memory; our projective boundary gives quantitative mass escape.','No common positive cone, UCP generator, normal PF state, full resolvent or physical clock follows from these separate producers.',[1,3,6,7,25,28,36,37,54,55,56,58,60,61,66,67,72,75],['boundary','choice','analytic Schur memory','original373 coefficient map'])]
for id,q,receiver,result,guard,cons,watches in cross:
 questions.append(dict(id='t429-integral-'+id,question=q,actual_receiver=receiver,current_result=result,guards=[guard],cheapest_falsifier='A proposed map fails its literal boundary, cup, coefficient, polarization, field/type, domain or initialized-state square.',remaining=q,consumer_test_ordinals=cons,watches=watches,full_parent_closed=False,new_scoped_result_is_input=True,automatic_promotions=0))
write('new-discoveries-v1.json',dict(schema='Theory429IntegralPersistentDiscoveries-v1',questions=questions,complete_inherited_scope_preserved=True,local_completion_does_not_close_parent=True,automatic_promotions=0))
search=read(D/'search-execution-v1.json')['rows'];mapping={'phase':'work2','regular':'q8','rounding':'metric','coherence':'unit','homotopy':'postnikov','building':'boundary','history':'choice','connection':'thin'};rr={r['family_id']:r for r in records}
proposals={
 'phase':'Continue exact active-set branches while certifying every primary integer sector and every secondary gap.',
 'regular':'Use the actual free residue orbits as integral regular modules; retain orbit representatives rather than rationally averaging choices.',
 'rounding':'Apply source31389 hollow quadratic rounding only after actual positive-Gram normalization; use rigorous interval signs.',
 'coherence':'Construct integral unit contractions and higher comparison fillers on strand25; do not import the source field conclusion over Z.',
 'homotopy':'Use the wedge-to-product relative group to classify all native pi5, with finite support and actual affine/deck signs.',
 'building':'Compute the full projective-boundary Radon-Nikodym cocycle and mass escape before proposing an operator/PF correspondence.',
 'history':'Rebuild source30700 probability-chain transport on the actual initialized joint laws and cubical boundaries, then test cups and positivity.',
 'connection':'Use the actual central gauge stabilizer and induced connection to reduce the retained orbit rank.'}
feedback=[]
for row in search:
 rec=rr[mapping[row['id']]]
 feedback.append(dict(question=row['question'],search_receipt=row,proposal=proposals[row['id']],probe_evidence=rec['evidence'],feedback=rec['statement'],remaining_guard=rec['guards'],successor_question=rec['next_exact_test'],temporal_statement='Questions and actual retrieval were frozen before implementations; this joined feedback is retrospective.',authority='advisory receiver-local written mathematics and exact/interval probes; no search promotion',automatic_promotions=0))
write('search-feedback-v1.json',dict(schema='Theory429IntegralQuestionProposalProbeFeedback-v1',prospective=pin(D/'search-freeze-v1.json'),rows=feedback,new_corpus_mechanisms_executed=['2609.31389','2609.30700'],retrieval_calls=16,all_returncodes_zero=all(x['returncode']==0 for x in search),corpus_mirror_read_only=True,automatic_promotions=0))
addenda=[
 ('novelty-and-essential-contributions','Original integral Q8 sections and literal denominator3 translation graph, native probability-chain transport and complete pi5 action are receiver-specific constructions using classical tools. Root applies an existing Fujiki classification. No literature novelty or Hodge theorem is asserted; essential contribution requires the actual geometric marked comparison.'),
 ('effective-domain-and-bounds','Ten certified original Work2 chambers stop at the next missing-sector dual; the finite bit decoder and source Gram rounding have explicit bounds. Existing octic existence/equation work remains completed at its stated scope, with original marking and effective-domain questions retained.'),
 ('actual-original-line-marking-comparison','Actual original homology84 and H1rank4 remain distinct. Integral Q8 splitting, rational MHS graph and pi5 coefficients are explicit. Root E0 non-CM obstruction forces a genuinely changed target or higher tensor route; a proper marked correspondence is still required.'),
 ('same-nonzero-object-deformation','Our rank8 induced curved connection is an actual different bundle. It does not provide global Cech/Atiyah semiregularity or all deformations of the same nonzero conductor object.'),
 ('mandatory-runtime-addendum','All16 current qualified428/corpus retrievals executed successfully before constructors. Four strict separately callable Sage services have24 changed/hostile CLI checks. Root owns public registration/runtime integration; no native Source composition or promotion is inferred.')]
write('mandatory-addenda-pass-v1.json',dict(schema='Theory429IntegralMandatoryAddendaPass-v1',root_addenda=prospective['mandatory_addenda'],rows=[dict(requirement=k,pass_result=v,pending=True)for k,v in addenda],assigned_original_discussion_consumers=0,all_original_discussion_consumers_remain_in_complete_scope=True,automatic_promotions=0))
write('trajectory-advisory-v1.json',dict(schema='Theory429IntegralTrajectoryAdvisory-v1',canonical_families=[dict(id=r['id'],question=r['next_exact_test'],receiver=r['actual_receiver'],guards=r['guards'],evidence=r['evidence'],native_composition=False,authority='advisory until root adjudication')for r in records],family_count=8,raw_service_calls=24,raw_receipts_are_not_independent_training_examples=True,all_ten_Work2_chambers_are_one_family=True,root_shared_MHS_and_Q8_are_one_family=True,learned_model_used=False,training_or_RL_readiness=False,root_must_adjudicate_before_canonical_export=True,temporal_and_whole_lineage_holdouts='Root trajectory lane evaluates the campaign; these prepared families are candidates, not independent held-out wins.',equal_checker_budget_claim=False,automatic_promotions=0))
effort=[('unit',9,7),('work2',12,0),('q8',11,8),('metric',8,7),('choice',11,9),('boundary',5,0),('postnikov',5,4),('thin',6,5),('public-service-engineering-and-validation',5,2),('substantive-interface-adjudication',4,0)]
write('effort-v1.json',dict(schema='Theory429IntegralAuthorEffortEstimate-v1',method='Retrospective active-author-minute estimates, not instrumented telemetry; uncertainty approximately35percent. Includes mathematical development, implementation, repairs and necessary validation. Concurrent runtime is not summed twice. Reading, administration, source catalogue work, generated joins and unchanged replay receive zero protected credit.',rows=[dict(family=f,substantive_minutes=t,new_source_execution_minutes=s)for f,t,s in effort],estimated_substantive_minutes=76,estimated_new_source_execution_minutes=42,estimated_reading_setup_search_administration_minutes=9,additional_independent_review_reserve_minutes=8,fraction_substantive=42/76,fraction_including_overhead_and_review_reserve=42/93,reference_expansion_credit=0,raw_source_count_not_effort=True,root_shared_source_credit=0,automatic_promotions=0))
specs=[('q8','q8-integral-section','original-H3-84-affine-Q8','q8'),('boundary','actual-boundary-density','original-P2-Q2-boundary','boundary'),('history','retained-history-pair-prefix','initialized411-two-history-couplings','choice'),('pi5','original-pi5-action','original-U-universal-cover-pi5','postnikov')]
contracts=[]
for short,op,receiver,fam in specs:
 contracts.append(dict(id='t429-integral-'+op+'-checked-v1',implementation=pin(D/'checked_services_v1.py'),input_schema='Theory429IntegralServiceRequest-v1',output_schema='Theory429IntegralServiceResponse-v1',positive=pin(D/'requests'/(short+'-valid.json')),changed=pin(D/'requests'/(short+'-changed.json')),evidence=[pin(D/'public-service-checks-v1.json'),pin(D/'derivations-v1.md')],dependency_manifest=pin(D/'service-pins-v1.json'),receiver=receiver,operation=op,record_ids=[rr[fam]['id']],guards=rr[fam]['guards'],environment='sage-python',invocation=['bash','campaign-code/theory361/run-python.sh',str((D/'checked_services_v1.py').relative_to(R)),'{input}'],launcher=pin('campaign-code/theory361/run-python.sh'),max_input_bytes=16384,timeout_seconds=120,duplicate_and_nonfinite_keys_rejected=True,native_composable=False,native_source_port=False,root_adjudicated=False,automatic_promotions=0))
write('candidate-contracts-v1.json',dict(schema='Theory429IntegralCandidateServiceContracts-v1',contracts=contracts,root_adjudicated=False,automatic_promotions=0))
(D/'public-services-v1.md').write_text('''# Theory429 integral/history standalone services

Run the common guarded dispatcher with a JSON request path:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory429/integral-history/checked_services_v1.py campaign-code/theory429/integral-history/requests/q8-valid.json
```

The request contains exactly schema, receiver, operation, input and claim.
Use schema `Theory429IntegralServiceRequest-v1` and claim
`scoped-checked-instance`. The four operation-specific changed examples and
receiver/claim/input hostile controls are under `requests/`.

* `q8-integral-section`: ten retained orbit choices, each an integer0..7;
  returns the literal integral80-by4 section and checks all eight squares.
* `actual-boundary-density`: bounded actual g/h/l word and projective point;
  computes the Q2 Radon-Nikodym value, not an original373/PF clock.
* `retained-history-pair-prefix`: case0 or1 and at most64 fair bits; uses the
  frozen laws produced by actual initialized411 executions, returning either
  an exact retained pair or REFINE. It does not rerun the source machine.
* `original-pi5-action`: an actual Q8 element and finite torsion/mixed-pair
  support; computes the affine/deck action with exterior signs. The global
  twisted k5 cocycle is a separate obligation.

All24 CLI controls passed, including changed inputs, receiver and theorem
claims, duplicate/nonfinite/oversized JSON and isolated dependency corruption.
The dispatcher verifies pinned dependencies before and after execution.
These are separately callable checkers awaiting root registration and review;
they are neither native Source composition nor formally checked proofs.
''')
print('Prepared14persistentquestions8searchfeedback4contracts; next run validate_and_seal_v1.py')

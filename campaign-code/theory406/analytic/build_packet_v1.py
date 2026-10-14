"""Bind actual new mathematical packets to all inherited exact questions."""
from pathlib import Path
import json,gzip,hashlib,datetime,collections
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p
    return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(name,value):
    p=D/name;b=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def ref(manifest,pointer):return {'manifest':manifest,'json_pointer':pointer,'full_record_preserved':True}
p=read('campaign-code/theory406/continuity-prep/analytic-portfolio-v1.json');inp=p['complete_inputs'];T={t['ordinal']:t for t in p['tests']}
F={
'AF':('af-repair-output-v1.json','An explicit cyclic colour permutation repairs the full conditional-expectation square on the actual three stored AF transitions; all13,104 rank identities and every old matrix coordinate pass. The same construction applies under the displayed triple-profile hypotheses.','Actual Theory403 stage algebras and multiplicities, with an explicitly changed embedding permutation.','Verify the same cyclic profile at all further stages or its symbolic construction; original Gamma/PB clock, source action hypotheses and native recorder adapter remain.'),
'entropy':('entropy-initial-output-v1.json','For the actual binary finite-entropy state outside every Lp,p>1, initial production is finite exactly when sum(beta_(N+1)-beta_N)/N is finite. Its exact Jeffreys tail is asymptotic to2log2/N, and the initial right derivative allows -infinity.','Actual binary cylinder density and its prescribed nondecreasing rates.','Evaluate the actual rate sequence through the criterion; noncommutative moving support and infinite nonnested PF derivative bounds remain.'),
'PF':('pf-nonnested-output-v1.json','Two exact nonnested conditional generators preserve the actual source Doob state; their commutators are nonzero and rank-one support leaks. The original L81 still fails this source-state stationarity test.','Actual Q(sqrt1609) Doob state on the40/41 split; explicitly changed weighted expectation generators.','The changed generator is not original L81; supply the original infinite PF operator, domain and reference-compatible state/core map.'),
'CIR':('cir-conditioned-output-v1.json','The actual lower-exit conditioned CIR has generator dzz-2/(B-z)dz and a same-path reflected-coordinate BES3 realization. Exact physical-duration and inverse-radius means solve their Poisson equations with the correct entrance boundary.','Original b0,A3/2 stopped CIR with0<a<z<B, conditioned on lower exit.','Compile the existing transformed initialized event and retained history into original instructions; compare the original stochastic force/generator and physical clock. An instantaneous deterministic smooth-flow pushforward is excluded.'),
'Thorin':('thorin-identification-output-v1.json','The full noiseless Thorin law identifies every positive alpha,b,k,r through its explicit rate density and differential invariants. The original k1,r2 whole-law Mellin strip is exactly1-alpha<Re(s)<3/2, with actual Mellin integrals.','Original positive Thorin family alpha E log(1+bc/Y^r), Y Gamma(k,1), including the time-five k1,r2 receiver.','Stable noisy or finite-observer all-parameter identification, full Fisher/RKHS equality, native physical readout and finite Gamma-product/Fox-H representation remain.'),
'state':('diffusion-obstruction-output-v1.json','The actual smooth Fejer/Rosenblatt map cannot intertwine original sparse L81 with any local scalar diffusion, including variable coefficients and drift: absent and present edges force contradictory carré-du-champ coefficients at the same grid node.','Actual original smooth geometry encoding and actual81-state L81.','Construct a genuinely different encoding or controlled nonlocal approximation with original reference, domain and clock; this no-intertwiner result is scoped to the fixed Fejer map.'),
'rotation':('npt-rotation-output-v1.json','Six of twelve changed general orthogonal block rotations strictly improve the actual completed403 NPT quotient. All12 preserve positivity and pass fresh NPT checks; constant original L81 spatial fields have zero spatial cost.','Actual54-state pinching/reset center, fixed q2/5 lambda17/10 reference, tensor original81-state L81.','Global/all-direction optimum, further population directions and an original smooth angular-generator comparison remain; the old phase-family rigidity is unchanged.'),
'Witt':('witt-defect-output-v1.json','Ordinary Witt on the actual semiperfect root colimit has nonzero3-torsion[e0^4], so derived reduction retains H1. Independently L_Rinfty/F3=Rinfty[1], supplying an actual quasiregular-semiperfect coefficient producer for the source derived-de-Rham route.','Actual root tower R_h=F3[e_h]/e_h^(10*3^h), its semiperfect colimit and perfect inverse limit.','Construct the actual PD envelope/Nygaard divided maps, original Galois action and K_n differentials, and solid completed-tensor comparison; ordinary Witt division by3 is nonunique.'),
'spin':('moving-spin-core-output-v1.json','Actual Heisenberg dilation covers preserve the moving-volume half-derivative correction and Dirac connection shift on an explicit changed positive metric family; smooth spinors form a common core on compact time ranges.','Actual compact Heisenberg spin cover with metrics a=1+t,c=1+2t and their simultaneous pullbacks.','The original prescribed force/pressure solution and E81/PB state/core map remain; no scalar/Dirac or full-cover/base isospectrality is inferred.'),
'period':('period-detail-output-v1.json','Eight changed actual symmetric geometric period enclosures become narrower using certified second-derivative midpoint details, with derivative calls and wall time separately counted.','Actual symmetric rank-two C_a integrands at changed z2/7,4/5.','No equal-operation comparison or original marking follows; octic and fully ordered cycle adapters remain.'),
'original_period':('original-period-detail-output-v1.json','Thirty-two certified integrals evaluate the literal original tau0 polynomial x(x-1)...(x-4), alpha=-1/3. The four adjacent-interval period rows have exact nonzero rank by a positive Vandermonde integral. All jet costs and branch phases are retained.','Literal original rank-four Pham endpoint integrands, separate from the rank-two C_a family.','Apply root existing C/kernel/divisor marking and all deck/Beta factors; moving-root and new b1/b3 character branches, and the octic adapter remain separate.')}
M={8:['CIR','Thorin'],9:['rotation','state'],10:['AF','spin','state'],11:['CIR'],12:['spin','CIR'],13:['Thorin'],14:['Thorin','CIR'],26:['Witt'],27:['Witt'],30:['CIR','state','PF'],34:['AF','entropy','PF','state'],35:['entropy','PF'],41:['Thorin'],45:['rotation','entropy','PF','state'],49:['Thorin','CIR'],52:['original_period','period','state','CIR'],59:['spin'],62:['AF','state','PF'],64:['AF','spin','Thorin'],65:['CIR','state','PF'],70:['PF','state'],71:['AF','CIR'],74:['AF'],84:['original_period','period'],85:['original_period','period']}
records=[]
for n,t in T.items():
    fs=M[n];statement=' '.join(F[f][1]for f in fs);remaining=' '.join(F[f][3]for f in fs)
    records.append({'id':t['id'],'ordinal':n,'title':F[fs[0]][1].split('.')[0],
        'actual_receiver':' '.join(F[f][2]for f in fs),'statement':statement,'construction':statement,
        'changed_receiver_local_result':statement,'remaining':remaining,'remaining_operand':remaining,'new_remaining_operand':remaining,
        'applicability':remaining,'guards':[F[f][3]for f in fs]+['No whole parent closure, native composition or new formal verification is inferred.','All original literal predicates and current qualification references are retained.'],
        'evidence':[pin(D/F[f][0])for f in fs]+[pin(D/'primary-proofs-v1.md')],
        'evidence_paths':[str((D/F[f][0]).relative_to(ROOT))for f in fs]+[str((D/'primary-proofs-v1.md').relative_to(ROOT))],
        'authority':{'written_derivation':True,'exact_or_interval_computation':True,'native_composable':False,'Lean':False},
        'full_test_ref':t['full_test'],'full_original_guards_ref':t['full_inherited_question_and_guards_ref'],
        'frozen_next_exact_test':t['next_exact_test'],'next_exact_test':remaining,
        'automatic_promotions':0,'full_parent_closed':False,'semantic_family_ids':fs,
        'missing_registered_producer':{'registered_commitment_ids':t['missing_registered_producer']['registered_commitment_ids'],'exact_required_input':remaining},
        'changed_inputs':fs,'source_action_ordinals':[]})
R={r['ordinal']:r for r in records}
put('per-test-results-v1.json',{'schema':'Theory406AnalyticPerTest-v1','rows':records,'automatic_promotions':0})
put('proposed-records-v1.json',{'schema':'Theory406AnalyticProposedRecords-v1','records':records,'automatic_promotions':0,'root_adjudication_required':True})

family_adapters={
'normal-CP-state-and-core':('AF','A repaired full conditional square is available only for the new cyclic AF embedding. The original smooth Fejer encoding is independently excluded for every local diffusion by its zero-edge/positive-edge contradiction.'),
'original-Thorin-law-and-Stein':('Thorin','The actual law now has a globally injective full-parameter map and an exact Mellin strip. A requested finite native readout, Fisher metric or finite Gamma-product representation is stronger and remains a named producer.'),
'geometric-metric-and-closed-domain':('state','The fixed smooth geometric state map fails the actual local principal-symbol test, irrespective of drift or variable metric. A different domain-preserving map must be supplied for this original predicate.'),
'original-entropy-and-support':('entropy','The actual outside-all-Lp state now has an iff initial-production criterion. Nonnested actual PF examples retain support leakage and a changed generator, so moving/noncommutative support cannot be silently compressed.'),
'prescribed-force-and-whole-box':('CIR','The actual conditioned physical generator and its entrance boundary are now explicit; its nonzero carré du champ rejects an instantaneous deterministic-force pushforward. The requested original force/whole-box map still needs its own data.'),
'contact-Ricci-spectral-and-Gamma':('spin','The actual cover common-core and moving-density correction hold for a declared positive metric family. The requested original forced solution and Gamma clock are not identified by this family.'),
'full-jet-density-connection-and-object':('state','The strengthened local-diffusion contradiction uses the exact second jet at Fejer grid points. Probability Jacobians and scalar normalizers do not supply the requested full original jet/metric connection square.'),
'EML-Fold-operation-and-raw-branch':('CIR','The same-path CIR construction supplies no signed Fold instruction: the original retained branch and event remain required, and a deterministic instantaneous map fails its quadratic-variation test.'),
'moment-brane-and-Floer':('original_period','The new actual rank-four endpoint periods retain phases and prove rank by ordered Vandermonde integration. They supply no brane/Floer operation or moment correspondence; the exact requested operation remains registered.'),
'native-cellular-higher-and-coefficient-variance':('AF','The repaired AF map is an algebra embedding with an exact expectation square, not a signed cellular or higher-categorical functor. Its changed permutation cannot supply an absent attaching-word/coefficient map.'),
'finite-moment-retained-degree7-law-choice':('Thorin','The original law has positive moment cutoff1/2, so raw degree-seven moments are infinite on k1,r2 even though bounded damped observers are valid. A retained degree-seven receiver needs different bounded data or a separately proved law adapter.'),
'complete-conditional-Gross-and-Gamma-modified-entropy':('entropy','The initial Jeffreys criterion and finite actual PF identities do not identify Gross with modified entropy or prove complete amplification. Those exact source hypotheses remain required.'),
'Work2-full-metric-and-sector':('state','The sparse actual L81 provides an exact local-diffusion obstruction for the supplied encoding; neither full metric sector equality nor an arbitrary alternate encoding is decided.'),
'initialized-recorder-and-retained-history':('CIR','A correct same-path conditioned generator and two-clock means are available, but original event/retained-label semantics and instruction compilation remain mandatory. The external Brownian realization is explicitly separate.'),
'discussion-t403-discussion-haar-geometric-period-adapter':('original_period','The actual original endpoint integrands now have certified second-derivative details and all costs. Applying the fixed root marking, new characters and octic adapter requires the retained exact deck/Beta conventions.'),
'discussion-t403-discussion-certified-geometric-periods':('original_period','Both the original rank-four endpoint and distinct rank-two family have direct certified integrals; an analytic enclosure is not an algebraic cycle identifier.'),
'AS-Witt-and-prismatic-coefficients':('Witt','The actual semiperfect root colimit is quasiregular, but ordinary Witt has an explicit nonzero derived-reduction H1 and nonunique division by3. Original Galois/solid complex maps must preserve this defect.'),
'fermat-integral-SNC-target':('original_period','The actual original polynomial endpoint integral has rank four, but its complex branch basis is not an integral SNC/Galois comparison. Root C/kernel/divisor data must enter through an explicit ordered map.'),
'C5-symmetric-powers-Abel-Jacobi-native-adapter':('original_period','A new original period rank proof does not create the missing symmetric-power/Abel-Jacobi native operation or an integral cycle correspondence.'),
'affine-marks-and-native-comparison':('AF','The cyclic AF permutation preserves the stated multiplicities and expectation, but gives no affine root-labelled chain or arithmetic mark comparison.'),
'native-deck-equivariant-integral-selector-and-retained-average':('spin','Fiber transfer remains normalized and valid on possibly nonnormal covers. No deck-group average or integral equivariant selector is inferred from it.'),
'building-group-and-arithmetic-action':('Witt','The compatible C2 sign symmetry is explicit and commutes with F,V; it is not the requested building arithmetic/Galois action.'),
'degeneration-and-filtered-strictness':('Witt','The actual coefficient colimit supplies L=A[1] while ordinary Witt reduction has H1. Any degeneration/strictness comparison must retain these derived degrees and its actual transition maps.')}
bindings=read(inp['complete_literal_binding_handoff']['path'])['rows'];routing=read(inp['complete_literal_routing']['path'])['rows'];lrows=[]
for idx in p['owned_literal_binding_row_indices']:
    b=bindings[idx];route=routing[idx];families=route['family_ids'];assert all(f in family_adapters for f in families)
    ns=[n for n in route['current_changed_producer_test_ordinals']if n in R]
    adapters=[{'family_id':f,'new_mathematical_family':family_adapters[f][0],'receiver_local_argument':family_adapters[f][1],
               'evidence':pin(D/F[family_adapters[f][0]][0])}for f in families]
    lrows.append({'inherited_exact_binding':ref(inp['complete_literal_binding_handoff'],f'/rows/{idx}'),
        'exact_routing_ref':ref(inp['complete_literal_routing'],f'/rows/{idx}'),'binding_index':b['binding_index'],'current_array_index':idx,
        'commitment_id':b['commitment_id'],'facet_id':b['facet_id'],'all_context_indices':b['all_context_indices'],
        'original_question':b['original_question'],'original_completion_test':b['original_completion_test'],
        'original_parent_question':b['original_parent_question'],'original_parent_completion_test':b['original_parent_completion_test'],
        'registered_required_producer':b['registered_required_producer'],'current_analytic_test_ordinals':ns,
        'new_receiver_local_attempts':adapters,'receiver_local_argument':' '.join(a['receiver_local_argument']for a in adapters),
        'current_changed_results':[{'test':n,'result':R[n]['statement'],'remaining_operand':R[n]['remaining_operand']}for n in ns],
        'exact_remaining_literal_clauses':b['original_completion_test'],'whole_binding_closed':False,'literal_closed':False,
        'original_literal_guard_executed':False,'independent_experiment_credit':0,'automatic_promotions':0})
put('literal-results-v1.json.gz',{'schema':'Theory406AnalyticLiteralFeedback-v1','rows':lrows,'automatic_promotions':0,'whole_parent_closures':0,
    'credit_boundary':'Receiver-local passes share eleven mathematical families;940 bindings are not940 experiments and a compound literal predicate is not automatically executed or closed.'})

specific={
'3':'The exact second-jet local-diffusion obstruction separates the new geometric state map from a full marked metric/third-jet chart; a probability Jacobian is not that chart.',
'4':'Actual BKM/divided-difference calculus is implemented in12 general-unitary NPT tests, with6 strict full-quotient improvements and fresh positivity/NPT checks.',
'5':'The repaired AF expectation square is fully matrix-valued on each stored stage. It changes the embedding and supplies no complete angular-generator equivalence or endpoint kernel identification.',
'6':'The new obstruction excludes all local diffusion coefficients for the fixed finite Fejer map; an original infinite spectral/resolvent core and numerical sector constants remain mandatory.',
'7':'The conditioned CIR entrance boundary and moving Heisenberg common core are explicit but distinct. No gap-separated Robin branch or contact-domain identification is inferred.',
'12':'The new AF permutation is not an adjacent PGL3 lattice or coefficient chamber map; the exact arithmetic building receiver remains a separate producer.',
'13':'The actual root colimit now has L=A[1], hence is quasiregular semiperfect. Ordinary Witt nevertheless has3-torsion and derived-reduction H1; source perfect/DVR minor arguments cannot discard it.',
'14':'Actual same-path CIR has nonzero carré du champ, while a deterministic prescribed flow has zero. Source ALE transposition still requires the original force and boundary data.',
'16':'Correct conditioned generator and entrance domain are available, but no original seven-rule inverse-CDF/native retained-history compilation is supplied.',
'17':'The actual transformed initialization remains a distinct input; same-path BES3 realization neither erases its retained labels nor supplies the requested graph-to-history conditional law map.',
'22':'The original source cube, geometric density and Beta-product event remain distinct. The local-diffusion obstruction now rejects dynamic identification through the supplied smooth map, despite its prior measurable state correctness.',
'23':'Questions were frozen before constructors. Exact AF/source probes and the bounded current corpus feedback searches do not themselves promote claims. Runtime equal-checker policy evaluation remains root-owned.',
'28':'Actual full-law Mellin integrals now have exact strip1-alpha<Re(s)<3/2. First moments remain infinite for original k1,r2; damped same-copy covariance is not replaced by independent-copy covariance.',
'29':'The full positive(alpha,b,k,r) family is globally identifiable from the noiseless law by explicit Thorin-density invariants. Finite/noisy identification and Fisher/RKHS metric equality remain separate.',
'30':'The repaired AF expectation preserves an algebra/refinement square but is not the required signed free-face original-word pushforward; that missing chain map remains registered.',
'33':'The CIR same-path reconstruction preserves conditional stopping semantics but does not supply whole route-tube/native-history coverage; this remains the same source17 family.',
'34':'Neither an expectation permutation nor a Brownian realization is a signed cubical-to-globular functor. The exact native word-order and zero-lift controls remain required.',
'38':'The actual cover now intertwines the moving-volume correction on a changed positive metric family with a uniform common core; full-cover extra modes and source curvature/collapse hypotheses remain.',
'39':'The original outside-all-Lp state has a sharp initial-production iff criterion. The exact nonnested PF examples show why a termwise commuting or moving-support compression proof cannot be transplanted.',
'40':'Actual simultaneous metric pullback preserves the Dirac shift and time correction. The scalar AF restriction is repaired only after an explicit embedding change; scalar/matrix Hilbert multiplicities remain distinct.',
'44':'The newly supplied physical SDE is an external stochastic realization. It is not a native tag-simulating seven-rule program or an implementation of the old monotone-zero-sweep machine.',
'45':'The original geometric Fejer map now fails a stronger all-local-diffusion test at exact grid zeros; a controlled infinite/nonlocal alternative is needed.',
'pearson-bellissard-0802.1336v2':'Cyclic child assignment supplies a repaired scalar/full-AF expectation bridge under explicit triple-profile hypotheses. Original PB/Gamma rate normalization is an additional comparison, not produced by the permutation.',
'carry-2609.19299v1':'The current same-path clock construction cannot erase retained carry labels or assert independence of raw geometric digits; actual source/state address maps remain required.',
'riesz-2609.24458v1':'The repaired AF conditional map is exact on its changed embedding. The geometric map still fails the source isometry/retraction requirement and now any local diffusion intertwining.',
'nilmanifold-2609.40042v1':'Moving normalized pullback and fiber transfer have the same half-volume correction; the explicit positive family does not supply the original forced strip solution.',
'pseudo-riemannian-2609.17183v1':'Positive metric uniform ellipticity supports the new common-core claim. Timelike-centre formulas do not satisfy those positivity hypotheses.',
'qprocess-2609.22499v1':'Two weighted generators are built over the exact actual Doob state; original L81 is explicitly rejected by stationarity. Endpoint/QSD/bulk states are not conflated.',
'chambers-2010-relative-gauge':'The new cyclic permutation genuinely fixes the full expectation square, but original graph/metric/cup/native recorder compatibility is still an additional map.',
'complex-heat-math0609429':'A local principal-symbol obstruction now blocks the supplied finite encoding before a complex-time estimate is relevant. No numerical weak-star sector constant is inferred from finite spectra.',
'holomorphic-subordination-1408.1417':'The repaired AF restriction permits functional-calculus comparison for identical supplied rates. It does not supply the original holomorphic angle or geometric common-core map.',
'cantor-af-2610.01460':'The actual triple multiplicities and cyclic child profiles admit a new exact full conditional square; free/minimal/amenable source action hypotheses remain unproved for this receiver.',
'oai290-modular-spectral-localization':'Actual PF weighted expectations are nonnested and preserve their own reference; modular/full-matrix and original L81 comparisons remain distinct.',
'insertion-tower-2609.36089v1':'The root colimit is now quasiregular semiperfect, while ordinary Witt reduction has explicit H1. A Roos/topology comparison cannot replace the original solid K_n differential.',
'oai-conditional-coordinate-memory-2026-09-26':'The compression defect P A(1-P)A P explains retained generator memory. Its vanishing follows from the new repaired square in the guarded AF setting, not from arbitrary coarse-state equality.',
'gardella-tracial-amenability-2024':'Repairing a trace expectation does not make an invariant-state F2 action amenable. The source action obstruction is unaffected and is explicitly retained.',
'puchta-2002-fabry-gap':'New AF embedding invariance is not a new gap-series spectrum. A natural-boundary claim still requires exact support/radius/remainder data for its declared rate sequence.',
'james-roynette-yor-0708.3932v2':'A genuine whole-law Mellin strip and actual same-path conditioned clock are now available; neither is a native finite sampler or a finite Gamma-product Fox-H representation.',
'yao-2609.17303v1-free-group-lsi':'The sharp scalar initial-production criterion and finite PF identities do not imply a complete Gross LSI on the required free-group tensor receiver; that source hypothesis remains.',
'dlmf-euler-hypergeometric-2026-10-14':'Actual rank-two derivative details and separate original rank-four endpoint integrals both have certified costs. Euler-function resemblance does not identify their markings.',
'ammann-baer-math9801091':'The actual Dirac shift becomes-c/(4a²), preserved by simultaneous dilation pullback. Its time-dependent density correction and common H1 core are proved without replacing full heat by scalar heat.',
'pichon-pharabod-2401.05131v2':'Actual original endpoint integrals and ordered Vandermonde rank are newly computed. Root C/kernel/divisor data still need the source-specific ordered geometric-cycle comparison.'}
source_rows=read(inp['complete_source_consumer_probes']['path'])['rows'];follow=read(inp['complete_source_followups']['path']);srows=[]
for idx in p['source_consumer_row_indices']:
    s=source_rows[idx];n=s['consumer_test_ordinal'];sid=str(s['source_id']);assert sid in specific
    pointer=f'/source_actions/{sid}'if s['source_kind']=='literal'else next(f'/additional_source_followups/{i}'for i,x in enumerate(follow['additional_source_followups'])if x['id']==s['source_id'])
    sf=follow['source_actions'][int(sid)]if s['source_kind']=='literal'else follow['additional_source_followups'][int(pointer.rsplit('/',1)[1])]
    srows.append({'source_consumer_row_index':idx,'inherited_source_consumer':ref(inp['complete_source_consumer_probes'],f'/rows/{idx}'),
        'source_id':s['source_id'],'source_kind':s['source_kind'],'consumer_test_ordinal':n,
        'exact_source_question_ref':ref(inp['complete_source_followups'],pointer),'exact_source_next_application':sf['next_source_application'],
        'source_hypothesis_probe':specific[sid],'new_consumer_result':R[n]['statement'],'evidence':R[n]['evidence'],
        'evidence_paths':R[n]['evidence_paths'],'exact_new_remaining_operand':R[n]['remaining_operand'],
        'original_source_predicate_closed':False,'source_role':'mechanism execution only where the explicit proof binds it; otherwise source-hypothesis investigation/adjacent receiver result',
        'independent_experiment_credit':0,'automatic_promotions':0})
put('source-action-results-v1.json',{'schema':'Theory406AnalyticSourceFeedback-v1','consumer_pairs':srows,'rows':srows,'consumer_pair_count':len(srows),
    'source_actions':[{'source_id':k,'source_hypothesis_probe':v}for k,v in specific.items()],'automatic_promotions':0})
disc=read(inp['complete_discovery_handoff']['path'])['questions'];drows=[]
for idx,n in p['discovery_question_index_and_consumer_ordinal']:
    q=disc[idx];r=R[n]
    drows.append({'inherited_discovery':ref(inp['complete_discovery_handoff'],f'/questions/{idx}'),'discovery_question_index':idx,'discovery_id':q['id'],
        'consumer_test_ordinal':n,'exact_consumer_question':q['declared_primary_next_questions_by_consumer'][str(n)],
        'new_receiver_local_result':r['statement'],'evidence':r['evidence'],'current_remaining_operand':r['remaining_operand'],
        'remaining_exact_consumer_question':q['declared_primary_next_questions_by_consumer'][str(n)],
        'receiver_local_probe':'The current consumer is evaluated using '+', '.join(r['semantic_family_ids'])+'. The exact discovered predicate stays bound to its original receiver; the new result supplies only the displayed operands and preserves the stated obstruction/residual.',
        'original_question_closed':False,'independent_experiment_credit':0,'automatic_promotions':0})
put('discovery-consumer-results-v1.json.gz',{'schema':'Theory406AnalyticDiscoveryConsumers-v1','rows':drows,'automatic_promotions':0})
new=[('cyclic-AF-full-tower',[10,34,62,64,71,74],'Extend the checked cyclic expectation repair through the symbolic infinite stage formula and compare original rates/action/native recorder.','AF'),
('initial-production-sharp-domain',[34,35,45],'Evaluate the sharp tail criterion on the actual Gamma rate formula and construct infinite nonnested PF production bounds.','entropy'),
('actual-CIR-radial-native-map',[8,11,12,30,65],'Compile the same-path radial conditioned process with the original initialized instruction/history source, preserving entrance domain and both clocks.','CIR'),
('full-law-identifiability-stability',[8,13,14,41,49],'Turn global full-law parameter injectivity into a quantitative finite/noisy observation theorem or prove a bounded information obstruction.','Thorin'),
('Fejer-local-diffusion-alternative',[9,10,30,34,45,52,62,65,70],'Construct a different state encoding or controlled nonlocal generator approximation after the fixed Fejer map is excluded for every local diffusion.','state'),
('NPT-general-rotation-optimum',[9,45],'Optimize the simultaneous general rotations and population directions beyond the new six strict improvements while retaining NPT and the full original quotient.','rotation'),
('quasiregular-root-PD-Nygaard',[26,27],'Use actual L_Rinfty=Rinfty[1] to construct PD/derived-de-Rham and Nygaard maps, retaining ordinary Witt3-torsion and original solid/Galois comparisons.','Witt'),
('moving-spin-original-force',[10,12,59,64],'Bind the moving positive Heisenberg common core to the original force/pressure and E81/PB operator data.','spin'),
('original-endpoint-details-marking',[52,84,85],'Compose the new actual rank-four endpoint integrals with root C/kernel/divisor marking, then extend branchwise derivative bounds to the moving path and b1/b3 characters.','original_period')]
put('new-discovery-questions-v1.json',{'schema':'Theory406AnalyticNewQuestions-v1','questions':[{'id':'t406-analytic-'+id,'consumer_test_ordinals':ns,'question':q,'evidence':pin(D/F[f][0]),'status':'pending','whole_parent_closed':False}for id,ns,q,f in new],'automatic_promotions':0})
eff=[('actual AF permutation repair and callable guard checker',10,0),('sharp original entropy tail and criterion',9,5),('actual nonnested PF construction and support control',7,4),('actual conditioned CIR radial generator and two clocks',7,3),('Thorin uniqueness execution and Mellin construction',9,7),('fixed smooth map local-diffusion obstruction',6,3),('actual NPT general-unitary improvements',10,7),('actual ordinary Witt and quasiregular cotangent adapter',10,6),('moving spin metric/core comparison',5,2),('actual rank-two and original rank-four period details',12,8)]
put('effort-v1.json',{'schema':'Theory406AnalyticEffort-v1','unit':'Retrospective bounded substantive derivation/implementation units, estimated; not wall-clock telemetry',
    'denominator':sum(x[1]for x in eff),'paper_to_execution_numerator':sum(x[2]for x in eff),'paper_to_execution_fraction':sum(x[2]for x in eff)/sum(x[1]for x in eff),
    'rows':[{'work':a,'substantive_units':b,'paper_execution_units':c}for a,b,c in eff],
    'excluded':['administration','source reading alone','generated coverage rows','inherited reconstruction needed only as input','unchanged replay','root/peer credit'],
    'native_composable_constructors':0,'separately_callable_candidates':1,'automatic_promotions':0})
put('query-feedback-v1.json',{'schema':'Theory406AnalyticProspectiveFeedback-v1','prospective':pin(D/'prospective-freeze-v1.json'),
    'initial_searches':'The exact frozen questions directed source-window inspections and rg searches before selecting each new constructor. Source pins preserve exact versions and anchors.',
    'feedback_searches':[pin(D/'search-af-v1.json'),pin(D/'search-surprise-v1.json')],
    'feedback_search_timing':'These bounded current corpus-card searches followed initial constructions and are feedback/reopening probes; they are not relabelled as blind discovery or constructor first-origin evidence.',
    'source_records':pin(D/'source-pins-v1.json'),'feedback':[{'question':k,'new_probe_result':v[1],'remaining':v[3]}for k,v in F.items()],
    'orthogonal_surprise':'Ordinary Witt3-torsion does not obstruct the actual quasiregular-semiperfect derived-de-Rham route; compression leakage likewise separates coarse heat from generator restriction.',
    'automatic_promotions':0})
put('service-candidate-v1.json',{'schema':'Theory406AnalyticServiceCandidate-v1','automatic_promotions':0,'service_id':'t406-actual-AF-cyclic-expectation-repair',
    'entrypoint':pin(D/'af_repair_v1.py'),'native_composable':False,'receiver':'theory403-simple-af','source_class':'independently reconstructed actual integer permutation mechanism; source AF context does not supply missing action hypotheses',
    'input_schema':{'receiver':'theory403-simple-af','transition':'integer1..3','rotation':[0,1,2]},
    'public_invocation':'python campaign-code/theory406/analytic/af_repair_v1.py campaign-code/theory406/analytic/af-positive-input-v1.json',
    'positive':pin(D/'af-positive-input-v1.json'),'changed':pin(D/'af-changed-input-v1.json'),'hostile':pin(D/'af-hostile-input-v1.json'),
    'validation':pin(D/'service-tests-v1.json'),'proof':pin(D/'af-repair-output-v1.json'),
    'remaining':'Unstored stages return a hard bounded-domain rejection; full symbolic extension and native admission remain separate.'})
put('cross-lineage-co-consumption-v1.json',{'schema':'Theory406AnalyticCrossLineage-v1','automatic_promotions':0,
    'root_marking':{'input':pin('campaign-code/theory404/root/marking/original-pham-gauss-manin-v1.json'),
        'new_analytic_operand':pin(D/'original-period-detail-output-v1.json'),
        'boundary':'Root existing C/kernel/divisor comparison is a completed input. New b1/b3 residue/transport was reported as still under verification; no dependent claim is made here.','implementation_credit':0},
    'native_history':{'boundary':'Original instruction/event/state map remains registered; external radial Brownian construction and finite conditional generator do not replace it.','implementation_credit':0}})
assert len(records)==25 and len(lrows)==940 and len(drows)==691 and len(srows)==92
put('advisory-packet-v1.json',{'schema':'Theory406AnalyticAdvisory-v1','authority':'Advisory written and exact/certified computation; root adjudication required','automatic_promotions':0,
    'tests':len(records),'pending_literal_rows':len(lrows),'source_consumer_pairs':len(srows),'discovery_consumer_pairs':len(drows),'semantic_families':len(F),
    'native_ports':0,'Lean_new_proofs':0,'full_parents_closed':0,'primary_derivations':pin(D/'primary-proofs-v1.md'),
    'proposed_records':pin(D/'proposed-records-v1.json'),'service_candidate':pin(D/'service-candidate-v1.json'),'effort':pin(D/'effort-v1.json'),
    'strongest_successor':'Full cyclic AF repair with actual rate/action comparison; different geometry-generator encoding; NPT general-unitary optimization; quantitative full-law Thorin inversion; quasiregular-root PD/Nygaard with original solid complex.'})
print(json.dumps({'tests':25,'literal':940,'discovery':691,'sources':92,'paper_fraction':sum(x[2]for x in eff)/sum(x[1]for x in eff)}))

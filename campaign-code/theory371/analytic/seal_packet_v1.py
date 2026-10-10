"""Advisory-only seal; root retains the promotion boundary."""
import gzip,hashlib,json
from pathlib import Path
R=Path.cwd();O=R/'campaign-code/theory371/analytic'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)) if p.is_absolute() and p.is_relative_to(R) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
 p=O/name;p.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
proof=pin(O/'proofs-v1.md');exact=pin(O/'exact-checks-v1.json');src=pin(O/'source-readings-v1.json')
records=[]
def candidate(id,claim,section,parents,guards,remaining,pending=False):
 records.append(dict(candidate_id=id,id=id,claim=claim,mathematical_statement=claim,
  authority='accepted-pending-question-proposal' if pending else 'advisory-written-receiver-local-proof-with-imported-analytic-foundations',
  pending=pending,parents=parents,guards=guards,remaining_operand=remaining,
  proof=proof,proof_section=section,exact_control=exact,source_readings=src,
  evidence=[proof,exact,src],root_independent_adjudication_required=True,
  full_parent_closed=False,broad_parent_closed=False,first_origin_claim=False,
  formally_verified=False,native_ports=0,automatic_promotions=0,
  candidate_volume_or_agent_agreement_not_authority=True))
candidate('t371-analytic-actual-Schur-diagonal-complete-entropy-reset',
 'The literal M7 Schur clock with energies4π²(i−j)² has fixed algebraEdiag and complete normal finite-tracial ancillary entropy contraction with p(u)=min(1,2(q1+q2+q3)), via a diagonally dominant residual correlation matrix.',
 'A',['rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','gamma-relative-optimal-entropy','gamma-diffuse-torus-subordination','semigroup-difference-regularity'],
 ['Actual positive original integral clock Ψ; identity full tensorK=I and marksie1.',
  'Ediag on fullM7 differs from scalarE7; imported Araki jointconvexity and source-checked normalCP DPI.',
  'Normal states may have zeros/unbounded densities; relativeAraki definition avoids∞−∞; every finiteu hasp>0.',
  'p=1 uses actual subordination, not invalid under-reset PSD.'],
 'Actual original81/native state/E/core and full free-fibre recovery; no optimal production constant or uniform48-mode-clock claim.')
candidate('t371-analytic-Toeplitz-Gram-finite-unitary-moment-lift',
 'A PSD Toeplitz7 residual matrix admits a retained finite Gram-space shift/unitary extension; its spectral probability has≤7atoms and the required six Fourier moments.',
 'B',['rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','object-variety-law-adapter','poly-affine-metric-distortion'],
 ['Shift well-defined even for singularGram via exact shifted norm identity; equal complement dimensions.',
  'Finite-dimensional unitary spectral theorem; conjugate moment convention explicitly corrected.',
  'Strict-resetp<1 finite-atom claim; earlyp=1 uses actual clock probability.',
  'Unitary extension is retained and high-degree moments are not determined.'],
 'Execute one selected extension in a typed native algebra/history receiver and compare degree7 action; no generalPSD-Schur random-unitary theorem.')
candidate('t371-analytic-actual-S-range-normal-complete-entropy-contraction',
 'On the actual normal S(M7⊗N) density family in L(F570)⊗L∞T³⊗N, G_uσ=(1−p)E_Gσ+pL_μσ and D_EG(G_uσ)≤pD_EG(σ) for any finite-tracial normal ancillaryN.',
 'B',['rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','gamma-relative-optimal-entropy','gamma-diffuse-torus-subordination','cosine-metric-gamma-native-adapter'],
 ['Actual trace-adjoint R/S and free/central marks; density/Heisenberg directions explicit.',
  'S-range central degrees−6,…,6; E_GSρ=identity⊗matrix marginal loses diagonal distinctions.',
  'Finite inverse-angle mixture acts identically on S-range; normal L1 extension explicit.',
  'Imported jointconvexity/DPI with common conditional reference.'],
 'Full-G/freefixed, original81 Sobolev-core and native receiver adapters; no reset identity for arbitrary off-band inputs.')
candidate('t371-analytic-literal-clock-u4-rational-reset-checkpoint',
 'For the actual infinite-mean clock, q_d(4)≤1/(9d⁴), hence p(4)≤1393/5832<1; this yields an explicit strict complete entropy checkpoint without a Gamma oracle.',
 'A/C',['rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','gamma-relative-optimal-entropy','semigroup-difference-regularity'],
 ['Ψ lower bound uses actual exponential integral, logt≤t, e<3 andπ>3.',
  'Literal energies4π²d² and timeu=4; metric or mark changes require recomputation.',
  'Bound is sufficient and coarse, not an optimum or a claimed exactq value.'],
 'Native evaluator/clock route and sharp spectral/BKM/coercivity comparison; no original benchmark gate closes.')
candidate('t371-analytic-rational-whole-inverse-Mellin-schedule',
 'For rationalu0≤U,0<r<u0/2 andδ>0, a terminating exact rational selector constructs positive left-rule Gamma-SUM parameters with actual shape≥p0>r, compact clock error, separate actual/atomic tails and whole inverse-moment error≤δ; Γ(r)>1/18 supplies normalization.',
 'C',['foxh-positive-heat-producer','gamma-stein-jump','gamma-stein-charts','gamma-diffuse-torus-subordination','rdic-normalized-diffuse-gamma','ricci-normalized-spectral-trace-choice'],
 ['Physical negative Mellin, not analytic continuation; actual original clock distinct from Gamma function.',
  'Positive independent GammaSUM; h≤1, p0 strictly betweenr andu0/2; separate tail envelopes.',
  'Three exact schedules constructed with152/204/492decimal-digit n; sums NOT materialized.',
  'No Gamma oracle, TV, optimal complexity, integrated energy or native state claim.'],
 'Practical adaptive/outward shared-DAG evaluator and actual density/state/Stein/domain attachment with both shifted legs.')
candidate('t371-analytic-64-positive-atom-physical-shape-producer',
 'The64 actual left-rule time/scale nodes atε=1/16,T=4,n64 have positive exact exp-expression weights, and foru0=4 their totalshape≥7/4>p0=1>r=1/2.',
 'C',['foxh-positive-heat-producer','gamma-stein-charts','gamma-stein-jump','rdic-normalized-diffuse-gamma'],
 ['Finite rational time/scale list is instantiated; exp weights are symbolic exact positive expressions.',
  'A finiteGammaSUM law is defined; no rounded masses or Gamma product.',
  'Whole error formula is explicit but mayloose; small-error schedules are a separate costly family.'],
 'Actual sharedEML DAG and outward-rounded useful observer with declared cost/error and selected-law interface.')
candidate('t371-analytic-finite-band-moment-completion-choice-hostile',
 'Haar and uniform seventh-root torus measures agree in moments1,…,6 and disagree in7; they implement the same Ediag on the actual seven-mode S-range and different actual degree7 central actions.',
 'D',['object-variety-law-adapter','poly-affine-metric-distortion','rdic-normalized-diffuse-gamma','metric-attachment-response'],
 ['Exact cyclotomic1+ζ7+…+ζ7⁶=0; declared central characteraction.',
  'This reset-limit hostile does not claim uniqueness/nonuniqueness for every strict-reset C.',
  'Retain completion choice, frequency and original initialization/marking.'],
 'Compare two actual strict-reset unitary completions on degree7 and bind original retained-law/history source constraints.')
candidate('t371-analytic-free-fibre-bounded-polynomial-observer',
 'On the actual original two-generator free subgroup, the normal UCP word-ball pair R_N/S_N observes the freefixed fibre, and embedded B_N^kδe=W^kδe for k≤N; cyclic return moments agree through2N+1 and first lose a positive return at2N+2.',
 'E',['poly-affine-metric-distortion','rdic-normalized-diffuse-gamma','gamma-diffuse-torus-subordination','semigroup-difference-regularity'],
 ['Actual declared free generators insideF570, reduced wordlength, normalized four-unitary adjacencyW.',
  'Cyclic finiteδe state is nontracial/nonfaithful on allmatrixalgebra; not interchangeable with uniformmatrixtrace.',
  'R_NE_G=R_N andE_GS_N=S_N; Gamma clock identity on thisfreefixed slice.',
  'Source2609.30014 finitepath move independently reconstructed; SL2norm and tail theorem NOT imported.'],
 'Combined central/free observer with actual state/E/core and original marked chain/Fold history adapter; no whole-group recovery or heat equivalence.')
candidate('t371-analytic-growing-free-window-uniform-trace-defect',
 'For actual word-ball dimensiond_N, uniform tr(B_N²)=(d_N−1)/(8d_N), whileτ(W²)=cyclic moment1/4. The CP multiplicativity defect(d_N+1)/(8d_N)>1/8 persists asN grows; uniformtrace cannot replace the cyclic input state.',
 'E',['poly-affine-metric-distortion','gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla'],
 ['Finite Cayleyball is a tree with d_N−1edges; W normalizedby1/4.',
  'Normal CP trace identities hold on one compressed image, not polynomial products.',
  'Exact dimensions5/17/53 and rational secondmoments; bounded family not universal finiteapproximation obstruction.'],
 'A genuine selected-state/reference or other finitewindow family must address the boundary defect before a tracial entropy transport.')

candidate('t371-analytic-free-word-ball-normal-CP-roundtrip-defect',
 'For the actual normal word-ball trace-adjoint pair, S_NR_N(lambda_a)=((3^N−1)/(2*3^N−1))lambda_a; the coefficient tends1/2 and operator/L2 recovery error stays>1/2, even for the first original free generator.',
 'E',['poly-affine-metric-distortion','rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','gamma-diffuse-torus-subordination'],
 ['Literal reduced-word F2 balls insideF570; normalized uniform synthesis weights retained.',
  'Exact cancellation count and independent intersections2/8/26; specified CP pair only.',
  'Single-application trace preservation and bounded cyclic history remain valid.'],
 'Construct a different weighted/bimodule or retained-cyclic observer and actual state/reference/core adapter; no universal finite-observer obstruction.')

candidate('t371-frontier-practical-whole-clock-Gamma-normalization-evaluator',
 'Build one practical outward shared-DAG clock/Gamma evaluator satisfying the new complete shape/two-tail/normalization schedule, and report actual primitive cost rather than the huge conservative atom count.',
 'C',['foxh-positive-heat-producer','gamma-stein-jump','gamma-stein-charts','rdic-normalized-diffuse-gamma'],
 ['ExactfiniteGamma-generation separator retained; positive atomSUM and strictphysicalstrip.',
  'A fixed64/16atomDAG does not cover all r<u0/2 without its own shape margin.'],
 'Executable outward evaluator and useful resource/error budget; currently a pending construction.',True)
candidate('t371-frontier-combined-central-free-normal-history-observer',
 'Combine the seven central/free-mixed marks and growing actual free-word windows in a declared normal CP or bimodule receiver with state/E/core maps and original marked history initialization.',
 'A/B/E',['poly-affine-metric-distortion','rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','cosine-metric-gamma-native-adapter'],
 ['Scalarization ofB, nontracial cyclic-window state and persistent uniformtrace defect allretained.',
  'Directsum candidate does not automatically supply state/recovery or original81 smooth core.'],
 'Actual combined carrier/trace/state and both variance-correct reference/generator squares.',True)
candidate('t371-frontier-domination-log7-S-range-entropy',
 'Investigate ρ≤7(Ediag⊗Id)ρ and the consequent Sρ≤7(E_G⊗Id)Sρ; source-check the dominated-normal-state Araki inequality before admitting D_EG(Sρ)≤log7 and the uniform p(u)log7 bound.',
 'A/B',['gamma-native-finite-ancilla','gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma'],
 ['Pinching order is a finite7-index input; unbounded normal densities require form/state-order handling.',
  'Dominated-state source order/conventions are not yet checked in thispacket.'],
 'Source-verified dominated-normal-state relativeentropy lemma plus receiver-local variance/support derivation.',True)
candidate('t371-frontier-degree7-retained-unitary-extension-test',
 'Construct two actual strict-reset Gram unitary completions, compare their seventh moments on a declared original central/history input, and preserve the choice in the search contract.',
 'B/D',['object-variety-law-adapter','poly-affine-metric-distortion','metric-attachment-response','rdic-normalized-diffuse-gamma'],
 ['Reset-limit Haar/seventhroot hostile is proved, but strictp<1 nonuniqueness remains to be constructed.',
  'Moment agreement through6 determines S-range, not arbitrary higherhistory.'],
 'Two actual choices, seventhmoment witness and original marked-state/law adapter.',True)

write('candidates-v1.json',dict(schema='Theory371AnalyticCandidatePacket-v1',candidates=records,
 counts=dict(scoped_proposals=sum(not c['pending'] for c in records),pending_questions=sum(c['pending'] for c in records)),
 authority='ADVISORY; root manual adjudication required',automatic_promotions=0))

watch=[]
for fid,why in [('370-frontier-analytic-normal-fullG-rank7-cp-pair','Ediag contraction and Toeplitz lift now supply a genuine actualS-range reset; fullfree fibre stillneedsanotherobserver.'),
                ('t369-additive-bar-augmentation-fails-normal-group-trace-binding','New R_N/S_N is genuinelynormalUCP rather thanaugmentation; cyclicanduniformstates differ onproducts.'),
                ('t370-analytic-physical-negative-Mellin-two-tail-adapter','Allshape/two-tail/normalizer guards now have an exact rational selector; practical outwardnativeword remains.'),
                ('t370-literal-clock-37471-node-EML-producer','Actualfinite16atomDAG shape is not automatically the refining selector; rebind its genuineweights beforewholeMellin.'),
                ('t369-upper-bounded-density-entropy-modulus-with-zeros','New normalcomplete endpointbound retainszero/unboundedstates but doesnotproduceeffectiveeK.'),
                ('t364-recorder-heisenberg-history-collision','Freeword finitepath window preservesboundedhistory; native recorderinitialization and phase-sensitive maps separate.'),
                ('t368-contact-nilmanifold-exact-Gamma-fulltensor-heat-adapter','Newfinitewindow clockcertificate mustretainΛ(h),fulltensor,multiplicities andtracechoice.')]:
 watch.append(dict(facet_id=fid,new_guard_feedback=why,parent_closed=False,original_native_target_executed=False))
write('after-feedback-watches-v1.json',dict(schema='Theory371AnalyticChangedProducerWatches-v1',rows=watch,
 current_after_feedback_freeze=pin(O/'after-feedback-queries-v2.json.gz'),all_facet_and_parent_inherited_watches_retained=True,automatic_promotions=0))
write('conditioned-four-client-receipts-v1.json',dict(schema='Theory371AnalyticConditionedBenchmarkReceipts-v1',
 blind=pin(R/'campaign-code/theory371/blind/advisory-v1.json'),
 clients=[dict(client=c,native_gate_change=False,reason=r) for c,r in [
  ('classical-hodge','FiniteGamma/clock quadrature doesnotproduce rationalBetti maps or an algebraiccycle.'),
  ('discrete-lie','Actualfree-word operatorwindow doesnotproduce arithmetic lattice/cocycle/building maps.'),
  ('categorical-kahler','Normalchannel andretainedunitarychoices have no Floer/brane/supportdescent producer.'),
  ('condensed-perfectoid','Finiteatomandwordwindow constructions have no solid infinite-tensor/limit or Nygaard/native adapter.')]],
 deep_attack_trigger=False,automatic_promotions=0))
artifacts=[pin(p) for p in sorted(O.iterdir()) if p.is_file() and p.name!='advisory-v1.json']
advisory=dict(schema='Theory371AnalyticAdvisory-v1',status='COMPLETE-ADVISORY-ROOT-ADJUDICATION-REQUIRED',
 baseline_commit='1330bae11',blind_frozen_before_corpus=True,blind_packet=pin(R/'campaign-code/theory371/blind/advisory-v1.json'),
 assignment=pin(R/'campaign-code/theory371/root/assignment-analytic-v1.json'),
 counts=dict(parents=17,facets=158,unique_receiver_bindings=502,source_actions=12,
   scoped_candidates=10,pending_questions=4,source_ranges=848,distinct_source_files=234),
 candidates=records,artifacts=artifacts,original_target_probes_executed=0,
 actual_new_named_components=['normal Schur reset','finite Gram unitary lift','actualS-range entropy contraction','exact wholeinverseMellin selector','64positiveatomparameters','freeword polynomial observer','uniformtrace defect'],
 shared_components_are_not_independent_proofs_or_training_examples=True,
 formally_verified=False,authority='receiver-local written proof + exactrational computations; imported primaryfoundations explicit; all originalnativeprobes prospective',
 no_new_Source_service=True,all_original_parents_pending=True,benchmark_native_success=False,
 native_ports=0,automatic_promotions=0,first_origin_claim=False,
 root_remaining_work='Independent receiver/source review, authoritative publication and complete successor integration.')
seal=write('advisory-v1.json',advisory);print(json.dumps(dict(status=advisory['status'],seal=seal,candidates=len(records))))

from pathlib import Path
import datetime,gzip,hashlib,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def read(n):
 p=OUT/n;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=OUT/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
coverage=read('complete-coverage-receipt-v1.json');assert coverage['counts']['operative_bindings']==734
common=['Original native grid origin0 and increasing-axis orientations retained',
        'Z coefficients and actual nontrivial Laurent deck action retained',
        'NativeC4 is absent; its81 cubes belong only to the comparison torus',
        'Source-byte exposure, source-scoped mechanisms, exact checks and new proofs remain distinct',
        'Root alone adjudicates; automatic_promotions=0 and native_ports=0']
specs=[
 ('T376-IH-signed-monomial-native-chain',
  'Every nonsingular signed integer monomial A with grid translationb/3 gives the explicit boundary-commuting native integral cellular map with negative interval shifts, permutation signs and semilinear deck substitution.',
  'primary-proofs-v1.md','native-signed-affine-receipt-v1.json.gz',
  ['Nonzero signed entries; exactly one per row and column','b is integer grid translation; fixed literal lift retained'],
  ['Singular constant-row carrier alternatives are not automatically cellular','Original arbitrary tagged-box and nonlinear EML maps still missing'],
  'Supply actual native maps outside this monomial class or original tagged-box source comparison.'),
 ('T376-IH-signed-semilinear-higher-and-Ext',
  'For the signed monomial map, M->phi_A^*M is split injective over R_A with free cokernel rank81(|detA|-1); the pushed/restricted four-extension class is primitive signed allones in Z^(81|detA|).',
  'primary-proofs-v1.md','native-signed-affine-receipt-v1.json.gz',
  ['Inherited d4 injection and pi3=M are necessary inputs','Source coefficients are substituted; ordinary R-linear rank is a different map','Exact signed Koszul square stated for b=0; translated augmentation lift retains whisker'],
  ['Full twisted Postnikov descent, Whitehead operations and physicalC5 remain','Integral/right versus field/left exterior comparison still missing'],
  'Construct the actual full twisted Postnikov/local-descent or source higher comparison with these coefficients.'),
 ('T376-IH-geometric-translation-lift-cocycle',
  'Chosen geometric gridtranslation lifts satisfy T_i^3=t_i on the actual higher module. No change of geometric lift makes a coordinate generator have order3, so these lifts cannot yield the prescribed strict G81 action.',
  'primary-proofs-v1.md','native-signed-affine-receipt-v1.json.gz',
  ['Statement concerns geometric lifts/based-whisker choices with fixed deck marking','All alternative lifts differ by t^u; cube t^(3u+e_i) is nonidentity'],
  ['The unbased finite action remains valid','No obstruction to unrelated abstract algebraic actions is claimed','Original machine histories/Fold remain missing'],
  'Construct a groupoid or cocycle-aware original object/history adapter retaining the deck carry.'),
 ('T376-IH-anisotropic-choice-fibres',
  'For the fixed27 unit-period atoms, diagonal signed pullback has3^r distinct outputs and3^(3-r) input labels per output, where r counts active degrees not divisible3. Natural pullback can exceed minimum entropy at its output profile.',
  'primary-proofs-v1.md','anisotropic-choice-receipt-v1.json',
  ['Exactly the declared27 atoms; integer cochains and zero puncture charges','Cochain variance; active coordinate signs and any permutation must be retained','Ray entropy minimum is an inherited input'],
  ['Generic full84/minimax selectors and all minimizer orbits remain','Normal-state VN entropy and original nonlinear operation laws remain distinct'],
  'Supply original full-profile constraints and actual operation maps, then compare retained law and optimum.'),
 ('T376-IH-arbitrary-prescribed-pi1-existence',
  'A continuous map from unpuncturedT4 to actualX3 induces integer matrixA on pi1 if and only if detA=0. For singularA an annihilator-character rational translate avoids every puncture and the written radial retraction constructs the map.',
  'prescribed-matrix-proof-v1.md','prescribed-matrix-receipt-v1.json',
  ['Actual unpunctured sourceT4 and actual3grid puncture centers','Nonzero integer annihilator k exists when detA=0, including rank0','Retain rational shift c, unbased map and chosen whisker','Generally nonlinear continuous map; cellular representative exists but complete addressed matrix not supplied'],
  ['All homotopy classes, based higher action and choice-dependence remain','Does not contradict affine-carrier classification','Original EML, smooth seams, force and full native higher comparisons remain'],
  'Construct and compare addressed cellular/higher maps for selected singularA while retaining k,c and whisker choices.')]
candidates=[]
for cid,claim,proof,receipt,guards,residual,reopen in specs:
 candidates.append(dict(candidate_id=cid,claim=claim,
  proposed_authority='independently reconstructed mathematical proof with exact bounded checks; root admission pending',
  evidence=[pin(OUT/proof),pin(OUT/receipt)],guards=common+guards,
  falsifiers_and_hostiles='Explicit signed-shift/permutation failures, lift-change equation, output-period/entropy comparisons, and all81puncture character separations are retained in the evidence.',
  residuals=residual,reopening=reopen,full_parent_closed=False,automatic_promotions=0,native_ports=0))
candidate_pin=save('scoped-candidate-records-v1.json',dict(candidates=candidates,root_adjudicated=False,automatic_promotions=0))
feedback=save('after-feedback-source-adjudication-v1.json',dict(utc=now,
 complete_proposal_packet=pin(OUT/'after-feedback-source-proposals-v1.json.gz'),
 reviewed_mechanisms=[
 dict(source='2609.31516v1/moduli_v2.tex:966-1137',role='orthogonal-surprise/exact-source',
  source_scoped_statement='Holomorphic maps between the declared compact complex nilmanifolds have affine group lifts after right translation.',
  source_guards=['left-invariant complex structures','holomorphic map','actual cocompact lattices','polynomial universal-cover coordinates and growth bounds'],
  receiver_local_result='The new radial f_A is a real continuous native-skeleton map with piecewise radial seams, not a holomorphic map between those nilmanifolds. The source affine-rigidity theorem cannot remove its translation or make it an EML smooth law.',
  automatic_theorem_import=False),
 dict(source='2609.24451v1/article.tex:1463-1495',role='source-target guard review',
  receiver_local_result='The displayed current/varifold pushforward estimate assumes a small diffeomorphism and area/Jacobian controls. Our nonunit covering or rank-deficient radial map fails that diffeomorphism premise; the bound is not a native force or metric theorem.'),
 dict(source='2609.38068v1/main.tex:3039-3057',role='source-target guard review',
  receiver_local_result='Puncture-quashing of cluster-algebra surface points uses a polygonal dissection and alternating arcs. This supplies no4torus character shift or native3skeleton map; the shared word puncture does not identify receivers.'),
 dict(source='2609.26239/arxiv_submission.tex:1941-1965',role='source-target guard review',
  receiver_local_result='Exact filtered colimits of O_S modules and locally free differential forms yield a limiting connection after actual compatible maps. No such algebraic filtration or connection is supplied by our finite integral cochain calculation.')],
 remaining_selected_spans='Other after-feedback selected spans are exposed candidate material, not claimed deeply verified or transferred. Their source inputs and guards remain in the packet.',
 source_bytes_are_not_theorem_authority=True,automatic_promotions=0))
traces=save('canonical-proposal-probe-traces-v1.json',dict(schema='Theory376IntegralCanonicalTrace-v1',utc=now,
 frozen_question=pin(OUT/'question-proposal-freeze-v1.json'),
 trajectory_families=[
 dict(family='signed-native-map',questions=['negative support','permutation orientation','semilinear composition'],
  accepted_probes=pin(OUT/'native-signed-affine-receipt-v1.json.gz'),hostile_paths=['omit-negative-shift','omit-permutation-sign'],
  effective_family_count=1,child_sample_independence_claimed=False),
 dict(family='anisotropic-choice-pullback',questions=['distinct outputs','full inputlabel fibres','same-period entropy minimum'],
  accepted_probes=pin(OUT/'anisotropic-choice-receipt-v1.json'),effective_family_count=1),
 dict(family='prescribed-pi1-existence',questions=['top cup determinant','annihilator-character puncture avoidance','actual radial receiver'],
  question_freeze=pin(OUT/'prescribed-matrix-question-freeze-v1.json'),accepted_probes=pin(OUT/'prescribed-matrix-receipt-v1.json'),effective_family_count=1)],
 root_owns_trajectory_evaluation=True,learned_component_run=False,readiness_gate=False,automatic_promotions=0))
advisory=save('advisory-v1.json',dict(schema='Theory376IntegralHistoryAdvisory-v1',utc=now,
 status='COMPLETE-SCOPED-ADVISORY-ROOT-REVIEW-PENDING',
 baseline='0aaa59e885b83b812ab45ec901e9e44bdf51937e',
 blind_seal_sha256='81c3459f54f34095d2af3f05fc255bf5fdb8cdf425bcf85962901c0a21353f8d',
 question_freeze=pin(OUT/'question-proposal-freeze-v1.json'),
 candidates=candidate_pin,proofs=[pin(OUT/'primary-proofs-v1.md'),pin(OUT/'prescribed-matrix-proof-v1.md')],
 complete_binding_coverage=pin(OUT/'complete-coverage-receipt-v1.json'),
 source_first=pin(OUT/'source-first-receipt-v1.json'),literal_actions=pin(OUT/'all22-literal-action-investigations-v1.json.gz'),
 source_after_feedback=feedback,canonical_guard_traces=traces,
 written_searches=[pin(OUT/n)for n in ['preconstruction-native-search-v1.json','after-feedback-native-search-v1.json','prescribed-matrix-before-search-v1.json','prescribed-matrix-after-search-v1.json']],
 exact_source_primary=pin(OUT/'hatcher-cellular-primary-pin-v1.json'),
 validation=dict(signed_boundary_squares=7290,composition_squares=5184,translation_cubes=5184,
  signed_map_specs=6,all84_H3_columns_per_spec=True,anisotropic_atoms=216,all85periods_per_atom=True,
  prescribed_ranks=[0,1,2,3],prescribed_native_rational_samples=324,literal_source_control_families=9),
 source_review_scope='19117 physical occurrences exposed/ranked,173 selected occurrences have bounded primary-byte reads,22literal actions have44read spans. Mathematical review is explicitly limited to authored action/family arguments and listed proof/feedback mechanisms; no universal theorem certification follows from byte exposure.',
 completed_local_inputs=16,completed_inputs_replayed_as_ritual=0,
 fresh_roles_run=['exact-source reader','atlas-adapter reader','orthogonal-surprise/historical-reopening'],
 benchmark_and_trajectory_coordination='Root owns blind/conditioned fourclient halo and actual recurring trajectory evaluation. This lane exports exact guard/probe traces and adds no learned policy.',
 selective_lean='No new Lean kernel claimed. Main new results combine explicit topological constructions, Laurent coefficient/action proofs and exact addressed checks; no computational shadow is labelled formal verification.',
 remaining_parent_count=30,all_original_parents_pending=True,all15_hard_gates_open=True,
 automatic_promotions=0,native_ports=0,root_adjudicated=False,
 strongest_successor='Construct addressed cellular/higher actions for singular prescribedA, retain geometric translation carry and anisotropic label fibres in actual original object/Fold/prism adapters; full twisted Postnikov/local descent and original complete Work2/field/force receivers remain.'))
# The seal covers all final lane files, including raw complete exposures, with
# no authority mutation. Freeze source PDFs by URL+digest rather than a binary.
files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v1.json']
seal=save('seal-v1.json',dict(schema='Theory376IntegralHistorySeal-v1',utc=now,advisory=advisory,
 files=files,append_only=True,automatic_promotions=0,root_adjudicated=False))
print(json.dumps(dict(status='PASS',advisory=advisory,seal=seal,files=len(files))))

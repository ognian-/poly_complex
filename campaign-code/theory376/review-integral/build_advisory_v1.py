"""Write this review's final advisory and append-only seal after exact checks."""
from pathlib import Path
from datetime import datetime,timezone
import json,gzip,hashlib
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
IH=ROOT/'campaign-code/theory376/integral-history'
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
    p=OUT/name
    with p.open('x') as f:f.write(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    return pin(p)
source_notes={
8:'Left exterior cancellation uses anticommutativity and square relations over Z. Division by the nonunit2 leaves the declared coefficient lattice. No field/right-module/infinite-resolution transport follows.',
12:'Scaled-ray integrality, central cocharacters, the connected reductive group and the framing remain actual inputs. An abelian torus deck extension does not produce a building action or arithmetic receiver.',
13:'The horizontal divisor argument retains the perfect supported complex, DVR ranks, divisor multiplicity, and actual specialization maps. Native target rank81D over R_A cannot be silently compared with81 over another ring.',
15:'For ([0,1],{0,1}), absolute d1 is injective while relative C0 vanishes. This checks the two-endpoint guard, without constructing original whole-box component or overlap maps.',
16:'The compared histories retain the old position and its tie-side acceptance. Equal future score pairs cannot recover that label. This remains a finite history control and no full original-tail encoder is inferred.',
17:'The conditional fine-state law determines the coarse next law. A representative alone does not define that law when the partition is not lumpable. The required original object/Fold fibre remains absent.',
18:'A cellular chain equality for the declared cubical monomial map does not give an actual source folk resolution, derived comparison mate, or all tagged-box swept seams. Those maps remain missing.',
19:'In the marked complex, (-2,1) is in the kernel of (2,4), and correction by -1/3 produces (1,0). The integer output1 of (1/2,0) has no integral preimage under (2,4); an integral-valued boundary is insufficient.',
20:'The relevant page is kernel(outgoing)/image(incoming). Incoming multiplication6 and outgoing0 give Z/6, while kernel(incoming) is0. Actual filtration and limit maps remain prerequisites.',
21:'Artin-Schreier equations must be independent after reduction modulo h^p-h to determine the cover. Integral Laurent semilinearity is not a field Frobenius comparison, nor a prime-to-p duality map.',
22:'On the identical event [0,1/2], densities1 and3x^2 have masses1/2 and1/8 and conditional means1/4 and3/8. Original event, Jacobian, geometric measure and normal-state comparison cannot be dropped.',
23:'Solver rankings and sampling source mechanisms remain proposal devices. Retained resampled assignments, input law, complexity hypotheses, whole-lineage leakage guards and exact checker boundaries remain separate; no learned proof authority is created.',
24:'A positive shared-atom quotient and cross-argument inverse/composition closure are different questions. Linear cochain pullback preserving periods does not supply nonlinear HSI congruence or an original unital operation map.',
25:'Ordered circuit lifts require actual ordered words, orientations and central observers. The native torus deck group is abelian, so its signed chain formula cannot certify a nonabelian Work2 relift.',
26:'Clique-supported tree paths justify only the permitted commutations. Both triangle orientations must be expanded. These are not automatically fixed-generator Andrews-Curtis moves or augmentation sections.',
27:'The displayed M laws do not classify admissible generators. Constants, inverse domains, positivity and principal branches remain necessary at each actual EML node. The stopped arithmetic sample is not a complete macrochain.',
30:'Signed incidence does not determine attaching maps or the free-face condition for elementary collapse/expansion. The based deck carry supplies a useful obstruction witness but not an original geometric expansion.',
32:'The monotone [n] to [1] cylinder has n+2 labels, including both constants. Low-degree counts and face restrictions do not supply continuous matching lifts, convergence, or an original integral polynomial extension.',
33:'The common event and attainable conditional fine laws are necessary for simultaneous routing. A two-state conditional mixture and a fixed cochain fibre do not provide all original boxes or neighborhoods.',
34:'Conduche uniqueness involves chosen higher identity/composition lifts and a free polygraph. Exact linear chain composition does not satisfy those hypotheses or create native seven-cells.',
43:'The cubical affine lift carries Bb+c and its deck normalization. A different order-four logarithmic cover still needs its actual branch, meridian and local vanishing-cycle comparison. Equal linear monodromy is insufficient.',
44:'The s=4 word00 example retains its length marker, valid positive logarithms and the stop below4. It supplies no iteration outside that domain, universal initialized machine or native rho/state conjugacy.'}
actions=json.loads(gzip.decompress((IH/'all22-literal-action-investigations-v1.json.gz').read_bytes()))
assert set(source_notes)=={a['inventory_ordinal'] for a in actions}
source_review=write('source-guard-review-v1.json',dict(
    schema='Theory376IntegralSourceGuardReview-v1',status='GUARDED-SOURCE-LOCAL',
    rows=[dict(action_id=a['inventory_ordinal'],commitment_id=a['commitment_id'],
               reviewer_guard_analysis=source_notes[a['inventory_ordinal']],
               retained_primary_span_count=len(a['actual_primary_spans']),
               original_parent_closed=False,universal_source_theorem_verified=False,
               source_to_original_receiver_map_supplied=False) for a in actions],
    additional_source_guards=[
       '2609.25140: compatible elevated-face chains and product quasi-isometries do not supply the native integral Laurent chain formula.',
       '2609.30022: boundary cancellation is separate from survival under full higher indeterminacy.',
       '2609.30236: sigma-twisted Frobenius multiplication retains the p-adic smooth curve, cup/residue basis and precision assumptions; the native analogy transports no crystalline theorem.',
       '2609.31516: holomorphic compact nilmanifold affine-rigidity assumptions do not apply to the generally nonlinear real radial construction.',
       '2609.24451: small-diffeomorphism and area/Jacobian estimates do not apply automatically to nonunit covers or singular radial maps.',
       '2609.38068: polygonal cluster-surface punctures are a different receiver from this four-torus.',
       '2609.26239: a limiting algebraic connection requires actual compatible filtered module maps.',
       'Hatcher torus ring and cellular approximation are standard background inputs with pinned primary references; no fresh PDF-wide source certification is claimed by this review.'
    ],
    primary_byte_audit='All44 action spans and their44 quoted hashes match the current read-only mirror; this is integrity evidence, distinct from proving every source theorem.',
    automatic_promotions=0))

samples=[
dict(binding=0,facet='t361-source-normal-compensated-metric',review='The literal common L2/core, weighted-divergence and state requirements survive. The new signed map supplies no actual metric isometry or prescribed forcing map.',disposition='guarded-no-change'),
dict(binding=15,facet='t363-nambu-second-jet-algebraic-eml',review='An affine JacobianA and Hessian0 do not meet the full shared-argument nonlinear EML and branch-sensitive operation requirement.',disposition='guarded-no-change'),
dict(binding=173,facet='t375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand',review='The arbitrary-A continuous existence theorem directly resolves the remaining nonscalar prescribed-pi1 existence datum for unpuncturedT4 and actualX3. Based higher action and original parent remain separate.',disposition='local-closure-supported'),
dict(binding=394,facet='t375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand',review='Same literal local existence operand under the group-tree parent; the theorem does not furnish that parent nonabelian presentation or history adapter.',disposition='local-closure-supported-parent-pending'),
dict(binding=441,facet='t375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand',review='Same literal local existence operand under the elementary-expansion parent; existence does not supply attaching maps or elementary-collapse data.',disposition='local-closure-supported-parent-pending'),
dict(binding=598,facet='370-frontier-general-ATS-typed-action-environment',review='Signed-map traces are one mathematical family and source rankings have no promotion authority. The root trajectory evaluation remains its own evidence requirement.',disposition='guarded-no-change'),
dict(binding=690,facet='t364-selected-branch-singular-prism-compiler',review='The explicit radial map proves prescribed-pi1 existence but its seam behavior does not supply full tagged rectangles, initialized tape, force detector or original prism columns.',disposition='guarded-no-change'),
dict(binding=733,facet='t375-positive-native-all-puncture-period-Markov-rigidity-remaining-operand',review='Period-preserving signed maps need not be positive, unital or tracial. Exact native incidence constraints are not supplied by the original Work2 optimum or a selected orbit.',disposition='guarded-no-change')]
coverage_review=write('coverage-sample-review-v1.json',dict(
    schema='Theory376IntegralCoverageSampleReview-v1',samples=samples,
    counts_verified=dict(parents=30,facets=250,bindings=734,context_occurrences=1880,
                         literal_actions=22,retained_completed_local_inputs=16,source_requests=788),
    shared_facet_family_arguments=20,
    classification='Complete structural crosswalk; inspected literal receiver passes and shared family no-change arguments; no universal mathematical completion claim.',
    completion_limit='A shared family paragraph with copied exact operands is not independent proof of each binding. All unresolved original tests remain pending; only the precisely scoped existence facet is recommended for local closure.',
    automatic_promotions=0))

ids=[r['candidate_id'] for r in json.loads((IH/'scoped-candidate-records-v1.json').read_text())['candidates']]
root_ids=['root/general-grid-entropy-proof-v1.md#claims-1-3-and-dimension-family',
          'root/degree-two-entropy-proof-v1.md#primitive-profile-comparison']
reasons=[
    'Signed interval telescoping, tensor/permutation orientation and exact deck substitution reconstruct the actual native map.',
    'The disjoint81D residue positions produce an integral R_A splitting; Koszul/Yoneda comparison produces a primitive signed all-ones Ext4 class.',
    'Every alternate geometric lift cubes to t^(3u+e_i), which is nonidentity on free Laurent M. Strict downstairs and unrelated abstract actions remain allowed.',
    'Partial sums recover each nonconstant tensor factor; exactly3^r outputs with3^(3-r) labels occur for the declared27 atoms. Their natural law need not minimize output entropy.',
    'Cup necessity and explicit rational-character avoidance followed by the glued radial retraction prove existence iff detA=0 for arbitrary integerA.',
    'Integral quotient descent gives k in |H|L_H; subgroup extension attains N*gcd(N^3,k), and orbit entropy decomposition proves the sharp law and its equality condition.',
    'Exterior descent forces stabilizer into the mod3 radical; actual486-coefficient native witnesses attain orbit9 and81 for equally primitive profiles.'
]
guard_lists=[
    ['nonzero signed monomial entries','native0-based3-grid','increasing-axis orientations','integer Laurent coefficients','fixed geometric lift','nativeC4 remains absent'],
    ['restriction toR_A via phi_A','target rank81|detA|','nontrivial deck action','pi3 identified via lifted d4','untranslated Koszul square only atb0; translated whisker retained'],
    ['geometric lifts only','fixed deck marking','based transport retained','no obstruction claimed for unbased finite action or arbitrary algebraic actions'],
    ['fixed27unit atoms','diagonal pullback or explicitly reindexed permutation','cochain variance','integer atoms','zero puncture charges','nonzero active m_i'],
    ['unpuncturedT4 source','actualX3 target','continuous generally nonlinear maps','integerA','rationalc and chosenwhisker retained','existence only'],
    ['N integer at least1','integral cochains','one fixed compact class at every atom','zero charges at every atom','fullG_N-invariant probability law','Shannon entropy','orientation-dual k convention'],
    ['same nativeX3','integer degree2cocycles','all324coboundaries','six fixed compact periods','mod3radical necessary only','no Hamiltonian/Floer inference']
]
proof=pin(OUT/'independent-reconstruction-v1.md')
checks=[pin(OUT/p) for p in ['independent-checks-v1.json','lattice-checks-v1.json','input-audit-v1.json']]
advisory=dict(
    schema='Theory376IntegralIndependentFinalReview-v1',status='ACCEPT-SCOPED-WITH-COVERAGE-QUALIFICATIONS',
    reviewer='fresh skeptical integral review subagent',utc=datetime.now(timezone.utc).isoformat(),
    baseline_commit='0aaa59e885b83b812ab45ec901e9e44bdf51937e',
    baseline=pin('theory376-baseline.json'),
    frozen_inputs=[pin(IH/'advisory-v1.json'),pin(IH/'seal-v1.json')],
    prospective_and_source_pins=[pin(p) for p in [
        'campaign-code/theory376/root/general-grid-question-freeze-v1.json',
        'campaign-code/theory376/root/general-grid-primary-book-pins-v1.json',
        'campaign-code/theory376/root/degree-two-question-freeze-v1.json',
        'campaign-code/theory376/integral-history/hatcher-cellular-primary-pin-v1.json']],
    root_additional_inputs=[pin('campaign-code/theory376/root/'+p) for p in [
        'general-grid-entropy-proof-v1.md','general-grid-cellular-controls-v1.json',
        'degree-two-entropy-proof-v1.md','degree-two-controls-v1.json']],
    accepted_ids=ids+root_ids,
    qualified_ids=['coverage:complete-coverage-receipt-v1','source:source-first-receipt-v1'],
    rejected_ids=[],blocking_issues=[],
    recommendations=[dict(id=i,disposition='accept-scoped',reason=r,guards=g,
                          authority='independently reconstructed mathematical argument plus bounded exact controls; root adjudication required',
                          full_original_parent_closed=False) for i,r,g in zip(ids+root_ids,reasons,guard_lists)],
    coverage_qualification='Counts and context hashes pass. The250facets use20 shared family arguments. Accept structural coverage and inspected receiver-local no-change passes, not250 independent solutions or universal source verification.',
    source_qualification='All22action guard cards and20facet-family guards reviewed;44quoted primary spans match bytes.19117physical occurrences and173selected reads are exposure counts, not theorem authority.',
    local_lifecycle_recommendation=dict(
        facet='t375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand',
        disposition='local-close-existence-only',bindings=[173,394,441],
        proof_result='continuous unpuncturedT4 to actualX3 with prescribed integerpi1A exists iff detA0',
        residuals=['selected singularA addressed cellular matrix','based higher/Ext action','dependence on annihilator,translation,radial choice andwhisker','full homotopy classification'],
        older_t374_all_carriers_and_Postnikov_facet='pending',all_broader_original_parents='pending'),
    new_hostile='3e1 wedge e2 has zero mod3form yet fails descent underH=<e1,e2>; pair value on e1/3,e2/3 is1/3. This reinforces necessary-only radical guard.',
    original_receiver_bridges_unsupplied=['actual original object/Fold/history transition','original Work2 full-profile minimax and selectors',
        'smooth EML shared-argument operation maps','prescribed forcing/common norm and state comparison',
        'field/coefficient/variance-changing higher comparison','filtered/prismatic compatible tower',
        'native higher attaching and full Postnikov/Whitehead data'],
    independent_proof=proof,exact_evidence=checks,source_guard_review=source_review,coverage_sample_review=coverage_review,
    exact_check_summary=dict(signed_boundary_squares=3645,composition_squares=1296,deck_substitution_squares=48,
        translation_cubes=5184,anisotropic_atoms=135,radial_samples=324,
        degree_two_cochain_count_each=486,degree_two_coboundary_count_each=324,
        lattice_profile_tests=1463,lattice_families=56,composite_sharp_examples=4,
        root_receipt_cases_arithmetically_checked=4464,root_full_cellular_witnesses_independently_checked=4),
    no_whole_old_campaign_replayed=True,mirror_mutations=0,automatic_promotions=0,
    atlas_mutations=0,grammar_mutations=0,native_ports=0,formal_proof_claimed=False,
    lane_boundary='This is the requested fresh bounded skeptical review. Root owns blind/conditioned benchmark, corpus integration, trajectory-policy evaluation, continuity checker and final campaign publication.'
)
advisory_pin=write('final-advisory-v1.json',advisory)
seal=write('seal-v1.json',dict(schema='Theory376IntegralIndependentReviewSeal-v1',
    advisory=advisory_pin,files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json'],
    append_only=True,automatic_promotions=0,root_adjudication_required=True))
print(json.dumps(dict(advisory=advisory_pin,seal=seal,accepted=7,qualified=2,rejected=0,blocking_issues=[])))

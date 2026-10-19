"""Root mathematical selection; immutable publication staging is a separate step."""
from pathlib import Path
import json, hashlib

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = 'campaign-code/theory437/'

def pin(path):
    b = (R/path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def read(path):
    return json.loads((R/path).read_text())

def save(name, value):
    p = D/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n')
    return pin(str(p.relative_to(R)))

def canon(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()

review_paths = [P+'review-math/pham-review-v2.json', P+'review-math/curved-final-review-v1.json',
    P+'review-math/marked-recipe-review-v1.json', P+'review-k3/review-manifest-v1.json',
    P+'review-math/unpermuted-review-v1.json', P+'review-math/paper-review-v2.json']
reviews = [pin(p) for p in review_paths]
runtime = pin(P+'review-runtime/review-manifest-v1.json')
o, k, c = P+'octic/', P+'k3/', P+'root/curved/'
proof_paths = [o+'ambient-pham-and-descent-proof-v1.md', k+'integral-lattice-proof-v2.md',
    c+'marked-cycle-derivation-v1.md', P+'continuity/unpermuted-projector-proof-v1.md']
adm = save('mathematical-admission-v1.json', dict(
    schema='Theory437MathematicalAdmission-v1', adjudicated_by='root', root_adjudicated=True,
    status='ADMITTED-SCOPED-WITH-GUARDS', proofs=[pin(p) for p in proof_paths], independent_reviews=reviews,
    receiver_local_decisions=[
        'Admit ambient integral primitivity of the rank-eight actual S orbit using actual integral Pham dual cycles and derived period normalization. This is stronger than the prior relative saturation, and does not saturate the rank-36 residual lattice.',
        'Admit arithmetic conjugation matrices, invariant lattices and transfer indices for actual cycle equations. The rational field-descent representatives are explicit; transfer-image index does not classify all integral Chow descent.',
        'Admit the oriented CI-to-curve adjoint, rank-two trace and exact original marked coefficients. Boundary localization removes only mixed-irrelevant factor divisors. The actual relative cycle recipes reconstruct every rational class in the retained V1 plane.',
        'Admit the unpermuted S orbit projection as zero in rational cohomology. Its coordinate-permuted projected receiver remains 4A; neither statement asserts Chow vanishing.',
        'Admit the literal cyclic-four integral quotient map with all ambient gluing, index one, full lattices T(Q)=U+U(3), T(S)=U(4)+U(12), and non-Kummer/no-Shioda-Inose obstruction for S on the nonisogenous locus.',
        'Admit the quotient-side Shioda-Inose existence bridge and degree-eight rational map to a Kummer, with NS(A)=U(3). Explicit involution, abelian equations, donor marking and field descent are not supplied.',
        'CM qualification: the theorem guard is Eplus not isogenous to Eomega. CM by another field can satisfy this guard. The finite nonintegral-rational-j certificate is only sufficient; the proof packet wording excluding CM is not exported as a theorem excluding all CM.',
        'Finite services execute supplied exact instances. Geometric and source theorems are separately reviewed written mathematics, not native constructors or Lean proofs.'
    ], novelty='Bounded exact primary-source comparisons; no global priority or general Hodge claim.',
    manuscript=pin(P+'paper/manuscript-v2.md'), user_acceptance=False,
    full_parent_closed=False, automatic_promotions=0))

source = save('source-context-v1.json', dict(schema='Theory437SourceContext-v1',
    blind_packet=pin(P+'blind-halo/advisory-v1.json'),
    fresh_roles=[
        dict(role='exact-source, adapter and cross-paper surprise after blind freeze', reader='t437_blind', evidence=pin(o+'source-to-execution-v1.json')),
        dict(role='exact-source, integral-lattice adapter and model discriminator', reader='t437_gate_and_k3', evidence=pin(k+'sources/manifest-v1.json')),
        dict(role='independent source/receiver reconstructions', evidence=reviews)],
    root_source=pin(c+'sources/manifest-v1.json'),
    mirrors_read_only=True, source_mirror_downloads=0,
    source_scope='Actual Pham/Gamma, arithmetic transfer and integral quotient mechanisms were executed. Broad corpus reingestion was not needed.',
    automatic_promotions=0))
feedback = save('curved/investigation-feedback-v1.json', dict(schema='QuestionProposalProbeFeedback-v1',
    chronology='Opening scope and qualified query preceded construction. This record consolidates their feedback after review; it is not a retrospectively invented blind prediction.',
    question='Determine individual original marked coefficients of the actual moving cycles, not just their norm and span.',
    opening=pin(P+'continuity/execution-scope-v1.json'), prospective_query=pin(P+'root/search/curved-v1.json'),
    proposal='Pull the actual old complete intersection through the resolved cylinder, discard only localized factor divisors, and compute polarized degrees of the resulting curve correspondences.',
    source_mechanism=pin(c+'sources/manifest-v1.json'),
    probes=[pin(c+'original-output-v1.json'), pin(c+'recipe-original-output-v2.json'), reviews[1], reviews[2]],
    proof=pin(c+'marked-cycle-derivation-v1.md'),
    feedback='Exact coordinates (-8,8,0,16) determine Z=-8v1+8v2 and rho_q*Z=-8v1-8v2. The inverse produces actual translated ideal recipes for arbitrary rational p,q in this plane. Different CM maps are central checks, not invented moving families.',
    retrieval_limit='The broad top-k query ranked older records first. Exact current addresses remain necessary; no ranking improvement is claimed.',
    automatic_promotions=0))
effort = save('effort-reconciliation-v1.json', dict(schema='Theory437Effort-v1',
    unit='Estimated bounded substantive work units, not measured minutes', actual_units=27, implementation_units=10,
    fraction=10/27, tasks=[
        dict(task='Octic Pham normalization, topological duals and arithmetic transfer', units=6, implementation=4, evidence=pin(o+'effort-and-coverage-v1.json')),
        dict(task='K3 integral gluing, finite quadratic form and actual parameter adapter', units=6, implementation=3, evidence=pin(k+'effort-v1.json')),
        dict(task='Moving actual curve adjoint, trace and marked target recipe', units=6, implementation=3, evidence=feedback),
        dict(task='Independent mathematical, source and runtime reconstruction', units=6, implementation=0, evidence=reviews),
        dict(task='Public changed-input integration', units=2, implementation=0, evidence=runtime),
        dict(task='New unpermuted support comparison', units=1, implementation=0, evidence=reviews[4])],
    administration_and_writing_excluded=True,
    notes='Protected numerator counts source mechanisms adapted to actual receivers and executable changed/hostile checks. Reading, manuscript, gate engineering, download, catalogue volume and wait time are excluded. Companion receipts are not independent discoveries.',
    new_native_constructors=0, new_separately_callable_checkers=3, automatic_promotions=0))
trajectory = save('trajectory-evaluation-v1.json', dict(schema='Theory437TrajectoryEvaluation-v1',
    prospective=pin(P+'continuity/trajectory-plan-v1.json'), families=[
        dict(family='octic-residual-cycle', steps=['source-normalized residue', 'actual integral Pham cycles', 'Gamma reduction', 'unit pairing', 'arithmetic transfer', 'unpermuted marking separator'], evidence=pin(o+'question-proposal-probe-feedback-v1.json')),
        dict(family='K3-product-quotient', steps=['actual cyclic-four fixed locus', 'all source gluing classes', 'odd determinant splitting', 'full integral lattice', 'negative S and positive quotient-side SI targets'], evidence=pin(k+'investigation-feedback-v1.json')),
        dict(family='moving-graph-cylinder', steps=['actual CI adjoint', 'localized boundary', 'polarized graph degrees', 'marked coordinates', 'finite ideal recipe'], evidence=feedback)],
    effective_lineages=3, independent_new_training_families=0, companion_receipts_not_independent_samples=True,
    hostile_abstention='Wrong receiver, sheet, CM extrapolation, omitted gluing, false scale and malformed requests rejected; nonintegral octic candidate returns an accepted negative computation.',
    hostile_evidence=runtime,
    useful_partials=['rank-eight primitive, residual rank36 still unresolved', 'quotient-side Kummer existence without equations', 'exact rational moving inverse without integral minimality or descent'],
    temporal_holdout='Not scored: no new model trained. This campaign follows visible435/436 ancestors.',
    whole_lineage_holdout='Keep each ancestral family and all companion receipts together. No cross-lineage generalization measured.',
    leakage_audit='Outcomes and sources were visible during this canonical export. Do not label this as blind prediction data.',
    equal_checker_budget_comparison='Not run; no ranker performance or superiority claim.',
    training=False, reinforcement_readiness_gate=False, large_weights=0, automatic_promotions=0))
halo = save('conditioned-halo-v1.json', dict(schema='Theory437ConditionedHalo-v1',
    blind=pin(P+'blind-halo/advisory-v1.json'), clients={
        'hodge':dict(disposition='scoped advances', changes=['exact marked moving-cycle equations', 'ambient rank-eight integral splitting and rational field descent', 'full K3 lattice and quotient-side Kummer existence'], guards=['specified smooth receivers', 'no general algebraicity result', 'K3 explicit bridge still missing']),
        'categorical-kahler':dict(disposition='no-change', reason='No actual Floer adapter or same-object semiregularity producer. Deferred commitments retained.'),
        'discrete-Lie':dict(disposition='no-change', reason='Finite Galois lattice action is not the standing boundary/building correspondence. Deferred commitments retained.'),
        'condensed-perfectoid':dict(disposition='no-change', reason='Integral complex lattices supply no filtered F,V/Nygaard or solid-limit comparison. Deferred commitments retained.')},
    orthogonal_surprise='Blind positive-Markov-trace/ETP reopening had no trigger. Actual surprises: algebraic pairings miss b000/2 nonintegrality; S has no SI structure while its quotient does; unpermuted and permuted marking receivers differ sharply.',
    automatic_promotions=0))
lanes = save('campaign-lanes-v1.json', dict(schema='Theory437RecurrentLanes-v1', blind=pin(P+'blind-halo/advisory-v1.json'),
    conditioned=halo, corpus=source, trajectory=trajectory, skeptical=reviews, runtime=runtime,
    intentionally_deferred='All275 unrelated frontier commitments and untriggered deep benchmark attacks under the authorized paper detour; no execution credit.',
    formalization='No new Lean proof. Actual geometric/source proofs and finite exact arithmetic retain distinct authority.', automatic_promotions=0))

records=[]
group_guards={
 'octic':['Fixed signed Fermat octic, actual reduced S and source volume orientation over Q(zeta8).',
          'Ambient saturation concerns exactly the rank-eight rational S span, not the rank36 residual lattice or all Hodge classes.',
          'Arithmetic conjugation of actual cycle equations is distinct from coefficient Galois on character decomposition. No Chow vanishing or integral descent inferred from cohomology alone.'],
 'curved':['Actual Theory418 retained smooth degree-six cover, fixed zeta8, old a²=omega, and c=1+i at the origin.',
           'Only m=-2,n=1 with the inherited rigidification gives the stated moving branch; other CM inputs are central computations.',
           'Rational cohomology equality and actual cycle recipes; no arbitrary-class inverse, singular-fibre extension, optimal denominator, integral saturation or Chow identification.'],
 'k3':['Actual S_a with a≠0,±1. Full lattice theorem requires Eplus not isogenous to Eomega.',
       'Rational nonintegral j is only a sufficient finite certificate. CM by another field need not violate the general nonisogeny guard; isogenous rank-jump fibres require separate analysis.',
       'Integral source pullback retains all ambient gluing. Lattice isometry does not supply a geometric marking, explicit Nikulin formula or field descent.']}
group_receiver={'octic':'The actual signed Fermat octic and rank-eight primitive diagonal orbit of S; each permuted, projected and residual receiver is explicitly distinguished.',
 'curved':'The actual Theory418 ruled image S_D and original Theory293/294 rational marking on the retained k=1 smooth branch.',
 'k3':'S_a:V²=tz(t²−z²)(t²−a²z²)−u⁶ and its actual symplectic cyclic-four quotient Q_a.'}
group_commitment={'octic':'paper-detour-octic-orbit-lattice-marking','curved':'paper-detour-curved-octic-effective-cycles','k3':'paper-detour-k3-correspondence-projector'}
group_review={'octic':[reviews[0]],'curved':reviews[1:3],'k3':[reviews[3]]}
def add(ident,group,statement,remaining,next_test,paths,service=None,extra_guards=None):
    records.append(dict(id=ident, record_kind='scoped-result', statement=statement,
        actual_receiver=group_receiver[group], authority_class='receiver-local written proof with independent reconstruction; exact computational certificates',
        remaining_operand=remaining, next_exact_test=next_test, canonical_family='t435-'+group+'-paper-family',
        paper_commitment_id=group_commitment[group], parents=['hodge-kuga-satake-tensor','compiler-definable-algebraization'],
        guards=group_guards[group]+(extra_guards or []), evidence=[pin(p) for p in paths]+group_review[group]+[adm],
        root_adjudicated=True, full_parent_closed=False, semantic_executable=False, native_ports=0,
        automatic_promotions=0, callable_services=[service] if service else []))
os='t437-octic-pham-descent-checked-v1';ks='t437-k3-integral-quotient-checked-v1';cs='t437-curved-marked-cycle-checked-v1'
add('t437-octic-ambient-primitive-Pham-splitting','octic',
    'Eight actual oriented integral Pham cycles pair as I8 with the primitive S orbit. Hence L_S=(L_S⊗Q)∩H4(X,Z), with Gram1024I8 and discriminant2^80. Pole-three reduction and Gamma identities derive the comparison normalization.',
    'Ambient saturation of the full rank36 residual lattice and its full marked comparison remain open.',
    'Extend the actual Pham pairing matrix to the residual lattice, retaining affine-to-projective and integral guards.',
    [proof_paths[0],o+'pham-probe-v1.json',o+'source-to-execution-v1.json'],os)
add('t437-octic-arithmetic-Galois-transfer','octic',
    'Arithmetic conjugation of actual equations gives L_S=Z_chi(sqrt2)^2 ⊕ Z_chi(sqrt−2)^2 ⊕ Z[G/<5>]^2. The Q-invariant lattice has basis b010+b011,b100+b101 and Gram2048I2. Subgroup transfer indices are1,4,16,4,4; half of the full transfers gives actual Q-defined rational cycle representatives.',
    'Integral Chow descent beyond the transfer image and individual scheme descent are not determined.',
    'Compare the actual field-transfer classes with candidate smaller-field equations and test integral descent obstructions.',
    [proof_paths[0],o+'galois-ambient-output-v1.json'],os)
add('t437-octic-algebraic-integrality-separator','octic',
    'The class b000/2 has even integral square256 and integral pairings with every member of the actual rank36 Aoki lattice, but pairs1/2 with an integral Pham cycle. Thus those algebraic pairing tests are insufficient for ambient Betti integrality.',
    'A sufficient ambient test for arbitrary classes in the larger residual span is still missing.',
    'Use a complete receiver-specific topological pairing rather than treating necessary source conditions as sufficient.',
    [proof_paths[0],o+'galois-ambient-output-v1.json'],os)
add('t437-octic-unpermuted-marking-zero','octic',
    'The actual eight-character S orbit has zero projection under the original512-element marked projector: e(L_S)=0 in rational cohomology, and its rational span intersects im(e) trivially. The separately permuted surface still satisfies e(sigma* S)=4A.',
    'The full rank36 residual marked comparison and any Chow-level vanishing remain separate questions.',
    'Compare the residual character support with the original marked sector and use actual intersections for any new Chow claim.',
    [proof_paths[3],P+'continuity/unpermuted-projector-witness-v1.json',P+'review-math/unpermuted-review-v1.json'],
    extra_guards=['This is a cohomology statement, not e[S]=0 in Chow. Nonzero primitive orbit classes lie outside the old marked image.'])
add('t437-curved-literal-CI-curve-adjoint','curved',
    'The old complete intersection pulls through the resolved cylinder to (h×h)*Gamma_tau in its mixed component, where tau(v,W)=(omega/v,2iW/v4). Boundary differences are factor divisors. Actual elliptic contractions are (omega,−omega,0,2), so oriented graph degrees fix the signs and rank-two traces.',
    'Broader receivers need their own boundary and marking comparisons.',
    'Reuse the localized correspondence adapter on a genuinely changed geometric receiver before extending the inverse.',
    [proof_paths[2],c+'original-output-v1.json'],cs)
add('t437-curved-exact-original-marking','curved',
    'On c=1+i, the central graph for m+n phi has coordinates(−8n,8n,0,−8m) in(A,B,C,D), with square2048(m²+2n²). For the actual moving alpha=phi−2, Z has coordinates(−8,8,0,16), while rho_q*Z=(−8,−8,−16,0). All four common sheets are explicit and consistent with V1.',
    'Integral saturation, monodromy/field descent and marked comparison beyond this retained family remain open.',
    'Compare actual integral periods and deck actions on the two prescribed marked generators.',
    [proof_paths[2],c+'original-output-v1.json',c+'validation-v1.json'],cs)
add('t437-curved-marked-plane-equation-inverse','curved',
    'For v1=A+C−D and v2=B+C+D, every rational target p v1+q v2 equals((q−p)/16)Z−((p+q)/16)rho_q*Z. Translating the actual saturated seed ideal by the512 phases and four rho_q cosets gives at most2048 exact ideal specifications, with basis-target denominator bound16384.',
    'Minimal cycle denominators, integral saturation, smaller-field descent and extensions to other Hodge branches are not proved.',
    'Track the four-sheet action and actual field of equations; test integral and descent refinements without reopening the solved rational reconstruction.',
    [proof_paths[2],c+'recipe-original-output-v2.json',P+'review-math/marked-recipe-review-v1.json'],cs,
    ['Finite checker target numerators/denominators are bounded by1024; the written rational formula has no such bound. Ideal recipes reference actual saturated seed equations, not newly expanded Gröbner bases.'])
add('t437-k3-full-integral-quotient-lattice','k3',
    'All ambient gluing makes q*H2(Q,Z)=H2(S,Z)^g. Odd detNS(Q)=9 and the two-primary norm relation give[T(S):q*T(Q)]=1. The actual finite discriminant form then yields T(Q)=U⊕U(3) and T(S)=U(4)⊕U(12), determinant2304 and Smith factors4,4,12,12.',
    'Geometric markings, isogenous rank-jump specializations and exact-carrier prior-art comparison remain.',
    'Use this full lattice to bind an explicit quotient-side involution and compare its cohomological normalization.',
    [proof_paths[1],k+'source-gluing-output-v1.json',k+'manifest-v2.json'],ks)
add('t437-k3-non-Kummer-and-SI-obstruction','k3',
    'On the nonisogenous locus, both T(S) and T(S)/2 have two-primary discriminant length4, preventing a primitive rank-four embedding in U³ with rank-two complement. Thus the actual S is not a Kummer of any abelian surface and has no Shioda–Inose structure in Morrison’s sense.',
    'Other finite correspondences are not excluded; rank-jump fibres are separate.',
    'Pursue the positive quotient-side Kummer map rather than identify S with a ruled-out model.',
    [proof_paths[1],P+'review-k3/review-v1.md'],ks)
add('t437-k3-quotient-side-Kummer-existence','k3',
    'The primitive embedding T(Q)=U⊕U(3) into U³ gives a Shioda–Inose structure on the actual Q and an abelian surface A with NS(A)=U(3). Composition gives a degree-eight rational map S⇢Km(A) as an existence theorem. The two elliptic rays of NS(A) have intersection3, so their addition map has degree3.',
    'Actual Nikulin involution, invariant Kummer equations, abelian donor identification, marking and field descent remain missing.',
    'Test the known base-change deck r↦a²/r composed with fibre inversion, then derive invariant equations and compare the degree-three elliptic gluing. This is a candidate, not an established involution.',
    [proof_paths[1],P+'review-k3/review-v1.md'],ks)

selected=save('selected-records-v1.json', dict(schema='Theory437RootSelectedRecords-v1',root_adjudicated=True,records=records,automatic_promotions=0))
services=read(P+'publication/candidate-services-v1.json')
services['root_adjudicated']=True
for row in services['services']:
    row['root_adjudicated']=True
    row['evidence'] += [runtime,adm]
servicepin=save('selected-services-v1.json',services)
def qual(row,statement=None,remaining=None,next_test=None,extra_guards=None):
    return dict(record_id=row['id'], historical_record_sha256=hashlib.sha256(canon(row)).hexdigest(),
        current_statement=statement or row['statement'], current_actual_receiver=row['actual_receiver'],
        current_guards=(extra_guards or row['guards']), current_remaining_operand=remaining or row['remaining_operand'],
        current_next_exact_test=next_test or row['next_exact_test'],retained_residual=remaining or row['remaining_operand'],
        evidence=row['evidence']+[adm]+reviews, native_execution=False,automatic_promotions=0)
quals=[qual(r) for r in records]
old={r['id']:r for version in ('435/root/selected-records-v2.json','436/root/selected-records-v1.json')
    for r in read('campaign-code/theory'+version)['records']}
newby={r['id']:r for r in records}
updates={
 't435-octic-global-self-intersection3072':'t437-octic-ambient-primitive-Pham-splitting',
 't436-octic-full-diagonal-primitive-orbit':'t437-octic-ambient-primitive-Pham-splitting',
 't436-octic-Aoki-relative-saturation':'t437-octic-ambient-primitive-Pham-splitting',
 't435-curved-octic-primitive-cylinder-cycle':'t437-curved-marked-plane-equation-inverse',
 't436-curved-explicit-cycle-basis-V1':'t437-curved-exact-original-marking',
 't436-curved-actual-cones-are-linear-sections':'t437-curved-marked-plane-equation-inverse',
 't435-k3-kumar-kuwata-comparison-executed':'t437-k3-full-integral-quotient-lattice',
 't436-k3-actual-cyclic-four-quotient':'t437-k3-full-integral-quotient-lattice',
 't436-k3-integral-product-discriminator':'t437-k3-non-Kummer-and-SI-obstruction'}
for ident,newid in updates.items():
    r,n=old[ident],newby[newid]
    quals.append(qual(r, 'Current Theory437 refinement of this historical receiver: '+n['statement'], n['remaining_operand'], n['next_exact_test'],
        n['guards']+['Historical statement is retained as dated evidence; the current refinement resolves its named pending operand only.']))
# Replacements are exactly the inherited qualification intersection, not all old record IDs.
b=read('theory436-search-current-v1.json')
old_ids={x['record_id'] for x in read(b['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']}
for p in b['reviewed_frontier'].get('qualification_overlays',[]):
    old_ids.update(x['record_id'] for x in read(p['path'])['qualifications'])
overlay=save('receiver-overlay-v1.json',dict(schema='ReviewedRecordQualificationOverlay-v1',adjudicated_by='root',root_adjudicated=True,
    qualifications=quals,replaces_record_ids=sorted(set(updates)&old_ids),automatic_promotions=0))
a=read(P+'publication/admission-template-v1.json')
a.update(root_adjudicated=True, selected_records=selected, selected_services=servicepin, receiver_overlay=overlay,
    mathematical_adjudication=adm,runtime_review=runtime,source_context=source,campaign_lanes=lanes,effort=effort,
    independent_reviews=reviews+[runtime],expected_records=len(records),expected_new_services=3,
    coordinates=[
        ['octic-ambient-splitting','t437-octic-ambient-primitive-Pham-splitting',dict(rank=8,ambient_saturation_index=1,Gram_diagonal=1024,det_power2=80,dual_pairing='I8')],
        ['octic-field-transfer','t437-octic-arithmetic-Galois-transfer',dict(subgroups=[[1],[1,3],[1,5],[1,7],[1,3,5,7]],fixed_ranks=[8,4,4,4,2],transfer_indices=[1,4,16,4,4],Q_fixed_Gram_diagonal=2048)],
        ['moving-original-marking','t437-curved-marked-plane-equation-inverse',dict(Z=[-8,8,0,16],Zprime=[-8,-8,-16,0],max_ideal_specs=2048,basis_denominator_bound=16384)],
        ['K3-full-lattice','t437-k3-full-integral-quotient-lattice',dict(index=1,TQ='U+U(3)',TS='U(4)+U(12)',det=2304,Smith=[4,4,12,12])],
        ['K3-quotient-bridge','t437-k3-quotient-side-Kummer-existence',dict(map_degree=8,NS_abelian='U(3)',elliptic_addition_degree=3,explicit_equations=False)]])
a['implementation_dependencies'] += [pin(P+'publication/services/checked_services_v1.py'),pin(P+'publication/services/specifications-v1.json')]
a.pop('instructions',None)
print(save('publication-admission-v1.json',a))
print('records',len(records),'services',len(services['services']))

"""Serialize the bounded geometry completion review; root alone adjudicates."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
G = ROOT / 'campaign-code/theory400/geometry'

def write(name, data):
    (P / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')

def pin(path):
    path = Path(path)
    b = path.read_bytes()
    try:
        label = str(path.relative_to(ROOT))
    except ValueError:
        label = str(path)
    return {'path': label, 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

derivations = {
 'schema': 'Theory400GeometryReviewDerivations-v1',
 'automatic_promotions': 0,
 'authority': 'Independent written review with exact finite receipts; no formal kernel proof and no root promotion.',
 'primitive_six': {
  'conclusion': 'The eight independent rational anti-involution divisor directions are supported, as retained-choice algebraic existence.',
  'argument': [
   'At a finite simple branch, t-a=s^6 and z is a parameter, so ord(t^i dt/z^k)=5-k. At infinity, t=s^-6 and z~s^-5, giving order 5k-6i-7. The primitive k=1 space is zero and the k=5 space has i=0,1,2,3. This agrees with the predecessor independent valuation receipt.',
   'For the image B6 of 6e6, sigma has scalar zeta6 on the four-dimensional tangent space. The actual rank-eight integral lattice is therefore a torsion-free O=Z[zeta6] module of rank four. O is a PID. An O-basis is complex-linearly independent because otherwise its real span would have dimension at most six and could not contain a full rank-eight period lattice. Thus B6 is analytically E^4; projectivity makes this group isomorphism algebraic.',
   'Hom(B6,E) has rational dimension eight. Pullbacks of the normalized Poincare divisor along these maps and q_prime:D->E give independent mixed divisor classes. The same holomorphic deck scalar on both factors makes each (1,1) mixed class invariant. Quotient transfer is multiplication six on this part; resolution corrections cannot erase it. The D involution acts as inversion on E, proving anti-invariance.',
   'The old rank-ten span is invariant, hence disjoint. With the inherited rho=18 result this supplies a rational rank-eighteen span and a rank-seventeen h-orthogonal space.'
  ],
  'guards': ['The O-basis is retained, not computed.', 'No map equations, period coordinates, degree matrix, minimal field, integral primitive marking, or ordered sixteen-Pham comparison.', 'Descent averages are rational; no division by six is silently integral.'],
 },
 'chow_projector': {
  'conclusion': 'The written rational Chow identity C C^t=12 Pi_W and idempotence of C^t C/12 are supported on the literal nonisogenous product receiver.',
  'argument': [
   'For a generically finite morphism of smooth surfaces, the composed graph cycle is supported on the fibre product. Off the finite exceptional locus, its surface components are precisely the deck graphs, with their generic multiplicities. Every extra surface component is a product E_i x E_j of curves contracted to the same point. The corresponding exterior-product cycle factors through the divisor Tate motive. This statement does not require the contracted curves themselves to have genus zero.',
   'The additional point blowups in an equivariant common resolution contribute Tate summands. Pushing an exterior-product divisor correction to A and sandwiching by Pi_W kills it once Pi_W is zero on CH^1(A), and self-transpose Pi_W supplies the same condition on both sides.',
   'For A=Eplus x Eomega with Hom(Eplus,Eomega)=0, the normalized product Picard decomposition gives Pic(A)=pr1^*Pic(Eplus)+pr2^*Pic(Eomega). This includes Pic0, which NS alone would miss. On every such pullback divisor, the h1 projector on the other factor kills its fundamental class. Thus Pi_W acts as zero on all CH^1(A), including homologically trivial divisors.',
   'The characteristic-zero elliptic differential calculation determines actual endomorphisms: p_*sigma^k p^* is 8 for 3|k and -4 otherwise, while q_*delta^k q^*=2a^k. Their tensor sum is 48 because 1+a+a^2=0. Division of both actual image correspondences by their proved generic multiplicity two gives 12. This is a Chow argument with finite algebra support, not a promotion from cohomology.'
  ],
  'falsifier': 'Replace Eplus by an isogenous copy of Eomega: the diagonal supplies a mixed divisor and the Picard-annihilation step fails.',
  'guards': ['Rational Chow correspondences only; the denominator and 2/3-primary comparison remain.', 'Uses the inherited actual quotient map, reduced multiplicity two, nonisogeny, and elliptic h1 projectors.'],
 },
 'kernel_ext': {
  'conclusion': 'For the actual reduced normalization kernel K0, Ext^2 has dimension 142+2 dim Ext^1, hence at least 142, whereas HH_-2 has dimension 28.',
  'argument': [
   'The inherited reduced parametrization resolves Q=(C x D)/j, whose twelve fixed points have local action (-1,-1), hence A1 singularities. The finite map Q->A identifies Q with the normalization of A in its function field. The normal graph N of the rational Q->S map has the same field and maps to A. Integrality and normality factor this map through Q, so N->Q is birational of finite type (indeed proper).',
   'Lipman Proposition 1.2(1), independently read at pages 199-200, gives rational singularities at the normal codimension-two points of N; smooth codimension-one points need no argument. A resolution Y->N therefore has derived structure-sheaf pushforward O_N. The finite normalization map N->W0 identifies K0 with nu_*O_N in degree zero.',
   'For a normalization B of an integral affine ring A with common fraction field, End_A(B)=B: any endomorphism is multiplication in the generic fibre, and applying it to 1 forces its multiplier into B. Thus End(K0)=H0(N,O_N)=C, since N is proper and connected. This is stronger than merely asserting that an arbitrary rank-one object is simple.',
   'The inherited reduced class has top-component self-pairing 48, Neron-Severi self-pairing 48, and transcendental self-pairing 48. Since rank and ch1 vanish, only ch2^2 enters GRR for chi(K0,K0), so chi=144.',
   'Only after concentration as a coherent sheaf on the smooth fourfold do negative self-Ext groups vanish. Serre duality with trivial canonical bundle then kills degrees above four and pairs ext4=ext0, ext3=ext1. Hence ext2=144-2ext0+2ext1=142+2ext1. For an arbitrary perfect complex negative self-Ext need not vanish, so the earlier wording unconditional Serre-duality identity requires correction.',
   'The independent Hodge polynomial convolution gives h02=2, h13=24, h24=2. Therefore the semiregularity map into HH_-2 cannot be injective for this kernel. Invertible Todd correction cannot alter injectivity.'
  ],
  'guards': ['The Euler pairing alone does not establish the Ext bound.', 'No obstruction to every perfect object with a transcendental component.', 'Full ch3, degree-zero part of ch4, Ext1, trace kernel, and prescribed full p remain open.'],
 },
 'hermitian': {
  'conclusion': 'The UV and UVU proper correspondences have nonzero Jacobian homomorphisms; zero-differential rows remain unresolved as homomorphisms.',
  'argument': [
   'Both quotient maps have tame degrees, 56 and 98, in characteristic three. The elliptic quartic has the declared F9 origin. The canonical residue polynomial for q^*(ds/r) is a nonzero scalar multiple of X^13 Y^6 Z^6; coordinate pullback by M includes det(M).',
   'The p deck group is mu4 x mu14 of order 56. Its action on a residue monomial includes the determinant character, so invariant exponents satisfy i+1 divisible by 4 and j+1 divisible by 14. This produces exactly X^3 Y^13 Z^9, X^7 Y^13 Z^5, X^11 Y^13 Z.',
   'The predecessor independent script explicitly averages over both cyclic groups and agrees with the coefficient projection for twelve words/scalar choices, including a changed norm scalar. Nonzero rows certify the pullback on differentials for h=q_M,* p^*:J(C7)->E (namely p_* q_M^* on invariant differentials), and hence h and its polarized transpose are nonzero.',
   'The converse does not hold in characteristic three. Multiplication by three on an elliptic curve is a nonzero homomorphism with zero differential. The U, V, and VU rows therefore prove only vanishing of the measured differential, not a zero H1 correspondence.'
  ],
  'guards': ['Defined over the declared F729, no F3 descent is supplied.', 'No integral Hom lattice, composition degree, CRT at 2/5, delta7-kernel condition, or degree-one target is supplied.'],
 },
 'moment20': {
  'conclusion': 'The actual source L_mu has normal rank seven and the displayed metric and normal connection are valid on |q|<1 for the declared compatible product metric.',
  'argument': [
   'The source Hamilton convention uses v# generated by exp(-tv), and Definition 2.1 has (-Omega) plus (-omega) plus omega, with Omega=-omega_can. For S1 the actual ambient form is therefore dtheta wedge deta - dq1 wedge dphi1 + dq2 wedge dphi2. With mu=q and phi2=phi+theta the pullback is zero.',
   'The embedding Jacobian with ambient coordinate order theta,eta,q1,phi1,q2,phi2 pulls diag(1,1,1/f,f,1/f,f) back to [[1+f,0,f],[0,1+2/f,0],[f,0,2f]], f=1-q^2. Its determinant is (f+2)^2. The diagonal abelian factor contributes 2g_A in real rank four.',
   'Choose the product complex structure compatible with these signed symplectic factors: the first Y factor uses the negative of its original complex structure. It is parallel for the product Kahler metric. Because the embedding is Lagrangian, J identifies its seven-dimensional tangent bundle with its normal bundle. The Gauss formula and parallel J yield nabla_perp_X(JY)=J nabla_L_XY, giving the eleven displayed Christoffel coefficients in the local J-coordinate frame.',
   'The independent predecessor check reconstructed the Jacobian pullback and zero symplectic pullback, rather than merely differentiating the announced metric. This finish pass reads and pins source lines 282-300 and 322-329 and verifies consistency of all serialized coefficients.'
  ],
  'guards': ['Local coordinate frame only; the polar chart does not cover q=+/-1.', 'The product metric is a declared receiver choice; no original physical Fourier-frame identification is inferred.', 'Six response terms, coupled disk/quilt transport, continuation, and the actual physical comparison remain pending.', 'The withdrawn equator-reduction potential must not return through old probe comments or historical strings.'],
 },
 'service_and_remaining': {
  'one_motive': 'For rational coordinates in an actually declared integral four-period basis, each point difference has exact order the lcm of its reduced coordinate denominators. Anchored differences generate Z[P]^0, so their order lcm equals the all-pairs exponent. Localization removes exactly the inverted prime powers. Poincare-Lefschetz duality identifies H3(A minus P) with H1(A,P)(-2), giving weight-three rank four and weight-four rank |P|-1. The integral extension interpretation requires this written adapter; the executable verifies rational torsion arithmetic only. Over rational coefficients all these torsion extension classes die.',
  'service_evidence': 'Thirty changed inputs are checked against an independent all-pairs formula; twelve CLI hostile cases reject with exit 2. The function output contains n-1 anchored orders, not all n(n-1) ordered differences. It does not verify that a supplied receiver name carries actual complex periods.',
  'CM19': 'The prescribed nine-dimensional CM19 type has trivial unit stabilizer, independently checked here, so its endomorphism field is the degree-eighteen field. If it occurs in the degree-36 CM57 primitive factor, its isotypic component is stable under that field. One copy cannot carry the degree-36 field inside its degree-eighteen endomorphism algebra. Two copies fill the factor; then the CM57 type must be induced from the CM19 type, excluded by all seventeen freshly reconstructed signatures under every unit relabeling. This uses CM/isogeny classification as written mathematics, not mere multiplicity inclusion.',
  'CM15': 'The weight argument is valid for total fibre classes of product-curve maps whose constraints factor through E3: each added constraint contributes only weights 5 and 10, and each listed exceptional support has a weight with no inverse in the full support plus {5,10}. Individual disconnected components and arbitrary surfaces remain outside the exclusion.',
  'conductor': 'In the fixed one-node irreducible curve model, a quotient presentation of nu_*M has nonfree limits nu_*(M(-p)) and nu_*(M(-q)). Equality of the two boundary sheaves requires M_next=M(q-p). The degree shifts by one under nu_*, confirming degree -1 above for degree 0 below. The two sections of the ruled normalization have mutually dual normal line bundles. The source separating-node product lemma does not construct this nonseparating model or collision p=q extension.',
  'quotient_chow': 'For phi of degree two, pulling back the norm theta divisor gives twice the theta class plus a Pic0 class of order dividing two. Its intersection with the inherited five-torsion cycle vanishes by bilinearity and coprime orders. The inherited Albanese multiplier four therefore becomes 8 phi(0,t), nonzero on order five. This supports the new quotient detector with the inherited finite-field CH0/Albanese input, and does not decide arbitrary Chow generation or the five-curve norm equality.',
  'crystal': 'The polynomial and polarized exact lattice model are retained as a model. The identity (r-4)(r+4)=-27 with r congruent 1 modulo 3 makes r+4 a unit and proves v3(r-4)=3. It does not identify the original marked Cech lattice or its Frobenius units.',
  'cubic': 'The modulus-101 screen is a valid necessary condition for literal integer graph-plane coefficients in the specified box. A negative result closes only that finite box, not other charts, algebraic fields, or surfaces.',
  'affine_open': 'A normal proper abelian surface minus finitely many points has only constant regular functions by codimension-two extension, hence is not affine of dimension two. Blowing up the punctures gives exceptional boundary with negative degree on exceptional fibres, so that boundary is not ample. This blocks the cited literal affine support hypothesis without settling other constructions.'
 },
}
write('review-derivations-v1.json', derivations)

qualifications = [
 {'id': 't400-review-geometry-zero-differential', 'severity': 'mandatory-current-field-qualification',
  'consumer_ordinals': [47, 69],
  'affected_fields': [{'path': 'campaign-code/theory400/geometry/hermitian-explicit-correspondence-v1.json', 'json_pointer': f'/results/{i}/nonzero_H1_correspondence'} for i in [0, 1, 3]],
  'replacement': {'nonzero_differential': False, 'homomorphism_nonzero_status': 'unresolved-by-this-test'},
  'replacement_claim': 'The measured differential vanishes; the underlying characteristic-three homomorphism may still be nonzero. The positive UV and UVU rows remain nonzero certificates.',
  'falsifier': 'Multiplication by three is a nonzero elliptic homomorphism with zero differential.',
  'preserve_raw_evidence': True},
 {'id': 't400-review-geometry-ext-concentration', 'severity': 'mandatory-derivation-order-qualification',
  'consumer_ordinals': [24, 32],
  'affected_fields': [{'path': 'campaign-code/theory400/geometry/geometry-derivations-v1.md', 'line': 45, 'phrase': 'unconditional numerical conclusion ... Serre-duality identity'}],
  'replacement_claim': 'The Euler pairing is 144 before the sheaf argument. After the normalized-graph/Lipman argument proves K0 is a coherent sheaf, Serre duality gives ext2=144-2ext0+2ext1; simplicity then gives ext2=142+2ext1. No arbitrary-perfect-complex version is claimed.',
  'preserve_raw_evidence': True},
 {'id': 't400-review-geometry-service-anchored-differences', 'severity': 'mandatory-output-description-qualification',
  'consumer_ordinals': [15, 22],
  'affected_fields': [{'path': 'campaign-code/theory400/geometry/geometry-derivations-v1.md', 'line': 100, 'phrase': 'every ordered point-difference torsion order'}],
  'replacement_claim': 'The service lists the n-1 anchored differences p_i-p_0, computes their exact orders, and returns their least common multiple, equal to the exponent of all point differences. It does not enumerate all ordered pairs.',
  'computational_result_changed': False, 'preserve_raw_evidence': True},
 {'id': 't400-review-geometry-moment-local-compatible-J', 'severity': 'retained-source-and-locality-guard',
  'consumer_ordinals': [20],
  'affected_fields': [{'path': 'campaign-code/theory400/geometry/moment-normal-v1.json', 'json_pointer': '/normal_frame'}, {'path': 'campaign-code/theory400/geometry/source-read-and-pins-v1.json', 'json_pointer': '/pins/4'}],
  'replacement_claim': 'Use source Definition 2.1 with Omega=-omega_can and the compatible product J, negative on the first Y factor. The rank-seven J-coordinate frame and connection are local on |q|<1 for the declared product metric. This does not identify the original five Fourier functions with a full normal frame.',
  'new_source_spans': [[282, 300], [322, 329]], 'preserve_raw_evidence': True},
]
write('qualification-findings-v1.json', {'schema': 'Theory400GeometryReviewQualifications-v1', 'automatic_promotions': 0, 'root_adjudication_required': True, 'preserve_sealed_primary_and_predecessor': True, 'findings': qualifications})

reviews = {
15: ('supported with service output qualification', 'Exact rational torsion arithmetic and the nonaffine same-open obstruction hold.', 'Declared integral period basis and MHS adapter required; no original full filtered/cup/nearby object.', ['service_and_remaining'], ['t400-review-geometry-service-anchored-differences']),
17: ('supported bounded written family exclusion', 'The unmatched-weight argument excludes every declared E3-constraint total fibre class.', 'No componentwise exclusion for disconnected fibres and no arbitrary-surface exclusion.', ['service_and_remaining'], []),
18: ('independently reconstructed finite types plus written CM argument', 'All seventeen primitive CM57 signatures exclude the prescribed simple CM19 factor.', 'The inherited order19 quotient obstruction and CM classification are inputs; other donors remain eligible.', ['service_and_remaining'], []),
19: ('retain bounded computational result', 'The negative modular screen rules out the exact 19683 integer graph-plane box.', 'No independent rerun of this unchanged finite screen; alternative fields/charts/surfaces remain open.', ['service_and_remaining'], []),
20: ('independent source and geometric reconstruction supported', 'Source signs, rank seven, Gram determinant, and eleven local connection coefficients are consistent.', 'Compatible signed product J, |q|<1, and declared metric; no six-term disk response or physical frame identification.', ['moment20'], ['t400-review-geometry-moment-local-compatible-J']),
21: ('supported fixed-curve written construction', 'The ruled normalization, degree -1 boundary sheaves, q-p translation, and Euler zero identity hold for the stated fixed nodal curve.', 'Collision p=q, walls, and universal 15/6 maps remain open; the separating-node lemma is not a substitute.', ['service_and_remaining'], []),
22: ('supported with service output qualification', 'Translation preserves the Abel map on degree-zero puncture divisors, and the exact extension exponents are valid.', 'No strict diagonal, physical recorder, full filtered chain map, or characteristic-three nearby comparison.', ['service_and_remaining'], ['t400-review-geometry-service-anchored-differences']),
23: ('written rational Chow upgrade supported', 'Exceptional surface corrections are divisor exterior products, and full Picard decomposition makes Pi_W annihilate them, yielding scalar twelve in Chow.', 'Hom(Eplus,Eomega)=0, actual reduced multiplicity two, rational coefficients, and original maps are required.', ['chow_projector','primitive_six'], []),
24: ('retained-choice divisors and simple-kernel Ext bound supported', 'Eight anti directions plus the old invariant rank ten supply the rational rank-eighteen span; the actual sheaf kernel has chi144 and Ext2 at least142.', 'Integral markings, explicit equations, full Mukai target, and other objects remain open; apply the sheaf proof before the Ext identity.', ['primitive_six','kernel_ext'], ['t400-review-geometry-ext-concentration']),
29: ('retained-choice algebraic existence supported', 'The pure primitive-six tangent type and O-PID argument give the required eight independent rational anti divisor classes.', 'No computed O-basis, period coordinates, degree matrix, or ordered integral Pham marking. The old tritangent screen is retained only within its stated line family.', ['primitive_six'], []),
31: ('retain exact algebraic model with comparison guard', 'The polarized F,V model and all-precision unit argument are internally sound.', 'No original Cech-gauge identification, formal-Lie resolution, or physical state map follows.', ['service_and_remaining'], []),
32: ('simple-kernel obstruction supported', 'The actual normalized-graph sheaf is simple, has Ext2=142+2Ext1, and cannot inject into HH_-2 of dimension28.', 'This is an obstruction for this kernel; full p and alternative perfect objects remain open.', ['kernel_ext'], ['t400-review-geometry-ext-concentration']),
33: ('retain exact second-jet calculation', 'The quadratic cube-root term is necessary for the genuine family; omitting it gives the stated second-order defect.', 'No proof of separate mixed Atiyah vanishing or identification of the three original Cech directions.', ['kernel_ext'], []),
43: ('written quotient detector supported with inherited arithmetic input', 'The norm theta detector is 8 phi(0,t), hence nonzero on the inherited order-five cycle despite zero numerical pairings.', 'The finite-field CH0/Albanese theorem and the inherited actual t remain input; no characteristic-zero state realization.', ['service_and_remaining'], []),
47: ('nonzero Hermitian correspondences independently supported', 'The full residue group average certifies UV and UVU as nonzero maps to the stated elliptic receiver.', 'Zero differentials are inconclusive; no F3 descent, full integral Hom, or prescribed CRT/degree target.', ['hermitian'], ['t400-review-geometry-zero-differential']),
50: ('written quotient detector supported with parent left open', 'The new quotient cycle gives a concrete nonnumerical five-primary detector.', 'It does not classify arbitrary CH1(J11), all generators, or the original norm equality.', ['service_and_remaining'], []),
51: ('retain coefficient and quotient-transfer guards', 'Five-primary detail survives degree-two transport and is killed by rational or 3-adic coefficients.', 'Root twelve-factor Pic0 representation is a separately reviewed producer; no original rank-ten state/Cartier map.', ['service_and_remaining'], []),
57: ('written detector and odd-prime NS transport supported', 'Norm/Albanese detects the cycle, while NS transfer becomes invertible after inverting two.', 'Original integral Chow norm equality and arbitrary kernel remain open; no saturation at two.', ['service_and_remaining'], []),
68: ('supported as separate guarded families', 'The E3-constraint total-class obstruction and finite-field five-torsion candidate can both be retained.', 'Their coexistence does not supply a characteristic-zero lift or physical comparison; root Pic0 work is not new review credit.', ['service_and_remaining'], []),
69: ('nonzero explicit operand supported with target open', 'The explicit Hermitian maps replace unchosen existence operands, and the quotient supplies a new five-primary detector.', 'No prescribed isogeny, CRT at2/5, delta7 kernel, degree-one pair, or full Chow idempotent follows.', ['hermitian','service_and_remaining'], ['t400-review-geometry-zero-differential']),
}
tests = json.loads((G / 'per-test-results-v1.json').read_text())['records']
rows = []
for i, t in enumerate(tests):
    disposition, claim, guard, sections, quals = reviews[t['ordinal']]
    rows.append({'id': t['id'], 'ordinal': t['ordinal'], 'review_disposition': disposition,
       'current_test_ref': {**pin(G / 'per-test-results-v1.json'), 'json_pointer': '/records/' + str(i)},
       'replacement_current_claim': claim, 'mandatory_guards': guard,
       'review_derivation_sections': sections, 'qualification_ids': quals,
       'original_literal_predicate_closed': False, 'broader_parent_closed': False,
       'whole_binding_closed': False, 'native_ports': 0, 'native_composable': False,
       'formally_verified': False, 'automatic_promotions': 0, 'root_adjudication_required': True})
assert len(rows) == 20 and {r['ordinal'] for r in rows} == set(reviews)
write('per-test-advisory-v1.json', {'schema': 'Theory400GeometryIndependentPerTestReview-v1', 'count': 20, 'records': rows, 'automatic_promotions': 0})

source = ROOT.parent / 'poly-assist/sources/arxiv/2609.12033/source/main.tex'
source_lines = source.read_text().splitlines(keepends=True)
source_review = {
 'schema': 'Theory400GeometryIndependentSourceReview-v1', 'automatic_promotions': 0,
 'moment_source': {'pin': pin(source), 'read_only_mirror': True,
  'spans': [{'start_line': a, 'end_line': b, 'sha256': hashlib.sha256(''.join(source_lines[a-1:b]).encode()).hexdigest()} for a,b in [(282,300),(322,329)]],
  'finding': 'The declared mu=q and actual ambient sign convention make the immersion Lagrangian; local normal/metric calculation is source-compatible.',
  'source_action_ordinal': 11, 'test_ordinal': 20},
 'lipman': {'pin': pin(G / 'lipman-1969-rational-singularities.pdf'),
  'url': 'https://www.numdam.org/item/PMIHES_1969__36__195_0.pdf',
  'anchor': 'Proposition 1.2(1), printed pp.199-200, PDF pages 5-6 zero-indexed',
  'fresh_body_read': True, 'method': 'Web primary PDF open, proposition and proof lines193-223 verified; the local PDF digest is pinned.',
  'finding': 'Normal codimension-two points on a birational finite-type model above a rational surface singularity are rational; applying this to the normalized graph supports degree-zero structure-sheaf pushforward.'},
 'source_scope': 'The complete source actions stay open; this independent review checks the moment and rational-singularity hypotheses and reuses the primary campaign source provenance for the other bounded families.',
 'reading_admin_execution_credit': 0,
}
write('source-review-v1.json', source_review)

effort = {
 'schema': 'Theory400GeometryReviewFinishEffort-v1',
 'unit': 'Estimated normalized substantive review unit; not measured wall time and not independent receipt count.',
 'finish_agent_estimated_substantive_units': 12,
 'finish_agent_changed_execution_units': 4,
 'finish_agent_source_to_execution_units': 4,
 'rows': [
  {'family':'Chow/Ext/primitive-six written review and source verification','units':4,'changed_execution_units':0},
  {'family':'Moment source sign and connection adapter review','units':2,'changed_execution_units':1},
  {'family':'Changed finite service all-pairs oracle and CLI hostiles','units':2,'changed_execution_units':2},
  {'family':'CM19 simplicity and seventeen CM57 type reconstructions','units':1,'changed_execution_units':1},
  {'family':'Remaining guarded families and per-test mathematical adjudication advice','units':3,'changed_execution_units':0}],
 'predecessor_effort': 'No additional numeric estimate assigned. Its independent exact receipt is reused and attributed as the same review family; root must not double-count it.',
 'primary_lane_effort': 'The primary ledger estimates 46/80 source-to-execution units. This review does not turn that estimate into measured wall time or certify a campaign aggregate.',
 'serialization_reading_and_duplicate_receipt_credit': 0,
 'native_constructor_credit': 0,
}
write('effort-ledger-v1.json', effort)

inputs = [G / n for n in ['advisory-packet-v1.json','geometry-derivations-v1.md','per-test-results-v1.json','source-read-and-pins-v1.json','source-actions-v1.json','k3-curve-motive-and-ext-v1.json','hermitian-explicit-correspondence-v1.json','moment-normal-v1.json','puncture_one_motive_service_v1.py','changed-cm-families-v1.json','remaining-junctions-v1.json','effort-ledger-v1.json']]
inputs += [ROOT / 'campaign-code/theory399/geometry/geometry-derivations-v1.md', ROOT / 'campaign-code/theory400/review-geometry/independent_probes_v1.py', ROOT / 'campaign-code/theory400/review-geometry/independent-probes-v1.json']
packet = {
 'schema': 'Theory400GeometryIndependentReviewFinishPacket-v1',
 'baseline_commit': 'e29bcd4dff3378daeac027f34aec0ef8eeae48f9',
 'completed_utc': datetime.now(timezone.utc).isoformat(),
 'reviewer': '/root/t400_geometry_review_finish', 'predecessor': '/root/t400_geometry_skeptic',
 'scope': 'Complete independent geometry review of twenty primary tests, with exact input pins, four current-claim qualifications, source20 correction review and finite service guard audit.',
 'review_result': 'Primary new mathematics is supported with the specified qualifications and retained effectivity/source/receiver guards. No full original predicate or parent is closed.',
 'root_sole_authority': True, 'automatic_promotions': 0, 'native_ports': 0,
 'whole_parent_closures': 0, 'whole_original_binding_closures': 0,
 'source_review': pin(P / 'source-review-v1.json'),
 'derivations': pin(P / 'review-derivations-v1.json'),
 'qualifications': pin(P / 'qualification-findings-v1.json'),
 'per_test': pin(P / 'per-test-advisory-v1.json'),
 'independent_audit': pin(P / 'independent-audit-v1.json'),
 'question_freeze': pin(P / 'question-freeze-v1.json'),
 'effort': pin(P / 'effort-ledger-v1.json'),
 'input_pins': [pin(f) for f in inputs],
 'reuse_boundary': 'Predecessor independent norm averaging, valuations, Hodge convolution, and metric reconstruction were inspected and digest-verified, not claimed as fresh reruns by this finish agent.',
 'new_execution': '30 changed exact puncture cases against all-pairs oracle, 12 hostile public CLI cases, 17 CM57 signature and genus reconstructions, CM19 stabilizer, and exact input pin consistency.',
 'recurrent_lanes': {'blind_halo':'Root frozen packet inherited; no duplicate blind claim.', 'literature':'Fresh exact moment Definition 2.1 and Lipman Prop1.2 read; mirror remains read-only.', 'orthogonal_surprise':'CM19 primitive-type simplicity and nonseparating conductor guards inspected.', 'trajectory':'Evaluated as guard-only evidence for deterministic receivers; no learned promotion, model training, or native constructor credit.'},
 'remaining_debt': ['Explicit period-basis/map equations and primitive integral 2/3 gluing for the eight anti directions.', 'Full object p, ch3/ch4 Chow data, Ext1 and trace kernel, or an eligible different kernel.', 'Hermitian integral Hom, composition, CRT2/5, delta7 kernel and descent.', 'Original moment physical frame/connection comparison and six response terms.', 'Puncture full filtered cup/recorder and characteristic-three nearby comparison.', 'Collision/stability compactification and original fifteen/six push maps.', 'Original Chow norm equality and arbitrary kernel/generation questions.'],
}
write('advisory-packet-v1.json', packet)
manifest = {'schema':'Theory400GeometryReviewFinishManifest-v1','automatic_promotions':0,'files':[pin(f) for f in sorted(P.iterdir()) if f.is_file() and f.name not in {'manifest-v1.json','seal-v1.json'}]}
write('manifest-v1.json', manifest)
seal = {'schema':'Theory400GeometryReviewFinishSeal-v1','automatic_promotions':0,'advisory_only':True,'root_sole_authority':True,'packet':pin(P/'advisory-packet-v1.json'),'manifest':pin(P/'manifest-v1.json'),'counts':{'tests':20,'qualifications':4,'changed_service_cases':30,'hostile_CLI_cases':12,'CM57_signatures':17}}
write('seal-v1.json', seal)
for row in manifest['files']:
    f = ROOT / row['path']
    assert pin(f)['sha256'] == row['sha256']
print('PASS sealed geometry finish advisory: twenty tests, four qualifications; root alone adjudicates')

"""Seal the bounded independent review, without touching authoritative records."""
from pathlib import Path
import hashlib
import json

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
A=ROOT/'campaign-code/theory376/analytic'

def pin(path):
    p=ROOT/path
    b=p.read_bytes()
    return {'path':str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def write(name,obj):
    (D/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')

def own(name): return pin('campaign-code/theory376/review-analytic/'+name)

sources=json.loads((A/'primary-exposure-v1.json').read_text())
source_scopes=[
    (0,[(165,202),(205,235),(327,329)],'Ordinary jet chain rule, b-filtration and variance; all-weight invariant generation is not imported.'),
    (13,[(1007,1046),(1124,1170),(1368,1405)],'Finite first-moment hypothesis and independent shifted legs; original infinite-mean law is handled by local damping.'),
    (19,[(303,342)],'Leading heat terms cite BGO/Gilkey external constants; no universal P3/P4 verification claimed.'),
    (23,[(865,890)],'Quantum torus state-space convergence requires its actual order/metric maps; no automatic B-fibre transfer.'),
]
local_sources=[]
for idx,spans,purpose in source_scopes:
    item=sources[idx]
    p=item['primary_anchor']['path']
    actual=pin(p)
    assert actual['sha256']==item['primary_anchor']['sha256']
    local_sources.append({'paper_id':item['paper_id'],'file':actual,'read_spans':spans,
                          'receiver_use':purpose,'read_only_mirror':True,'full_source_certification':False})
write('source-import-review-v1.json',{
    'schema':'Theory376AnalyticIndependentSourceReview-v1',
    'automatic_promotions':0,'full_source_certification':False,
    'local_sources':local_sources,
    'haagerup_knudby':{
        'file':pin('campaign-code/theory376/analytic/haagerup-knudby-primary-v1.html'),
        'read_scope':'Section 2 radial recurrence; Theorem 3.1 universal-state proof, especially full C*(mu1) and [-1,1].',
        'receiver_use':'Recurrence and full-C* viewpoint; new signed-measure identity independently reconstructed.',
        'complementary_series_theorem_imported':False,
    },
    'theta_product':{
        'url':'https://dlmf.nist.gov/20.5.E3',
        'primary_browser_read':True,
        'date':'2026-10-11',
        'equation_verified':'theta3(z,q)=product_n (1-q^(2n))(1+2q^(2n-1)cos(2z)+q^(4n-2))',
        'author_transcription':pin('campaign-code/theory376/analytic/theta-product-primary-equation-v1.txt'),
        'receiver_guards':'Real q in (0,1), real angle, product flat torus; no variable-metric minimum theorem.',
    },
    'source_bytes_authority':'Byte equality authenticates local provenance, not every theorem or dependency.',
})

records=json.loads((A/'typed-records-v1.json').read_text())
companions=json.loads((A/'pending-companions-v1.json').read_text())
assert len(records)==len(companions)==10
assert {r['id'] for r in records}=={r['watched_producer'] for r in companions}
details={
 't376-analytic-whole-joint-sharp-scalar-reset':{
  'section':'1',
  'reconstruction':'Exceptional and generic radial recurrence, common universal negative-edge detector, toral antipode, dominated integration, CP iff PD, same-marginal entropy consequence.',
  'qualification':'Exact optimal scalar CP reset on marked LF570 x flat T4 with the original whole clock. No optimal entropy/complete-LSI conclusion; no fixed-B/E81 identification. k_min<=1 is needed for strict a_u<1.',
  'hostiles':['Reduced-norm localization cannot replace universal-norm localization.','The whole coefficient state need not be normal although its Fourier multiplier is normal.','A changed reference invalidates the entropy consequence.'],
 },
 't376-analytic-cusp-exact-Gamma-Poisson-physical-law':{
  'section':'2',
  'reconstruction':'Positive Frullani decomposition, low-mark uniform product mixture, independent exponential-rate mixture, compact density/derivative/score tails, zero/tail asymptotics and sharp Mellin strip.',
  'qualification':'Changed bounded Thorin-rate law; exact ideal sampler. Analytic Poisson-tail formulas are exact bounds, floating decimal diagnostics are not outward certificates. Finite-bit/native cost and original-vs-changed TV stay pending.',
  'hostiles':['Deterministic finite atom sums have all positive moments and cannot identify the cusp law.','The original clock has unbounded rate support and cannot use the same finite B construction.','Different B choices yield different count/mark representations of the same scalar law.'],
 },
 't376-analytic-fractional-characteristic-Stein-RKHS':{
  'section':'3',
  'reconstruction':'Uniform shifted envelope, absolute fractional integral, derivative-first inversion through an absolutely convergent beta integral, analytic continuation and mass-zero Laplace uniqueness.',
  'qualification':'New fixed 0<r<1 result; r=0 continuum is inherited Theory369. Characteristic on probabilities, not strictly positive definite on all signed measures. No finite-truncation characteristicness, selected fractional operator, or arbitrary unbounded feature mixture.',
  'hostiles':['delta0-delta1 makes direct undifferentiated inverse integration logarithmically divergent.','r=1 fails at x=0.','Reweighting an already computed Stein feature omits shifted inverse weights.'],
 },
 't376-analytic-unbounded-entangled-whole-jump-balance':{
  'section':'4',
  'reconstruction':'Exact Bell spectrum and partial transpose, reference-preserving direct sum, whole Levy integral, positive Tonelli energy balance, separate entropy and energy 1/J bounds.',
  'qualification':'Explicit changed block generator with original Psi, classical-block/M2-ancilla expectation and unbounded normal states. No general original81/ambient-state theorem or subtraction of infinite absolute entropies.',
  'hostiles':['Initial energy and absolute entropy diverge while integrated relative-entropy balance remains finite.','L2 initialization is false for the displayed family.','Actual generator/reference/core maps are required to move this result to another receiver.'],
 },
 't376-analytic-contact-conditioned-full-label-TV':{
  'section':'5',
  'reconstruction':'Decreasing midpoint-error telescoping, complete 2n multiplicity sum, whole-clock correction, normalization inequality and disjoint-cell reverse-kernel TV equality.',
  'qualification':'Fixed u=4, h>=1, actual complete signed/copy labels; maps are between diagonal observable algebras. Full central mass still vanishes. No fixed B(H) normal limit or uniform u down to 3 claim.',
  'hostiles':['Conditioning away vanishing sector mass cannot prove no mass loss of the full state.','Omitting signs or n copies changes the normalization and limiting law.'],
 },
 't376-analytic-contact-full-local-tensor-constructor':{
  'section':'5',
  'reconstruction':'Connection matrices, curvature commutators, all Riemann symmetries, first Bianchi identity, covector actions on every derivative slot; all ten arrays match entry-for-entry.',
  'qualification':'Complete tensors through declared derivative order four, fixed curvature convention and a^(m+2) homogeneity. Polynomial cost is understood in fixed finite output size, not uniformly in unbounded derivative order. Universal P3/P4 constants remain missing.',
  'hostiles':['Differentiating only the original tensor slots fails beyond first derivative.','Exact local arrays do not certify externally cited universal heat constants or global period maps.'],
 },
 't376-analytic-relative-B-compact-Dirac-module':{
  'section':'6',
  'reconstruction':'Fourier-block Clifford resolvents and finite B-rank norm approximation; infinite powers of one free generator give a quotient Lipschitz-ball separation.',
  'qualification':'B-module compactness, not norm total boundedness modulo B or scalar quantum metric convergence. Infinitely many distinct words a^j can be used; the hostile also has a selfadjoint real-part version.',
  'hostiles':['Infinite B coefficients survive finite Fourier truncation.','Subtracting B constants cannot remove first Fourier coefficient separation.'],
 },
 't376-analytic-critical-damping-normal-initializer-thresholds':{
  'section':'6',
  'reconstruction':'Critical L1 base pushed through the normal multiplier, shell Plancherel, actual logarithmic Psi asymptotic, positive spectral-edge mixture and negative-second-moment test.',
  'qualification':'Changed damping a=log(q)/2 and marked words: normal L1 all u>0, L2 iff u>1, bounded iff u>4. This does not remove the original a=0 obstruction or supply an initialized recorder.',
  'hostiles':['u=1 and u=4 endpoints diverge.','Finite pointwise edge values cannot stand in for an essential-supremum argument; positive near-edge spectral mass is required.'],
 },
 't376-analytic-actual-theta-weight10-full-filtered-transition':{
  'section':'7',
  'reconstruction':'Direct third-jet substitution for (z,w)->(z,rw), full lower terms, square generators, b-degree at most one, weight ten and evaluated affine cocycle.',
  'qualification':'Complete weight-ten transition for the three specified quadratic generators on the normalized nonzero theta overlap. No all-weight invariant-generation theorem or global full-module classification; characteristic zero, c/discriminant and cotangent variance stay explicit.',
  'hostiles':['Discarding L terms fails an exact substitution test.','The second-overlap lower term must be evaluated on transformed jets.'],
 },
 't376-analytic-weighted-angular-unital-conservative-flow':{
  'section':'7',
  'reconstruction':'Symbolic actual-density weighted divergence, compact complete flow and invariant state, skew core generator, exact flat non-Killing test.',
  'qualification':'Given smooth positive periodic mu is retained. State preservation and unitality do not imply Killing or heat intertwining; prescribed force/seam/pressure/native maps remain pending.',
  'hostiles':['Flat Lie metric derivative is 8*pi^2 at the origin.','Changing the density after choosing a vector field would not answer this actual-volume receiver.'],
 },
}
reviews=[]
for r in records:
    d=details[r['id']]
    reviews.append({
        'candidate_id':r['id'],
        'author_statement':r['statement'],
        'recommendation':'eligible for root admission as a guarded scoped result',
        'authority_recommended':'receiver-local written proof with fresh independent reconstruction and separately labelled exact symbolic checks',
        'blocking_issues':[],
        'independent_reconstruction':d['reconstruction'],
        'proof_section':d['section'],
        'candidate_qualifications':[d['qualification']],
        'hostile_controls':d['hostiles'],
        'remaining_operand':r['remaining_operand'],
        'parent_closure_recommended':False,
        'native_port_created':False,
        'semantic_executable':False,
        'formal_verification_claimed':False,
    })

review={
 'schema':'Theory376IndependentAnalyticReview-v1',
 'status':'sealed advisory; root mathematical adjudication required',
 'automatic_promotions':0,
 'author_advisory':pin('campaign-code/theory376/analytic/advisory-v1.json'),
 'author_seal':pin('campaign-code/theory376/analytic/seal-v1.json'),
 'required_author_qualifications':[pin('campaign-code/theory376/analytic/proof-qualifications-v1.md'),pin('campaign-code/theory376/analytic/proof-qualifications-v2.md')],
 'review_scope':{'scoped_candidates':10,'pending_companions':10,'additional_retained_chart':1,'selected_historical_incidences':6,'sealed_author_files_byte_checked':49},
 'blocking_issues':[],
 'candidate_reviews':reviews,
 'pending_companion_reviews':[
   {'candidate_id':p['id'],'watched_producer':p['watched_producer'],
    'recommendation':'keep pending','question':p['question'],
    'reason':'The reviewed scoped producer supplies no actual original receiver/native comparison; the recorded remaining operand is not discharged.'}
   for p in companions],
 'additional_chart_review':{
   'suggested_id':'t376-analytic-retained-Gamma-Poisson-chart-metric-fibre',
   'recommendation':'eligible for root admission with the metric-direction and density-conditioning qualifications',
   'statement':'Every fixed Poisson-count stratum has an invertible determinant-one retained polynomial chart with positive-simplex scalar fibres; full directed metrics differ from identity for n>=1, graph metric determinant is n+2, and changing B changes retained count/chart data without changing the scalar law.',
   'blocking_issues':[],
   'required_qualifications':[
      'For J=d(g,y -> x,y), J^T J pulls the Euclidean target metric back to input coordinates; transport of the Euclidean input metric to retained coordinates instead uses J^-T J^-1.',
      'Conditioning on retained rates gives product R_i exp(-R_i y_i); product h(y_i) is the rate-marginal density conditional on N=n.',
      'All component coordinate inequalities and mark/count laws remain part of the retained chart; integrating rates alone does not integrate jump coordinates.',
      'Countably many varying-dimensional strata are not a fixed-dimensional native variety, original EML/Fold object or an operation/history transport.'
   ],
   'evidence':[pin('campaign-code/theory376/analytic/retained-stochastic-chart-probe-v1.md'),own('independent-reconstruction-v1.md'),own('independent-exact-checks-v1.json')],
   'parent_closure_recommended':False,
 },
 'narrow_lifecycle_recommendations':[
  {'facet_id':'t375-analytic-actual-whole-reset-optimum',
   'recommendation':'may mark the literal integrated-base-floor improvement operand answered',
   'reason':'The actual whole clock has an exact maximal scalar CP coefficient strictly improving the old event floor, and its same-ancillary-marginal entropy consequence is proved. The literal test explicitly permits this integration route.',
   'residual':'Optimal entropy-production and complete-LSI constants, originalE81/fixedB/native transport and the two broad parents remain pending.',
   'full_historical_guard_checked':True},
  {'facet_ids':['370-frontier-analytic-inverse-weighted-Stein-feature-hostile','t370-analytic-inverse-weighted-Stein-feature-hostile'],
   'recommendation':'may retire only the literal finite-Exp(1) operator-reapplication/integrability operand',
   'reason':'The actual finite atom is treated directly for every 0<r<1,s>=0 including s=0; all four independently shifted two-leg terms have finite absolute expectations and cancel exactly.',
   'residual':'Retain the inherited incorrect-reweighting hostile and original-law/selected/native/full-parent questions. The finite atom is not identified with the infinite-mean clock.',
   'full_historical_guard_checked':True},
 ],
 'source_authority':'Bounded necessary source-mechanism reads and byte checks; not certification of all source assertions or cited dependencies.',
 'formal_verification_claimed':False,
 'native_ports_created':0,
 'broad_parent_closures_recommended':0,
 'candidate_qualifications':[
    'The two author append-only qualification files are mandatory parts of the reviewed statements.',
    'Exact analytic formulas and rational identities are distinct from floating quadrature, Monte Carlo and finite Fourier diagnostics.',
    'Read-only inspection and selected historical guard reconstruction do not certify campaign-wide coverage or lifecycle bookkeeping.',
    'The scalar CP optimum is not the optimal entropy/complete-LSI constant.'
 ],
 'review_artifacts':[own('independent-reconstruction-v1.md'),own('independent-exact-checks-v1.json'),own('input-byte-verification-v1.json'),own('selected-full-contexts-v1.json'),own('source-import-review-v1.json')],
 'recurring_lanes':'This is the fresh bounded skeptical-review lane assigned by root. Root owns the campaign halo/corpus/trajectory receipts and commitment closure checks; no duplicate campaign execution was performed.',
 'strongest_successor_frontier':'Optimal entropy beyond the sharp CP reset; actual original receiver and core transport; effective original-law/native evaluation; universal contact heat contractions once literal coefficients are supplied.',
}
write('final-advisory-v1.json',review)

files=[pin(str(p.relative_to(ROOT))) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',{
  'schema':'Theory376IndependentAnalyticReviewSeal-v1',
  'automatic_promotions':0,
  'author_seal':pin('campaign-code/theory376/analytic/seal-v1.json'),
  'advisory':own('final-advisory-v1.json'),
  'files':files,
  'immutable_versions':True,
  'root_only_promoter':True,
})
print(json.dumps({'advisory':own('final-advisory-v1.json'),'seal':own('seal-v1.json'),
                  'blocking_issues':0,'candidate_reviews':len(reviews),'pending_companions':len(companions)},indent=2))

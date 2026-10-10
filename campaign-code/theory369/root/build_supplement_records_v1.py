"""Serialize the root's explicit scoped decisions, never infer promotion."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
NOTE='campaign-code/theory369/root/supplement-adjudication-v1.md'
A='campaign-code/theory369/analytic/coverage-addendum/'
I='campaign-code/theory369/integral-history/coverage-addendum/'
T='campaign-code/theory369/review/integral/twirl/'
G='campaign-code/theory369/review/graph/'
C='campaign-code/theory369/review/continuity/'
records=[]


def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())


def admit(ident,claim,parents,guards,next_test,proofs,*,question=False,
          authority='independently-reconstructed-written',qualifies=None):
    records.append(dict(schema='ReviewedTypedMathematics-v1',id=ident,campaign='Theory369',
        record_kind='pending-question' if question else 'scoped-result',statement=claim,
        parents=parents,guards=guards,remaining_operand=next_test,
        original_completion_tests_pending=True,authority_class=(
            'accepted-pending-research-question' if question else authority),
        root_qualification=qualifies,origin='Root-selected supplement after independent mathematical review; no first-origin claim.',
        evidence=[pin(p) for p in dict.fromkeys([NOTE,*proofs])],
        semantic_executable=False,native_ports=0,full_parent_closed=False,
        automatic_promotions=0,formal_verification_claimed=False,
        receiver_scope_binding=False,native_input_inferred=False,
        status='pending-question' if question else 'scoped-result-with-guards'))


entropy=['gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla']
analytic_proofs=[A+'new-receiver-arguments-v1.md',A+'new-exact-shadows-v1.json']
admit('t369-upper-bounded-density-entropy-modulus-with-zeros',
    'On the actual normalized finite tracial fullG receiver, rho<=MI suffices: identical E marginals and d=||Q_u rho-Q_uF_R rho||inf<=1 give entropy difference<=d[5+3|log d|+3log(M+1)], including zero eigenvalues.',
    entropy,['Same actual normal UCP channels and E marginal.','Normalized finite tracial ancilla; actual supplied M>=1.','Positive-time cb estimate for quantitative error; no unrestricted unbounded stopping bound.'],
    'Bind the actual original81 state/channel/core or an unbounded uniform-integrability/energy error certificate.',analytic_proofs,
    qualifies='The prior positive lower-density bound is unnecessary for this stated upper-bounded class; historical proof remains valid.')
admit('t369-all-normal-tracial-Fejer-relative-entropy-convergence',
    'For every normal L1 density on the actual finite tracial fullG receiver and each fixed u>=0, D_E(Q_uF_R rho) converges to D_E(Q_u rho), including infinite values, by L1 approximate identity, data processing and norm lower semicontinuity.',
    entropy,['Actual Fejer map fixes E rho and commutes Q_u.','Araki normal-UCP DPI and predual-norm LSC explicitly imported; finite trace supplies faithful normal state.','Qualitative fixed-state/fixed-time convergence; no monotonicity inR, uniform rate, numerical stopping bound, nonnormal or typeIII trace formula.'],
    'Produce effective state-specific unbounded tail/energy control and actual original81/native receiver diagrams.',
    [*analytic_proofs,A+'new-foundation-and-postchange-source-pins-v1.json',A+'sources/araki1977-relative-entropy-II-primary.pdf',G+'independent-reconstruction-v1.md'],
    authority='independently-reconstructed-with-imported-Araki-foundations',
    qualifies='Partially integrates the accepted unbounded entropy question; quantitative control remains pending.')
admit('t369-tilted-jump-positive-acceptance-resource-floor',
    'The actual q_a rejection sampler has p_a=2aPsi_prime(a)>=(1-exp(-1))a/(a+4/3); expected proposals are at most its reciprocal, and p_a increases to1.',
    ['gamma-stein-jump','gamma-stein-charts','foxh-positive-heat-producer'],
    ['a>0; actual exponential proposal and independent acceptance/jump variables.','Samples tilted jump q_a, not original clock mu_u; no installed random primitive.'],
    'Supply certified stochastic primitives and typed original/selected-law dispatch with independent legs.',analytic_proofs)
admit('t369-compact-Laplace-control-does-not-bound-tail-moments',
    'Mixing epsilon of a distant atom into any compact probability changes every positive-axis Laplace value by at most epsilon while its p-th positive moment can exceed epsilon R^p without bound.',
    ['foxh-positive-heat-producer','gamma-stein-charts','object-variety-law-adapter'],
    ['Probability contamination control; p>0.','Transform comparison alone gives no TV, continued-Mellin or moment error.'],
    'Provide actual tail/uniform-integrability, density and normalization bounds for each stronger observer.',analytic_proofs)
admit('t369-additive-bar-augmentation-fails-normal-group-trace-binding',
    'The actual additive bar augmentation sends a nonidentity free unitary to1, whereas canonical tau_G sends it to0. It cannot be substituted for a trace-preserving normal algebra/state map.',
    ['group-tree-path-presentation','rdic-normalized-diffuse-gamma','retained-splitting-parallel-transfer'],
    ['Canonical tau_G(1)=1; Hilbert operator trace ofQ_u is separately infinite.','Additive chain comparison is not a CP algebra correspondence.'],
    'Construct a declared normal UCP or bimodule correspondence retaining unit, state, E and generator domains.',
    [*analytic_proofs,'campaign-code/theory369/integral-history/advisory-proof-v2.md'])
admit('t369-signed-SL3-rank7-scalar-twirl-literal-Gamma-entropy',
    'The actual signed Ind_K^SL3(F2)(chi) onC7 is irreducible, all49 matrix-unit averages give E(X)=Tr(X)I7/7, and its normal UCP projection generator yields Q_u=e^-uPsi(1)Id+(1-e^-uPsi(1))E with complete Araki entropy coefficient e^-uPsi(1).',
    ['discrete-lie-boundary-building','rdic-normalized-diffuse-gamma','gamma-relative-optimal-entropy','group-tree-path-presentation'],
    ['Declared M7 complex End algebra and tau7=Tr/7, not the integral module as a CP algebra.','Allnormal states/arbitrary VN ancilla, actual input-dependent marginal and imported Araki joint convexity.','Positive literal clock inherited; integralSL3 factors through mod2, Gamma(2) kernel retained.','No original81/fullG/building/native binding; unsigned permutation carrier has a different nonscalar expectation.'],
    'Supply a CP correspondence to one standing actual algebra with state/expectation/generator and finite-quotient diagrams.',
    [T+'finite-UCP-Gamma-entropy-proof-v1.md',T+'exact-receipt-v1.json',T+'exact-operators-and-twirls-v1.json',T+'source-guard-feedback-before-construction-v1.json'])
admit('369-frontier-signed-rank7-CP-correspondence',
    'Can the new finite signed End receiver connect by a declared CP correspondence to original81 or fullG with their retained state, fixed expectation and actual generator cores?',
    ['rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','discrete-lie-boundary-building'],
    ['Finite quotient and changed algebra carrier retained.','A positive unital map, not a signed lattice identification, is required.'],
    'Construct the actual bimodule/channel and allunit/state/E/core squares; test unsigned-reference and quotient-kernel hostiles.',
    [T+'advisory-v1.json',T+'finite-UCP-Gamma-entropy-proof-v1.md'],question=True)
admit('369-frontier-CM11-good-prime-saturated-stabilizer',
    'Can actual CM11 good reduction, a common faithful good realization prime and rational cycle weights generate the saturated even character kernel and eliminate finite residual stabilizers?',
    ['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor'],
    ['Source finite-field/good-prime/Tannakian hypotheses are not established on complexCM11.','Integral saturated character kernel required; rational rank misses finite mu2 residuals.'],
    'Construct actual good reduction/Frobenius/prime and rational cycle-weight certificates, separately from cubic/KS target correspondence.',
    ['campaign-code/theory369/geometry/coverage-addendum/additional-source-guard-v1.json'],question=True)
admit('369-frontier-cubic329-all-seven-full-chart-Hensel',
    'Continue all seven outside-directrix literal cubic329 plane seeds in full nine-variable Grassmann charts: three mod4 and four mod9, retaining old bounded chart failures.',
    ['hodge-cubic329-producer-growth','cubic329-planes-away-directrix','hodge-cubic329-target-membership'],
    ['Only finite first-order lifts constructed.','No characteristiczero/infinitepadic/ramified cycle or independent target pairing yet.'],
    'Construct higher compatible or ramified lifts on each of the seven seeds, then actual characteristiczero cycle and marked target residual moduloV.',
    ['campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json','campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json'],
    question=True,qualifies='Append-only refinement of old five-seed Hensel proposal; preserve earlier Schubert-cell bounds.')
admit('t369-nonconstant-density-nested-bracket-derivative-hostile',
    'For the declared naive coordinate brackets, {w,{z,w}_r}_r=-r*rprime and {w,t,{z,w,t}_r}_r=r*rprime. Nonconstant density creates higher derivative terms missed by a determinant-only grammar.',
    ['eml-generator-completeness-invariant','poly-work2-polynomial-extension','376-eml-affine-jet'],
    ['Coordinate ordered operation and specified orientation only.','Exact polynomial control r=1+x+x²; actual theta scalar has its own overlap/domain.','No global native tensor law or originalpoly chart adapter.'],
    'Construct complete chart/volume/connection transport and its signed boundary compatibility on original marked poly.',
    [I+'mathematical-qualification-v1.md',I+'changed-density-and-adjoint-receipt-v1.json'])
admit('t369-weighted-PDE-stationary-adjoint-and-empty-norm-hostile',
    'The displayed source P^(1,2,alpha) derivative index set is empty. Independently, L=dxx+sin(x)dx has stationary dual exp(-cos x); ordinary-mean-zero forcing can accumulate nonzero dual mean and prevent decay.',
    ['recorder-native-chain-forcing-observer','poly-affine-metric-distortion','object-jacobian-metric-gamma-rdic'],
    ['Literal source norm qualification separate from independent periodic drift hostile.','mu>1, zero initial state, prescribedforcing; actual adjoint/work/metric/domain retained.','Skew half-divergence B1!=0 is not a unital Markov generator.'],
    'Supply genuine weighted parabolic norm, actual adjoint-compatible forcing/domain and initialized observation map.',
    [I+'mathematical-qualification-v1.md',I+'changed-density-and-adjoint-receipt-v1.json',I+'new-native-source-pins-v1.json'])
leads=json.loads((ROOT/I/'followup-leads-v1.json').read_bytes())['records']
for lead in leads:
    admit(lead['id'],lead['question'],sorted({b['parent'] for b in lead['existing_parent_facet_bindings']}),
        lead['full_source_guards']+lead['exact_controls_and_hostiles'],lead['proposed_first_construction'],
        [I+'followup-leads-v1.json',*[p['path'] for p in lead['local_control_refs']]],question=True)
admit('t369-real-algebraic-derivative-DAG-graph-dimension-and-metric',
    'Allfinite h derivatives have rational polynomial graphs with positive D=1+3t² denominators. The full shared real DAG graph is smooth/Nash diffeomorphic toRd, rankd, with Euclidean g=I+J^T J,detg>=1 and infinite whole-space volume ford>=1; minimal h graph hasg(0)=2.',
    ['eml-generator-laws','eml-generator-completeness-invariant','object-variety-law-adapter','object-jacobian-metric-gamma-rdic','compiler-definable-algebraization'],
    ['Finite rational real DAG, declared derivatives, unique real branch and shared auxiliary nodes.','Imported RCF QE; no general native solver executed.','Smooth/Nash, not polynomial affine-space isomorphism; complex cubic has three branches at0.','Metric depends on pinned DAG/ambient embedding; duplicate equalh node changesg(0)to3.','No normalized probability, originalpoly/Gamma/CP/CM or native adapter.'],
    'Supply original native expression/dimension receiver and presentation/metric/prior comparison without discarding retained choices.',
    ['campaign-code/theory369/root/real-algebraic-derivative-graph-metric-v1.md',G+'independent-reconstruction-v1.md',G+'exact-controls-receipt-v1.json'],
    qualifies='Accept root graph-isomorphism wording only in the smooth/Nash real sense; retain exact embedding.')
lead=json.loads((ROOT/G/'advisory-v1.json').read_bytes())['accepted_pending_leads'][0]
admit(lead['id'],lead['question'],lead['parent_ids'],
    ['Pinned real DAG/ambient metric; value equality does not fix presentation.','Different metrics/volume densities remain explicit; canonical quotient/weighting rule not supplied.'],
    lead['first_actual_test'],[G+'advisory-v1.json',G+'independent-reconstruction-v1.md'],question=True)
admit('t369-finite-positive-Gamma-sum-Mellin-Dirichlet-factorization',
    'For finite independent Xi~Gamma(ai,thetai), A=sumai, the SUM Mellin is Gamma(A+s-1)/Gamma(A) times E_Dir(ai)[(sumthetaiPi)^(s-1)], with literal stripRe(s)>1-A and simple continuation poles; equal scales give theta^(s-1)Gamma(A+s-1)/Gamma(A).',
    ['foxh-positive-heat-producer','gamma-stein-charts','object-variety-law-adapter'],
    ['Finitepositive shapes/scales, real-positive logarithm for complexpowers.','Product Laplace ofindependent sums differs fromproduct Mellin ofindependent products.','Finite-mean law; no original infinite-clock/Mellin/TV/FoxH transfer.'],
    'Compare actual finiteatom and originalclock Mellin/remainder on declared strips with tail control, not compact Laplace error alone.',
    [C+'finite-Gamma-sum-Mellin-qualification-v1.md',C+'finite-Gamma-sum-Mellin-controls-v1.json'],
    qualifies='Corrects prospective integral facet127 finiteGamma-convolution Mellin product operand without rewriting old evidence.')

value=dict(schema='RootSelectedReviewedSupplementInput-v1',records=records,automatic_promotions=0)
raw=(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
p=ROOT/'campaign-code/theory369/root/supplement-records-input-v1.json'
if p.exists() and p.read_bytes()!=raw:raise ValueError('Frozen selected records changed')
p.write_bytes(raw)
print({'records':len(records),'scoped':sum(r['record_kind']=='scoped-result' for r in records),
       'pending':sum(r['record_kind']=='pending-question' for r in records),'sha256':sha256(raw).hexdigest()})

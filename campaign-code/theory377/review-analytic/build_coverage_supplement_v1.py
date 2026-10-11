"""Freeze actual bounded guard probes; do not turn plans into executions."""
from pathlib import Path
import gzip,json,hashlib,collections
P=Path(__file__).resolve().parent
A=P.parent/'analytic'
ROOT=P.parents[2]
def read(n):
    b=(A/n).read_bytes()
    return json.loads(gzip.decompress(b) if n.endswith('.gz') else b)
def dump(n,x):
    b=json.dumps(x,indent=2,ensure_ascii=False).encode()
    (P/n).write_bytes(gzip.compress(b,mtime=0) if n.endswith('.gz') else b)
def pin(path):
    p=Path(path); b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_absolute() else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
inp=read('full-input-v1.json.gz'); facets=read('facet-passes-v1.json')
groups=[]; assigned={}
def add(code,indices,producer,derivation,result,missing,kind='blocked-composition-with-exact-missing-input'):
    for i in indices:
        assert i not in assigned,(i,code,assigned.get(i))
        assigned[i]=code
    groups.append(dict(probe_id=code,facet_indices=indices,tested_current_producer=producer,
                       completed_receiver_local_derivation=derivation,
                       actual_result=result,exact_missing_input_class=missing,
                       disposition=kind,unrestricted_impossibility_claimed=False,
                       evidence=[pin(P/'independent-reconstruction-v1.md')],automatic_promotions=0))

add('reference-coarsening-versus-fixed-smooth-force',[0,1,3,4,5,7,10,11,16,168,180,206,210],
    'The new marked reference change C(g2,y,z)=(g2+sum(z),y).',
    'On k>=1 extra-jump strata DC kills e_zj-e_g2; the refined graph metric gives that vector energy 2 and every pulled old metric gives energy 0. P(k>=1)=1-exp(-u theta log(B2/B1))>0. Thus C is neither an invertible fixed-dimensional smooth flow nor a full-metric isometry.',
    'The proposed Gamma reference change fails the invertibility/full-tensor input to the literal transport, pressure and swept-prism receiver. A scalar sum law supplies no vector field v, pressure p or externally prescribed force. The exact kernel, not an absence-of-search argument, defeats this particular replacement.',
    'The registered weighted transport/prism/force producer must provide a fixed carrier, div(mu v), prescribed force-minus-acceleration and boundary data. No general nonexistence of other flows is asserted.')

add('initialized-recorder-versus-random-count-history',[2,15,35,114,124,151],
    'The retained B1/B2 coupling and the exponentially selected original clock.',
    'Reference refinement changes N by an independent positive-mean Poisson count and preserves the old list; selection changes each positive spectral value from Psi(lambda) to Psi(c+lambda)-Psi(c). Neither operation defines the deterministic initialized machine update or a map of its marked word alphabet.',
    'A retained random list is a concrete history, but its independently added labels are not the original initialized recorder transition. The tested composition stops at the missing alphabet/update map; it does not bypass the original a=0 normal-initializer obstruction.',
    'The existing initialized machine/blank recorder/native-history commitments must supply the actual initial state, decoder and conjugacy on each generator.')

add('selected-Nielsen-marking-test',[12,44,109],
    'The selected multiplier Psi_c on the marked LF570 word generator.',
    'A Nielsen replacement g1 -> g1 g2 changes the displayed generator length from 1 to 2. Psi_c is strictly increasing because its Levy integrand is positive; hence Psi_c(1)<Psi_c(2). The identity-on-labelled-word map therefore fails the heat square after this replacement.',
    'Positive exponential selection does not make word heat Nielsen invariant. This is a new direct test with the changed selected multiplier. The compact connection alpha+dx/2, pulled complex structure and flat twist are different geometric operands and are not furnished by this word calculation.',
    'A marked Nielsen SLP action, original chain/history map and any separate connection/flat-line transport from the existing Nielsen commitment remain required.',
    'bounded-obstruction-on-declared-marked-map')

add('diagonal-channel-versus-original-algebra-core',[8,9,13,14,18,30,31,33,36,37,38,39,46,47,48,49,50,51,53,54,105,112,113,115,127,128,130,131,132,133,136,137,138,140,143,145,146,148,153,156,161,201],
    'The new full-label diagonal binning/reverse kernels and scalar reset remainder.',
    'On a two-dimensional off-diagonal test, D(e12)D(e21)=0 whereas D(e12 e21)=e11. A diagonal state comparison therefore does not preserve the actual noncommutative product. Its codomain contains label functions, not the original Sobolev-domain matrix units or a map into the fixed E81 range.',
    'The new diagonal comparison can transport its declared probabilities. It fails as the proposed whole algebra/product recovery, and the packet supplies no addressed original generator/core map. Relative fixed-B or signed/full-free information cannot be recovered by calling the diagonal kernel a native adapter.',
    'The binding’s registered state/E/core/metric producer must provide an actual channel or correspondence on its full original algebra and domain. This does not reject other noninjective CP pairs or bimodules.',
    'bounded-product-obstruction-plus-registered-missing-core')

add('original81-fixed-space-dimension-test',[32,125],
    'The changed unbounded block heat system proposed as a whole original81 heat receiver.',
    'The first 82 block projections are independent and fixed. Any heat-intertwining linear injection sends them to independent vectors in Fix(original heat)=range(E81), whose dimension is 81. Rank 82<=81 is impossible.',
    'The entire changed block system has no injective heat-intertwiner into the unamplified original system. This is the tested transport class only; a declared ancilla, a noninjective map or a restricted finite block system changes the hypothesis.',
    'The existing original81 state/core commitment must supply a different declared transport class with reference and generator squares.',
    'bounded-obstruction-on-declared-unamplified-injection')

add('whole-reset-versus-optimal-original-entropy',[21,22,23,24,25,27,28,34,40,41,42,43,45,103,104,107,108,110,116,117,120,121,122,126,134,135,141,149,154,157,158,159],
    'The new alpha_R extraction and actual free-generator tangent on LF570 tensor flat T4.',
    'The cutoff UCP decomposition proves decay to the same ancillary marginal with lower rate alpha_R>0; the faithful perturbation 1+epsilon Re(u_g) proves alpha_opt<=2Psi(1). The construction uses scalar E, flat I4 and the declared word marking. Original E81 fixes 81 independent directions, so replacing scalar E by E81 changes the zero-mode subspace.',
    'This supplies a new honest interval on the named flat joint receiver. It does not compute the variational infimum, a general full-metric eigenpair, a fixed-B relative constant, or a source complete LSI2. The changed zero modes give a concrete failed direct transfer, not a global entropy no-go.',
    'The corresponding registered original metric/state/reference producer and actual entropy variational directions or eigenpair certificate remain missing.',
    'proved-scoped-rate-interval-with-failed-original-reference-cast')

add('reset-inequality-versus-endpoint-equality',[6,118,119,123,129,139,142,144,160],
    'The same-marginal whole-Levy entropy contraction and the 82/81 route obstruction.',
    'The proof uses convexity and data processing, which yield an inequality and allow a strict defect. It gives no identity D(rho_0)-D(rho_T)=integral I and no state-specific entropy-tail modulus. Importing the changed block equality by a whole-system injection also fails the 82/81 rank test.',
    'The proposed use of the new lower rate as an original unbounded endpoint/energy equality is rejected. Endpoint entropy and integrated jump energy are separate missing operands even when both are nonnegative; finite marginal p moments are not an entropy convergence certificate.',
    'The existing original-state endpoint/energy commitment must supply its actual approximants, entropy uniform integrability, integrated nonlocal energy and the state/E/core map.',
    'blocked-equality-transport-with-independent-missing-limits')

add('selected-full-operator-and-characteristic-family',[20,59,60,61,63,69,77,81,83,92,99,102,164,165],
    'The new positive exponential selected fractional feature and hard-interval corrected feature.',
    'Exponential selection changes the integral kernel to exp(-cy)k(y); differentiate-first fractional inversion gives injectivity for every fixed 0<r<1. For [a,b] the lower flux J_a is strictly positive and d_a=x-J_a/p; the Exp(1) hostile gives d_a=x-a. Omitting J_a leaves residual a E f>0. The squared envelope behaves as Gamma(1-r)^2 near r=1.',
    'The selected fractional clause is answered for each explicitly marked c>0. Arbitrary selectors, r=1, nonintegrable infinite mixtures, hard-selection uniqueness and a-down-to-zero uniformity are not answered. The operator is applied before inverse weighting and both randomized product legs remain independent.',
    'The existing selected-law/native-test commitment still needs the literal selector-specific density or conditional normalizer, hard-selection uniqueness/resolvent bounds and executable stochastic/test ports.',
    'proved-selected-clauses-plus-explicit-remaining-family-guards')

add('finite-bit-CDF-versus-continuous-native-sampling',[65,68,71,72,98,100,163,196],
    'The new dyadic CDF-table contract and positive Volterra CDF recursion.',
    'The categorical table has TV<=m(eta+2^-b) to Q_*P. Any finite-string physical output has countable support and TV=1 to the continuous law. Monotonicity and H0,H1 bound the recursion error by K(H0+H1*x)d, after separate oracle errors.',
    'A terminating computable CDF algorithm and honest rounded-law interface are supplied. They do not constitute a practical outward implementation, a density/score port, or exact continuous finite-bit sampling. This directly rules out the finite-output interpretation of the requested continuous sampler.',
    'The existing native/CDF/density implementation commitment must supply actual outward routines and a requested error/cost run; lazy-real exact semantics require a different output interface.',
    'proved-rounded-law-contract-and-countable-support-obstruction')

add('fractional-coupling-versus-Mellin-and-FoxH',[55,57,64,66,67,70,73,74,75,76,78,80,84,85,86,94,95,96,97,101],
    'The new common gamma-random-measure coupling of original and changed clocks.',
    'The shared low random sum cancels, yielding finite E|X-Xplus|^p for p<1; the individual p moments diverge for p>=1/2. The measures have different total Thorin masses, so their logarithmic Laplace slopes differ. These are positive-real probability estimates, with no complex continuation or inverse-Mellin contour in their construction.',
    'Literal original/changed equality is refuted. The coupling does not supply Mellin endpoint subtraction, pole multiplicities, continued branches, Fourier normalization, or a whole-density/TV bound. In particular the unbounded observer x^p cannot be evaluated by subtracting marginal infinities.',
    'The registered original FoxH/Mellin evaluator needs the explicit continued remainder, contour and tail/normalization certificate on its literal strip and requested output.',
    'proved-law-separator-and-bounded-observer-comparison-only')

add('outward-cost-and-native-operation-dispatch',[56,62,87,88,89,90,91,93,239],
    'The new CDF-oracle table and marked Gamma/Poisson construction.',
    'The supplied operation count is b fair bits and m CDF calls; Gamma, Poisson, log-rate and interval-integration operations are explicit prerequisites. No executed outward interval evaluator is present in the sealed analytic packet, whose candidates all have semantic_executable=false and native_ports=0.',
    'The requested practical certified run cannot execute against the frozen backend from this packet alone: its required CDF oracle/native random primitives are absent. This is an actual guard-dispatch rejection, not evidence that such implementations are impossible. Duplicated binding receipts are one proof family, not training examples.',
    'The existing practical evaluator/native random-operation commitments must supply callable outward routines and one measured requested error/cost execution.')

add('original-changed-bounded-observer-cost',[79,82],
    'The original/changed common-Gamma coupling and root observer qualification.',
    'Equation (4) has finite middle, upper-tail and low-excess integrals for p<1. For bounded p-Hölder f it gives |E f(X)-E f(Xplus)|<=C E|X-Xplus|^p. For f=x^p and p>=1/2 both marginal expectations diverge, so the same unqualified expectation subtraction is invalid.',
    'A whole-law bounded-observer comparison is now available, beyond compact Laplace control. It supplies neither a small requested outward numeric bound nor a total-variation/density certificate.',
    'The existing bounded-observer optimization/native atom-law commitment still needs a useful outward cost evaluation and its specified stronger observer.',
    'proved-new-observer-bound-with-hostile-unbounded-test')

add('full-reference-refinement',[166],
    'The marked B1/B2 Gamma reference coupling.',
    'Draw extra count Pois(u theta log(B2/B1)), original b mark U/theta, R log-uniform on [B1,B2], and Y~Exp(R); exchangeably interleave tagged old/extra lists. G1=G2+sum(extra Y) and reverse coarsening are exact. The full marked intensity splits at R=B1.',
    'This completes the marked generative coupling and its deterministic reverse direction. Conditional forward generation from an already supplied G1 remains an unimplemented bridge, and count-stratified charts remain distinct from a single native variety.',
    'The existing chart/native-operation commitment must supply the effective conditional Gamma/CP bridge and actual original operation/history/integral map.',
    'proved-scoped-marked-coupling-with-forward-bridge-debt')

add('full-metric-versus-scalar-sum',[26,167,169,171,190,192,203,205,207],
    'The retained sum chart, graph metric and the new reference coarsening.',
    'For n jumps the graph metric is I+11^T with determinant n+2; after k extra jumps it has determinant n+k+2. Coarsening has k-dimensional kernel with refined energy 2 and pulled-old energy 0 on e_z-e_g2. D2 of the affine coordinate map is zero.',
    'Equality of the scalar physical sum cannot identify full density tensors, graph priors, higher nonlinear tensors or orientation/filler data. The rank and positive-energy defect is explicit; determinant-one coordinate replacement cannot repair it.',
    'The existing full-tensor/state/form/orientation producer must give the actual target tensor, common prior and oriented map on its named carrier.',
    'exact-metric-kernel-obstruction-on-the-proposed-coarsening')

add('finite-choice-versus-Poisson-count',[52,212,213],
    'The new retained extra-count law.',
    'For u theta log(B2/B1)>0 the count has positive probability at every nonnegative integer. Its count entropy and labels therefore are not the finite 27-choice or marked native grid fibre, even when a scalar cochain or physical sum has collapsed.',
    'A count-labelled sampler cannot be identified with the requested native finite choice fibre without an actual marked quotient/kernel. Its Shannon count cost is distinct from the fixed native cochain-orbit objective.',
    'The registered native power/grid choice commitment must supply the finite marked label map and original metric/history square.',
    'concrete-label-law-mismatch')

add('ordered-history-operation-test',[17,170,172,181,182,193,147,155,228,230],
    'The ordered retained reference chart and scalar coarsening.',
    'Take Heisenberg marks H(1,0,0) and H(0,1,0): their two products differ in the central entry, while their scalar positive marks have the same sum 2. Coarsening a list to its sum erases this tested operation/history distinction; exchanging labels also does not choose a missing degree-7 unitary completion.',
    'The sum is a valid commutative physical-time observer. It cannot serve as the proposed faithful ordered-operation/Fold/loop-history receiver, Nambu identity checker or partial-domain law by scalar equality alone.',
    'The corresponding registered ordered-operation, finite-extension, partial-law or compact geometric commitment must supply its actual marked multiplication/domain and history adapter.',
    'exact-ordered-operation-separator')

add('Work2-objective-interface',[173,175],
    'The analytic physical-sum coupling and the marked count distribution.',
    'The coupling preserves a scalar X and has no entries indexed by the original 84/324 Work2 equations, primitive faces or target periods. Changing B changes expected count by u theta log(B2/B1) without changing the scalar X law, so count entropy cannot be the invariant original Work2 optimization objective.',
    'The analytic producer fails the proposed automatic multistar/global-objective identification. This does not reject the separate actual integral-lane optimizer; that producer must be bound with its own certificates.',
    'The existing Work2 commitment requires its actual constraint matrix, primal/dual optimizer and native period marking; cross-line certificates are root integration inputs.')

add('Floer-native-geometric-inputs',[174,177,221],
    'The count-stratified positive Gamma/Poisson graph and reverse coarsening.',
    'Each fixed positive-coordinate stratum is contractible and noncompact; random count change has nonzero probability of changing its dimension. The specified construction includes no symplectic form, Lagrangian brane, spin/local-system datum, Novikov coefficient or pseudoholomorphic moduli space.',
    'Its scalar probability equality fails the literal input signature for a Floer product or quilt correspondence. Contractibility and variable dimension explain why this particular graph is not already the requested compact marked brane receiver.',
    'The registered moment/Floer commitment must supply actual branes, common potential, coefficient/degree data and compactness/regularity of the counts. Other geometric constructions remain open.')

add('common-prior-channel-test',[176,195],
    'The same deterministic reference coarsening applied to two supplied priors.',
    'For a declared probability P and Q=fP, C_*Q has Radon-Nikodym derivative E_P[f|C] relative to C_*P, by integrating bounded test functions of C. Independent re-selection of the two priors need not satisfy this identity. It is the exact likelihood transport for the new common C.',
    'The common-kernel clause can be supplied conditionally on actual original priors and their map into this chart. The analytic packet contains no such Fermat/RDIC-to-chart map or original reference density, so that composition stops at those explicit missing operands.',
    'The registered common-Fermat-prior/native-state commitment must provide P,Q and the same addressed original kernel.',
    'proved-conditional-likelihood-transport-plus-missing-original-map')

add('ramification-is-not-repaired-by-extra-labels',[178],
    'Appending the independent rate/count labels from reference refinement to a ramified spin-fibre map.',
    'For a map with DF(v)=0 at ramification, the extended product F times Id has derivative (DF,Id) and still kills (v,0). Appending independent labels does not invert the original derivative or restore its missing jet.',
    'The proposed bookkeeping enlargement preserves the rank-deficient spin-fibre direction. It supplies no native operation law, brane or Hodge transport.',
    'The existing ramified spin/native jet commitment must give an actual altered geometric map or retain the ramified relation.',
    'exact-product-derivative-obstruction')

add('contact-critical-moving-probability',[179,200,204,233,244,245,248,249,252,253],
    'The full-multiplicity uniform contact asymptotics and label kernels.',
    'Uniform e=O(h^-2),d=O(h^-1) and toral Riemann convergence give central mass K/(K+kappa), delta log n => Exp(1), and full-label binned TV<=e+d(1+e). Every fixed finite-n projector still has vanishing conditional mass; copy/n convergence is weak and cannot be TV.',
    'The two-sector moving diagonal probability and near-critical uniformity are new actual constructions. Exactly u=3 remains divergent; a fixed-Hilbert normal state, no-mass-loss source theorem, native period map or noncommutative heat intertwiner is not supplied.',
    'The existing contact/native RDIC commitment must give its actual geometric or original-algebra response map and the retained period/core marking.',
    'proved-scoped-critical-crossover-and-moving-diagonal-comparison')

add('symplectic-versus-unit-determinant-chart',[183,198],
    'The actual n=3 retained replacement (g,y1,y2,y3)->(x=g+y1+y2+y3,y1,y2,y3).',
    'For the displayed standard paired form dg wedge dy1+dy2 wedge dy3, pullback of dx wedge dy1+dy2 wedge dy3 adds dy2 wedge dy1+dy3 wedge dy1. Its determinant is 1 but this two-form difference is nonzero.',
    'The reference/sum coordinate replacement fails the proposed automatic Hamiltonian or symplectic identification. Additional coarsening has a derivative kernel as well. Equal volume and law do not supply periods or a Hamiltonian moment map.',
    'The existing cubic/Hamiltonian/moment-graph commitment must specify and check its actual symplectic form and period map.',
    'exact-two-form-hostile-on-the-new-chart')

add('nonlinear-third-jet-versus-affine-random-chart',[184,202,209,231,232],
    'The actual affine coordinate and reference-coarsening maps.',
    'Both maps have D2=D3=0 on every fixed count/rate stratum. A nonlinear coordinate change z2->z2+z1^2 has nonzero second derivative, and its induced full third-jet law contains lower-jet products absent from this affine producer.',
    'The analytic chart does not supply the nonlinear lower-jet cocycle or invariant module needed by the literal ruled/theta receiver. This is a failed candidate interface, not a claim that the independently constructed geometry-lane full jet module is absent.',
    'The registered nonlinear ruled/theta/EML commitment must provide the full transition and lower filtration, with its dual convention; root may bind the separate geometry producer.')

add('native-inverse-DAG-versus-conditional-probability',[19,58,162,185,191,215,216,219,220],
    'The exact generative reference refinement and regular conditional forward kernel.',
    'The supplied construction uses Gamma/Poisson random draws and analytic integrals; its inverse direction from an already given G1 is only a regular conditional probability. The sealed candidates declare no native random port and no semantic executable. Conditional expectation on a genuine nontrivial fibre is not multiplicative: E(f^2|C)-(E(f|C))^2 is the conditional variance.',
    'A real conditional law is not an admitted deterministic EML/HSI inverse or a ring inverse. The typed native operation dispatch is blocked at explicitly missing primitives, and scalar-law equality cannot discharge generic operation classification.',
    'The existing EML/HSI/native-inverse commitment must supply the admitted operations, branch/domain predicates, expression and effective conditional bridge.')

add('finite-germ-versus-nonlocal-jump',[217,218,256],
    'The selected integral operator with kernel exp(-cy)k(y)>0.',
    'For any requested finite jet order k at x0, take the analytic nonnegative test f(x)=(x-x0)^(2m)exp(-b x), with 2m>k and b>0. Its k-jet at x0 vanishes, but its selected jump integral equals a strictly positive finite integral of y^(2m)exp(-(c+b)y)k(y). Thus the operator value is not determined by that finite jet even among analytic tests.',
    'This direct changed-operator hostile blocks the proposed recovery from finite germ/three-jet data. The characteristic Laplace family uses global test values, not a finite-jet operation classifier.',
    'The existing germ/native operation commitment needs a global remainder or an operation-compatible full-function map; arbitrary analytic germ classification remains pending.',
    'exact-nonlocality-separator')

add('positive-product-versus-sum-history',[186],
    'Physical sum preservation in the new reference coupling.',
    'The two positive lists (1,3) and (2,2) have the same sum 4, products 3 and 4, and geometric means sqrt(3) and 2. Sum coarsening therefore loses both the product and the geometric-mean observer even at fixed count.',
    'The new sum-law equality cannot identify edge-product or weighted-chain metrics.',
    'The existing weighted-chain commitment must retain the actual product/rate list and its observer.',
    'exact-positive-list-hostile')

add('uniform-toral-normalizer',[187,188],
    'The toral trace under u in [3,4] and fixed ell.',
    'Compact uniform continuity plus the q3 lattice-annulus bound proves Zt/h -> Ct(u) uniformly. Combining with Zc gives the single normalized mixture K/(K+kappa); renormalizing each sector independently would discard this weight.',
    'Fixed-ell changing-u toral normalization and its actual sector mixture are supplied. The tail constant is ell-dependent, so simultaneous ell collapse and an original receiver map remain unproved.',
    'The existing moving-toral commitment must supply simultaneous-degeneration bounds and its native state/domain map.',
    'proved-uniform-normalizer-on-fixed-ell-receiver')

add('critical-clock-does-not-generate-curvature-invariants',[189,243,246,247],
    'The new critical trace-normalized probability law.',
    'Its normalization uses exp(-u Psi(lambda)) and depends on the extrinsic clock parameter u; the geometric heat coefficients of the fixed metric do not change when u is changed. A probability mixture coefficient therefore cannot be substituted for the geometric volume or universal curvature polynomial.',
    'The proposed normalization-based producer does not evaluate the missing full-tensor contractions or source P3/P4 constants. Existing pointwise tensors remain inputs; the new law supplies no coefficient convention.',
    'The registered contact curvature commitment needs the explicit universal source polynomial, full contraction and original integral-period/native map.')

add('singular-prism-versus-compact-selection',[194],
    'The new hard-selection identity on a positive-density interval.',
    'The explicit lower-boundary influx is J_a>0 and omission gives a positive residual. That already shows that transferring a selected identity across a cut without the actual boundary contribution fails; singular prism seams require their own trace and chain-boundary data.',
    'The compact a>0 identity cannot be pasted across an unspecified singular selected branch by ignoring its incoming term. No singular-chain image is constructed by the scalar operator.',
    'The registered selected-branch prism commitment must provide the actual seam trace, oriented chain and corresponding boundary term.',
    'exact-boundary-flux-hostile-and-missing-seam-producer')

add('integral-period-versus-contractible-count-stratum',[197,211,224,226,227,229,234,236,240,241,242],
    'A fixed positive Gamma/Poisson coordinate stratum and deterministic coarsening.',
    'At fixed count and discrete marks the positive-coordinate domain is contractible, so all positive-degree reduced integral homology and homotopy vanish. A continuous map from that stratum has zero induced positive-degree homology image. It cannot recover a nonzero marked period/cycle lattice or a higher native class merely by preserving the scalar sum. A disjoint union over counts does not add positive-degree cycles within these components.',
    'This particular stochastic graph cannot be a positive-degree period/cycle-surjective replacement for the original native carrier. It contains no addressed cellular boundaries, deck action or cycle-class realization. No obstruction to a different source with extra topology is asserted.',
    'The registered integral/native-cycle commitment must provide an actual marked cell/chain map and coefficient-correct periods; separate root/integral constructions remain eligible.',
    'bounded-H1-obstruction-for-the-proposed-count-stratum-source')

add('Kahler-source-receiver-test',[199],
    'The critical law on the actual real three-dimensional contact geometry.',
    'The contact carrier has odd real dimension and cannot itself carry a complex structure; the new diagonal measure construction does not change that manifold. Its escaping n coordinate also prevents a naive fixed-label tightness claim.',
    'The source Kahler/RCD/no-mass-loss hypotheses are not supplied by the new probability normalization. This rejects that source transfer on the unchanged contact receiver, not an explicitly changed even-dimensional complex carrier.',
    'The existing contact/source commitment needs the actual Kahler/RCD metric-measure receiver and its controlled map.',
    'exact-dimension-and-tightness-guard-rejection')

add('symmetric-product-versus-count-degree',[208],
    'The Poisson count label as a proposed degree of an effective divisor.',
    'A count n provides an integer but the retained coordinates are positive real summands and rates. No point of a curve, divisor, Abel-Jacobi map, polarization or Chow class is specified. The count alone cannot evaluate addition in the target symmetric product.',
    'The degree-only proposal fails its required marked-divisor input; same n is not an actual object law.',
    'The registered symmetric-product commitment must supply its curve, divisor points, addition morphism and original object/history adapter.')

add('alternating-form-versus-symmetric-metric',[214],
    'The new graph tensor I+11^T and reference coarsening.',
    'The graph tensor is symmetric positive definite, so its alternating part is zero. A nonzero integral alternating period/Riemann form cannot be identified with that tensor by relabelling entries; a marked construction relating them is required.',
    'The sampler full metric does not replace the root alternating-form classification or a positive Riemann-form map. Those are separate concrete producers.',
    'The registered degree-two/metric commitment must bind the actual integral form and compatible positive metric with its markings.',
    'exact-variance-and-symmetry-type-rejection')

add('ring-return-versus-conditional-expectation',[222],
    'The probabilistic reverse/conditional maps for the refined chart.',
    'The pullback C* is a unital algebra map in its contravariant direction. The conditional averaging return fails multiplication whenever a fibre observable has nonzero conditional variance. The retained extra-count indicator has nontrivial conditional law, since both zero- and one-extra-jump contributions have positive density at every G1>0.',
    'The conditional return is not a two-sided ring inverse or an operation-preserving retraction. The direction of C* cannot be exchanged with its averaging return.',
    'The registered ring/Fold commitment must supply the actual multiplicative return or retain the weaker Markov correspondence.',
    'exact-conditional-variance-obstruction')

add('real-coefficients-versus-positive-characteristic',[223,225],
    'The positive-real Gamma/log-rate chart and selected feature coefficients.',
    'There is no unital ring homomorphism from R to a field of positive characteristic p: the invertible real p would map to zero. Thus the real coefficient operations cannot be reduced modulo p without selecting a separate integral coefficient model and checking every denominator.',
    'The new real analytic receiver cannot supply the characteristic-two Frobenius action or positive-characteristic cubic recursion through coefficient relabelling.',
    'The registered characteristic-specific commitment needs its coefficient ring, unit denominators and naturality map.',
    'exact-coefficient-transport-obstruction')

add('period-scale-versus-trace-normalization',[235],
    'The fixed-ell contact critical toral constant Ct and mixture K.',
    'The determinant-one change diag(ell^-1,ell) makes Ct independent of fixed ell. Yet the first toral eigenvalue is 4pi² min(ell^-2,ell²)/h, which changes with ell. Thus the same trace mixture normalizer occurs with distinct directional spectral/metric data.',
    'The new normalizer cannot reconstruct the full period-radius energy or a metric intertwiner.',
    'The registered period/metric commitment needs its actual marked cycle map and full tensor.',
    'exact-anisotropy-separator')

add('selected-graph-domain-versus-strict-filtered-map',[237],
    'The selected multiplier Psi_c and original Psi.',
    '0<=Psi-Psi_c<=Psi(c) gives equivalent L2 graph norms, while Psi_c(lambda)<Psi(lambda) for lambda>0. Equal asymptotic order therefore does not give equality of generators or a strict map of a separate integral/algebraic filtration.',
    'The graph-domain comparison supplies no filtered localization map, associated graded isomorphism or coefficient transport for the literal source receiver.',
    'The registered filtered-localization commitment needs the actual filtered morphism and strictness check on its modules.',
    'proved-graph-comparison-with-missing-filtered-morphism')

add('augmentation-versus-normal-state',[238],
    'The new normal diagonal Markov comparison and selected word multiplier.',
    'For a nonidentity group word g, augmentation(g)=1, canonical trace(g)=0, and the selected positive-time multiplier has coefficient exp(-u Psi_c(|g|)) strictly between 0 and 1. These three named functionals disagree on an actual basis element.',
    'An additive bar augmentation cannot be substituted for the selected normal reference or the canonical group trace in the proposed probability map.',
    'The registered bar/native-state commitment needs its actual normal state and variance-correct map.',
    'exact-functional-value-separator')

add('gap-crossing-after-critical-time-change',[106,250,254],
    'The critical time substitution u(h) in the actual two-branch gap.',
    'At an equal-value crossing the u-prime terms cancel in the difference of the two branch derivatives, leaving the nonzero factor u exp(-u Psi(lambda)) Psi-prime(lambda) times the old derivative jump (up to sign). Positive time change therefore preserves a transverse cusp.',
    'The critical mixture does not remove the nonsmooth spectral minimum or justify source secant/concavity transfer across its crossing.',
    'The registered gap-response commitment must retain one-sided derivatives and its actual interval/branch domain.',
    'exact-persistence-of-the-existing-branch-guard')

add('contact-spectrum-versus-original-invariant-eigenpair',[251],
    'The fully evaluated contact trace and conditional spectral law.',
    'This producer sums the known contact eigenvalues with their multiplicities. Its input has no variable original angular/Fermat metric coefficients and no trial residual or Rayleigh enclosure for that other operator.',
    'A trace asymptotic for the contact operator cannot evaluate the first invariant eigenpair of the distinct original full-metric operator. The requested probe is blocked at the missing common operator/metric map.',
    'The registered invariant-spectrum commitment must provide that literal operator and an eigenpair enclosure or exact spectral construction.')

add('toral-eigenvalue-convexity-guard',[255],
    'The actual fixed-ell toral eigenvalue branches at h>0.',
    'Every ordered positive toral eigenvalue on this fixed-ell family has form A_j/h, A_j>0, with multiplicities retained. Its second derivative is 2A_j/h³>0. Changing the trace clock u does not alter these geometric eigenvalue derivatives.',
    'The actual h parameter gives strict convexity, so a source concavity assertion cannot be imported using h as that source parameter. A different parameter or ratio requires its own calculation.',
    'The registered toral/source commitment must supply the actual proposed parameter change and source-specific first-two-eigenvalue or ratio hypotheses.',
    'exact-second-derivative-guard-check')

add('selected-allorder-L2-graph-domains',[111,150,257],
    'The exponentially selected generator Psi_c(L) on the same nonnegative selfadjoint L.',
    'Concavity gives 0<=Psi(lambda)-Psi_c(lambda)<=Psi(c), hence (1+Psi_c)^m <= (1+Psi)^m <= (1+Psi(c))^m(1+Psi_c)^m. Spectral functional calculus proves identical L2 graph domains for every m>=0.',
    'The selected L2 all-order comparison is proved. It supplies neither the weak-star Linfinity derivative bound in source2609.22898:340-433 nor a uniform cb/complex-sector bound on increasing original bands. Strict positive-spectrum inequality also prevents identifying the two generators.',
    'The existing Campanato/band/native regularity commitment needs actual operator-norm resolvent/sector estimates and its common original domain map.',
    'proved-selected-L2-domains-with-unmet-source-norm-guard')

add('shared-versus-independent-selected-clocks',[29],
    'The selected clock exponent Psi_c on two commuting positive eigenvalues.',
    'For lambda,mu>0, Psi_c(lambda)+Psi_c(mu)-Psi_c(lambda+mu) is the strictly positive integral of exp(-c s)(1-exp(-lambda s))(1-exp(-mu s))nu(ds). Thus a common selected clock has coefficient exp(-u Psi_c(lambda+mu)) different from the product of two independent selected-clock coefficients.',
    'The changed selected clock retains the shared-versus-independent distinction. It does not make the scalar angular observable autonomous or supply the missing enriched original invariant subspace.',
    'The registered cosine/enriched-angular commitment needs its actual invariant-domain producer and an explicitly independent second clock when independence is claimed.',
    'exact-selected-clock-independence-separator')

add('reverse-Lipschitz-coarsening-hostile',[152],
    'The new deterministic reference coarsening C.',
    'Two positive-coordinate points separated by a sufficiently small multiple of e_z-e_g2 have the same C image and positive refined metric distance. No positive lower Lipschitz constant can hold for C on that stratum.',
    'This supplies an actual new reverse-Lipschitz obstruction to interpreting same scalar law as a two-sided metric equivalence. It does not reject a declared fibre quotient with its separately defined quotient metric.',
    'The existing finite-defect/metric-observer commitment must specify a quotient or a different injective observer and its original domain.',
    'exact-lower-Lipschitz-obstruction')

missing=sorted(set(range(258))-set(assigned))
assert not missing,missing
assert len(assigned)==258

parent_analysis={
'376-rdic-smooth-core':('reference-coarsening-versus-fixed-smooth-force','C has a positive-probability dimension-changing kernel; it is not an invertible weighted conservative flow. The original prescribed force and pressure are absent.'),
'cosine-metric-gamma-native-adapter':('diagonal-channel-versus-original-algebra-core','D(e12 e21) differs from D(e12)D(e21). The diagonal probability channel does not furnish the original weighted-cosine algebra/heat square.'),
'foxh-positive-heat-producer':('fractional-coupling-versus-Mellin-and-FoxH','Different Thorin mass rejects literal law identity; the finite fractional difference permits bounded observers but not complex continuation or unbounded moment subtraction.'),
'gamma-diffuse-torus-subordination':('whole-reset-versus-optimal-original-entropy','The actual new reset factors the flat marked joint semigroup with scalar E. Changing the metric, fixed algebra or marginal changes its receiver and requires an actual map.'),
'gamma-native-finite-ancilla':('original81-fixed-space-dimension-test','An unamplified injective whole-system map fails at 82 independent fixed projections. With an explicitly enlarged ancilla this rank test ceases to apply; the same ancillary marginal is still mandatory.'),
'gamma-relative-optimal-entropy':('whole-reset-versus-optimal-original-entropy','The actual tangent bounds the optimum above by 2Psi(1); alpha_R bounds it below. Neither determines the infimum on the original fixed-B or full-metric receiver.'),
'gamma-stein-charts':('full-reference-refinement','The full marked generative coupling and deterministic reverse map exist. The conditional forward bridge, operation ports and arbitrary selected charts are distinct missing inputs.'),
'gamma-stein-jump':('selected-full-operator-and-characteristic-family','The full exponentially selected operator and hard-interval influx are necessary. The naive drift has an exact positive residual, and only the exponential fractional family has the proved characteristicness.'),
'metric-attachment-response':('full-metric-versus-scalar-sum','A refined fibre vector has graph energy 2 and pulled-coarse energy 0. Equal scalar sum does not preserve an attachment or whole-metric response.'),
'object-jacobian-metric-gamma-rdic':('common-prior-channel-test','For an actually supplied common prior pair, pushed likelihood is E[f|C]. The positive-dimensional coarsening loses metric directions and no original RDIC/state map is supplied.'),
'object-variety-law-adapter':('native-inverse-DAG-versus-conditional-probability','The analytic producer is a countable stochastic family with missing native random/conditional operations, not a single actual marked variety law or generic EML classifier.'),
'poly-affine-metric-distortion':('integral-period-versus-contractible-count-stratum','A fixed positive-coordinate stratum has H1=0; it cannot recover nonzero original integral periods. A native addressed cell map and its independent full tensor remain necessary.'),
'rdic-normalized-diffuse-gamma':('selected-allorder-L2-graph-domains','The selected multiplier has the same L2 graph domains but different positive-spectrum values. That does not produce a common original normalized state/E/core or weak-star analytic bound.'),
'ricci-integral-period-heat-bridge':('period-scale-versus-trace-normalization','Ct is independent of fixed ell while the toral gap varies with ell; trace normalization cannot identify original periods, marking and full metric.'),
'ricci-normalized-spectral-trace-choice':('contact-critical-moving-probability','The full trace gives the new two-sector mixture; fixed finite labels still escape and exactly u=3 has no normalized trace state.'),
'ricci-spectral-rdic-bridge':('contact-critical-moving-probability','Actual moving diagonal state comparison is supplied. Off-diagonal products, original E81/core transport and gap-crossing guards survive.'),
'semigroup-difference-regularity':('selected-allorder-L2-graph-domains','All-order L2 graph comparison is now explicit, but the source/operator-norm target remains unproved and native operation/domain maps remain absent.')}
assert set(parent_analysis)=={x['commitment_id'] for x in inp['questions']}
gmap={x['probe_id']:x for x in groups}; qmap={x['commitment_id']:x for x in inp['questions']}
fmap={x['facet_id']:x for x in facets}
fr=[]
for f in facets:
    g=gmap[assigned[f['index']]]
    rows=[(i,r) for i,r in enumerate(inp['incidences']) if r['facet_id']==f['facet_id']]
    fr.append(dict(facet_id=f['facet_id'],index=f['index'],literal_remaining_operand=f['literal_remaining_operand'],
                   proposed_test_from_sealed_author=f['new_investigation'],
                   actual_guard_probe=g,exact_binding_indices=[i for i,r in rows],
                   all_literal_guard_variants=[r['original_operative_row']['guards'] for i,r in rows],
                   registered_missing_producer=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],exact_missing_input=r['original_operative_row']['remaining_operand']) for i,r in rows],
                   source_of_new_evidence='Independent reviewer reconstruction and actual interface rejection, not an execution claim for the sealed author future test.',
                   source_proposed_test_executed_as_written=False,actual_bounded_guard_probe_performed=True,
                   full_facet_closed=False,root_adjudication_required=True,automatic_promotions=0))
bindings=[]
for i,r in enumerate(inp['incidences']):
    f=fmap[r['facet_id']]; q=qmap[r['commitment_id']]; pg,pa=parent_analysis[r['commitment_id']]
    bindings.append(dict(input_index=i,commitment_id=r['commitment_id'],facet_id=r['facet_id'],
                         literal_original_operative_row=r['original_operative_row'],
                         full_parent_question=q['question'],literal_completion_test=q['completion_test'],
                         guard_rule=r['guard_rule'],all_context_refs=r['all_context_refs'],
                         complete_context_occurrences=r['complete_context_occurrences'],
                         actual_facet_probe=assigned[f['index']],actual_parent_composition_probe=pg,
                         actual_parent_guard_result=pa,
                         registered_producer_obligation=dict(commitment_id=r['commitment_id'],facet_id=r['facet_id']),
                         exact_missing_literal_input=r['original_operative_row']['remaining_operand'],
                         disposition='scoped-producer-tested; literal larger receiver stays pending',
                         null_guards_are_not_wildcards=True,
                         mathematical_families_not_independent_solutions=True,
                         actual_bounded_guard_probe_performed=True,
                         original_completion_changed=False,full_parent_closed=False,
                         root_adjudication_required=True,automatic_promotions=0))

source_map={3:['nonlinear-third-jet-versus-affine-random-chart'],4:['whole-reset-versus-optimal-original-entropy'],5:['original81-fixed-space-dimension-test'],6:['selected-allorder-L2-graph-domains'],7:['gap-crossing-after-critical-time-change'],14:['reference-coarsening-versus-fixed-smooth-force'],28:['selected-full-operator-and-characteristic-family'],29:['full-reference-refinement'],38:['critical-clock-does-not-generate-curvature-invariants'],39:['reset-inequality-versus-endpoint-equality'],40:['contact-critical-moving-probability'],45:['diagonal-channel-versus-original-algebra-core','common-prior-channel-test']}
sr=[dict(global_inventory_ordinal=x['inventory_ordinal'],commitment_id=x['commitment_id'],full_literal_action=x,completed_probe_ids=source_map[x['inventory_ordinal']],source_theorem_imported=False,original_action_closed=False,root_adjudication_required=True,automatic_promotions=0) for x in inp['source_actions']]
parents=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],actual_composition_probe=parent_analysis[q['commitment_id']][0],actual_result=parent_analysis[q['commitment_id']][1],binding_indices=[i for i,r in enumerate(inp['incidences']) if r['commitment_id']==q['commitment_id']],full_parent_closed=False,automatic_promotions=0) for q in inp['questions']]
completed=[]
for i,x in enumerate(inp['completed_local_inputs']):
    completed.append(dict(index=i,literal_completed_input=x,new_use='Retained as an inherited input to the addressed grouped probes; its old completed local clause is not reopened or claimed as a new execution.',completed_input_only=True,replay_performed=False,root_adjudication_required=True))
dump('actual-guard-probe-groups-v1.json',groups)
dump('actual-facet-probes-v1.json',fr)
dump('actual-binding-probes-v1.json.gz',bindings)
dump('actual-parent-probes-v1.json',parents)
dump('actual-source-action-probes-v1.json',sr)
dump('completed-input-audit-v1.json',completed)
summary=dict(schema='Theory377IndependentActualGuardProbeCoverage-v1',parents=len(parents),bindings=len(bindings),facets=len(fr),
             grouped_mathematical_probe_families=len(groups),source_actions=len(sr),completed_inputs=len(completed),
             exact_global_source_ordinals=sorted(source_map),
             seal_author_prospective_execution_claims=0,reviewer_actual_bounded_guard_probes=258,
             grouped_derivations_are_not_953_independent_solutions=True,
             all_literal_questions_guards_contexts_preserved=True,full_parent_closures=0,
             closure_checker_pass_claimed=False,root_substantive_coverage_adjudication_required=True,
             caution='Some outcomes are exact missing-input dispatches for these named new producers. They do not execute unprovided constructors, close the full original tests, or imply impossibility of other producers.',
             automatic_promotions=0)
dump('actual-coverage-summary-v1.json',summary)
print(json.dumps(summary))

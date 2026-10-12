"""Receiver-local Theory384 experiments. Sequencing advice, never admissions."""

SPECS = []

def add(ident, records, predecessors, guard, experiment, falsifier, success,
        nonclaim, source, trigger, lane, protected=False):
    SPECS.append(dict(id=ident, record_indices=records,
        predecessor_test_ids=predecessors, exact_current_guard=guard,
        experiment=experiment, cheapest_falsifier=falsifier,
        bounded_success=success, broader_nonclaim=nonclaim,
        read_only_source_lead=source,
        missing_producer_and_reopening_trigger=trigger,
        primary_lane=lane, protected_implementation_candidate=protected))

add('work2-off-diagonal-negative-chambers-and-weighted-wall', [9],
 ['work2-negative-half-square-and-weighted-walls'],
 'The original negative diagonal has the global radius min(t/7,(1-t)/8), wall 7/15 and matching integer-sector certificates. A diagonal theorem and changed-weight point checks do not cover off-diagonal chambers or all anisotropic sectors.',
 'Starting with the two admitted diagonal minimizer sectors, move the two negative puncture parameters independently. Derive a genuinely two-dimensional adjacent chamber and all competing walls using the original 85 periods, their one relation, 324 equations and the fixed compact periods. Then vary the stated anisotropic weights continuously across one wall and determine whether an additional integer sector becomes active. Retain the full minimizer fibre at a tie and an exact uncovered-region description.',
 'A feasible integral correction beating the proposed radius, a missed original period, or a vertex without a matching dual certificate rejects that chamber. The weighted optimum must be globally certified over the stated sector range.',
 'One new off-diagonal chamber with exact primal/dual certificates and a distinct weighted-wall result or bounded new-sector obstruction.',
 'No full 84-phase classification, universal equivariant selection, all-parameter entropy or geometric H1 map.',
 'Quantitative integral filling and retained-projector mechanisms, executed on the actual changed Work2 lattice rather than a rational proxy.',
 'A new active integer sector or weight-sensitive wall reopens object/normalization and integral-correction facets only with an explicit metric/observer map.', 'integral-history', True)

add('six-input-coherence-and-character-local-descent', [10,11],
 ['fiveary-coherence-with-puncture-comparison'],
 'The integral five-input signed comparison is proved in its declared cubical carrier; full local-system descent and arbitrary higher arity remain open. Original X3 formality is ordinary untwisted DGA formality only.',
 'Construct the next six-input defect from the admitted F,H,Q,R,V with the ordered Koszul signs, prove its boundary vanishes before applying the carrier contraction, and identify the first term changed by a literal nontrivial ordered character. Write one coefficient-local descent square with its actual left/right variance and test whether the carrier contraction respects it. Preserve the 80 puncture directions in any X3 comparison.',
 'A signed face with nonzero defect boundary, an implicit commutation of noncentral character actions, or a claimed coefficient-equivariant contraction without its matrix rejects the extension.',
 'One exact new higher comparison and either a literal coefficient-local square or its first explicit obstruction.',
 'No all-arity A-infinity theorem, full Milnor/Frobenius square, normal CP correspondence or geometric five/seven filler.',
 'Cubical carrier, higher-coherence and integral exterior source mechanisms with the actual source coefficients retained.',
 'A coefficient-compatible contraction or nonzero higher defect reopens the original higher attachments and signed semilinear relift questions.', 'integral-history', True)

add('x3-relative-power-and-attaching-data-comparison', [11,8],
 ['x3-puncture-kernel-and-integral-dga-transfer'],
 'The full untwisted X3 cellular DGA is integrally formal with H3=Z84 and a retained rank80 puncture part. C(T4,X3)=Z81 in degree4 has boundary rank80. Neither the relative inclusion nor ordinary DGA formality retains every coalgebra or attaching-map datum.',
 'Compute the actual cellular power action on the primitive puncture lattice and the relative sequence 0→Z→Z81→Z84→Z4→0, keeping every label and the augmentation relation. Test a declared Laurent/local-system lift of the ordinary contraction on one nontrivial character. Compare the first failed relation with the concrete commutator-versus-constant attaching-map control; identify exactly which extra homotopy datum is required for an original geometric relift.',
 'A divided average over 81, a nonzero character boundary discarded after untwisted specialization, or identical ordinary incidence asserted to imply identical fundamental group rejects the lift.',
 'One new marked relative operator or coefficient-lift identity, or a precise obstruction with a minimal missing attaching datum.',
 'No E-infinity formality, global box-to-X3 address map, Conduche functor, geometric H1 realization or faithful group reconstruction.',
 'Integral exterior resolutions, local coefficients and cellular elementary-expansion source mechanisms; compare on the actual original cells.',
 'An integral local-system contraction or actual attaching map reopens poly/Work2/Fold and higher geometric compiler facets.', 'integral-history', True)

add('cellular-minimizer-fibres-with-controlled-loss', [12,9],
 ['degree2-cellular-stabilizers-and-two-edge-fibres'],
 'A genuine cellular symmetry fixes the named half-integral input and swaps its exactly two optimal corrections. Thus an equivariant optimal selector fails on that fibre; arbitrary-radius, larger-orbit and entropy requirements remain distinct.',
 'Vary the two actual coboundary coefficients away from the midpoint to compute the neighbouring minimum/fibre chamber and its cellular stabilizer. On the symmetric fibre determine the least extra radius permitting a fixed integral correction, if one exists. Compare an orbit-valued retained-choice output with scalar selection, retaining the next differential and all six period guards.',
 'A purported invariant correction not fixed by the actual cellular action, or a rounded cochain outside the literal coboundary lattice, rejects the construction.',
 'A new exact chamber or a sharp equivariance-versus-radius tradeoff on this actual orbit, with a complete finite choice fibre.',
 'No universal normalization, global entropy law or closure of the arbitrary-input filling problem.',
 'Complementary projectors and quantitative filling source bounds, tested against the actual cellular obstruction.',
 'A controlled-loss equivariant receiver or canonical retained orbit supplies a new normalization producer without removing the optimal-selector obstruction.', 'integral-history')

add('weight10-integral-saturation-and-next-labelled-kernel', [13],
 ['weight9-integral-saturation-and-weight10-matching'],
 'Weight9 integral saturation is complete. Weight10 has 1584 Lyndon coordinates, rational kernel dimension300, 176 known independent boundaries and 124 rational complementary fillers; integral weight10 saturation is not proved.',
 'Construct the full integral weight10 face kernel and the integral lattice generated by all 176 boundaries and the retained 124 fillers. Clear denominators only with a recorded index and compute certified Smith/Hermite invariants, using sparse unimodular certificates when possible. After the integral result, derive the first next-weight labelled matching defect using the updated actual boundary lattice and retain both constant endpoint labels.',
 'Rational rank300 cannot certify integral equality; any nonunit invariant or omitted labelled face refutes a claimed saturated filling.',
 'A complete weight10 integral lattice result, including torsion if present, and a genuinely changed next matching equation or bounded obstruction.',
 'No all-weight resolution, minimality, ambient general-five/seven attachment or strict augmentation section.',
 'Lie/PBW matching and integral exterior syzygy mechanisms; sparse integer elimination from the independent CM11 review is a candidate algorithm whose receiver must be checked.',
 'An integral weight10 torsion class or saturated next boundary changes the watched higher-filler and group-relator questions.', 'integral-history', True)

add('exterior-third-syzygy-and-changed-three-relation-module', [14,11],
 ['nonprincipal-exterior-second-syzygy-and-power-map'],
 'The second kernel for ΛZ(x,y[,z])/(ax,by) is complete, with unit Smith factors and power weights through the stated two-stage segment. Arbitrary presentations and every higher syzygy remain pending.',
 'Compute the next kernel of the actual four-generator second-syzygy map over Z, including noncoprime a,b and all left-action signs. Independently add a genuinely coupled third relation involving z, so a tensor-product reduction is justified or explicitly fails. Construct a power-natural chain comparison on the changed segment and compare one marked module map into the actual X3 cochains only when its relations vanish there.',
 'A composite differential with a wrong exterior sign, a rational division hiding torsion, or a source relation not killed in the proposed X3 receiver rejects the adapter.',
 'One new integral third-syzygy or coupled three-relation resolution segment with a tested semilinear comparison.',
 'No integral Schreyer theorem for arbitrary modules, periodic Tor/Laurent identification or Hermitian gluing from this example.',
 'Exterior Schreyer source field assumptions remain distinct from the integral receiver; execute a literal signed coefficient expansion and integer certificate.',
 'A longer coefficient-correct resolution with an actual receiver map reopens the general integral/exterior transfer.', 'integral-history', True)

add('extra-register-recorder-full-alphabet-and-seam-realization', [15,16],
 ['initialized-recorder-rational-boundary-and-extra-register'],
 'All finite-degree initialized two-coordinate rational Henon encoders are excluded in the stated receiver. The explicit length register r=2^n supplies a changed three-register affine branch with determinant1/2; a fourth register restores determinant1. It is not yet the full source376 state machine.',
 'Bind the changed register encoder/decoder to the literal source376 control/work/history/mark alphabet and its actual instruction table. Prove injectivity and inverse transitions on reachable encoded states for all lengths, then construct one compatible neighbourhood extension across a named pair of adjacent legal branch domains. Track the length and determinant-compensation registers, forcing terms and real floor seams separately. Revisit the changed analytic history families using this producer rather than reasserting the old two-register impossibility.',
 'A collision, hidden pole, unrepresented instruction/history symbol, lost length register or disagreement of the extension on a retained seam rejects the native lowering.',
 'A full-alphabet changed-state transition with certified inverse and one genuine seam/neighbourhood comparison, or a new exact obstruction at its stated boundary.',
 'No native original two-register encoder, all-tail stationary law, global prescribed-force ODE or erased-history recovery.',
 'Read-only OpenAI376 transition construction and initialized-history source controls; preserve all seven rule types and source alphabet provenance.',
 'A full retained-register transition or legal seam extension reopens Fold, EML, original forcing, object observers and compiler adapters.', 'integral-history', True)

add('projective-eml-overlap-jets-and-original-signature-boundary', [16,15],
 ['inverse-eml-scaled-receiver-and-explicit-signature-extension'],
 'The original term M6 equals6xy and external pairs[n:d] interpret rational operations under nonzero-denominator guards. The selective Lean identities do not make n/d an original scalar term. Literal376 affine branches now have exact inverse and jets on their declared boxes.',
 'Compose two distinct legal source376 branches in projective pairs, retain their control/history state and derive the full first/second jet chain rule on the actual overlap. Test one genuinely nonaffine changed chart with an explicit denominator divisor and Hessian. Ask whether a typed retained-pair interface, including equality/scaling and domain checks, can execute the overlap without inserting unavailable scalar constants. Keep any signature extension separately declared and carry the original mod3/analytic obstructions as rejection rules.',
 'A hidden scalar reciprocal or1/6, an arbitrary macro inverse, a projective pair with zero denominator, or a missing mixed Hessian term rejects the claim.',
 'One reusable guarded projective overlap/jet constructor with actual changed valid and hostile inputs, or a precise remaining original-signature operand.',
 'No scalar xy/reciprocal term, full EML classification, HSI quotient congruence, global TM flow or physical force map.',
 'Actual source376 rules, original EML jets and supported-open charts; the formal algebra kernel can be reused only within its exact field hypotheses.',
 'A typed retained-pair jet interface reopens EML/Fold/object/compiler gluing while preserving the original scalar-language obstruction.', 'integral-history', True)

add('source376-all-seven-rule-control-state-validator', [16,15],
 ['initialized-recorder-rational-boundary-and-extra-register','inverse-eml-scaled-receiver-and-explicit-signature-extension'],
 'The existing numeric prefix-branch service assumes membership in the literal instruction table. Only three decoded A_r/F_q/L_q examples are separately sourced. Numeric inverse and jets do not validate the full work/history/mark control machine.',
 'Extract the actual finite transition table for all seven source rule types, including control state, complete work/history/mark symbol, direction and legal preconditions. Implement a typed validator that either produces the exact branch parameters and next control state or rejects the tuple before numeric execution. Exercise every rule type, a changed legal instruction set, invalid history/mark combinations, incompatible direction and an otherwise numerically valid forbidden transition. Then compose the validated branch with the retained pair/register arithmetic and keep global derivative, forcing and seam obligations separate.',
 'A table entry inferred from its digits alone, omitted control/history precondition or numerically legal forbidden source transition accepted by the validator rejects the claimed machine interface.',
 'One actual source-faithful all-seven-rule finite validator with explicit decoded source witnesses and hostile controls, followed by a checked composition with a numeric branch.',
 'No entire Turing-machine trajectory, all-tail initialization or stationary law, smooth global differential equation, forcing solution or native port until those additional interfaces are supplied.',
 'Read-only OpenAI376 literal seven-rule construction and the newly reviewed prefix numeric service; pin the table source and distinguish it from a separately selected instruction set.',
 'A verified control-state/table producer reopens the full initialized source376, EML, Fold and compiler transition questions.', 'integral-history', True)

add('noninteger-gamma-finite-prefix-and-fisher-constructor', [19],
 ['unequal-gamma-finite-prefix-coupling-and-fisher-observer'],
 'The current fair-bit producer is proved for positive integer shapes on a declared product-bit law. Every finite stop is included unconditionally. Fisher is the Hessian of the unshifted partition; physical randomness provenance is external.',
 'Implement a positive noninteger-shape Gamma proposal mechanism with a proved envelope or inverse-CDF enclosure and explicit uniform-bit coupling. Compose it with the existing unequal-rate conditional rejection and bounded Fisher observer on one rational noninteger shape vector, retaining normalization, unresolved-enclosure, attempt and source-word failures. Check a common-rate shift, a minimum tie and a small-shape tail separately. If the chosen envelope fails, construct its exact missing bound or change the mechanism within this pass.',
 'Conditioning on successful termination, assuming independence from shared bits, using a min-shifted Hessian or hiding a shape-dependent unbounded tail rejects the contract.',
 'One implemented noninteger-shape changed-law producer with a complete unconditional error budget and observer certificate.',
 'No physical bit-source certification, native composition merely from a command, original retained-history map or universal all-shape efficiency theorem.',
 'Gamma rejection/inverse-CDF and conditional Dirichlet source mechanisms; source assumptions must be instantiated on the actual retained law.',
 'A noninteger proposal with propagated error reopens the full conditional stochastic interface and object/Gamma/RDIC observer.', 'analytic', True)

add('original-rdic-angular-threshold-and-noncommuting-corner', [20],
 ['original-rdic-finite-angular-descent-witness'],
 'The nonzero-amplitude original q100 witness improves the certified scalar minimum; the q50 changed check is also local. Positivity and the full original metric remainder are part of the certificate. The global optimum and arbitrary ancilla remain open.',
 'Vary q through a certified interval near the angular-descent threshold, optimizing a rational amplitude only within a declared faithful band and retaining the full E81/weighted metric. Separately choose one genuinely noncommuting ancillary direction and compute its BKM second variation plus a finite-amplitude remainder. Compare both against the actual scalar branch using outward bounds; retain regions where the test is inconclusive.',
 'A finite deck average replacing E81, a lost generator convention, an unfaithful state or an uncertified remainder rejects an apparent improvement.',
 'A rigorously bounded descent threshold or a new noncommuting upper witness, with exact parameter and metric guards.',
 'No unrestricted optimum, all-q instability, full cb/Lp lower bound or scalar global optimality.',
 'Wave44/45 matrix production and Ricci/entropy mechanisms consumed on the actual original full-metric receiver.',
 'A new angular/ancillary producer or uniform lower estimate reopens the optimum and complete entropy clients.', 'analytic', True)

add('finite-dirac-realization-and-normal-cp-square', [21],
 ['relative-state-complete-domain-and-dirac-cp-adapter'],
 'The finite-cell seminorm is a quotient of an actual Dirac seminorm, not yet a commutator seminorm of a finite Dirac operator. Complete CP estimates are uniform over finite amplifications; capped uniformly integrable normal fibres are distinct from all normal states.',
 'For one nontrivial finite partition, either construct a faithful finite representation and self-adjoint D_N whose commutator seminorm equals the declared quotient, or prove an explicit finite constraint it violates. If equality fails, construct a source-compatible finite spectral pair with quantified two-sided seminorm distortion and a literal CP return square. Keep the chosen density cap, non-scalar kernel, C1 constants and amplification dependence in the public contract.',
 'A quotient norm relabelled as a spectral triple, a pair of states with different kernel restrictions, or compactness asserted for unrestricted normal states rejects the source transfer.',
 'An actual finite Dirac realization or a proved obstruction with a quantitatively controlled alternate spectral pair.',
 'No source2610.01132 theorem without its literal spectral hypotheses, absolute metric, multiplicative return or heat/force equivalence.',
 'Pinned CP/Dirac and finite approximation source actions, implemented on the new quotient and actual weighted de Rham carrier.',
 'A realizing D_N or valid alternate spectral CP pair supplies the watched categorical/object/RDIC producer.', 'analytic', True)

add('cir-local-time-excursion-marks-and-retained-radius', [22],
 ['gamma-zero-excursions-and-higher-mode-memory'],
 'The full stationary two-time fraction kernel and all degree-k correlations are known for A>0. Actual coordinate restart after a stopping zero is proved; it does not define iid successive-zero excursions or a fraction Markov semigroup.',
 'For0<A<1 fix a normalization of radial local time at zero and derive the associated Ito excursion measure from the actual CIR scale and speed measures. Mark each positive excursion by its coordinate-derived angular entrance law, and calculate one finite local-time/height-truncated marked intensity. Test the joint law with retained radial duration against the already known higher-mode two-time correlations. Give a bounded computable truncation if the source hypotheses permit it.',
 'An unspecified local-time normalization, an iid enumeration of zeros, a continuous boundary fraction or replacement of the random radial clock by its mean rejects the result.',
 'One normalized marked excursion intensity or exact failure of an assumed marking factorization, with actual retained-radius semantics.',
 'No autonomous fraction semigroup, independent consecutive excursions without proof, full native stochastic interface or recovered recorder history.',
 'CIR/Bessel excursion and Wright-Fisher skew-product source mechanisms, tested against the actual coordinate process and declared boundary law.',
 'A valid local-time marked producer reopens temporal object/Gamma and retained-state interfaces.', 'analytic', True)

add('critical-contact-observer-and-original81-map', [23,18],
 ['fixed-lattice-ricci-critical-crossover-and-loop-transport'],
 'The fixed-lattice critical scale is delta*sqrt(h), the central labels satisfy delta log(n)→Exp1, and the physical lowest-gap branch has a derivative corner. Contact/Haar transport is known for the pulled metric; the original generator changes.',
 'Construct a marked observable jointly retaining central label, energy level and the mode-crossing branch in the critical window. Prove a uniform error estimate for one nontrivial joint test and compare it with the physical-time gap derivative. In a separate map test, attempt an explicit original81 state/expectation/Dirichlet-form square through the admitted contact carrier; retain its killed H1 and zero H3 rather than treating connection period as a faithful state map.',
 'Dropping the full2n multiplicity, exchanging limits without a uniform remainder, identifying a connection integral with closed H1 or inferring original heat intertwining from Haar preservation rejects the transfer.',
 'A new uniform critical observable or an actual marked original-state square with exact obstruction if unavailable.',
 'No normal fixed-label limit, original81 geometric identification, faithful contact quotient or universal Ricci/RDIC equivalence.',
 'Wave44/45 Ricci, integral-period and heat sources, consumed with actual physical time and changed full-metric conventions.',
 'A uniformly controlled joint law or actual state/core map reopens spectral/RDIC and original poly metric comparisons.', 'analytic')

add('thorin-general-u-positive-inversion-and-finite-foxh-test', [24],
 ['thorin-central-mellin-ordinate-and-certified-inversion'],
 'The original u2 continuous-Thorin law has positive Stieltjes inversion and certified central Mellin/density values. It retains infinite mean. No finite Fox-H parameter list or all-u extension has been supplied.',
 'Choose one non-shape-one u in the original law and derive its cut boundary values with the actual branch, Gamma factor and continuous Thorin measure. Prove positivity and explicit near-zero/infinity bounds before implementing central quadrature and Mellin inversion. Independently test a proposed finite Fox-H pole/parameter list against the retained singularity and asymptotic structure; reject a finite list that cannot represent the actual logarithmic/cut behaviour.',
 'Replacing the continuous Thorin measure by a finite mixture without an error theorem, a branch-sign error, or missing continuous quadrature tails rejects the density certificate.',
 'One new u with a rigorous positive evaluator and finite-input hostile controls, or a correctly bounded obstruction to the stated finite Fox-H representation.',
 'No all-u theorem from one parameter, finite-H classification from a numerical fit, or source moment hypothesis satisfied by the infinite-mean law.',
 'Pinned positive GGC/Thorin, inverse-Mellin and Fox-H sources, executed against the original measure and exact branch.',
 'A new positive continuous-law producer or finite-H obstruction reopens Fox-H/EML/Gamma continuation and native heat interfaces.', 'analytic', True)

add('independent-stein-native-composition-and-bounded-kernels', [25,24],
 ['two-leg-stein-independent-producer-and-identifying-set'],
 'The original u2 law has an independent two-leg finite-prefix producer with all stops accounted for. Countably many interior-accumulating damping identities identify a probability law; a finite feature list does not.',
 'Bind the accepted product-bit producer and bounded two-leg observer through actual typed stochastic ports if their declared source-law interface can be supplied. Test a richer bounded kernel class with an explicit source envelope and propagate both coupling errors. Keep exact countable identification separate from a finite-budget discrepancy; quantify what a finite prefix of dampings can and cannot distinguish using an explicit competing measure.',
 'Shared bit coordinates, omitted failure branches, source RKHS/Fourier growth beyond the proved envelope or finite-feature identification asserted from countable analyticity rejects the adapter.',
 'A genuinely installed typed composition with changed valid and hostile tests, or an exact missing port together with a new bounded-kernel/finite-feature result.',
 'No native credit from a standalone invocation, physical source certification, unrestricted Stein/RKHS theorem or erased-history reconstruction.',
 'Two-leg jump/Stein source mechanism and original positive rate-mixture construction; retain independent-law and bounded-observer hypotheses.',
 'An actual typed producer/observer interface or new identifying bounded family reopens native law execution and analytic history comparisons.', 'analytic', True)

add('cm11-a2-42-certified-integral-product-block', [0],
 ['cm11-next-degree-integral-cycle-arithmetic'],
 'A cubic and A2(5,1) blocks have unit Smith factors in the retained local marking. The distinct A2(4,2) matrix9450x350 stopped without a conclusion; finite prime ranks are not saturation certificates.',
 'Reconstruct the saved A2(4,2) actual divisor-product matrix and apply the independently replayed sparse unit-pivot/Bezout elimination or a transpose-Hermite method. Save replayable unimodular operations and the residual integer matrix. Compare the certified image with the actual Frobenius-weight invariant kernel; test integral indices at2 and3 explicitly.',
 'A nonunit remaining invariant, loss of an exterior shuffle sign or an unsigned/mere mod-prime rank certificate rejects full integral generation.',
 'Exact Smith/index information for this specific block, or a bounded partial reduction with saved certificates and a precise remaining integer subproblem.',
 'No all-power CM11 theorem, physical Betti marking, divided Chow cube or Hodge-cycle target from rational dimension.',
 'CM divisor/switch mechanisms and the fresh geometry-review sparse Bezout algorithm, executed on the previously stopped actual matrix.',
 'A saturated new block or genuine arithmetic index reopens the integral CM11/Hodge and normalization questions.', 'geometry', True)

add('cm11-a3-211-certified-integral-product-block', [0],
 ['cm11-next-degree-integral-cycle-arithmetic'],
 'The separate A3 codimension2 block(2,1,1) has4500 rows and150 columns; its prior Smith calculation stopped after a recorded CPU bound. Its answer is not implied by the completed A2 block.',
 'Use the exact saved A3(2,1,1) constructor with the sparse Bezout certificate method and an independent replay of all integer column/row operations. Determine the residual invariant lattice and certify any2/3-primary factors. If this block finishes, use its literal relations to propose the next different Kunneth block rather than re-running a finished product.',
 'A denominator, unchecked pivot inverse, or result copied from the A2 marking rejects the arithmetic claim.',
 'A complete integer index certificate for this A3 block or an explicitly saved bounded remaining matrix.',
 'No all-degree, all-power, actual physical H1 comparison or automatic geometric target closure.',
 'Actual CM11 integral divisor source and independently reconstructed sparse integer elimination.',
 'A new integral higher-power cycle or nonunit factor changes the watched CM11 lattice and compiler arithmetic frontier.', 'geometry', True)

add('bar-to-x3-actual-power-chain-homotopy-and-higher-product', [1,8,11],
 ['cm11-degree3-bar-and-multiplicative-filtered-comparison','x3-puncture-kernel-and-integral-dga-transfer'],
 'The literal binomial-to-X3 DGA map preserves differential, unit and products, with image ranks4,6,4, and misses80 punctures. It fails strict[2] equivariance because[2]gamma2=4gamma2+gamma1. This defect alone does not exclude an integral chain homotopy.',
 'Construct the actual X3[2] cellular/cochain operator and compare the two composites on every cubic binomial generator. Use the unit-Smith source contraction and retained target contraction to solve the integral chain-homotopy equation, preserving puncture labels. Only after that equation is certified, derive and test its multiplicative homotopy defect and the first higher coherence. Run a separate actual Frobenius substitution comparison where its coefficient category is defined.',
 'A scalar degree-weight proxy for the actual target power map, division by2/3, a missing gamma carry or an unaccounted puncture term rejects the homotopy.',
 'An actual integral[2] chain homotopy plus a new multiplicative/higher equation or exact obstruction.',
 'No strict equivariance, all-degree filtered formality, Nygaard interpretation of etale flags, geometric variety map or four rational H1 maps.',
 'Integral binomial bar and retained-complement sources, composed with the newly admitted original X3 DGA and its exact power operator.',
 'A genuine operator-compatible homotopy reopens CM11/poly/normalization; a higher nonzero defect becomes an explicit retained producer obligation.', 'geometry', True)

add('cm15-actual-theta-cover-cup-matrix-and-rational-h1', [2,1],
 ['cm15-nonproduct-theta-surface-and-rational-h1'],
 'The source pass identifies a common arithmetic theta cover and ordered four-cup matrix K_ab as missing. The new K3 abelian correspondence is in H2 and cannot supply four surface H1 maps. Product-dominated and unchanged-H1 surfaces remain excluded under the retained six pair guards.',
 'Fix the actual four CM15 types for both switches and finite Schwartz vectors on one explicitly defined principal congruence cover. Verify the Weil phases on its generators before extracting a finite certified nonzero coefficient or linear combination of K_ab. Construct all four rational Betti-H1 maps on that same surface and retain integral5 denominators,12 directions,index625 and isogeny2025. If a theta coefficient cannot yet be certified, implement the precise finite arithmetic phase or cup-input producer rather than treating the formal tensor as a cycle.',
 'Wrong common cover, complex-only periods, a product-dominated seed, missing rational H1 map or zero selected ordered cup rejects the switch.',
 'A new finite geometric theta/cup operand with certified source hypotheses, or a complete admissible nonzero switch surface if all operands are supplied.',
 'No CM15 solution from Work2 ranks, formal vector spaces, H2 K3 correspondence or an uncomputed K_ab.',
 'Read-only OpenAI CM switch/theta construction and exact finite arithmetic implementation suggested by the Theory383 source read.',
 'A common-cover nonzero cup and four rational maps reopen the actual Hodge switch; failed candidates remain source-scoped with their exact guard.', 'geometry', True)

add('cm19-new-h1-nonproduct-mixed-vector', [2],
 ['cm19-new-h1-cover-or-nonproduct-mixed-cycle'],
 'The actual CM19 target requires H1(E) tensor Lambda3 H1(B). Product domination still forces zero; the elliptic factors of C2 in the new K3 construction have the wrong CM type and supply only a different H2 correspondence.',
 'Fix the actual tuple(v0,v6,chi19,-v12) and construct one nonproduct surface or cover with a computed genuinely new H1 summand. Supply algebraic correspondences to the actual E and ninefold B before evaluating the full six-direction marked mixed vector. Alternatively produce one proper codimension2 seed with that complete vector and verify its norm target.',
 'Unchanged H1, wrong elliptic CM type, an abstract isogeny without its algebraic correspondence, or a vanishing E-B contraction rejects the candidate.',
 'One actual new-H1 geometric operand or a nonzero complete mixed cycle, with a precise bounded obstruction if the chosen surface fails.',
 'No CM19 cycle from factor dimensions, a single numerical period, the K3 seed or CM15 type substitution.',
 'CM factor/projector and theta/KS cycle sources on the actual nonproduct receiver; all six marked directions remain required.',
 'A new surface H1 summand and nonzero full mixed vector reopen CM19 producer-span growth.', 'geometry', True)

add('cubic329-fano-divisor-outside-known-span', [3],
 ['cubic329-new-fano-producer-after-irreducible-scroll'],
 'Both prior tangent residual and new degree3 conic-pencil residual are irreducible. R=2h2-S is an involution inside V, so repeating it cannot grow the span. The full P2 conic family is a Fano surface, not a divisor.',
 'Use a fresh source-guided construction of a genuine codimension1 cycle on the literal Fano fourfold, or an explicit incidence operation taking the existing conic surface to that degree. Verify the incidence dimension, degree, exceptional loci and effectivity first. Compute the actual integral Beauville pairings and project its inverse-cylinder class modulo V before any amplification. If that residual vanishes, use the same pass to investigate a different producer with a new geometric premise.',
 'A surface relabelled as a divisor, an isotropic vector in the known anisotropic rational span, missing prime3 integrality or splitting either proved irreducible residual rejects the route.',
 'A genuine outside-V marked class or a new exact obstruction for the stated different producer.',
 'No Hodge target closure from an in-span surface, all-iterate theorem or effective isotropic fibration from lattice arithmetic alone.',
 'Literal cubic/Fano incidence and fibration sources; preserve the no-plane result and this cubic rather than generic-cubic hypotheses.',
 'An independently constructed nonzero complement or actual target pairing reopens Hodge producer growth and target membership.', 'geometry', True)

add('maslov-zero-actual-brane-orientation-and-curved-relation', [6],
 ['diagonal-circle-maslov-zero-evaluation-and-brane'],
 'The displayed original Maslov0 disk components have compact marked T2 evaluation cycles under a declared product spin/background0 choice. At changed level their energies differ, so they cannot mutually cancel across energy. Other equal-energy components and the source-induced brane remain unclassified.',
 'Compute the determinant-line orientation comparison between the actual source-induced relative spin/local systems and the declared product brane. Push forward both oriented evaluation2cycles with exact holonomy and Novikov weights. Investigate all additional components at the first relevant energy, then write the first curved MC or quilt equation with transported bprime. The low-energy compact component may be used as input without repeating its regularity proof.',
 'Maslov2 point counts assigned to a Maslov0 family, a chosen sign without brane comparison, omitted same-energy components or cancellation across unequal Novikov exponents rejects the operation.',
 'A source-compatible oriented contribution and one correctly graded curved relation or a precise remaining brane/bubble operand.',
 'No full disk classification, bprime=0, Floer equivalence or categorical-Kahler solution from the two known components.',
 'Moment Lagrangian2609.12033, supports and Floer orientation source passages on the original Hamiltonian carrier.',
 'An actual transported brane and verified operation reopen categorical response compilation and supported descent.', 'geometry', True)

add('genus2-boundary-test-cycle-and-localization-matrix', [5],
 ['unlabelled-torsion-two-node-consistency-and-chow-test'],
 'The same-stack two-node degree15 specialization is known in both orders, with3 locally free, four multiplicity2 and one multiplicity4 supports. The smooth Jacobian fibre forces zero-section coefficient15 but proves no Chow independence.',
 'Construct a second named complementary cycle meeting the one-node boundary in the same fine compactified Jacobian. Evaluate each locally free/nonfree support with its branch multiplicity and normalization multidegree, alongside the zero section and retained boundary cycles. Assemble the resulting intersection/localization matrix, checking the actual separating stability and graph-automorphism descent before interpreting its rank.',
 'A lost multiplicity, use of the labelled square-root base instead of the unlabelled base, mismatched chi/rigidification or support-only independence rejects the equation.',
 'A new independent same-stack intersection/localization equation with exact coefficients, or its exact remaining properness/descent operand.',
 'No rank-six/fifteen full Chow basis, genus10 comparison or every stability chamber from two degree equations.',
 'Fine compactified-Jacobian/PT and genus2 source constructions, executed with the actual two-node and smooth-fibre receipts.',
 'A verified localization relation or additional functional reopens global cycle gluing and target comparison.', 'geometry', True)

add('supported-rees-proper-boundary-and-response-correspondence', [4],
 ['supported-open-direct-rees-with-log-positive-boundary'],
 'The pole Rees family is flat with integral cusp times Gm central fibre. Adding both torus boundary directions gives two components. K+D remains positive and the marked inverse elliptic response has poles.',
 'Give a specified proper compactification of the actual Rees family over its parameter base and compute every boundary component, multiplicity and supported specialization map. Test a declared correspondence carrying the marked elliptic coordinate and cotangent data, since the known inverse morphism cannot extend. If an integral multigraded central fibre is required, construct a different explicit prime presentation and prove flatness and integrality rather than relabelling cusp times axes.',
 'Erasing the positive log boundary, applying a logCY theorem with a false premise, a nonconstant A1→E map or calling the reducible two-axis fibre integral rejects the adapter.',
 'An actual proper supported comparison or a new prime multigraded model, with exact response-category guards.',
 'No native full compiler, original marked inverse extension, arbitrary logCY transfer or complete definable algebraization.',
 'Supported/Rees and definable-algebraization source mechanisms under a deliberately proved log-positive extension or declared correspondence category.',
 'A proper support/cotangent comparison supplies a new geometric compiler producer while retaining the failed morphism and logCY hypotheses.', 'geometry', True)

add('six-line-k3-integral-product-lattice-at-two-and-three', [2],
 ['six-line-k3-monodromy-and-product-curve-correspondence'],
 'The resolved degree6 product-curve morphism and non-sign rational rank16 H2 correspondence are actual. Its integral cokernel is killed by6, but its2/3-primary Smith factors and exact Poincare normalization remain uncomputed.',
 'Choose explicit integral symplectic bases on the genus10 and genus2 curves and a marked integral basis on the resolved K3 non-sign lattice. Construct F* and F*F_*=6 with all12 exceptional curves and the mu6 action. Compute the2/3-primary Smith factors and normalize both ordered Poincare actions, their Tate shifts and polarization signs. Preserve the exceptional genus2 character3 summand that does not enter this tensor.',
 'Rational division by6 used as an integral inverse, omission of exceptional classes, wrong character or unmarked period matching rejects the index claim.',
 'A certified integral index/normalization for the actual H2 tensor correspondence or a precise missing integral marking.',
 'No prescribed KS tensor, CM15/CM19 four-H1 maps, original affine84/95 marking or full double-octic family.',
 'Actual curve-cover, integral correspondence and Kuga-Satake companion source mechanisms; retain H2 variance throughout.',
 'A marked2/3-integral H2 map reopens K3/KS compiler comparison and the separate original-boundary marking questions.', 'geometry', True)

add('six-line-k3-special-locus-ks-target', [2],
 ['six-line-k3-monodromy-and-product-curve-correspondence'],
 'The new codimension2 abelian seed is nonzero on H2,0, but NS rank at least14 makes the generic full-SO Hodge-group premise false. The seed is not already the prescribed Kuga-Satake tensor.',
 'Determine the actual transcendental Hodge substructure and its algebraic endomorphisms on this six-line K3. Search prospectively for a source theorem or explicit Clifford/tensor construction valid for that special locus, then test its exact tensor/composition against the existing product-curve abelian correspondence. Keep all polarization, field and effectivity hypotheses explicit; a missing special-locus theorem is a producer question, not a theorem by specialization.',
 'Reusing the failed full-SO theorem, treating nonzero H2,0 action as equality with a specified KS tensor or assuming specialization preserves the needed algebraic correspondence rejects the inference.',
 'A valid special-locus KS comparison or a precisely typed tensor/endomorphism obstruction with one new concrete source probe.',
 'No Hodge-conjecture breakthrough, prescribed cycle from nonvanishing alone, or surface H1 producer from the K3.',
 'KS companions and the exact surface-to-correspondence proposition already used; seek an actually applicable special-locus mechanism.',
 'An applicable Hodge-group/tensor theorem or explicit Clifford correspondence reopens the stronger geometric compiler Hodge target.', 'geometry', True)

add('sl3-signed-induced-correspondence-and-complex-framing', [17],
 ['sl3-seven-coset-building-chain-and-coefficient-cocycle'],
 'The seven-coset SL3 chain transfer is integral with actual Schreier cocycles and the original sign-induced coefficient system; ordered vertex type/volume shift is minus1. It does not supply a complex toric-bundle framing or normal CP state map.',
 'Compose the admitted signed correspondence with its transpose on one finite ordered chamber receiver, derive the actual double-coset/coefficient action and test all boundary squares. Separately instantiate the literal complex reductive toric-framing source on a named fan, basepoint and integral scaled rays; construct a typed comparison to the Q2 building only if the two coefficient/geometric categories admit one. Preserve the historical nonextension of the rank1 sign.',
 'A standard Z3 vector acted on directly by g^-1, silent localization at2, sorted-vertex sign loss, seven-point division over Z7 or Q2 apartment substituted for complex framing rejects the construction.',
 'A new signed composition identity or actual complex framing object with a verified comparison or explicit category obstruction.',
 'No whole arithmeticity theorem, faithful original Work2 group, complex Hodge cycle, normal CP channel or native interface from the building transfer.',
 'Twisted finite lattice mechanism and source2609.33488 complex framing; source categories remain distinct until an actual adapter exists.',
 'A boundary-compatible signed composition or literal source framing reopens discrete-Lie and original group/coefficient realization.', 'integral-history', True)

add('cm-nygaard-descent-and-actual-cm11-comparison', [26],
 ['supersingular-elliptic-integral-prismatic-lift'],
 'The reviewed finite perfect-cone/base-change/Nakayama proof identifies each actual finite odd Nygaard stage and its transition map; it replaces the insufficient completeness argument. The CM eigenbasis normalization is noncanonical and supplies no explicit Galois descent datum or actual CM11/poly map.',
 'Retain the actual elliptic curve overZ3 and compute how the chosen CM eigenbasis and normalizing period unit transform under a specified arithmetic Galois action. Derive and verify the descent cocycle, its semilinear Frobenius square and its action on the r1 window and one changed finite cut, including the automorphism that permutes the two CM embeddings. In a separate receiver test, propose an actual coefficient/variance-preserving map to the retained CM11 or original poly diagram and identify its geometric operand before transporting any flags.',
 'Treating a noncanonical eigenbasis as Galois invariant, dropping the embedding permutation/Frobenius twist, using the retracted filtered exactness or identifying etale degree flags with Nygaard flags rejects the transfer.',
 'One explicit arithmetic descent/transition square or an actual CM11/poly comparison operand with its exact missing geometric map.',
 'No universal descent, infinite tensor-limit exchange, CM11 prismatic realization or original poly identification from the elliptic model alone.',
 'Anschutz CM BKF periods with the filtered-exactness erratum, Anschutz-Le Bras prismatic Dieudonne and the independent finite geometric adapter; finite model realization is an input, not a replay target.',
 'A genuine descent cocycle or coefficient-correct actual original-receiver map reopens the arithmetic condensed-perfectoid/CM11/compiler edge.', 'geometry', True)

add('ainf-derived-limit-specialization-cone-after-nonzero-ordinary-limit', [27,26],
 ['actual-ainf-source-vanishing-and-specialization-square'],
 'The actual finite geometric tower is identified by the reviewed finite perfect-cone proof. Its ordinary inverse limit is aA plus bA, abstractly A2, while its generators specialize to zero and the specialized ordinary inverse limit is zero. This does not compute R1lim, completed derived tensor or a solid comparison.',
 'For the exact twisted tower choose and state the derived topology, compute the Roos difference map on the product and determine R1lim with the explicit period sections retained. Then compute the completed derived W-specialization and its comparison to Rlim of specialized stages, exposing Tor and the comparison cone. Use the admitted finite geometric maps without commuting tensor past the infinite limit, and retain the filtered-extension counterexample as a guard against unsupported exactness.',
 'Repeating an ordinary source-vanishing goal contradicted by the period sections, interchanging tensor and Rlim from finite-stage agreement, or inferring derived nonvanishing from abstract W tensor A2 alone rejects the argument.',
 'One actual derived-limit/coefficient cone calculation or a precise derived-completeness obstruction with all ordinary results preserved.',
 'No universal solid tensor/limit exchange, unrestricted filtered exactness, CM11/poly arithmetic descent or derived conclusion from ordinary rank.',
 'Actual inverse-Frobenius CM period equation, BMS/prismatic sources and solid tensor-limit mechanism; retain the erratum and exact topology.',
 'A computed R1lim/Tor comparison or explicit descent datum reopens the condensed-perfectoid source specialization frontier.', 'geometry', True)

add('contact-general-group-map-top-class-and-faithful-extension', [18,11],
 ['original-graph-contact-cellular-map-and-volume-obstruction'],
 'The admitted quotient carrier sends the central loop nontrivially in pi1 but kills its H1 class, surjects H2 and kills H3; every based map inducing that same homomorphism has the same top obstruction. Strict group equivariance and coherent based homotopies do not imply strict carrier equivariance.',
 'Classify homomorphisms F570 times Z3→the integral Heisenberg group by the centralizer of the free-factor image. Determine whether every such map kills the target orientation class, treating nonabelian and abelian images separately. If the obstruction is universal in that source category, identify the minimal actual extra attachment or changed carrier needed to support a nonzero degree3 pullback, then test it against the original X3 puncture and cup markings.',
 'A contact connection treated as closed H1, a nonfaithful quotient treated as an embedding, or an auxiliary extra cell silently inserted into the original complex rejects the relift.',
 'A precise all-homomorphism top-class theorem on the stated source or a genuine changed carrier counterexample with its extra attachment explicit.',
 'No faithful original-history/Work2 realization, full metric or Haar/heat equivalence, or a native original fourth cell.',
 'Contact nilmanifold, group centralizer and actual cellular attachment mechanisms; reuse the new DGA formality only for its declared ordinary cochains.',
 'A required nonzero top class or an explicit necessary attachment reopens poly/object/group/RDIC/compiler realization.', 'integral-history')

add('literal-character-harmonic-gauge-and-prime19-integrality', [7],
 [],
 'The actual scalar-character centered gauge has denominator norm19 for the changed measure, versus norm7 under uniform measure. Centering and harmonic-energy minimization are different choices; neither alone supplies the geometric target map.',
 'On the same marked character and integral lattice choose an explicit actual metric/energy form and solve the harmonic representative equations. Compare its cohomology class and denominators with the admitted centered gauge, checking the prime over19 and the uniform norm7 control. Determine how the retained choice changes under one legal measure/metric perturbation and whether any actual target correspondence preserves it.',
 'A permutation gauge substituted for the scalar character, a denominator canceled after unrecorded localization or a centered representative declared harmonic without its energy equation rejects the transfer.',
 'A checked harmonic-versus-centered comparison with an exact arithmetic denominator or obstruction on the same receiver.',
 'No canonical integral splitting, full Gale/Hodge target, metric-independent normalization or geometric map from a scalar identity.',
 'Complementary projectors, Hermitian forms and literal character source mechanisms; preserve the retained integral and metric choices.',
 'A prime-sensitive harmonic representative or actual choice-preserving target map reopens normalization/Gale/compiler facets.', 'geometry', True)

add('retained-history-law-and-object-map-after-register-change', [15,16,19,25],
 ['initialized-recorder-rational-boundary-and-extra-register','unequal-gamma-finite-prefix-coupling-and-fisher-observer','two-leg-stein-independent-producer-and-identifying-set'],
 'The new extra-register and projective branch constructions change the deterministic receiver, while the Gamma/Stein producers act on an explicitly declared product-bit law. Neither restores erased old history. Analytic historical families1,15,23 require a later pass after these producers are admitted.',
 'Use the full source376 register tuple to define one actual observable and its common-selection event. Compute the pushforward or conditional law on the changed receiver and compare two retained histories that previously collided after forgetting state. Include the actual branch Jacobian, event normalizer and disintegration; only then test a map to the original Gamma or bounded RDIC state receiver. Preserve analytic review qualifications and any later integral post-change findings in the chosen experiment.',
 'Identifying states because a future continuation merges them, treating one representative as the common-event law, or adding independent randomness to reconstruct discarded history rejects the comparison.',
 'A concrete full-register conditional-law/observer square or a new exact obstruction naming the required retained operand.',
 'No deterministic original-history inverse, stationary all-tail law, Fermat selection map or full physical state/forcing identification.',
 'Literal376 complete-alphabet source, common-event/disintegration mechanisms and the actual new finite-prefix Gamma/Stein interfaces.',
 'An explicit retained-register law and observer map reopens EML, Fold, object-per-dimension, Gamma, RDIC and native compiler history facets.', 'analytic', True)

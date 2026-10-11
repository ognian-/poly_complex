"""Theory383 sequencing advice. Every input is pinned; no execution or promotion."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import sys

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory382/'
sys.path.insert(0, str(R/'campaign-code/theory381-385/continuation-prep'))
from read_inventory_v1 import Adapter, LANES

def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p): return json.loads((R/p).read_bytes())
def write(name,x,final=False):
    raw=(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
    assert len(raw)<100_000_000
    p=O/name
    if final: assert not p.exists() or p.read_bytes()==raw,('immutable final',str(p))
    p.write_bytes(raw)

specs=[]
def add(ident,indices,predecessor,guard,experiment,falsifier,success,nonclaim,lead,trigger):
    specs.append(dict(id=ident,indices=indices,predecessor_test_ids=predecessor,
        exact_current_guard=guard,experiment=experiment,cheapest_falsifier=falsifier,
        bounded_success=success,broader_nonclaim=nonclaim,read_only_source_lead=lead,
        missing_producer_and_reopening_trigger=trigger))

add('work2-negative-half-square-and-weighted-walls',[8],['work2-remaining-signed-sectors'],
'The opposite mixed half-square, negative quarter-square and global corner (-1/2,-1/2) are completed. The raw two-star continuation predicts 1/14 at that corner whereas the actual integer-sector radius is 1/16; the 512-sector stop is only a search bound.',
'Use the new nonzero corner correction to construct adjacent exact chambers in the remaining negative half-square. Derive competing sector walls with all 85 periods and 324 original equations, retain every minimizer on a wall, and test the first wall under the already changed anisotropic weights. A bounded chamber search must return uncovered parameter regions explicitly.',
'At a proposed chamber vertex, one original period lower cycle or feasible integral correction with smaller radius rejects the formula; a negative-quarter J=0 certificate cannot be extended past its proved sector.',
'A genuinely new maximal certified chamber or the remaining quadrant, with matching primal/dual witnesses and a retained minimizer-fibre description; one changed-weight wall is a separate result.',
'No dense84 classification, global orbit selector, geometric H1 map or universal weighted correction theorem.',
'Quantitative filling correction source19 and retained-choice/projector actions, applied to the original addressed cochain lattice and its new signed-sector witnesses.',
'A new minimizer sector or weight-sensitive wall reopens actual Work2 period selection and object/Gamma transfer only through an explicit receiver map.')
add('fiveary-coherence-with-puncture-comparison',[9,10],['fourary-coherence-and-exterior-comparison'],
'The integral fourth comparison R and strict coalgebra q:X3→Λ≤3 Z4 are now inputs. The section i is not coalgebra, and 80 puncture classes survive in ker H3(q).',
'Derive the next five-input defect from the admitted F,H,Q,R with all ordered tensor signs and prove it is closed before applying the carrier contraction. Compare the result after strict q, and compute the first section-defect homotopy on an actual two-face. Preserve puncture terms rather than assuming a coalgebra deformation retract.',
'A signed three-face with nonzero defect boundary, or a claimed coalgebra identity for i, rejects the construction before any filler is accepted.',
'An exact next coherence and a compatible comparison identity on the literal X3 receiver, or an identified nonzero obstruction with its minimal missing term.',
'No all-order A-infinity theorem, quasi-isomorphism, arbitrary matching filler or native geometric realization.',
'Pinned cubical carrier and higher-coherence readings, together with the exterior source under integral rather than field coefficients.',
'A coherent section correction or new puncture interaction reopens original poly higher attachment and Work2 multiplicative relift facets.')
add('x3-puncture-kernel-and-integral-dga-transfer',[10],['fourary-coherence-and-exterior-comparison','nonprincipal-integral-exterior-module'],
'The actual q is counital and strictly coalgebra, giving a dual truncated DGA inclusion. Its H3 kernel has rank80; i is merely a chain section.',
'Construct the actual relative chain/cochain complex of q, identify integral puncture generators with retained labels, and compute their module structure and character/power action. Test whether a relative contraction compatible with the admitted multiplication exists in degrees≤3; compare the first nontrivial obstruction with the nonprincipal exterior module rather than identifying them by rank.',
'An explicit puncture cycle killed by q but not bounded in X3 falsifies a purported absolute contraction; a nonzero multiplication/character defect falsifies the corresponding relative compatibility.',
'A checked relative complex and one new product/action identity or exact obstruction, with a literal map to any exterior presentation used.',
'No replacement of original X3 by its torus quotient, no all-degree minimal model, and no geometric H1 realization from a DGA map alone.',
'Exterior Schreyer batch0036 and integral retained-complement mechanisms; execute on the new q and its actual puncture kernel.',
'A marked relative DGA/module map supplies a watched producer for integral syzygies, original poly and group/loop comparisons.')
add('degree2-cellular-stabilizers-and-two-edge-fibres',[11],['degree2-minimizer-fibres'],
'The midpoint affine stabilizer has no fixed integral minimizer. This is not yet a statement about a genuine cellular symmetry of the original complex.',
'Choose two actual edges with overlapping coboundaries, determine a rational two-parameter minimum/fibre chamber and its tie locus, and compute the stabilizer inside the original translation/cellular action. Test the selection obstruction under that actual action separately from the completed affine involution.',
'A purported cellular stabilizer that moves the input cochain is rejected; a rounded candidate with wrong next differential is not a correction.',
'A new exact two-edge fibre with all minimizers and either an actual cellular equivariant selector or a demonstrated cellular selector obstruction.',
'No all-input normalization, complete Work2 orbit/entropy law, or general integral filling theorem.',
'Quantitative filling and complementary projector papers, retaining the new affine obstruction as an input and changing the symmetry receiver.',
'An actual symmetry-preserving section or new finite fibre supplies a watched choice/normalization producer.')
add('weight9-integral-saturation-and-weight10-matching',[13],['weight9-matching-and-integral-lattice'],
'Weight9 has 88 rational cycles, 48 bracket boundaries and 40 new fillers; only the first eight-cycle integer window has unit Smith factors.',
'First compute the complete integral relation between all weight9 cycles and all admitted boundaries/fillers, including saturation and torsion. Insert the full reviewed weight9 data before deriving the weight10 joint-face problem and one new labelled cylinder. Use the new X3/exterior comparison only after constructing the relevant receiver map.',
'A nonunit Smith invariant or surviving labelled face rejects an integral-exactness assertion; rational rank closure cannot remove it.',
'An exact full weight9 lattice result and a genuinely new next-weight matching construction or explicit torsion obstruction.',
'No all-weight resolution, minimality, complete integral Lie saturation or original geometric attachment.',
'Pinned Lie/PBW matching sources and integral exterior syzygy mechanism, with all cylinder labels and coefficients preserved.',
'New integral torsion, a saturated matching kernel or actual geometric attachment reopens five/seven/general filler obligations.')
add('nonprincipal-exterior-second-syzygy-and-power-map',[12],['nonprincipal-integral-exterior-module'],
'The complete first syzygy of E/(ax,by) is established with the signed overlap ((b/g)y,(a/g)x). General higher syzygies and semilinear comparison remain open.',
'Compute the kernel of that actual three-generator first-syzygy matrix over ΛZ(x,y,z), including repeated/noncoprime a,b and a changed third relation. Retain torsion-sensitive presentation images and construct one power-natural comparison through the resulting two-stage segment.',
'The composite differential must vanish with left-module signs; a denominator introduced by rational row reduction or a missed nonunit Smith factor rejects an integral lift.',
'A new exact second-syzygy segment and a checked semilinear map, or a precise arithmetic obstruction on the changed presentation.',
'No arbitrary integral Schreyer theorem or automatic identification with the original X3 module.',
'Exterior Schreyer source field hypotheses, integral direct coefficient expansion and the new actual X3 coalgebra/DGA map as a separately guarded producer.',
'A longer marked integral resolution with literal comparison maps reopens the general-module transfer.')
add('initialized-recorder-rational-boundary-and-extra-register',[14,15],['nonlinear-initialized-recorder-encoder'],
'Every finite-degree two-coordinate polynomial encoder for all initialized prefix00 tails fails. The full inverse-enriched EML obstruction separately forbids unscaled multiplication/reciprocal on open sets, but does not exclude discrete-state or extra-register encoders.',
'Test whether the polynomial identity argument extends to rational two-coordinate encoders on the full initialized tail set with poles excluded. Then construct one explicit extra retained register or genuinely piecewise/nonpolynomial encoding from the actual OpenAI376 register semantics, with inverse, branch transitions and forcing written before a native lowering is attempted.',
'An encoder collision, a pole on an actual initialized state, a changed history register, or an intertwining failure on a new length family rejects the construction.',
'A correctly scoped rational obstruction or an injective changed-state encoder/decoder satisfying its actual transition equations, with unresolved physical seams named.',
'No unrestricted analytic impossibility, recovery of erased history from new randomness, or automatic native realization of a changed state machine.',
'OpenAI math376 and exact original EML/recorder history, read-only; consume actual register and initialized-tail contracts.',
'A legal extra-register or discrete-state producer reopens Fold, original forcing and compiler adapters; any signature extension must be explicitly typed.')
add('inverse-eml-scaled-receiver-and-explicit-signature-extension',[15,26],['full-eml-overlap-multiplication-and-registers','nonlinear-initialized-recorder-encoder'],
'The common-field mod3 argument excludes xy in the full stated inverse-enriched finite term language; global analyticity excludes reciprocal on every nonempty open interval. Generated rational constants are integers. These are completed obstructions, subject to final root adoption.',
'Build a declared scaled-coordinate receiver using the existing 12xy expression and track exactly where initialization, unit and chart overlap require unavailable rational constants. In a separately tagged mathematical extension, add only the missing partial operation or retained register, state its domain and compare the original ruled overlap cocycle with actual derivative/force registers. Keep original and extended signatures distinct in every contract.',
'A hidden 1/12, an inverse of an arbitrary macro, an open-set reciprocal claimed in the original language, or a lost overlap divisor immediately rejects the proposed lowering.',
'An explicit useful scaled construction with all remaining operands exposed, or a minimal guarded extension that actually executes a changed overlap; the original obstruction is preserved as a rejection rule.',
'No native default signature change, complete EML invariant, global metric/pressure/force map or Fold equivalence follows from this local construction.',
'Exact inverse-enriched EML proof and original jet/supported-open sources; compare arithmetic obstruction with actual source domains rather than replaying the excluded term search.',
'A typed scaled-coordinate or explicit extended-signature producer reopens object-per-dimension, EML, Fold and compiler gluing.')
add('unequal-gamma-finite-prefix-coupling-and-fisher-observer',[18],['conditional-gamma-unequal-rates-and-native-law'],
'The reviewed unequal-rate service certifies supplied Taylor/enclosure arithmetic only. The Hessian belongs to unshifted log Zcal; min-normalized Z is nonsmooth at ties. Ideal proposals and independence are external premises.',
'Compose an actual independent fair-bit Gamma/Dirichlet proposal producer with the reviewed unequal-rate interval decision. Give one finite-prefix coupling and a declared simplex/Fisher observer, accounting for unresolved enclosures, proposal attempts, normalization stops and fallback without conditioning on success. Test a common-rate shift and minimum tie as hostile metric controls.',
'A claimed exact conditional law after finite success conditioning, an unchecked proposal field on a budget stop, or use of the min-shifted Z Hessian rejects the composition.',
'A complete changed-rate finite-prefix sampling/error contract and one checked observer with exact retained total; native composition receives credit only if its typed ports are installed.',
'No deterministic reconstruction of forgotten fractions, total-variation identity, complete object-law equivalence or universal metric transport.',
'Gamma/Dirichlet conditional sampling sources plus the admitted fixed-bit coupling and newly reviewed unequal-rate checker.',
'An actual nested independent proposal stream and propagated error bound reopens the conditional native kernel and object/Gamma/RDIC receiver.')
add('original-rdic-finite-angular-descent-witness',[19],['rdic-angular-ancilla-variational-step'],
'The strict angular descent is on the declared original epsilon=1/4,q=100 instance with E81 and the full metric; scalar local optimality and one ancillary ascent do not imply global optimality.',
'Choose an explicit small nonzero amplitude in the admitted angular direction, bound positivity and the full entropy/production Taylor remainder, and certify a numerical or symbolic upper witness strictly below the scalar branch value. Then vary q or a genuinely different noncommuting ancillary direction with the actual core and expectation retained.',
'A finite deck average substituted for E81, loss of uniform faithfulness, wrong generator convention or an unbounded remainder rejects the proposed improvement.',
'One finite admissible original state with a certified better RDIC upper value, and a bounded q threshold or distinct ancillary Hessian result if obtained.',
'No exact full optimum, global scalar proof, cb/Lp endpoint lower bound or all-parameter instability.',
'Wave44/45 Ricci/entropy and matrix-production papers, applied to the actual new angular mechanism rather than a scalar-spectrum analogy.',
'A better finite-amplitude state or full-sector lower estimate reopens the optimum; uniform endpoint/core control remains separately watched.')
add('relative-state-complete-domain-and-dirac-cp-adapter',[20],['relative-cp-fixed-kernel-state-comparison'],
'Compact weak-star metric fibres are established for the continuous C*-algebra at each finite amplification, with the full nonscalar kernel fixed. They are not compact fibres of all normal von Neumann states, and factor-one Clifford identification is false.',
'Test uniform amplification dependence of the existing relative CP distortion and construct a source-Dirac compatible pair with its actual C1 constants, or prove its concrete obstruction. On a declared normal-state domain, determine the exact additional tightness/core condition needed for passing the fibre comparison to the von Neumann receiver.',
'A pair of states with different kernel restrictions, a claimed factor-one map contradicted by the supported Pauli field, or a compactness claim for unrestricted normal states rejects the transfer.',
'A genuine improved relative/complete comparison on a specified domain, or a necessary extra premise with an explicit hostile normal-state sequence.',
'No absolute quantum metric, multiplicative return, full force/pressure or heat intertwining from approximate state maps.',
'Pinned CP/Dirac source action45 and the actual globally supported Pauli witness; retain spin/density conventions and all amplifications.',
'A valid source C1 CP map or uniform normal-state/core condition reopens categorical, object and RDIC adapters.')
add('gamma-zero-excursions-and-higher-mode-memory',[21],['radial-clock-boundary-and-two-time-generator'],
'The exact first-mode correlation and fractional regimes hold for every A>0. At A<1 the fractions have no continuous extension through a total-radius hit; at A=1 the finite-time clock is finite but has infinite stationary mean.',
'Use the original coordinate CIR process to derive one second-degree Dirichlet-mode correlation or a full conditional two-time kernel, retaining boundary laws. For A<1, define an excursion-indexed angular observation with an explicit restart rule derived from the actual coordinate process and test whether it is independent, coupled or non-Markov across zeros.',
'An assumed continuous fraction path through zero, finite forbidden clock moment, or unproved independent angular restart rejects the construction.',
'A new higher-mode two-time law or rigorously identified excursion transition on a declared observer, with an executable bounded receiver where possible.',
'No averaged-clock Markov quotient, unspecified reset, complete fraction process or recovered deterministic recorder history.',
'Gamma radial/Wright-Fisher and boundary/semigroup source passages, consumed against the actual all-shape correlation and coordinate generator.',
'A genuine boundary/core transition or richer temporal observable reopens object-metric and retained-state process comparison.')
add('fixed-lattice-ricci-critical-crossover-and-loop-transport',[22,16],['fixed-lattice-contact-ricci-state-map','heisenberg-index3-period-and-loop-realization'],
'At fixed u>3, raw central trace scales as h^(2-u/2), normalized central mass tends to zero, and fixed toral labels lose mass. Geometric Haar state is preserved by the identity but heat is not. Legal graph/contact Nielsen moves are now actual inputs.',
'Derive uniform two-parameter estimates near u=3 for the actual fixed-lattice Ricci path, identify the crossover with the inherited critical mixture without interchanging limits blindly, and compute a named mode crossing with one-sided physical-time derivatives. Compare one newly realized Nielsen contact pullback with the original metric, connection and generator, retaining its nonfaithful graph quotient.',
'Confusing raw central trace with normalized probability, varying ell along the fixed-lattice flow, discarding central modes or declaring heat intertwining from Haar invariance rejects the comparison.',
'A certified crossover law or actual mode-crossing formula, plus a checked changed marked map or its exact generator defect.',
'No normal fixed-label limit, original81 identification, universal Ricci/RDIC equivalence or unmarked full group theorem.',
'Wave44/45 Ricci sources, inherited critical-law sources and the new literal graph/contact producer; preserve source physical time and gap hypotheses.',
'Uniform critical estimates or a full marked period/state/core map reopens spectral-RDIC and original native comparisons.')
add('thorin-central-mellin-ordinate-and-certified-inversion',[23],['original-mellin-vertical-tail-and-two-sample-stein'],
'The actual Gamma random-mean factorization proves exponential vertical decay and a u=2,c=1 tail. A central Mellin ordinate is still missing; no finite Fox-H parameter list follows from this factorization.',
'Construct a certified evaluator for E M^(it), or an equivalent original-law Mellin integral, on a bounded central contour. Control the continuous Thorin measure approximation near x=0 and infinity, combine ordinate/quadrature error with the explicit tail, and produce one nontrivial density enclosure. Compare any proposed Fox-H pole list with the actual strip and asymptotics before admission.',
'Ignoring the x=0 scale singularity, swapping divergent moments, using only the contour tail, or fitting finitely many moments as a Fox-H proof rejects the evaluator.',
'An actual certified original-law density/inverse-Mellin evaluation at a declared point and error, or a precise remaining integrability/ordinate obstruction.',
'No finite Fox-H representation, all-observer native heat map or unrestricted inverse formula from a bounded contour calculation.',
'Thorin/Gamma random-mean and Mellin/Fox-H sources, applied to theta=3/(4x²), exp(-x)dx and the actual interior strip.',
'A central ordinate producer plus deterministic error control reopens Fox-H executable search and the original heat observer.')
add('two-leg-stein-independent-producer-and-identifying-set',[23,18],['original-mellin-vertical-tail-and-two-sample-stein','conditional-gamma-unequal-rates-and-native-law'],
'The current checker computes arithmetic cross statistics on supplied arrays. Independence is not inferred from two arrays; a finite feature family need not identify the law and a finite cross statistic can be negative.',
'Bind two genuinely independent declared sample producers to the damped observer and propagate their truncation/coupling errors. Separately prove whether a specified countable positive damping set with an interior accumulation point identifies the law under the actual analytic hypotheses, retaining finite-feature failure examples.',
'Reusing one sample leg, asserting finite-statistic positivity or finite-feature characteristicness, or treating array literals as independence evidence rejects the claim.',
'A composed two-leg discrepancy with a checked expectation/error contract and a valid identifying-set theorem or counterexample on the exact law class.',
'No complete stochastic native interface or all-law identification from one finite feature vector.',
'Positive-kernel/Stein papers and the admitted actual-law damped transform, with independence and analytic continuation made explicit.',
'An independent sample port or valid identifying observer family reopens Gamma/object/Fox-H search composition.')
add('cm11-next-degree-integral-cycle-arithmetic',[0],['cm11-all-power-integral-cycle-generation'],
'The complete rank165 Tate lattice on A² in codimension2 is integrally generated by the actual twenty-divisor products. This does not prove all powers or higher degree; rational Frobenius weights alone cannot prove saturation.',
'Compute actual cubic divisor products first on A, then the first informative Künneth block of A² in codimension3. Determine exact integer Smith factors, particularly at 2 and3, and compare any divided-power candidate with an actual integral Chow producer rather than formal division. If no new obstruction occurs, advance a changed A³ codimension2 block using the same marked geometry.',
'A nonunit Smith factor, wrong inverse-polarization convention or fixed-mod-l class without an integral lift rejects universal integral generation.',
'A new degree/power integral generation result or exact index obstruction with a geometric repair candidate and its missing cycle spelled out.',
'No all-power integral Hodge/Tate theorem, global physical marking, arbitrary KS tensor or effectivity claim.',
'Hermitian source2610.01731 and CM cycle/switch sources, now tested against actual higher product lattices rather than another rational rank calculation.',
'A genuine higher integral cycle or nonunit index reopens CM11 lattice, normalization and KS target construction.')
add('cm11-degree3-bar-and-multiplicative-filtered-comparison',[1,10],['cm11-geometric-filtration-and-common-homotopy','fourary-coherence-and-exterior-comparison'],
'The strict low-degree Frobenius quotient is valid through degrees1,2 only; the ordered section is equivariant up to homotopy and the [2] filtration is nonsplit over Z2. These are etale structures, not Nygaard flags.',
'Extend the actual integer-valued polynomial bar complex to the first cubic cochains and its genuine H3. Construct Frobenius and [2] on all generators, derive an integral multiplicative comparison with ΛH1 through degree3, and identify the first higher section homotopy. Compare the strict X3 exterior inclusion only through a literal typed chain map.',
'Killing the real H3 by a two-term truncation, inserting 1/2 or1/6 without integral binomial generators, or using scalar flags as crystalline data rejects the extension.',
'A new integral degree3 comparison with actual cohomology and retained nonsplitting, or an exact denominator/higher-coherence obstruction.',
'No full bar quasi-isomorphism, all-degree formality, Nygaard/Ainf comparison or native geometric compiler from finite cochains.',
'Actual etale/bar and retained-complement source passages, with higher-coherence and exterior mechanisms used only under integral matching hypotheses.',
'A genuine higher multiplicative/Frobenius comparison supplies a watched CM11/poly/normalization producer.')
add('cm15-nonproduct-theta-surface-and-rational-h1',[2],['cm15-nondivisor-albanese-surface'],
'Every product-dominated smooth surface, and every cover with unchanged H1, has zero selected four-cup under all six retained CM15 pair guards. Products, symmetric squares and resolved product quotients cannot repair this target.',
'Extract the actual arithmetic theta-surface construction from the pinned CM source and test a declared surface outside the product-domination/unchanged-H1 class. Construct its Albanese and all four rational H1 maps with the actual CM15 types before evaluating the ordered four-cup. A new-H1 cover is a candidate only after its new Hodge summand is computed.',
'Any hidden product domination, pullback-isomorphic H1, failed rationality of a selected map or zero selected cup rejects the proposed switch seed.',
'One actual rational geometric surface correspondence with a nonzero admissible ordered cup, or a new exact obstruction that eliminates the stated producer without closing all surfaces.',
'No CM15 solution from complex periods, Work2 H1 rank, generic Hodge dimensions or an auxiliary K3 with H1=0.',
'Pinned OpenAI CM switch/theta surface and companion KS papers; source hypotheses, rationality and divisor kernels must be executed on the actual factors.',
'A genuinely new H1 surface with nonzero selected cup reopens the four-factor switch; the product obstruction remains an active rejection guard.')
add('cm19-new-h1-cover-or-nonproduct-mixed-cycle',[2],['cm19-jacobian-factor-mixed-cycle'],
'Even putting E and B factors in both curve Jacobians cannot escape the product-domination obstruction: every mixed E–B pairing vanishes under the actual nonisogenous simple-factor guard.',
'Construct one nonproduct surface or genuinely new-H1 cover carrying actual algebraic correspondences to E and B, compute the new Hodge summand, and evaluate the full H1(E)⊗Λ³H1(B) component. Retain the existing Bertini factor projector as an input, not as a completed surface cycle.',
'A zero E–B pairing in every 2+2 term, unchanged H1 cover or merely abstract Jacobian isogeny without the actual correspondence rejects the attempt.',
'A proper nonzero mixed cycle with marked target coordinates, or a precise obstruction for the changed geometric producer.',
'No CM19 target from factor dimensions, products or automorphism types alone; CM15 and CM19 slots stay distinct.',
'CM factor/projector and KS cycle papers, with an explicit new geometric surface and rational maps.',
'A nonproduct/new-H1 seed with a nonzero actual mixed component reopens the CM19/Hodge producer.')
add('cubic329-new-fano-producer-after-irreducible-scroll',[7],['cubic329-isotropic-fano-divisor-producer'],
'The new residual T=9h²−2S is geometrically irreducible and birationally ruled; the no-plane theorem excludes vertical components. Its component-splitting question is locally finished, its AJ class lies in V and has square278. The known two-dimensional Fano Gram remains rationally anisotropic.',
'Use a fresh source-guided Fano fibration/divisor construction genuinely different from splitting T, or justify the tangent construction on one changed family/iterate by its actual Gauss and exceptional loci before using it. For a claimed new Fano divisor compute its integral Beauville pairings, effectivity/nef premises and inverse-cylinder target. If an iterate only preserves V, record that closure and redirect to a different producer within the same pass.',
'A purported residual component of the now irreducible T, an isotropic vector in the known anisotropic span, or use of generic-cubic stability without checking this cubic rejects the route.',
'An actual outside-V marked divisor/surface or a rigorously new obstruction to a concrete producer, preserving the still-open target-membership test.',
'No new Hodge target from the degree21 surface, no all-iterate formula and no isotropic effective class from lattice arithmetic alone.',
'Actual cubic/Fano/isotropic-fibration source constructions and the pinned no-plane theorem; literature must propose a different geometric mechanism with checkable hypotheses.',
'An independently constructed divisor with nonzero residual modulo AJ(V), or an actual isotropic fibration, reopens producer-span growth and target membership.')
add('diagonal-circle-maslov-zero-evaluation-and-brane',[4],['diagonal-circle-brane-and-disc-count'],
'The small disks are regular Maslov0 with once-marked local dimension2; the large cap has Maslov4. The toric Maslov2 count and bprime=0 are not supplied by the moment source.',
'Fix the actual relative spin, orientation and local-system data and identify the compactification of the small-energy once-marked disk component. Compute its oriented evaluation chain and possible boundary/bubbling terms, then test the first curved/Floer or quilt relation with the source-induced brane. Compare the two pole families under a changed regular level, retaining their unequal energy weights.',
'A zero-dimensional Maslov2 count assigned to this Maslov0 family, omitted moving normal graph, unproved energy-gap compactness or arbitrary spin sign rejects the operation.',
'One globally justified oriented evaluation contribution or exact obstruction to its closure, and a specified relation to the transported bounding data.',
'No full disk classification, bprime identification, Floer equivalence or categorical-Kahler benchmark from local regularity alone.',
'Moment Lagrangian source2609.12033 and actual supported/Floer orientation passages, applied to the original response rather than an independent toric fibre.',
'A counted/chain-level operation with the actual brane data reopens categorical response compilation and supported descent.')
add('unlabelled-torsion-two-node-consistency-and-chow-test',[5],['unlabelled-moduli-distinct-closure-cycle'],
'The unlabelled degree15 two-torsion closure has generic separating6+9 and nonseparating7+4·2 limits. Different supports and generic boundary degrees do not prove Chow independence.',
'Choose a literal two-node genus2 degeneration in the same fine compactified Jacobian and compute both specialization orders, including normalization multidegrees, gluing and branch multiplicities. Then intersect the resulting closure with a named complementary test family or use same-stack localization to compare it with ZA,ZB,ZN and the completed Poincare closure.',
'A lost multiplicity2 branch, unstable multidegree, mismatched two specialization orders or a support-only independence argument rejects the proposed global relation.',
'An actual deeper-boundary consistency formula and at least one exact intersection/localization coefficient or a precise remaining stack-theoretic operand.',
'No full rank-six Chow basis, marked rank15 target, arbitrary stability chamber or labelled-to-unlabelled identification without descent.',
'Fine compactified-Jacobian/PT source and genus2 cycle passages, preserving rigidifications and deleted-edge degree conventions.',
'A same-stack global relation or independent intersection functional reopens compiler gluing and target cycle comparison.')
add('supported-open-direct-rees-with-log-positive-boundary',[6],['supported-open-changed-boundary-rees'],
'Changing compactification or using a reduced-SNC logCY surface mapping dominantly and generically finitely back cannot repair V=(E minus P)×Gm. Fractional boundaries and correspondences change the hypotheses; logkappa after resolution is controlled by open invariance, not automatic Q-triviality.',
'Construct a direct multigraded Rees/degeneration model on the actual affine coordinate ring of V with its full positive logarithmic boundary retained. Test flatness, support, cotangent/log-canonical terms and the requested response map explicitly. If a correspondence or higher-dimensional carrier is used instead, state and verify its new map category before any source transfer.',
'A relabelled logCY compactification of V, suppressed boundary component, unproved affine/source premise or claimed dominant morphism from the excluded surface class rejects the adapter.',
'A genuine supported Rees construction under a correctly extended log-positive contract, or a precise obstruction showing which source theorem needs extension.',
'No automatic source logCY theorem, original full geometric compiler, or native transfer through an untyped correspondence.',
'Pinned supported/logCY/Rees paper mechanisms, used to derive and verify a changed lemma rather than waive their failed hypotheses.',
'A direct source-compatible log-positive construction or actual new-category comparison reopens supported descent and definable algebraization.')
add('six-line-k3-monodromy-and-product-curve-correspondence',[3,2],['original-degeneration-exceptional-period-square','cm15-nondivisor-albanese-surface'],
'The new proper six-line smoothing has nearby K3 Y0, H1=0 and integral specialization beta+aE. Before the sixth-root base change, the actual automorphism T→zeta6 T supplies monodromy. A product domination here concerns H2 of a K3, not the forbidden CM15 four-H1 surface seed.',
'Compute fixed loci of each monodromy power, its integral/rational H2 eigensummands and the eigenspace carrying H^{2,0}, checking all weighted-chart and Lefschetz terms. Test the root-proposed actual product-curve map C1:u^6=f6(t,1), C2:v²=1-w^6, (t,u;w,v)→[t:1:uw:u³v]. Compactify and resolve it, determine degree and the mu6 action (u,w,v)→(zeta u,zeta^-1 w,zeta^-3 v), then compute pull-push on H2 and the H1(C1)⊗H1(C2) component. Use this actual correspondence to formulate a marked KS/period target, retaining possible integral indices at2,3.',
'A fixed-point contribution lost at X=Y=0, unproved degree6, unresolved rational-map base locus, integral division by6 or treating H1(Y0)=0 as a nonzero switch seed rejects the claim.',
'An actual monodromy decomposition and resolved curve-product correspondence with checked degree/pull-push, yielding one new explicit H2 tensor/period target or a precise obstruction.',
'No CM15/CM19 four-H1 cycle, automatic CM property, KS algebraic cycle, original84/95 marking or full historical double-octic family.',
'Pinned six-line/double-cover and Kuga-Satake companion sources; source global double-octic admissibility remains inapplicable, while the new map is checked directly on the literal sextic.',
'An actual H2 tensor correspondence or monodromy-compatible integral marking reopens K3/KS geometric compilation; a separate nonzero rational surface-H1 producer is still needed for CM15.')
add('sl3-seven-coset-building-chain-and-coefficient-cocycle',[17],['sl3-extended-building-and-integral-cocycle'],
'The actual g-inverse Q2 lattice/apartment map retains H twisting, valuations, type shift−1 and extended volume. The seven-point cocycle splits over Z2 but remains obstructed over Z7; complex toric-bundle framing is a separate source datum.',
'Extend the marked vertex/apartment action to oriented simplicial chains and construct the actual seven-coset correspondence on one finite chamber complex, checking both subgroup-index push-pull and boundary identities. Carry the exact permutation cocycle over Z2 and Z7 through that correspondence. If the complex toric framing source is used, supply its literal basepoint/fan/scaled rays through a separate comparison, not by changing fields silently.',
'A wrong orientation, missing coset, push-pull factor other than7, Z7 centering by1/7 or a Q2 apartment substituted for complex source framing rejects the construction.',
'One new exact chain-level Hecke correspondence with coefficient-local cocycle behavior and explicit source guards.',
'No whole arithmeticity theorem, original abstract-group identification, complete building quotient or complex toric framing from lattice proximity.',
'Twisted finite lattice source and toric framing source2609.33488, with the actual local-field and coefficient categories retained.',
'A chain-level boundary-compatible index/cocycle map or actual source framing reopens discrete-Lie original realization.')
add('supersingular-elliptic-integral-prismatic-lift',[24,1],['nonsplit-geometric-nygaard-and-solid-base-change','cm11-geometric-filtration-and-common-homotopy'],
'The actual odd crystalline elliptic Nygaard receiver is proved after specialization, with F=A sigma and V=-A sigma^-1. The descended Z3 service is narrower. A height-one companion matrix or special-fibre Hodge line alone does not identify a geometric generic filtration.',
'Use the actual smooth Z3 lift y²=x³−x and its de Rham differential to construct or identify its integral Breuil-Kisin/prismatic module with Frobenius, Hodge filtration and transition maps. Check the j1728/CM action over the appropriate unramified extension and recover the admitted special-fibre matrix in an explicitly related basis. Compare its genuine flags with the separately etale CM11 flags without conflating them.',
'A determinant-height check without geometric identification, dropped Frobenius twist, constant-basis generic Hodge guess or use of etale degree flags as Nygaard data rejects the lift.',
'One actual geometric integral prismatic lift with all named comparison maps, or an exact remaining crystalline-to-prismatic realization operand.',
'No universal Ainf specialization exchange, CM11 prismatic realization, original poly native map or perfectoid descent.',
'Nygaard2610.05892, actual elliptic/Dieudonne source and integral prismatic/Breuil-Kisin passages, read-only; execute the geometric comparison rather than add another abstract 2x2 matrix.',
'A genuine integral prismatic producer with transitions reopens the nonsplit geometry and before-specialization limit comparison.')
add('actual-ainf-source-vanishing-and-specialization-square',[25,24],['nonsplit-geometric-nygaard-and-solid-base-change'],
'The specialized solid-W iteration limit is M[-1] by uniform two-step contraction. Finite-perfect W tensor exchange is established; W[1/3] is hostile. The before-specialization Ainf source limit vanishing is still missing.',
'For the actual new geometric prismatic tower, identify its source transition ideal and prove or refute uniform contraction in its correct derived topology. Evaluate the two separate conditions W tensor Rlim E_s=0 and Rlim(W tensor E_s)=0, using the already proved second condition as an input. Derive one actual specialization comparison square only if the first condition is supplied.',
'Assuming derived tensor commutes with inverse limits from finite-stage agreement, replacing Ainf contraction by a constant W matrix or dropping the nonperfect coefficient counterexample rejects the exchange.',
'An actual before-specialization vanishing/comparison theorem on the declared elliptic tower, or an explicit obstruction or required completeness/derived-limit hypothesis.',
'No all-Ainf or nonperfect-solid coefficient theorem, infinite-tower perfectoid descent or universal geometric base change.',
'Nygaard2610.05892 and solid tensor/limit2605.03658 source passages, with derived topology, coefficient category and twists explicit.',
'An actual uniform Ainf source contraction or precise derived base-change criterion reopens condensed-perfectoid specialization and compiler flags.')
add('original-graph-contact-cellular-map-and-volume-obstruction',[16,10],['heisenberg-index3-period-and-loop-realization','fourary-coherence-and-exterior-comparison'],
'The sealed primary quotient kills t1. The reviewed changed quotient sends t1 to the central commutator and already has a continuous carrier realization with based-homotopy equivariance. Its t1 image is zero in target H1; its contact-loop period is not a closed cohomological period. Graph and X3 kernels remain distinct.',
'Give an explicit cellular/cochain refinement of the already constructed Q=(R570×T3)^(3) map, choose the legal-move homotopies and test their first composition coherence. Compute integral H1,H2,H3 and the pulled connection. The exhibited map factors through graph times one circle: prove its top-degree vanishing, then test whether every group map F570×Z3→Heisenberg has the same obstruction by analyzing centralizers and abelian images. Compare with the actual X3 exterior map only through a literal marked map.',
'A quotient presented as faithful, a central connection form treated as closed H1, an unfilled source2/3-cell or a claimed volume/state map with zero top-degree pullback rejects the identification.',
'An actual cellular and integral cohomological comparison with legal-move homotopies, or an exact top-degree/marking obstruction separating period transport from full state/heat transport.',
'No full original group/Work2 identification, metric isometry, Haar/heat equivalence or common puncture kernel from matching ranks.',
'Graph/PBW, contact nilmanifold and actual index3 source mechanisms, cross-tested with the new strict X3 coalgebra and analytic full-metric receivers.',
'A marked cellular/connection map and nonzero required class, or a precise missing attachment, reopens poly/object/group/RDIC/compiler connections.')

# The draft can be rebuilt as the parent finishes root adjudication. Final mode
# requires all authoritative inputs and writes a byte-stable immutable artifact.
def build(final=False):
    a=Adapter(str(R/(D+'continuity-prep/adapter-input-v1.json')))
    desc=read(D+'continuity-prep/adapter-input-v1.json')
    old={t['id']:t for t in a.portfolio['tests']}
    assert len(old)==25
    assert {p for s in specs for p in s['predecessor_test_ids']}==set(old)
    record_path=D+'root/selected-records-input-v1.json'
    if not (R/record_path).exists():
        assert not final,'Root selected records pending'
        record_path=D+'root/selected-records-draft-v1.json'
    records=read(record_path)['records']
    coverage_path=D+'root/complete-receiver-coverage-v1.json'
    rows=read(coverage_path)['rows'] if (R/coverage_path).exists() else None
    row_index={} if rows is None else {(r['commitment_id'],r['facet_id']):i for i,r in enumerate(rows)}
    required=[D+'root/selected-records-input-v1.json',coverage_path,D+'root/root-residual-decisions-v1.json',D+'root/local-debt-lifecycle-v1.json',D+'root/mathematical-adjudication-v1.md']+[D+'review-'+l+'/review-v1.json' for l in ['geometry','integral','analytic']]
    missing=[p for p in required if not (R/p).exists()]
    assert not final or not missing,missing
    assert not final or len(records)==27,len(records)
    tests=[]
    for raw in specs:
        s=dict(raw)
        indices=s.pop('indices')
        unresolved=[i for i in indices if i>=len(records)]
        ids=[records[i]['id']for i in indices if i<len(records)]
        pairs=sorted({(b['commitment_id'],b['facet_id']) for p in s['predecessor_test_ids'] for b in old[p]['existing_bindings']})
        refs=[]
        for cid,fid in pairs:
            entry=a.entries[cid,fid];assert entry['operative_assignment_required']
            payload=a.binding_payload(cid,fid)
            ref=dict(commitment_id=cid,facet_id=fid,original_question_ref=a.parents[cid]['question_record'],
                inherited_binding_ref=entry['inherited_operative_record'],
                current_theory381_receiver_ref=payload['latest_receiver']['latest_coverage_ref'],all_context_refs=payload['all_context_refs'])
            if rows is not None:
                ref['current_theory382_receiver_ref']=dict(manifest=pin(coverage_path),json_pointer='/rows/'+str(row_index[cid,fid]))
            refs.append(ref)
        parents=sorted({cid for i in indices if i<len(records) for cid in records[i]['parents']}|{cid for cid,fid in pairs})
        evidence=set()
        for i in indices:
            lane='geometry'if i<8 else 'integral'if i<18 or i>=24 else 'analytic'
            proof='geometry/primary-proofs-v1.md'if i<8 else 'integral-history/primary-proofs-v1.md'if i<18 else 'analytic/primary-proofs-v1.md'if i<24 else 'root/nygaard/proof-v1.md'if i<26 else 'root/eml-inverse/proof-v1.md'
            evidence.update([D+proof,D+'review-'+lane+'/review-v1.json'])
        tests.append(dict(**s,consumes_record_ids=ids,unresolved_draft_record_indices=unresolved,
            original_selected_clause_refs=[dict(manifest=pin(record_path),json_pointer=f'/records/{i}')for i in indices if i<len(records)],
            predecessor_tests=[dict(manifest=a.documents['latest_successor_test_portfolio'],json_pointer=f'/tests/{list(old).index(t)}')for t in s['predecessor_test_ids']],
            declared_parent_question_refs=[a.parents[c]['question_record']for c in parents],contextual_parent_ids=parents,
            existing_bindings=refs,proof_and_review_pins=[pin(p)for p in sorted(evidence)if(R/p).exists()],
            hostile_controls=s['cheapest_falsifier'],watched_producer=s['missing_producer_and_reopening_trigger'],
            review_qualifications_override_unqualified_primary_or_draft_wording=True,
            completed_clauses_are_inputs=True,broader_parents_remain_open=True,status='advisory-next-attempt-not-executed',automatic_promotions=0))
    assert {r for t in tests for r in t['consumes_record_ids']}=={r['id']for r in records}
    lanes={cid:lane for lane in LANES for cid in a.assignment(lane)['primary_parent_ids']}
    assert set(lanes)==set(a.parents)
    parent_plan=[]
    for cid,p in a.parents.items():
        owned=[i for i,r in enumerate(a.inventory['incidences'])if r['commitment_id']==cid and r['operative_assignment_required']]
        parent_plan.append(dict(commitment_id=cid,primary_lane=lanes[cid],original_question_ref=p['question_record'],
            complete_operative_incidence_indices=owned,proposed_test_context=[t['id']for t in tests if cid in t['contextual_parent_ids']],
            context_is_not_a_binding_application=True,every_operative_binding_requires_substantive_receiver_pass=True,
            no_contextual_test_drops_the_literal_question=True))
    actions=[dict(inventory_ordinal=i,commitment_id=x['commitment_id'],primary_lane=lanes[x['commitment_id']],
        original_action_ref=x['full_action_ref'],proposed_test_context=[t['id']for t in tests if x['commitment_id']in t['contextual_parent_ids']],
        exact_literal_action_and_source_hypotheses_remain_mandatory=True,complete_source_action_manifest=a.inventory['literal_source_actions'])for i,x in enumerate(a.actions)]
    assert len(parent_plan)==63 and sum(len(p['complete_operative_incidence_indices'])for p in parent_plan)==2298 and len(actions)==46
    suffix='v1'if final else 'draft-v1'
    assignment=dict(schema='Theory382SuccessorWholeViewAssignment-v1',authority='Advisory addressing only; no executed receiver passes.',
        complete_assignment_bundle=desc['bundle'],inventory=pin(D+'continuity-prep/generated/operative-inventory-v1.json'),
        complete_current_receiver_coverage=pin(coverage_path)if rows is not None else None,
        parent_assignments=parent_plan,source_action_assignments=actions,
        completed_whole_inputs=dict(count=86,lifecycle=a.documents['local_debt_lifecycle'],replay_required=False),
        all5307_historical_contexts=a.inventory['context_occurrences'],
        assignment_rule='Every lane receives the complete shared scope, all literal parent tests, all 2298 bound applications and every historical context. Parent test contexts sequence discovery, never replace receiver-local binding passes. Every literal source action remains mandatory. Existing completions are consumed as inputs and are replayed only after changed dependencies or concrete failure.',automatic_promotions=0)
    write('whole-view-assignment-'+suffix+'.json',assignment,final)
    protected=['fiveary-coherence-with-puncture-comparison','nonprincipal-exterior-second-syzygy-and-power-map','unequal-gamma-finite-prefix-coupling-and-fisher-observer','thorin-central-mellin-ordinate-and-certified-inversion','cm11-degree3-bar-and-multiplicative-filtered-comparison','cm15-nonproduct-theta-surface-and-rational-h1','six-line-k3-monodromy-and-product-curve-correspondence','diagonal-circle-maslov-zero-evaluation-and-brane','sl3-seven-coset-building-chain-and-coefficient-cocycle','supersingular-elliptic-integral-prismatic-lift','actual-ainf-source-vanishing-and-specialization-square']
    out=dict(schema='Theory382AdvisorySuccessorTests-v1',proposed_campaign='Theory383',
        authority='Complete successor sequencing advice; root adopts final reviewed qualifications. No future execution claimed.',
        inputs=[pin(p)for p in required if(R/p).exists()]+([]if record_path in required else [pin(record_path)]),pending_root_inputs=missing,
        complete_shared_scope=a.documents['opening_scope'],complete_assignment_bundle=desc['bundle'],
        whole_view_assignments=pin(D+'successor-prep/whole-view-assignment-'+suffix+'.json'),counts=a.counts(),
        complete_frontier_required=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,historical_contexts=5307,completed_whole_inputs=86,new_scoped_clause_inputs=len(records)),
        tests=tests,new_parent_ids=[],new_facet_ids=[],whole_binding_closures=0,sequencing_is_not_scope_reduction=True,
        all_other_literal_obligations_remain_mandatory=True,no_unbounded_absence_claim_from_failed_bounded_test=True,
        recurring_lane_requirements=dict(blind='Fresh source-free four-client sentinel before disclosure of expected conclusions or corpus leads.',
            corpus='Fresh exact-source/adapter reader and an orthogonal-surprise or historical-reopening role. Read-only mirror. Every literal action and changed source hypothesis gets its own receiver-local pass.',
            trajectory='New canonical constructions, hostile rejections and useful partials, version-pinned; temporal and whole-lineage holdouts, effective sample size and leakage audit, equal-checker-budget symbolic baselines. Learned proposals never promote or mutate.',
            review='Fresh independent mathematical reconstruction and runtime/publication review; selective formalization for a stable reusable kernel when useful.'),
        protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,proposed_substantive_effort_units=21,
            proposed_paper_implementation_units=7,proposed_fraction='1/3',candidate_portfolio=protected,
            allocation='Three primary lanes: five substantive units each, including two implemented source-to-receiver units each; root mathematical integration: two units including one implementation unit; fresh reviews: three units; trajectory evaluation: one unit.',
            accounting='Research/implementation estimate, not elapsed time or number of records; reconcile actual substantive effort at closure and add protected implementation if other effort grows.',
            native_composition_credit='Only actual installed typed ports and verified composition. Separately callable exact services and written results retain distinct authority.',administrative_preparation_credit=0),
        root_proposed_unexecuted_cross_line_leads=['Actual six-line K3 order-six H2 monodromy','Resolved C1×C2→Y0 mu6 quotient correspondence; no CM15 four-H1 inference','Original graph/contact cellular map and top-degree state obstruction'],
        automatic_promotions=0)
    write('next-tests-'+suffix+'.json',out,final)
    validation=dict(status='PASS'if final else 'DRAFT-PASS-WITH-PENDING-ROOT-PINS',tests=len(tests),
        all_current_root_clauses_consumed=True,current_record_count=len(records),all25_inherited_tests_have_successors=True,
        exact_existing_binding_refs=sum(len(t['existing_bindings'])for t in tests),full_parent_assignments=63,
        full_operative_bindings=2298,unique_facets=557,literal_source_actions=46,historical_contexts=5307,
        completed_whole_inputs=86,new_parent_or_facet_ids=0,full_frontier_carried_by_pin=True,
        pending_root_inputs=missing,unresolved_record_indices=sorted({i for t in tests for i in t['unresolved_draft_record_indices']}),
        mathematical_execution_claimed=False,automatic_promotions=0)
    assert not final or not validation['unresolved_record_indices']
    write('validation-'+suffix+'.json',validation,final)
    print(json.dumps(validation,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--final',action='store_true');build(p.parse_args().final)

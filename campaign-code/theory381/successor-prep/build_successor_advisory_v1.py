"""Theory382 sequencing advice; preserve full scope and do not confer authority."""
from pathlib import Path
from hashlib import sha256
import json
import runpy

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory381/'
api = runpy.run_path(str(R / D / 'continuity-prep/read_inventory_v1.py'))
a = api['Adapter']()

def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

def read(p):
    return json.loads((R / p).read_bytes())

def write(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False) + '\n').encode()
    assert len(raw) < 100_000_000
    f = O / name
    assert not f.exists() or f.read_bytes() == raw, ('immutable destination', str(f))
    f.write_bytes(raw)

records_path = D + 'root/selected-records-input-v1.json'
records = read(records_path)['records']
assert len(records) == 27
old = {t['id']:t for t in a.portfolio['tests']}
current_coverage_path = D + 'root/complete-receiver-coverage-v1.json'
current_rows = read(current_coverage_path)['rows']
current_index = {(r['commitment_id'], r['facet_id']): i for i, r in enumerate(current_rows)}
specs = []

def add(ident, indices, predecessor, pairs, guard, experiment, falsifier, success, nonclaim, lead, trigger):
    specs.append(dict(id=ident, indices=indices, predecessor_test_ids=predecessor, pairs=pairs,
        exact_current_guard=guard, experiment=experiment, cheapest_falsifier=falsifier,
        bounded_success=success, broader_nonclaim=nonclaim, read_only_source_lead=lead,
        missing_producer_and_reopening_trigger=trigger))

def pairs(key):
    return [(b['commitment_id'],b['facet_id']) for b in old[key]['existing_bindings']]

add('work2-remaining-signed-sectors', [10], ['signed-work2'], pairs('signed-work2'),
    'The positive half-square and a>=0,b<=0 rectangle are completed inputs. On the latter R=max(a/8,-b/8,(1/9-b)/27); absolute-value continuation is false.',
    'On the same X3 and four compact periods, construct exact primal/dual certificates first for a<=0,b>=0 and then a,b<=0. Enumerate candidate modular walls only to propose chambers; prove all integer-sector coverage and retain nearest-integer ties. Reuse translated compact cycles to test a changed weighted norm.',
    'A single rational point where the proposed symmetry formula violates a translated compact-period dual cycle rejects that formula before a chamber proof.',
    'An exact new closed chamber or whole remaining quadrant, with lower cycle and upper integral-cochain witness and explicit wall/tie behavior.',
    'No dense84 classification, all minimizer-orbit theorem, H1 realization or universal weighted-norm optimum follows from a two-parameter phase extension.',
    'Read-only quantitative filling correction source19 and retained-choice source actions; apply their coefficient/lift hypotheses to the original addressed cochain complex.',
    'New nonuniform sector or integral minimizer orbit reopens the literal Work2 completion tests; an actual chain-to-geometric H1 map is separately watched.')
add('fourary-coherence-and-exterior-comparison', [11], ['multiplicative-higher-coherence'], pairs('multiplicative-higher-coherence'),
    'Integral binary H and ternary Q are now supplied; Q is an operation coherence, not a general attaching-map filler.',
    'Write the four-input Stasheff defect with the actual cubical diagonal, H and Q, retain all tensor Koszul signs and character powers, and use the integral carrier contraction to construct its next filler. In parallel build one augmentation-compatible X3-to-exterior chain comparison on actual cells and test its binary compatibility.',
    'Compute the boundary of the proposed four-input defect on a signed edge and one two-face; a nonzero result exposes a sign or lower-coherence omission before solving.',
    'A literal four-input chain identity and face-compatible filler, or a bounded obstruction with its omitted operand identified; one actual comparison map is a separate positive deliverable.',
    'A finite coherent prefix is not an A-infinity equivalence, native Whitehead/Postnikov realization, or a universal five/seven-cell attachment.',
    'Pinned cubical carrier/contraction and exterior-resolution readings in the integral source packet, with field assumptions separated from Z.',
    'An integral comparison preserving augmentation/products, or a new labelled matching map, triggers the original poly/Work2 and higher-filler receivers.')
add('degree2-minimizer-fibres', [12], ['non-top-integral-correction'], pairs('non-top-integral-correction'),
    'Two actual nonzero-coboundary examples have sharp3/5 correction; L2^R(X3)=1/18 and universal37/18 are distinct facts, not an orbit classification.',
    'Parameterize a changed rational family around an admitted degree2 example, solve its constrained integer-correction chambers, and compute stabilizers and all minimizers on one tie wall. Compare equivariant selectors under a literal original translation action; retain the integral-coboundary premise.',
    'Show whether nearest rounding breaks the next differential and whether a proposed unique selector changes under the stabilizer of the same cochain.',
    'One nontrivial family of exact minimum and minimizer-fibre certificates, including the group action and an honest selector or selector obstruction.',
    'No general integral filling theorem or all Work2 orbit/choice entropy claim from these fibres; the changed d=2 torsion complex is not X3.',
    'Quantitative filling source19 and complementary-projector/retained-choice mechanisms; construct the lattice constraint rather than crediting another source read.',
    'New actual orbit action or preserved section reopens retained normalization and full period-selector questions.')
add('weight9-matching-and-integral-lattice', [14], ['higher-lie-matching'], pairs('higher-lie-matching'),
    'Weight8 has a24-dimensional rational joint-face kernel,12 retained bracket lifts and12 complementary V fillers; neither minimality nor integral saturation is established.',
    'Insert all admitted weight8 fillers before computing the next normalized joint-face kernel. Construct its degree3 matching maps and both labelled cylinder endpoints. For one small changed sublattice compute integral Smith factors and compare rational versus integral closure.',
    'One surviving face component or nonunit Smith factor falsifies an asserted filler or integral saturation; do not recount old rational generators.',
    'The next nonzero weight matching problem resolved with full retained labels, plus a stated integral-lattice result on a bounded receiver.',
    'No all-weight simplicial resolution, minimal-model assertion, augmentation section or original ambient attachment follows.',
    'Pinned Lie matching/PBW source passages and the actual Heisenberg labelled-cylinder packet; use exterior torsion controls across lineages.',
    'New joint-kernel generator, integral torsion or actual geometric attachment reopens the corresponding five/seven/higher-filler facets.')
add('nonprincipal-integral-exterior-module', [13], ['general-integral-exterior-module'], pairs('general-integral-exterior-module'),
    'The completed principal module E/(d ell), primitive ell, has an exact periodic resolution. General multi-relation modules and the original X3 DGA comparison are pending.',
    'Choose a genuinely two-relation integral exterior module with one shared nonunit coefficient and an overlap syzygy, compute its signed first two syzygies and Smith saturation, then test the semilinear power comparison on the actual presentation. Preserve source Groebner/PBW prerequisites or replace the import by a direct integral proof.',
    'A relation overlap whose signed lift has nonzero differential, or a nonunit Smith factor suppressed by rationalization, rejects the proposed resolution.',
    'An exact nonprincipal integral resolution segment with torsion and power-natural comparison on a changed presentation.',
    'No arbitrary-module Schreyer theorem, integral Lie saturation or automatic native X3 realization.',
    'Read-only exterior Schreyer source in batch0036 and existing integral source-action8; keep field antecedents visible.',
    'A marked nonprincipal presentation satisfying exact lift identities triggers general-module transfer; an X3 DGA map remains a separate producer.')
add('nonlinear-initialized-recorder-encoder', [15,24], ['original-recorder-from-real-eml'], pairs('original-recorder-from-real-eml'),
    'Three initialized tag tails exclude invertible affine encoders into the specified nonlinear Henon transition. They do not exclude polynomial, rational, analytic or state-extended encoders.',
    'Attempt a degree2 then degree3 retained-state encoder and decoder on the actual initialized tag/rho branches, writing the intertwining equations in the full EML signature. Preserve branch domains, tail compatibility and actual forcing. If finite-degree equations fail, retain that degree bound and test one extra retained register instead of asserting nonlinear impossibility.',
    'Evaluate the exact intertwining and inverse on the three affine-hostile tails plus one new initialized tail; a collision or failed transition rejects the candidate before global extension.',
    'One injective initialized branch with an explicit nonlinear inverse and transition map, or a certified finite-degree obstruction with an untested larger class clearly pending.',
    'No erased-history reconstruction from new random fractions, no unrestricted nonlinear impossibility and no global physical map from determinant1.',
    'OpenAI math376 differential-equation construction and pinned original recorder/EML source passages, read-only; use their actual register semantics.',
    'A native encoder/decoder or a new retained register enabling consistent whole-tail extension triggers Fold, EML, compiler and original forcing tests.')
add('full-eml-overlap-multiplication-and-registers', [24], ['native-jets-and-supported-gluing'], pairs('native-jets-and-supported-gluing'),
    'The full signature f(t)=t^3+t+1, subtraction and1 already constructs the cubic shear and jet polarizations. The12xy-only obstruction is restricted; unscaled tw and guarded1/t are not supplied.',
    'Determine the full-signature polynomial clone on a two-variable overlap, first seeking an exact expression for tw from cubic polarization and retained constants. If a coefficient obstruction survives, prove it for the full signature. Separately install a guarded inverse operation only if its existing native contract permits it, bind actual derivative registers, and check the ruled transition cocycle on t!=0 and w+12t^2!=0.',
    'Use coefficient congruences for every admitted generator, then exact overlap substitution; reject a formula that silently inserts1/12, changes the signature, or crosses a removed divisor.',
    'An exact full-signature overlap expression or correctly bounded clone obstruction, plus one native register/jet dictionary with checked domain and cocycle.',
    'Do not reopen the completed cubic-expression task. Local jets, Jacobian or symplectic form do not give the original full metric, state, forces, invariant completeness or global Fold law.',
    'Pinned full EML history and source jet/definable-algebraization passages; compare the supported-open and negative-characteristic guards separately.',
    'Unscaled multiplication, legal guarded inverse or actual register lowering reopens original object-per-dimension/EML/Fold/compiler global gluing.')
add('conditional-gamma-unequal-rates-and-native-law', [18], ['conditional-rational-gamma'], pairs('conditional-rational-gamma'),
    'Common-rate rational shapes now have a fixed-bit coupling, exact retained total and small-denominator failure bound. Success conditioning is not exact Dirichlet; simplex fallback is g e1.',
    'For two unequal positive rational rates at fixed total, derive the tilted simplex normalizer and an executable envelope or certified rejection scheme. Bind the actual independent fair-bit stream and a declared simplex observer to the retained kernel. Compare a changed rational-shape example with the common-rate limit and quantify all stopping/fallback errors.',
    'Check that the tilted density integrates to one and that the proposed acceptance bound stays valid at both simplex endpoints; unequal rates must not pass the common-rate-only service.',
    'A separately callable unequal-rate kernel with certified bounded normalization/error and explicit randomness provenance, plus exact retained-total tests.',
    'No native operation composition without installed ports; no total-variation equality after success conditioning or deterministic recovery of forgotten masses.',
    'Pinned Gamma/Dirichlet envelope and Stein source passages; consume existing fixed-bit service evidence rather than replaying it unchanged.',
    'A native stochastic interface or certified changed-rate kernel reopens object-law/Gamma/Fold receiver questions under distinct probabilistic and deterministic semantics.')
add('rdic-angular-ancilla-variational-step', [19], ['original-branch-rdic-variational'], pairs('original-branch-rdic-variational'),
    'The original branch gives an upper witness below1.96164915 Psi(3q); this is not optimal. Noncommuting finite corners and angular-core perturbations are actual but not a complete bound.',
    'Derive the scalar critical equation and certify its stationary point on the admissible branch. Then perform a second-variation calculation in one true angular mode coupled to the admitted noncommuting ancilla block, retaining E81 and the actual jump/heat generator. Seek a strictly better admissible witness or a proved nonnegative local variation.',
    'Compare the exact second variation with the BKM lambda and entropy2lambda tangent conventions; a perturbation outside the faithful-state or generator-core domain is rejected.',
    'A certified branch minimizer or explicit improved angular/ancillary upper witness, with a bounded local stability result if no improvement is found.',
    'No full original variational infimum, cb/Lp endpoint estimate or lower bound from a finite upper witness.',
    'Read-only Ricci/RDIC and entropy source actions4,5,6,39; preserve matrix reference and operator-domain assumptions.',
    'A better admissible state or rigorous full-sector lower bound triggers the original optimal constant; an endpoint/core producer is independently watched.')
add('relative-cp-fixed-kernel-state-comparison', [20], ['smooth-two-sided-cp-domain'], pairs('smooth-two-sided-cp-domain'),
    'Heat-smoothed S and conditional-expectation T have two-sided operator-Lipschitz estimates. Their nonscalar angular-constant kernel is retained and TS is not exact off it.',
    'Define the relative state space by fixing the restriction to the actual kernel algebra, prove when the quotient seminorm gives a finite separating metric there, and quantify both CP state transports. Test the prescribed source Dirac/C1 domain against this relative formulation and compute the geometric-generator commutator on one true Fourier mode.',
    'Two states agreeing on the kernel but not separated by the quotient seminorm, or a kernel mismatch under S/T, falsify the proposed relative metric comparison.',
    'An actual relative-state comparison with controlled distances and amplification, or a precise additional compactness/domain premise; one explicit generator defect is retained.',
    'No absolute compact quantum metric, multiplicative return, exact retraction or native full force/period map without those further constructions.',
    'Pinned CP approximate-order/Dirac source and action45, with source C1 assumptions checked instead of silently replaced by geometric Lipschitz bounds.',
    'A preserved kernel assignment plus valid source domain opens relative categorical/object/RDIC transfer; an exact generator intertwiner would reopen the stronger native question.')
add('radial-clock-boundary-and-two-time-generator', [21], ['radial-memory-retained-process'], pairs('radial-memory-retained-process'),
    'For A>1 the retained CIR radius and random clock give the joint process. A=2 has infinite second spectral moment; component simplex faces may be hit.',
    'Study the first unresolved lower-shape regime0<A<=1 using stopped total-radius paths and a declared boundary extension. Determine whether the angular clock can be restarted and whether a specified two-time observable has a limit. For1<A<=2 derive a fractional small-time correlation estimate compatible with the divergent second moment.',
    'Track the clock integral on an actual radius hitting event and compare stopped boundary conventions; finite variance or averaged-clock claims must fail when their integrals diverge.',
    'A precise boundary/core classification or fractional correlation bound for a declared regime, with an executable stopped-clock receiver when valid.',
    'No universal averaged-clock Markov quotient, restored erased history, or unspecified boundary process.',
    'Pinned Gamma radial/Wright-Fisher and semigroup-domain passages; reuse the established joint generator and independently verify boundary hypotheses.',
    'A valid clock boundary/core map triggers original object-metric and process-law comparison; new source boundary data reopens the exact stopped regime.')
add('fixed-lattice-contact-ricci-state-map', [22], ['contact-critical-boundary'], pairs('contact-critical-boundary'),
    'The beta1/2 moving-marking law retains integer q and Bstar_u. The varying ell=sqrt(h) path is not the fixed-lattice Ricci flow, which has ell prime0.',
    'Use the actual fixed-lattice Ricci ODE and retained lattice connection to derive the spectral branch evolution, with gap-separated derivatives and normalized trace. Compare its long-time rescaling to the newly completed mixed continuous/integer law only through an explicit marking/state map; keep every q and central multiplicity.',
    'A purported correspondence with nonconstant lattice ell, wrong periods, lost q mass or a fixed-label normal limit is rejected immediately.',
    'A concrete marked fixed-lattice trajectory with a state/period comparison on an explicitly defined observation, or an exact incompatibility under that proposed map.',
    'No original81 RDIC equivalence, universal source Kähler contraction, or normal fixed-label limit from matching scalar spectra.',
    'Read-only Ricci papers from waves44/45 and existing actions7,38,40; execute the actual ODE and trace normalization rather than an analogy.',
    'A marked period/core/state map or new valid normalized trace limit reopens Ricci-spectral-RDIC and heat-period bridge facets.')
add('original-mellin-vertical-tail-and-two-sample-stein', [23], ['original-damped-stein-foxh'], pairs('original-damped-stein-foxh'),
    'The original infinite-mean law has a positive damped Gram and absolute Mellin strip1-u/2<Re z<3/2. Neither a Fox-H gamma quotient nor vertical contour decay is established.',
    'Choose an interior vertical line, derive an explicit decay/tail estimate for the actual original Mellin transform from its law, and build a certified truncated inverse-Mellin observer. Separately construct the two-independent-leg damped discrepancy with its native observer contract. Attempt a finite Fox-H parameter identification only if its actual poles and branches match.',
    'Check the derived vertical bound against the actual transform and both endpoint divergences; two independent samples must not be replaced by the same-sample Gram. A finite gamma quotient with wrong pole multiplicities is rejected.',
    'One certified original inverse-Mellin contour/tail evaluator or precise failure of a specified contour bound, and an explicit independently sampled observer statistic.',
    'No full Fox-H representation, unrestricted RKHS identifiability, undamped first moment or ordered-history recovery.',
    'Pinned Fox-H/Mellin and damped Stein source24681; its undamped first-moment assumption fails and must remain outside the import.',
    'Actual vertical decay plus matching positive-heat parameter data opens Fox-H composition; a two-sample native interface opens jump-observer execution.')
add('cm11-all-power-integral-cycle-generation', [0], ['cm11-integral-cycle-and-cochain'], pairs('cm11-integral-cycle-and-cochain'),
    'Five actual divisors form the integral fixed lattice on A at the reviewed local primes; rational all-power generation does not imply saturated integral generation on A^m.',
    'Start with A^2 at a retained coefficient prime and codimension2. Construct all factor and Poincare divisor classes in the marked tensor/exterior lattice, compute their product span and Smith factors against the actual Frobenius-fixed lattice, and turn any extra saturation class into a precise algebraic-cycle target. Preserve the polarization-compatible local marking.',
    'A nonunit Smith factor or a finite mod-l invariant with no integral lift rejects integral equality before claiming new cycles.',
    'An exact higher-power integral divisor-product lattice comparison with a cycle map, equality or a quantified index and named missing target.',
    'No all-powers integral Tate theorem, physical/global marking or prescribed KS correspondence from one power/degree.',
    'CM construction and Kuga-Satake corpus sources plus actual divisor/endomorphism inputs from the reviewed CM11 proof; read-only source-local hypotheses.',
    'A saturated new product degree, nondivisor integral class or actual prescribed tensor map triggers the Hodge geometric compiler target.')
add('cm11-geometric-filtration-and-common-homotopy', [1,25], ['cm11-integral-cycle-and-cochain','original-filtered-solid-comparison'],
    [('compiler-cm-primitive-field-extension','369-frontier-CM11-physical-marking-and-target-bridge'),('prismatic-filtered-native-receiver','t369-nonsplit-finite-filtered-minor-specialization')],
    'The étale bar cochains and integral Frobenius homotopy are actual. Their scalar quotient is not Frobenius-stable, and declared coefficient flags are not geometric Nygaard data.',
    'Construct a genuinely Frobenius-stable finite subquotient or a retained derived comparison of the actual cochains, then obtain a geometric filtration basis from an identified crystalline/prismatic model. Feed its full stages and lower homotopy to the common-lattice solver, retaining semilinearity explicitly rather than disguising it as an arbitrary linear operator.',
    'First test Frobenius descent on the proposed quotient and filtration preservation; separate stage solutions with no common solution remain a decisive hostile.',
    'An actual geometric filtered comparison object and a common lift or exact obstruction for it; if the original geometric model is missing, supply a derived comparison map and name the unfilled filtration operand.',
    'No étale/crystalline identification by analogy, no scalar-quotient Frobenius, no inferred original Nygaard flags or all-power compatible geometric tower.',
    'Pinned crystalline/Nygaard source2610.05892 and actual CM11 tower imports; source comparison theorems must match coefficients, completion and variance.',
    'A geometric full filtration plus Frobenius-stable chain map triggers condensed-perfectoid and CM11 compiler reuse of the finite solver.')
add('cm15-nondivisor-albanese-surface', [2], ['cm15-new-h1-surface'], pairs('cm15-new-h1-surface'),
    'Nonample elliptic-base covers add four H1 dimensions yet their Albanese surface class remains divisor-generated and both selected four-cups vanish.',
    'Search the pinned CM/surface corpus for a surface with an explicitly computable non-divisor-generated Albanese class, then construct its four rational H1 maps into the actual CM15 factors. Test the ordered four-cup before applying any switch. Alternatively alter one exact pair-vanishing premise with an actual geometric correspondence and compute the resulting target.',
    'Project the proposed Albanese class to the selected exterior component; if it is divisor-generated under the admitted pair vanishing, reject before another cover search.',
    'One actual rational surface witness with nonzero selected four-cup and all maps marked, or an exact exclusion of a newly specified non-divisor class family.',
    'New H1 dimension, a complex period vector or another product/ample cover is not an exceptional cycle. Keep both switches,12directions,index625,isogeny2025 and integral5 gluing.',
    'Read-only OpenAI CM15 construction and corpus surface/Albanese/correspondence sources; the positive target is a geometric class outside the proven divisor-generated obstruction.',
    'An actual non-divisor Albanese component or changed valid pairing map reopens CM15; Work2 supplies H1 only after an actual rational geometric realization.')
add('cubic329-isotropic-fano-divisor-producer', [9], ['cubic-divisor-outside-ajv'], pairs('cubic-divisor-outside-ajv'),
    'The marked known Fano Gram[[6,6],[6,2]] is anisotropic over Q. Any actual rational isotropic divisor is outside AJ(V); none is yet constructed.',
    'Test an actual fibration/rational-map construction on F(X) for a nef isotropic divisor, checking its existence from the original cubic equations and computing the marked Beauville pairing. If a different independent divisor appears, apply the accepted inverse cylinder and compute its exact target vector.',
    'A rational vector in the known two-plane cannot be isotropic; reject a candidate whose computed class is still in that plane or whose fibration has no actual map.',
    'An independently realized Fano divisor outside the old span with exact class/pairings, or a bounded obstruction to a specified geometric fibration family.',
    'No universal nonexistence, Hodge target, Q descent, Chow equality or integral inversion at2/3 from the rational Gram test alone.',
    'Original cubic329/OAI source and pinned Fano/cylinder literature; new equations or a certified divisor construction are required.',
    'An actual new divisor or independent marked Hodge target triggers producer-span growth and standing target membership.')
add('cm19-jacobian-factor-mixed-cycle', [3], ['cm19-new-proper-seed'], pairs('cm19-new-proper-seed'),
    'An actual Bertini curve has the prescribed ninefold as a Jacobian factor via correspondences. The obvious C times E product kills three same-curve H1 slots.',
    'Use the constructed algebraic factor projector to test a surface correspondence involving two independent curve factors or a nonproduct family; compute the complete ordered mixed CH2/Betti component on the actual target. Seek an explicit proper cycle seed rather than further automorphism-type dimension matching.',
    'Count the H1 slots on each curve and apply the exact projector; any three slots on a single curve or zero full marked vector rejects the product recipe.',
    'One proper mixed cycle with nonzero prescribed marked component or a new exactly bounded projector-family obstruction.',
    'No exceptional target from the existence of a Jacobian quotient alone; physical integral, spin/metric and coefficient guards remain.',
    'CM19/OAI factor construction and read-only algebraic-correspondence/Jacobian literature; CM action through correspondences lies outside old rotation exclusions.',
    'A nonzero proper mixed seed or independent correspondence connecting the factor to target tensors reopens CM19/KS producer growth.')
add('diagonal-circle-brane-and-disc-count', [4], ['original-circle-floer-quilt'], pairs('original-circle-floer-quilt'),
    'The original diagonal-circle response topology and two area2pi/6pi discs are actual. The source transports some bounding cochain; bprime=0 and counts are unproved.',
    'Choose the actual regular middle chamber and retain its source-induced spin/orientation/local-system data. Compute Maslov indices and regularity for the displayed disc classes, then a signed count or an explicitly justified potential contribution. Compare the transported bounding cochain and the first quilt/continuation operation with the response receiver.',
    'A disc with wrong boundary condition, missing regularity or orientation reversal invalidates its contribution; a nonzero obstruction term rejects the assumed zero bounding cochain.',
    'One rigorously counted original-carrier disc contribution and brane-compatible operation, or an exact obstruction to a specified brane choice.',
    'Areas and topology are not Floer counts; no full category equivalence, independent-torus substitution or native response map without the adapter.',
    'Moment-Lagrangian source2609.12033 and Fukaya-with-supports passages, read-only; source hypotheses and transported bprime are explicit.',
    'A counted operation with actual brane data triggers categorical-Kahler and geometric response compilation.')
add('unlabelled-moduli-distinct-closure-cycle', [7], ['relative-jacobian-closure-maps'], pairs('relative-jacobian-closure-maps'),
    'Two ordered separating loci descend to the same unlabelled image closure. The invariant cycle is available; an independent pair on the quotient is not.',
    'Construct a branch-swap-invariant incidence condition with genuinely different support, for example a specified relation between the two rigidified sheaf coordinates, and compute its proper image and fibre intersections. Test separating and nonseparating stability labels before comparing the required six/fifteen global targets.',
    'Pull back the proposed new unlabelled cycle to the ordered cover; if its support is merely the swapped old locus or its class is dependent after descent, reject independence.',
    'One actual distinct invariant closure with retained stack/degree multiplicities and exact intersection data, or a precise dependency proof for the specified condition.',
    'Fibre intersections do not establish global independence; full boundary/PT, nonseparating and genus10 maps remain pending.',
    'Pinned universal Poincare source2610.01829 LemmaL:prod and compactified-Jacobian source actions36; preserve rigidifications and stability.',
    'A genuine quotient-distinct cycle or explicit global relation reopens the full genus2 closure comparison without duplicating labels.')
add('supported-open-changed-boundary-rees', [5,24], ['supported-log-boundary-and-exceptional-periods','native-jets-and-supported-gluing'],
    [('compiler-multi-rees-degeneration','369-frontier-multi-Rees-valid-compactification'),('compiler-definable-algebraization','t368-later-actual-ruled-surface-nonlinear-third-jet-quotient')],
    'The fixed open(E minus P) times Gm has log Kodaira dimension1 for every smooth SNC compactification; changing only its compactification cannot yield log CY.',
    'Keep that same-open obstruction as input. Specify a changed boundary coefficient theory or a genuinely changed open for which the source theorem remains valid, construct its flat integral multi-Rees family, and write the actual restriction/nearby-cycle comparison back to the original receiver. Check the full EML overlap before asserting global algebraization.',
    'Compute K+D and the common-open map before any degeneration claim; a hidden deletion/addition of boundary invalidates a supposed same-open comparison.',
    'A valid changed-boundary family with exact source hypotheses and an explicit comparison map, or a receiver-local obstruction identifying the failed premise.',
    'No same-open log-CY compactification, automatic original source import or global period/metric map.',
    'Pinned supported-Fukaya/log-boundary/multi-Rees passages and source action35; changed coefficients must have an independently applicable theorem.',
    'A valid common comparison family or legal boundary-theory adapter reopens the original geometric compiler rather than replaying the excluded compactification search.')
add('original-degeneration-exceptional-period-square', [6], ['supported-log-boundary-and-exceptional-periods'],
    [('compiler-global-retained-choice','t366-genus2-universal-boundary-monodromy'),('compiler-multi-rees-degeneration','t370-ordered-double-cover-multiplicity')],
    'The ruled surface and its blowup SNC family are proper and actual but auxiliary; they do not identify the unspecified original degeneration.',
    'Insert the explicit genus2 exceptional geometry into the original ordered-centre degeneration where its equations permit it, construct the comparison morphism and compute the central/nearby marked cycle square with every excess term. Use the existing Gysin and Mayer-Vietoris maps as inputs, then test a higher-degree period component.',
    'Reversing the centre order or confusing central restriction(a,a) with specialization to a must break the proposed square on an explicit H1 basis.',
    'An actual original-to-auxiliary comparison with a commuting integral period/cycle square, or a precise obstruction localized to a stated centre or excess term.',
    'The auxiliary family has trivial monodromy and cannot certify the original global degeneration; its H1 does not give a CM15 four-cup.',
    'Pinned semistable/nearby-cycle and ordered-double-cover source actions2,31,35; retain the exact original global family as a required operand.',
    'A geometric comparison map carrying the marked exceptional curve triggers compiler and poly-SNC period realization.')
add('sl3-extended-building-and-integral-cocycle', [8,17], ['property-t-lattice-correspondence'], pairs('property-t-lattice-correspondence'),
    'The index7 SL3Z correspondence and rational/real flag map are actual; the integral augmentation class has order7. They are not yet source extended apartments or a7-sheeted coarse quotient.',
    'At the changed characteristic-zero local field Q2, construct the action of the actual g=diag(2,1,1) correspondence on lattice classes/apartments, retaining valuation and framing. Compare its induced boundary flag map and the existing subgroup cocycle. Check whether the source scaled-ray hypotheses hold in this concrete reductive receiver.',
    'Test one adjacent lattice pair and one stabilizer intersection: loss of adjacency, framing or the order7 integral residue rejects the proposed source transfer.',
    'A literal equivariant extended-building/apartment map with source guards and cocycles on the same correspondence, or an exact failed hypothesis for that map.',
    'No arithmeticity theorem for the original Work2 group, no scalar-character import for the rank7 module, no coarse covering degree from subgroup index.',
    'Read-only extended-building source33488 and finite-lattice source2609.17506; scalar versus induced-module hypotheses remain separate.',
    'An actual valued apartment/framing/scaled-ray producer triggers the discrete-Lie source route; a marked Work2/group map is a distinct future bridge.')
add('nonsplit-geometric-nygaard-and-solid-base-change', [26,25], ['original-filtered-solid-comparison'], pairs('original-filtered-solid-comparison'),
    'All finite projective cuts, fixed-coefficient completion and varying-iteration solid W homotopy limit are now inputs. Perfect W coefficients commute; W[1/p] is an exact hostile to arbitrary exchange.',
    'First candidate, not an admitted theorem: verify the actual supersingular elliptic curve E:y^2=x^3-x over F3, trace0, its rank2 crystalline H1 and an integral Dieudonne basis giving F=[[0,-3],[1,0]] with sigma=id on W(F3). Read source2610.05892 iterative Nygaard definition before comparing this slope1/2 block: do not assume it equals the naive F^-s(3^(rs)M) lattice. Supply Hodge filtration, cochain origin and transition maps, then use the common-flag solver on a finite retained window and prove compatibility. If this candidate fails, choose another actual nonsplit geometric filtered complex. Separately test A_inf-to-W base change for the completed tower under stated derived-completeness/Tor conditions.',
    'A nonsplit extension lost after choosing a basis, an incompatible common lift, or W[1/p]-type tensor failure rejects the proposed exchange before any perfectoid descent assertion.',
    'One actual nonsplit geometric tower with a proved compatible comparison, or a precise derived base-change criterion applied to a genuine receiver with a computed obstruction.',
    'No general A_inf specialization-limit exchange, nonperfect solid coefficient theorem, perfectoid descent or inferred native ports.',
    'Pinned Nygaard2610.05892 and Scholze2605.03658 solid tensor/limit passages, read-only; distinguish W-linear dualizability from A_inf specialization.',
    'An actual nonsplit geometric filtration plus transition maps, or a valid derived base-change criterion, reopens condensed-perfectoid and CM11 filtered compilation.')
add('heisenberg-index3-period-and-loop-realization', [16], ['property-t-lattice-correspondence'],
    [('group-tree-path-presentation','t368-contact-nilmanifold-central-loop-connection-adapter'),('poly-log-metric-cell-adapter','t368-contact-nilmanifold-exact-Gamma-fulltensor-heat-adapter')],
    'The marked contact-compatible GL2Z subgroup has index3 and canonical composition. It is distinct from the reductive SL3 correspondence and from a full original graph/Work2 group identification.',
    'Construct one legal original graph/loop move whose integral action lies in the admitted index3 subgroup, lift it to the marked contact nilmanifold, and compute the connection/central period and full metric/Gamma pullback. Compare composition on two noncommuting legal moves with retained loop data.',
    'A move outside the parity subgroup, changed central period, or same abelian action with distinct retained loop behavior rejects the purported original identification.',
    'One actual original loop-to-contact map preserving the declared marked structure, or an exact obstruction to the specified legal move.',
    'No whole group presentation, PBW filtration, original Work2 equivalence or reductive arithmeticity from a contact lift.',
    'Pinned Heisenberg/contact and graph/PBW source actions27,43 plus actual index3 construction; use full marked maps rather than abstract group likeness.',
    'A legal loop realization with integral period and metric/core transport reopens poly/group/Work2/RDIC connections.')

assert len(specs) == 25
old_covered = {p for s in specs for p in s['predecessor_test_ids']}
assert old_covered == set(old), (set(old)-old_covered)
tests=[]
for s in specs:
    refs=[]
    for cid,fid in s.pop('pairs'):
        entry=a.entries[cid,fid]
        assert entry['operative_assignment_required'],(cid,fid)
        payload=a.binding_payload(cid,fid)
        refs.append(dict(commitment_id=cid,facet_id=fid,
            original_question_ref=a.parents[cid]['question_record'],
            inherited_binding_ref=entry['inherited_operative_record'],
            current_theory380_receiver_ref=payload['latest_theory380_receiver']['latest_coverage_ref'],
            current_theory381_receiver_ref=dict(manifest=pin(current_coverage_path),json_pointer='/rows/'+str(current_index[cid,fid])),
            all_context_refs=payload['all_context_refs']))
    indices=s.pop('indices')
    parent_ids=sorted({cid for i in indices for cid in records[i]['parents']}|{r['commitment_id']for r in refs})
    proof_paths=set()
    for i in indices:
        if i<10: proof_paths.update([D+'geometry/primary-proofs-v1.md',D+'review-geometry/review-v1.json'])
        elif i<18: proof_paths.update([D+'integral-history/primary-proofs-v1.md',D+'review-integral/review-v1.json'])
        elif i<25: proof_paths.update([D+'analytic/primary-proofs-v1.md',D+'review-analytic/review-v1.json'])
        else: proof_paths.update([D+'root/nygaard/proof-v1.md',D+'review-integral/review-v1.json'])
    tests.append(dict(**s,consumes_record_ids=[records[i]['id']for i in indices],
        original_selected_clause_refs=[dict(manifest=pin(records_path),json_pointer=f'/records/{i}')for i in indices],
        predecessor_tests=[dict(manifest=a.documents['latest_successor_test_portfolio'],json_pointer=f'/tests/{list(old).index(t)}')for t in s['predecessor_test_ids']],
        declared_parent_question_refs=[a.parents[c]['question_record']for c in parent_ids],
        contextual_parent_ids=parent_ids,existing_bindings=refs,
        proof_and_review_pins=[pin(p)for p in sorted(proof_paths)],
        hostile_controls=s['cheapest_falsifier'],watched_producer=s['missing_producer_and_reopening_trigger'],
        review_qualifications_override_unqualified_primary_or_draft_wording=True,
        completed_clauses_are_inputs=True,broader_parents_remain_open=True,
        status='advisory-next-attempt-not-executed',automatic_promotions=0))
assert {r for t in tests for r in t['consumes_record_ids']}=={r['id']for r in records}

lane_for_parent={cid:lane for lane in api['LANES']for cid in a.assignment(lane)['primary_parent_ids']}
assert set(lane_for_parent)==set(a.parents)
parent_plan=[]
for cid,p in a.parents.items():
    owned=[i for i,row in enumerate(a.inventory['incidences'])if row['commitment_id']==cid and row['operative_assignment_required']]
    contextual=[t['id']for t in tests if cid in t['contextual_parent_ids']]
    parent_plan.append(dict(commitment_id=cid,primary_lane=lane_for_parent[cid],
        original_question_ref=p['question_record'],complete_operative_incidence_indices=owned,
        proposed_test_context=contextual,context_is_not_a_binding_application=True,
        every_operative_binding_requires_substantive_receiver_pass=True,
        no_contextual_test_drops_the_literal_question=True))
action_plan=[]
for i,action in enumerate(a.actions):
    cid=action['commitment_id']
    action_plan.append(dict(inventory_ordinal=i,commitment_id=cid,primary_lane=lane_for_parent[cid],
        original_action_ref=action['full_action_ref'],
        proposed_test_context=[t['id']for t in tests if cid in t['contextual_parent_ids']],
        exact_literal_action_and_source_hypotheses_remain_mandatory=True,
        complete_source_action_manifest=a.inventory['literal_source_actions']))
assert len(action_plan)==46
assert sum(len(p['complete_operative_incidence_indices'])for p in parent_plan)==2298
coverage=dict(schema='Theory381SuccessorWholeViewAssignment-v1',authority='Advisory addressing only; no executed receiver passes.',
    complete_assignment_bundle=api['BUNDLE'],inventory=pin(D+'continuity-prep/generated/operative-inventory-v1.json'),
    parent_assignments=parent_plan,source_action_assignments=action_plan,
    assignment_rule='Every lane receives the complete shared scope, all literal parent tests, all bound facets and every historical context. Primary lane partitions work, not visibility or responsibility for watched cross-line changes. Portfolio contexts never substitute for unlisted binding passes.',
    automatic_promotions=0)
write('whole-view-assignment-v1.json',coverage)
protected=['fourary-coherence-and-exterior-comparison','nonprincipal-integral-exterior-module','conditional-gamma-unequal-rates-and-native-law','original-mellin-vertical-tail-and-two-sample-stein','cm11-geometric-filtration-and-common-homotopy','diagonal-circle-brane-and-disc-count','sl3-extended-building-and-integral-cocycle','nonsplit-geometric-nygaard-and-solid-base-change']
write('next-tests-v1.json',dict(schema='Theory381AdvisorySuccessorTests-v1',proposed_campaign='Theory382',
    authority='Complete successor sequencing advice; root must adopt final reviewed qualifications. No future execution claimed.',
    inputs=[pin(records_path),pin(D+'root/mathematical-adjudication-v1.md'),pin(current_coverage_path),pin(D+'root/root-residual-decisions-v1.json'),pin(D+'root/local-debt-lifecycle-v1.json')]+[pin(D+'review-'+l+'/review-v1.json')for l in ['geometry','integral','analytic']],
    complete_shared_scope=a.documents['opening_scope'],complete_assignment_bundle=api['BUNDLE'],
    whole_view_assignments=pin(D+'successor-prep/whole-view-assignment-v1.json'),counts=a.counts(),
    complete_frontier_required=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,historical_contexts=5307,completed_whole_inputs=86,new_scoped_clause_inputs=27),
    tests=tests,new_parent_ids=[],new_facet_ids=[],whole_binding_closures=0,
    sequencing_is_not_scope_reduction=True,all_other_literal_obligations_remain_mandatory=True,
    no_unbounded_absence_claim_from_failed_bounded_test=True,
    recurring_lane_requirements=dict(blind='Fresh source-free four-client sentinel before corpus packet disclosure.',
        corpus='Fresh exact-source/adapter and orthogonal or historical-reopening role; mirror read-only.',
        trajectory='New canonical construction/guard/partial traces, equal-checker-budget symbolic comparison, temporal and whole-lineage holdouts; no learned promotion.',
        review='Fresh independent receiver-local mathematics and runtime/publication review.'),
    protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,
        proposed_substantive_effort_units=20,proposed_paper_implementation_units=6,
        proposed_fraction='3/10',candidate_portfolio=protected,
        accounting='Estimated substantive effort, not elapsed time or item counts; reconcile actual implemented source-to-receiver constructions at closure.',
        native_composition_credit='Only installed typed source ports and checked composition; separately callable and written outcomes classified separately.',
        administrative_preparation_credit=0),automatic_promotions=0))
write('validation-v1.json',dict(status='PASS',tests=len(tests),all27_root_admitted_clauses_consumed=True,
    all22_inherited_portfolio_tests_have_successors=True,exact_existing_binding_refs=sum(len(t['existing_bindings'])for t in tests),
    full_parent_assignments=len(parent_plan),full_operative_bindings=sum(len(p['complete_operative_incidence_indices'])for p in parent_plan),
    literal_source_actions=len(action_plan),new_parent_or_facet_ids=0,
    full_frontier_carried_by_pin=True,mathematical_execution_claimed=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',tests=len(tests),records=len(records),parents=len(parent_plan),bindings=2298,source_actions=len(action_plan))))

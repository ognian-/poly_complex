#!/usr/bin/env python3
"""Freeze receiver questions from inherited mathematics; never execute proposals."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "02a2c5802c5fcb364d11f53bdde9641db1547860"
INHERITED = "b3dcf2a652c2d6dc6e33b48e16775f342238f81f"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def baseline_bytes(path):
    return subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)


def pin(path):
    data = baseline_bytes(path)
    return {"path": path, "commit": BASELINE, "bytes": len(data), "sha256": digest(data)}


# Receiver profiles describe existing local mathematics, not an executable native
# binding, a source theorem promotion, or a count of independent samples.
PROFILES = {
    "cubic329": {
        "evidence": ["theory329-scroll.md", "theory347-hodge.md", "theory356-geometry.md"],
        "inputs": [
            ("smooth-cubic-scroll", "AlgebraicCycleOnNamedCubic", "Pinned smooth cubic and scroll S; V=Q h^2+Q[S] has Gram [[3,3],[3,7]], determinant 12."),
            ("residual-scroll", "ChowClassWithPairings", "Smooth residual R has [R]=2h^2-[S], pairings (3,-1), square 7; effective producer growth has not enlarged V."),
        ],
        "missing": "A rational Hodge target or actual algebraic producer on this exact cubic with a receiver-local class map outside the known span.",
        "guards": ["Q coefficients and the named smooth fibre", "Cycle existence, rational Hodge membership, and span independence are separate tests"],
    },
    "affine-cover": {
        "evidence": ["theory356-geometry.md", "theory345-overlap.md", "theory348-integral.md"],
        "inputs": [
            ("etale-cube-cover", "MarkedAffineCover", "X:1+sum z_i^3=0 in (C*)^4 maps to Y:1+sum w_i=0 with degree 81 and deck mu_3^4; meridian subgroup 3Z^4."),
            ("retained-integral-model", "IntegralChainComplex", "Original 3-skeleton ranks (81,324,486,324), Betti (1,4,6,84), C4=0; integral top deck extension is nonsplit, with invariant image 3Z^4."),
            ("torus-quotient", "MarkedQuotientChainMap", "Actual cubical torus quotient has commutator 2-cells and cube attachments; qT=81 Id, homology q_*t_I=3^d[I], and native top correction is nonzero."),
        ],
        "missing": "Native marked chains and explicit forward/inverse comparison maps with homotopies; metric, full periods and compactification require additional producers.",
        "guards": ["Integral coefficients, meridian marks, deck action, signs and C4=0", "An abstract Hattori homotopy model is not a native chain map or an isometry", "No quotient bouquet cast accepting a commutator disk"],
    },
    "object-metric": {
        "evidence": ["theory167-tree-native-object-per-arity.md", "theory335-main-integration.md", "theory299-metric.md", "theory306-metric.md", "theory310-metric.md", "theory346-metric.md", "theory348-metric.md"],
        "inputs": [
            ("retained-law-object", "MarkedLawAndTransitionObject", "O(D,a,q,r) separates support/color, arity and coherence degree; integral torus maps f_A carry AW cup defects Q and transported fillers P(H)-Q+kT."),
            ("jacobian-and-variation", "DerivativeAndConstraintComplex", "Full J, J^T W J and higher obstructions are available; det J=0 or equal determinants do not identify nonlinear flexes or laws."),
            ("addressed-metric-complex", "FiniteMetricDifferentialComplex", "G, D, adjoints and attachment map D3 are addressed; retained harmonic rank 84 decomposes 4+80, while completion kills the 80 attachment modes. Best approximation fails to commute in the existing explicit comparison."),
            ("normalized-product-metric", "MetricOnActualCarrier", "For actual normalized product Abel/Kummer carrier, form density D wedge^q G^-1 and variable-coefficient principal symbol are full tensor data; old flat Gamma heat has no supplied transport."),
        ],
        "missing": "A named actual law/chain comparison, full derivative and metric pullback, and a normalized trace/domain response adapter; no dependency on the affine route alone.",
        "guards": ["Derivative Jacobian differs from universal Jacobian variety", "Full J and G rather than det J", "Row weights, moving frames, native integral lattice and attachment residuals", "Ordinary finite trace differs from normalized diffuse trace"],
    },
    "work2-radius": {
        "evidence": ["theory349-integral.md", "theory350-period.md", "theory351-period.md", "theory348-integral.md"],
        "inputs": [
            ("retained-period-lattice", "IntegralCochainAndPeriodConstraints", "85 entered top rows have one constraint and 84 primitive periods; corrections J+delta h live on all 324 cells and must retain the 81 attachment tests."),
            ("radius-bounds", "BoundedPeriodOptimization", "Universal 10/81<=L<=55/162; all-one-third attachment/four-flux family has a restricted exact formula and maximum 19/216. Full nonuniform radius remains open."),
            ("polynomial-shadow", "PolynomialRetainedCocycle", "The retained cocycle v0 has nonzero completion defects (1,1,-2); a quadratic polynomial top cochain has completion period one. Polynomial degree alone does not ensure descent."),
        ],
        "missing": "Full nonuniform constraint/period producer or native integral extension map, with an exact primal-dual/correction certificate.",
        "guards": ["Retain all primitive periods and attachment constraints", "Reduced circle/flux families are not the full feasible set", "Integral correction differs from rational or real shadow"],
    },
    "work2-group": {
        "evidence": ["work-2.md", "work2-native-prism-presentation-theorem.md", "work2-native-obstruction-complex.md", "work2-native-face-registry-audit.md", "theory345-overlap.md"],
        "inputs": [
            ("native-route-face-graph", "OrientedGraphWithNativeFaceRegistry", "One frozen route/face graph has 41 vertices and 54 edges, H1=Z^14, with 14 four-face cycles and dual observers. Freely attaching 14 disks collapses it, but those disks are not source-native."),
            ("source-face-obstruction", "NativeCellProvenanceAndComponentData", "Source obstruction complex has B in degree 2; independent free F-to-B identity fillers are only a changed receiver. Audit has 703 vertices, 408 edges, 296 components, and freshness/inverse guards on candidate faces."),
            ("cubical-torus-group", "SeparateFundamentalGroupReceiver", "Marked cubical torus quotient has actual commutator disks and cube attachments. This is a distinct receiver, requiring an explicit group map to the route graph."),
        ],
        "missing": "Source-native ordered attaching words, componentwise basepoints/spanning trees and legal presentation transformations; an actual comparison to the cubical receiver has not been supplied.",
        "guards": ["Signed order, all powered relators, component wedge/basepoint data", "Abelianized cycle agreement is not a group inverse or disk", "Tietze and Andrews-Curtis moves have distinct legality", "Native versus freely adjoined cells"],
    },
    "exterior-integral": {
        "evidence": ["theory347-integral-exterior.md", "theory348-integral.md", "theory348-semantics.md"],
        "inputs": [
            ("ordered-exterior-segment", "GradedIntegralPresentation", "Two-variable exterior PBW signs/square relations and finite field segments are checked separately from the fixed Z segment; general Schreyer/BGG comparison is absent."),
            ("retained-splitting-fibre", "IntegralAttachmentAndChoiceFibre", "Primitive retained H3=Z^84, attachment rank 80 and four dual-number diagonal sections exist; parallel choices 0 and epsilon remain incompatible."),
        ],
        "missing": "Higher integral maps and homotopies preserving grading, signs and the full splitting/parallel-choice fibre, or an actual finite-degree kernel comparison.",
        "guards": ["Coefficient ring and characteristic-2 sign changes", "A complement is not a canonical splitting", "A bounded degree test does not establish all-degree or group-ring exhaustion"],
    },
    "quadric-compiler": {
        "evidence": ["theory349-geometry.md", "theory350-geometry.md", "theory351-geometry.md", "theory352-geometry.md", "theory353-geometry.md", "theory354-geometry_v2.md", "theory355-geometry.md"],
        "inputs": [
            ("quadric-higher-chains", "IntegralHigherChainAndChoiceData", "On Q=P1xP1, geometric power maps have B_k degree3, A_kl degree4, E_mn degree5, F_gf degree6; general ruling triple 5-fillers and ambient 7-fillers are absent. A special seven-filler exists for (2,2),(1,2),(2,1)."),
            ("relative-quadric", "DegeneratingFamilyWithMonodromy", "X_s:x0x1+x2^2-sx3^2, split u^2=s, rulings swapped by deck action. Invariant/anti sum index2; central cone Pic image2Z; local two small resolutions have kernel/cokernel choice exchange."),
            ("sphere-cycle", "SpecifiedSymplecticVanishingCycle", "Actual graph sphere has class (1,-1), square -2 and specified form; no literal integral thimble has been supplied."),
        ],
        "missing": "Actual general higher chains with exact boundaries, global choice-resolved/semistable families, or integral thimble/correspondence; imported statements do not instantiate them.",
        "guards": ["Integral orientation/seams and retained H4 choice torsor", "Strict forms do not imply strict covariant chain coherence", "Specified symplectic form differs from ambient FS", "Proper push, flat pull, Gysin and PD variance kept separate"],
    },
    "hodge-cm-ks": {
        "evidence": ["theory347-hodge.md", "theory347-specialization.md"],
        "inputs": [
            ("cm-surface-correspondence", "RationalSurfaceMapAndDivisorKernel", "E:y^2=x^3-x, E^2->E^4 via (u,u,v,v), Q(i) actions and labels (1,1,c,c) have explicit period -4 and divisor-kernel/push classes. Only the permutation switch is supplied."),
        ],
        "missing": "A specified non-permutation CM map or Kuga-Satake tensor/variety and actual algebraic correspondence with exact class action.",
        "guards": ["Rational coefficients versus complex period witnesses", "Isogeny choices, cup-product normalization and variance", "Source-scoped existence differs from a supplied native adapter"],
    },
    "connecting-clients": {
        "evidence": ["theory347-main-integration.md", "theory347-primary.md", "theory347-actions.md", "theory347-specialization.md"],
        "inputs": [
            ("moment-correspondence", "SignedGeometricCorrespondence", "S1 on S2 has moment -height and signed cotangent correspondence, spin/fundamental-groupoid data; no named Floer response object is supplied."),
            ("sl3-finite-index-correspondence", "TwistedArithmeticBimodule", "SL3(Z), g=diag(2,1,1), line/plane stabilizers mod2 each have index7 and endpoint coboundary twists; ratio-phase bimodule has factor dimensions7. No boundary/building or nontrivial H2 exhaustion."),
            ("finite-thickness-model", "PolynomialKoszulMinorReceiver", "Local A=Z_(p)[x,y]_(p,x,y), xi=p-x,p-y gives horizontal (2,2;4) and vertical mismatch (5,1) versus (4,0); no actual A_inf filtered complex."),
        ],
        "missing": "Respectively an actual categorical Floer object, equivariant boundary/building chain map, or filtered prismatic complex with coefficient/domain certificates.",
        "guards": ["No standing client replaces the primary atlas frontier", "Moment signs, endpoint twists, and finite versus infinite receivers", "No universal building/prismatic/categorical cast"],
    },
    "eml": {
        "evidence": ["theory356-computation.md", "theory306-metric.md"],
        "inputs": [
            ("strict-exp-log-dag", "SharedPrimitiveAnalyticDAG", "E=exp(a)-log(b) macros yield affine (5X-1,Y,(t+1)/5), Jacobian diag(5,1,1/5), Hessian zero; 234 nodes/230 E calls checked as code/proof."),
            ("raw-jet-residual", "UnexecutedDerivativeEvaluation", "Existing affine identity is checked, but raw expanded DAG Hessian run was interrupted; no completed raw-jet receipt. Existing local toolchain differs from the full source version."),
        ],
        "missing": "Executed shared-DAG derivative evaluation, branch/prefix certificates, source generator primitive/inverse data, or a separately typed smooth-cutoff adapter.",
        "guards": ["Positive log domains and real/complex inverse branches", "Analytic exp/log cannot realize a nontrivial flat smooth cutoff", "Finite jets do not decide unbounded reachability", "Consequent affine identity differs from raw evaluator execution"],
    },
    "recorder-fold": {
        "evidence": ["theory356-computation.md", "theory356-main-integration.md"],
        "inputs": [
            ("toy-history-transition", "PartialBoxMapWithFullTailInverse", "Two-letter digits1,3/base5 map F_a acts on independent tails, with inverse on the valid target-history fibre. Repeated history scale5^-n shrinks separation; no unbounded uniform margin."),
            ("one-box-flow", "LocalConservativeWholeBoxMotion", "One-box curl compact flow is valid on a neighborhood with determinant1 and nonnegative beta,nu; simultaneous boxes, actual tagged recorder control table and universal machine are unsupplied."),
            ("endpoint-interpolation", "SeparateAffineHomotopy", "Straight endpoint interpolation has midpoint determinant9/5 and is not the actual routed isotopy."),
        ],
        "missing": "True recorder alphabet/control table and admitted boxes; simultaneous neighborhood/observer/forcing routing; full arbitrary-tail history and repeated-step precision certificates.",
        "guards": ["Initialized trajectories do not characterize every admitted tail", "Retained history and parallel choice obstruction differ", "One-box motion is not simultaneous routing", "Precision shrinks with steps"],
    },
    "affine-formal-chain": {
        "evidence": ["theory356-computation.md", "theory345-overlap.md"],
        "inputs": [
            ("formal-affine-prism", "AlternatingFormalAffineChains", "Distinct rational R3 vertices define formal chains; dependent 4-tuples are not zero generators. Six tetrahedra/12 faces, prism24 and side36 satisfy boundary P+P boundary=F#-Id."),
            ("side-flux-control", "ClosedFormWithSideFlux", "Formal 4-mass is zero but closed 3-form x dx dy dz has target-source1/25 equal to side flux; volume alone is preserved."),
        ],
        "missing": "A declared native realization functor or nonlinear triangulated isotopy preserving all boundaries/seams; original retained C4=0 has no new 4-cell producer.",
        "guards": ["Formal affine generators differ from geometric degeneracy quotients", "All seam orientations and side terms", "No original native 4-cell or Hodge producer from a smooth prism"],
    },
    "gamma-finite": {
        "evidence": ["theory354-clock.md", "theory355-entropy.md", "theory356-gamma.md"],
        "inputs": [
            ("finite-gamma-clock", "FiniteTranslationSemigroup", "81-vertex Gamma clock on M81 with tau=Tr81/81 is CP, unital and trace-preserving; fixed commutant has dimension81 and is not primitive."),
            ("relative-entropy-bound", "CompleteRelativeEntropyInequality", "Translation expectation E satisfies E(rho)>=rho/81; written all-finite-ancilla lower bound c*=81 q4, capacity log81. Native ancillary API absent."),
            ("finite-density-control", "FaithfulDensityEntropyRatio", "rho_epsilon with -1<epsilon<2 gives EP/D upper at epsilon1/2: Psi(3) log2/(3log(9/8))<2Psi(3); spectral-gap shortcut is falsified."),
        ],
        "missing": "Optimal complete entropy variational certificate or native every-finite-n ancillary interface on the actual fixed-algebra receiver.",
        "guards": ["Relative fixed algebra, support and faithful limits", "Doeblin subtraction optimum differs from MLSI optimum", "No infinite/diffuse amplification claim", "Finite ordinary normalized trace is explicitly specified"],
    },
    "gamma-diffuse": {
        "evidence": ["theory348-diffuse.md", "theory352-gamma.md", "theory353-levy.md"],
        "inputs": [
            ("affiliated-matrix-multiplier", "DiffuseAffiliatedOperatorWithDomain", "H=L2(e^-x dx,C2), M2(L-infinity), normalized half-matrix trace; A_a=x^2 diag(1,2)+a V has common maximal x^4-integrability domain, noncommuting perturbation, no uniform gap/compact resolvent."),
            ("gamma-clock-law", "CompleteBernsteinClockAndLevyLaw", "Psi(a)=half integral e^-x log(1+3a/(4x^2)) dx; Thorin density sqrt3/(8sqrt(lambda)) exp(-sqrt(3lambda)/2) has mass1/2. mu_u has Laplace exp(-u Psi), infinite activity and infinite first moment for u>0, but finite a.s. sum."),
            ("bounded-resolvent-response", "BoundedFunctionalCalculus", "B_a=(I+A_a)^-1 is a bounded monotone/concave response; this does not supply domains for an unbounded Psi(A) or RDIC generator."),
        ],
        "missing": "Actual-law jump/kernel test domain and controlled tails, or a closed normalized RDIC/Gamma operator comparison on this exact carrier.",
        "guards": ["Psi'(0)=infinity and mu_u infinite first moment", "Thorin measure is not the law or an eigenvalue probability", "Scale/rate and branch conventions", "Functional calculus domain and normalized trace must match"],
    },
    "rdic": {
        "evidence": ["theory356-computation.md", "theory348-diffuse.md"],
        "inputs": [
            ("flat-diffuse-core", "NormalizedTransportDiffusionCore", "Side6 flat T3, M2(L-infinity), tau=Tr2/2 dx/216; real divergence-free curl V has skew smooth core, unitary volume flow/dense resolvent ranges, written essential skew-adjointness and viscous dissipation."),
            ("weighted-hostile", "TraceDivergenceDefect", "Replacing normalized flat trace by weight exp(sin(pi x/3)) yields nonzero defect -pi log5/12 at0; old weighted one-dimensional carrier is not a free adapter."),
        ],
        "missing": "Closed common-domain Gamma calculus/transport/diffusion/forcing adapter with actual normalized trace on a named shared receiver.",
        "guards": ["Core identity, closure and generator domain kept separate", "Forcing can maintain computation despite viscosity", "No entropy/detailed-balance/Gamma transfer without a map"],
    },
    "ricci": {
        "evidence": ["theory349-ricci.md", "theory349-main-integration.md"],
        "inputs": [
            ("product-ricci-flow", "GeometricHeatAndIntegralPeriodModel", "P1 x square elliptic curve has omega=2tau FS+beta, tau=1-t; vertical harmonic degree2 class persists. Integral periods vanish only cyclewise at the specified time scale."),
            ("spectral-limit", "ProjectedHeatAndResolventLimit", "Explicit product spectrum/theta, positive-time heat norm exp(-2s/tau), resolvent (2/tau+z)^-1; projected heat limit is not full resolvent and zero orders differ."),
        ],
        "missing": "Native normalized RDIC algebra/trace, closed domain and spectral/period comparison; full normalized heat/determinant claim needs separate estimates.",
        "guards": ["Cyclewise versus uniform vanishing", "Positive-time projection versus zero-time/full-resolvent limit", "No uniform gap, determinant or entropy cast from geometry"],
    },
    "search": {
        "evidence": ["search-current.json", "search-manual.md", "apoly/mechanism_discovery.py", "apoly/mechanism_runtime.py", "apoly/mechanism_role_index.py"],
        "inputs": [
            ("reviewed-technique-schema", "TechniqueContractAndTypedState", "Runtime accepts reviewed TechniqueContract roles/guards/positive and hostile instances; checked-instance, research-recipe and structural-analogy are distinct. Deterministic guard rejection surrounds proposal services."),
            ("current-search-boundary", "VersionedOperationalRoute", "Opening operational registry is historical Theory267; separate intake/library/original-slot routes are callable with distinct visibility. Default integrated federation is not established by this question freeze."),
        ],
        "missing": "Actual backend routes and valid reviewed contracts populated by selected exact-source mechanisms, with frozen query/proposal/probe/feedback and fresh receiver guard tests.",
        "guards": ["automatic_promotions=0", "Retrieval record/card/slot is not a native relation or independent mathematical family", "Inherited source suggestions are disclosed; no suggestion-blind or first-origin claim", "Contract/state validity is not theorem authority"],
    },
    "proposed-geometry": {
        "evidence": ["theory356-main-integration.md", "theory349-hermitian.md", "theory354-geometry_v2.md", "theory355-geometry.md"],
        "inputs": [
            ("available-cycle-compiler", "ExistingCycleAndVarianceReceiver", "Q=P1xP1 has explicit cycle algebra and separated proper push/flat pull/PD/Gysin variance; relative quadric retains global choice debt. No generic graph/family/stack casting is supplied."),
            ("hermitian-special-fibre", "ExplicitDivisorLattice", "F4 cubic has 27 line ideals, 45 tangent planes, unimodular numeric divisor rank7, 20 principal relations and E6 determinant3/index3 data; full Picard/integral etale comparison is not supplied."),
        ],
        "missing": "A declared source/target and actual graph, family, cycle, stack/sheaf or integral lattice comparison satisfying the specific source hypotheses.",
        "guards": ["Source-scoped theorem versus actual cycle producer", "Rational span, integral saturation and full target equality differ", "Properness, flatness, effectivity, coefficient and variance certificates"],
    },
}

# Every line is an exact commitment ID followed by its receiver profile, a
# substantive proposed test, a hostile control, two alternate approaches, and
# the specific producer missing at the pre-source boundary.
SPEC_TEXT = r"""
hodge-cubic329-producer-growth|cubic329|Construct an actual codimension-two cycle on the pinned cubic, compute pairings with h^2 and S and its own square, then certify span independence through the enlarged intersection matrix and Chow/class map.|Run the same independence test on R=2h^2-S and reject span growth; test whether a proposed cycle belongs to another cubic fibre.|Explicit incidence/degeneracy-locus cycle; specialization with a separately verified exact-fibre lift|Independent exact-fibre cycle and class map
hodge-cubic329-target-membership|cubic329|Specify a rational cohomology vector in an explicit marked basis and independently verify Hodge type on the exact cubic before solving its V coordinates or demanding an algebraic producer.|Challenge a complex (2,2) period vector and a very-general rank assertion; neither alone certifies rational membership or exact-fibre exhaustion.|Exact Picard-Fuchs/period membership with rational structure; specialization plus monodromy/invariant-cycle comparison|Certified rational target or exact-fibre exhaustion certificate
compiler-global-retained-choice|quadric-compiler|Build an actual global choice-resolved or semistable family and its cycle specialization maps; track both rulings, deck exchange, Cartier index and kernel/cokernel fibres through s=0.|Transport the two local small resolutions separately and test whether parallel choices agree; retain nonlift if no actual global comparison exists.|Explicit blow-up/semistable charts with descent; correspondence on a retained choice stack rather than selecting one branch|Global family, gluing/descent and integral cycle specialization
compiler-integral-thimble|quadric-compiler|Give a literal oriented integral relative chain whose boundary is the specified graph sphere, verify every seam and boundary, and compare its class and monodromy in the relative pair.|Substitute equality of periods or an ambient-FS sphere for the chain; reject the missing boundary/form identification.|Explicit local thimble triangulation and integral gluing; algebraic correspondence with separately supplied relative chain|Integral relative chain with exact boundary and specified-form compatibility
original-poly-affine-cube-cover|affine-cover|Produce marked integral chain maps both ways between native affine chains and the original cubical three-skeleton, boundary equations and homotopies; verify meridian/deck actions and primitive top periods.|Test a bouquet replacement, a map using ambient fourth cells, or a rational-only comparison; reject lost commutator disks, C4=0 or nonsplit extension.|Geometric stratification/Morse cell construction; explicit lifted arrangement cover and triangulation|Meridian-marked native integral chain equivalence
object-variety-law-adapter|object-metric|Choose a named variety and actual retained law object, supply maps carrying support, arity, chains, transitions and law fillers, and verify cup-defect/composition corrections on this receiver.|Compare two same-dimensional or determinant-equal objects with different retained laws; reject generic dimension casting and uncarried fillers.|Direct torus/Kummer geometric law adapter; higher or other geometric comparison retaining all law data|Actual variety-to-law and transition comparison, unrestricted to affine cover
work2-original-nonuniform-radius|work2-radius|Form the exact full nonuniform primal problem on all native cells and periods, derive a feasible integral correction and matching dual bound or an explicitly larger unresolved gap.|Remove one attachment or primitive period and exhibit a spurious improved solution; do not report restricted four-flux optimum as full optimum.|Parametric exact linear/integer duality; geometric period lower bounds with full correction reconstruction|Full period/correction input and exact optimization certificate
compiler-general-higher-fillers|quadric-compiler|For arbitrary declared power-map parameters, write native higher boundaries and all seam/orientation coefficients, then construct fillers and verify the higher coherence equations.|Apply a local low-degree or fixed-parameter filler to a general triple and compare every missing boundary term and H4 choice shift.|Parametric cellular construction; independent chain homotopy/coherence resolution|General native higher-fillers and parameter/choice transport
gamma-relative-optimal-entropy|gamma-finite|Optimize EP/D relative to the actual fixed algebra over faithful densities and each finite ancilla; obtain a proved lower bound matching an upper family or a certified interval with unresolved ancilla scope.|Include rho_(1/2) and reject 2Psi(3) gap shortcut; distinguish optimal uniform Doeblin subtraction from optimal complete MLSI.|Symmetry reduction with exact variational inequalities; noncommutative interpolation or conditional-expectation decomposition|Complete variational bound on the actual fixed-algebra receiver
gamma-native-finite-ancilla|gamma-finite|Implement a typed arbitrary finite-n carrier with tensor trace, amplified generator and expectation, verify positivity/support and the written entropy estimate on that interface.|Test n=1 versus a genuinely entangled finite-n density; reject fixed hard-coded n or an infinite/diffuse claim.|Symbolic finite-dimension family API; coordinate-free matrix-algebra tensor construction|Native all-finite-n allocation, trace and operator maps
rdic-normalized-diffuse-gamma|gamma-diffuse|Name a common Hilbert/von-Neumann receiver, trace and dense common domain; construct closed RDIC/Gamma operator maps and verify calculus, transport and viscous identities there.|Try the weighted flat transport or M81 cast on the affiliated multiplier and expose the trace/domain mismatch; check zero gap and infinite mean.|Start with bounded resolvents and extend with domain control; build a distinct shared normalized carrier before unbounded calculus|Closed common-domain normalized RDIC/Gamma comparison
ricci-spectral-rdic-bridge|ricci|Supply an explicit algebra/trace and domain adapter from the product geometric spectral model to a named normalized RDIC generator, then verify heat/resolvent convergence in a stated topology.|Interchange zero-time and collapsing limits or infer a full resolvent/entropy limit from projected positive-time heat; record the failure.|Fiberwise spectral decomposition with conditional expectation; measured operator-algebra construction and resolvent estimates|Native spectral algebra, normalized trace and closed-domain bridge
foxh-positive-heat-producer|gamma-diffuse|Derive an actual positive-time heat Fox-H integral for the declared clock/operator, including parameter strip, contour, normalization and convergence; verify equality by Laplace/Mellin inversion on that domain.|Check t>0 rather than zero parameter; test inadmissible contour/branch and distinguish determinant identity from heat kernel positivity.|Mellin-Barnes inversion from the exact Thorin clock; subordination integral followed by a justified transform|Positive-heat representation and branch/contour certificates
exterior-schreyer-general-transfer|exterior-integral|Construct a higher comparison from a declared exterior syzygy resolution to the native integral complex, preserving PBW order, grading, signs and all boundary squares.|Test characteristic2 and Z torsion; reject a field-only recipe or two-variable checked segment as a general integral theorem.|Integral Schreyer resolution with explicit syzygies; BGG-style comparison with separately proved descent|General signed graded comparison and integral descent
retained-splitting-parallel-transfer|exterior-integral|Parametrize the entire complement/splitting fibre and transport it along actual comparison maps, including the kernel/cokernel diagram and 0/epsilon parallel obstruction.|Pick one complement and compare incompatible parallel sections; expose any asserted canonical choice or erased attachment residual.|Relative extension-class calculation; choice groupoid/fibre representation with equivariant maps|Full splitting-fibre and parallel-obstruction comparison
hodge-cm-nonpermutation-switch|hodge-cm-ks|Construct rational surface maps implementing a declared non-permutation CM switch, compute divisor kernels and pushed class/period action against the explicit E^4 receiver.|Run a relabeling/permutation and reject novelty; reject a correct period without a rational map and divisor-kernel producer.|CM endomorphism matrix and explicit graph surface; isogeny correspondence with checked coefficients|Non-permutation rational surface map and exact class action
hodge-kuga-satake-tensor|hodge-cm-ks|Specify the exact Kuga-Satake variety, tensor and rational marking, construct an algebraic correspondence and calculate its action onto that tensor with cup/isogeny normalization.|Test a source existence assertion or isogeny-changed target lacking the declared class map; retain missing algebraic producer.|Explicit cycle on a chosen abelian variety; motivated/source-scoped tensor followed by separate algebraicity test|Named tensor/variety and exact algebraic correspondence
categorical-moment-floer-adapter|connecting-clients|Construct the named Floer/response object from the actual signed correspondence, including brane/orientation data, differential and composition maps, and compare with the retained categorical law.|Reverse moment/cotangent signs or omit unobstructedness/compactness; reject a geometric Lagrangian as an instantiated Floer object.|Finite Morse model with continuation maps; exact symplectic/Fukaya correspondence with explicit hypotheses|Actual categorical object and response/composition adapter
discrete-lie-boundary-building|connecting-clients|Write an equivariant chain map to a declared boundary/building complex that intertwines both index7 subgroup inclusions and endpoint twists; calculate its actual cohomological/bimodule action.|Replace coboundary endpoints by an asserted nontrivial H2 class or omit finite-index direction; reject arithmetic exhaustion.|Explicit modular building cell model; group cohomology resolution with boundary comparison|Equivariant boundary/building map retaining twists and finite-index data
prismatic-filtered-native-receiver|connecting-clients|Name an actual filtered prismatic/A_inf complex and map the finite minor/thickness mechanism into it; compare filtrations and derived tensor/Koszul outputs with precise coefficients.|Apply the finite polynomial lengths to an infinite/solid tensor limit without convergence; retain the (5,1) versus (4,0) discrepancy.|Finite filtered truncations with verified transition maps; genuine prism example and explicit derived comparison|Actual filtered prism, coefficients and bounded-to-native comparison
376-eml-affine-jet|eml|Verify values, full Jacobian and Hessian of the strict shared DAG on source-prefix-guarded inputs, carrying every log-domain certificate and branch map.|Approach forbidden log boundaries or substitute a flat cutoff; distinguish affine theorem consequences from executed primitive derivatives.|Memoized exact jet interpretation; compositional symbolic differentiation with independent interval/domain checks|Actual branch/prefix input certificates and derivative execution
376-rdic-smooth-core|rdic|On the actual normalized side6 carrier verify transport closure via unitary flow/resolvent range, viscosity form and forcing balance separately, with an invariant dense core.|Insert the known nonconstant weight or force-maintained computation; reject conservation-to-entropy and core-to-closure shortcuts.|Flow-generator reconstruction; closed quadratic form/semigroup construction with forcing estimates|Source forcing/core compatibility and any changed-carrier closure adapter
376-poly-whole-box-map|affine-formal-chain|Apply the whole-box diagonal map to every formal oriented simplex and verify integral boundary commutation; then specify which native retained receiver can actually accept its image.|Collapse affine-dependent generators or cast ambient R3 into the rank84 complex; expose the missing realization functor and native cells.|Actual rational triangulation of admitted boxes; separately typed formal affine chain receiver|Native whole-box realization or honest formal-chain boundary
376-object-retained-transition|recorder-fold|Construct the transition object with independent state, history, support, arity and chain-degree fields; verify forward/inverse law on every admitted box and compare objects through actual maps.|Use equal determinant or stack count to identify two histories/laws; test off-initialized tails and omitted tags.|Explicit state/history fibre object; groupoid of transitions with retained inverse and law witnesses|Actual source state/history/arity/control data
376-fold-full-tail-history|recorder-fold|Prove injectivity and write the inverse for all independently admitted tails and complete history fibres, then quantify separation after n steps and legal domain changes.|Choose noninitialized tails or two histories projecting to one visible state; test shrinking 5^-n margins rather than asserting uniform precision.|Symbolic tagged stack encoding; compact-set/topological embedding with explicit precision bounds|All-tail source history/inverse and repeated-step separation certificate
376-compiler-swept-prism|affine-formal-chain|Triangulate the actual time-dependent routed homotopy and compute integral prism chains, all side seams and boundary equation; compare with the endpoint prism only through an explicit chain relation.|Test the x dx dy dz side flux and affine-dependent formal generators; reject volume-only or midpoint interpolation as the actual isotopy.|Piecewise rational time-slab triangulation; singular-chain prism with separately certified native realization|Actual isotopy-to-native-chain producer and full seam comparison
t356-true-recorder|recorder-fold|Instantiate the true tagged recorder alphabet/control table on admitted boxes, prove forward/inverse routing and history laws, and verify simultaneous neighborhood/observer conditions.|Compare with digits1,3/base5 toy encoding and one-box motion; require actual source transitions and every admitted box.|Direct exact source-table extraction and routing; alternative tagged state encoding with verified conjugacy|True recorder table, box geometry, neighborhood and control guards
t356-affine-native-chain|affine-cover|Construct affine native cycles and boundary-commuting marked maps realizing the integral model, including choices and top nonsplit deck extension; verify exact primitive periods.|Test loss of commutator words, rationalization of the extension, or use of forbidden native C4; keep the full chain question open.|Lifted arrangement/Morse chains; direct geometric triangulation with integral deck-equivariant comparison|Native affine chains and retained-choice integral maps
t356-source-filtration|exterior-integral|Name an integral filtered presentation, compute finite-degree kernel/image with exact Smith data, and construct the source-to-native filtered map carrying the predicted kernel.|Test mod-p versus integral kernels and a higher degree outside the frozen bound; do not infer all-degree or N-series equality.|Integral group-ring/augmentation filtration; exterior/PBW filtered resolution with explicit truncation maps|Exact filtered native receiver and finite-degree kernel comparison
t356-source-affine-preimage|quadric-compiler|Implement actual contravariant pullback of affine constraints through a named compiler map, check composition and feasibility with exact coefficients and variance.|Reverse pullback direction or include inequalities/domain guards without proof; reject an abstract preimage identity as a geometric chain/cycle map.|Linear dual/constraint algebra; actual incidence graph and geometric preimage with certified flat/proper conditions|Named compiler affine map and constraint/variance adapter
t356-source-inseparable|affine-cover|Declare a characteristic-p field extension and actual observer grading, then construct the prime-to-p comparison and verify separability/inseparability and retained degrees.|Use the C-cube cover or p-divisible degree as an unchecked field cast; reject lost inseparable/prime-to-p information.|Explicit finite field/valuation example; etale prime-to-p observer with independent inseparable residual|Actual field input and observer/degree comparison
t356-source-cube-prior|affine-cover|Define a typed geometric observer on an actual cube/affine receiver, carry measure normalization and boundary conditions, and test the proposed volume prior through a receiver map.|Identify a probability prior with an integral period or use determinant balance as full metric geometry; exhibit the lost information.|Exact cubical measure pushforward; geometric period/volume observer with separately retained metric tensor|Actual geometric observer, measure and normalization map
search-reviewed-mechanism-adapter|search|Create a valid reviewed TechniqueContract for each selected mechanism and feed fresh frozen receiver states to actual runtime services; record role fill, guard rejection and exact local probe feedback.|Submit incomplete roles or wrong coefficients/native cells and require deterministic rejection; do not treat custom JSON or replayed known constructors as operational discovery.|Receiver-to-mechanism role lookup; source-to-unmet-need adapter with independent hostile checker|Reviewed contracts and callable service integration for fresh questions
search-literature-federation|search|Run documented current queries across both intake libraries and retained original slots, including cardless leads, through the actual default/backend route; preserve IDs/digests and compare route coverage.|Use a relevant cardless record and a stale/historical registry query to expose invisible data; source candidates must remain unbound.|Federated FTS with origin-preserving union; explicit typed routing plus source/result-slot joins|Actual default federation, ID/provenance joins and tested recipes
search-prospective-cross-lineage|search|Execute frozen receiver and reverse need queries before choosing constructors, retain first query/contact chronology and propose cross-lineage actions with real guard/probe feedback.|Include an unexpected historical alternative and a deliberately noncomposable close source; reject authored trajectory replay as first-origin breadth.|Orthogonal historical reopening; cross-paper composition of separately typed roles|Prospective query/proposal/probe chronology and guarded cross-lineage actions
intake-targeted-mechanism-extraction|search|Read selected cardless/incompletely mapped proof moves exactly, identify construction inputs/outputs and falsifiers, form reviewed role proposals and perform actual receiver probes.|Compare a statement-only slot, a proof-only mechanism and an unmapped receipt; reject complete accounting as semantic review.|Exact-source mechanism extraction; independent proof-map reconstruction and historical source comparison|Selected exact-source proof producers and receiver-local mechanism mapping
hsi-polynomial-fibre-fold|eml|Define the positive-term shared-atom quotient and polynomial-fibre map on a declared domain, then prove compatibility with every admitted operation and separate HSI/Wilkie dependencies.|Use recorded prime-grid/finite-model defects and complex branch ambiguity to falsify an unguarded quotient or HSI completeness claim.|Positive real normal forms with explicit atoms; retained fibre algebra rather than a forced global quotient|Normal-form atoms, congruence laws and operation-compatible fibre maps
ordered-circuit-work2-relift|work2-group|Choose native basepoints/spanning trees and write ordered edge words for all signed quotient cycles and powered relators; prove the exact lift criterion and supply actual Work2 forward/inverse group maps.|Use an abelianized telescoping cycle or an alpha-renamed face missing freshness/inverse guards; reject it as a native group inverse.|Circuit relift in free-group words with component wedge data; covering/path-groupoid comparison retaining ordered relators|Native ordered circuits, attaching words and declared Work2 group maps
group-tree-path-presentation|work2-group|Apply a tree-path recipe to the actual native presentation, list every legal Tietze or separately legal Andrews-Curtis move, and verify induced group maps/invariants including powered relators.|Test a clique-spanner lacking native face certificates and a zero-holonomy commutator; reject homology rank as group equivalence.|Explicit free-group normal forms and presentation maps; group-ring/N-series invariants as bounded obstructions|Legal move sequence and actual native presentation/comparison
eml-generator-activation|eml|Reconstruct the source activation from explicit M,f,f-inverse, constants and branch domains, then express each operation in actual EML primitives with exact equality on the admitted domain.|Cross an inverse branch or treat complex exp as globally injective; test constants rather than a qualitative expressivity assertion.|Positive-real inverse realization; branch-indexed analytic atlas with retained state tags|Source primitive pair, constants and inverse-domain certificates
eml-generator-laws|eml|For a declared class of admissible M,f pairs, prove transported laws and identify which pairs generate the retained object; keep law validity separate from generating completeness/classification.|Use one known pair or matching scalar observations to assert all-pair classification; test branch and operation closure failures.|Conjugacy classification under guarded inverses; invariant-based obstruction and family parameterization|Admissible pair family, law maps and completeness criterion
eml-generator-dispatch|recorder-fold|Construct native floor/payload dispatch including branch boundaries, tags and retained transitions, then compare it to actual EML/recorder producers through an explicit state map.|Demand analytic realization across a discontinuous floor boundary or infer smooth/trainable dispatch from expressivity; retain exact discontinuity guards.|Piecewise typed dispatcher with tags; smooth separate adapter with changed receiver and controlled residual|Actual source dispatch table and retained-state comparison
gamma-stein-jump|gamma-diffuse|Construct the convention-correct jump operator for mu_u on a declared test domain, prove the identity by Levy compensation/truncation and controlled tails, then test a Fox-H/EML observer only with a map.|Apply an uncentered first-moment identity to the infinite-mean law or substitute a finite Gamma atom; display divergence/domain failure.|Compactly supported or bounded-difference compensated tests; Laplace-test characterization with exact Thorin scaling|Actual-law jump operator, test domain and controlled limit
gamma-stein-kernel|gamma-diffuse|Build the independent two-leg kernel on explicitly independent copies of the actual law, prove its domain identity and the intended characterization under stated integrability.|Use dependent copies or formal polynomial tests with divergent moments; check whether a finite-atom kernel survives the actual-law limit.|Laplace/resolvent two-leg tests; compensated bounded kernels with independence certified at the probability-space level|Independent actual-law kernel and justified characterization domain
gamma-stein-charts|gamma-diffuse|Construct an intrinsic Thorin/atomic measure-to-chart map, identify every loss fibre and scale convention, then compare the actual diffuse Thorin measure with finite representatives without equating lost laws.|Produce equal chart observations from distinct measures and compare Thorin mass1/2 with probability normalization; reject silent identifiability.|Measure-valued invariants and injective transform classes; enriched charts with retained scale/tail data|Measure/chart maps and exact identifiability/loss description
gamma-stein-compactness|gamma-diffuse|Replace finite-first-moment compactness with a valid tightness/separation criterion for mu_u, prove controlled truncated limits on the actual test domain and state what discrepancy identifies.|Attempt first-moment bounds for u>0 or infer equality from small discrepancy on an insufficient test class; retain exact bounded failure.|Laplace-transform tightness and uniqueness; weighted/truncated jump tests with explicit tail estimates|Infinite-mean compatible topology, limits and separating test class
semigroup-difference-regularity|gamma-diffuse|For the actual Gamma clock prove a stated difference/derivative norm comparison with constants, generator domain and sectorial/resolvent conditions; handle zero and large parameter regimes.|Reproduce the recorded coefficient/derivative or divergent-integral control on the proposed formula; reject polynomial checks as all-order equivalence.|Complete-Bernstein subordination with exact resolvent estimates; local difference norms with separately bounded global tails|Native clock regularity norm/domain theorem and corrected constants
openai312-elementary-expansion|quadric-compiler|Reconstruct a cellular elementary expansion on a declared coherator/arity model, list genuine attaching maps and composite-cell boundaries, then give a native realization functor/comparison.|Cast a weak globular cell into a strict groupoid or singular chain, or infer universal higher fillers from a fixed example; reject the missing functor.|Explicit cell induction with boundary certificates; independent topological realization and comparison maps|Actual cellular expansion and native realization/coherator adapter
object-jacobian-metric-gamma-rdic|object-metric|For actual retained law maps compute full J and tensor metric pullback, transport addressed D/adjoints and normalized trace/domain, then compare Gamma and RDIC responses on that same carrier.|Compare determinant-equal shears or same-dimensional laws and the weighted trace defect; include moving-frame terms and attachment loss to reject scalar casts.|Constraint/variation complex with full metric and native gluing lattice; direct geometric or higher-law adapter plus bounded response before unbounded generators|Full derivative/metric/law maps and actual trace/domain response bridge
poly-affine-metric-distortion|object-metric|Given a native affine chain comparison, construct geometric/cellular energy or norm maps with explicit upper/lower distortion and boundary/adjoint compatibility on each retained degree.|Use a homotopy equivalence or deck character without metric control, or a ramified semipositive pullback as positive Kahler; expose unsupported bounds.|Geometric triangulation with local metric estimates; independent higher/geometric comparison and controlled weighted chain norms|Actual metric and norm comparison with explicit constants, unrestricted route
poly-affine-period-compactification|affine-cover|Supply native cycles spanning all primitive periods and compute their normalized integrals; construct a compactification boundary complex and filtered mixed-Hodge maps with retained choices.|Check only p*dlog w=3*dlog z or substitute compact Fermat threefold; reject full-period/MHS completion and lost boundary cycles.|Normal-crossings compactification with explicit boundary maps; arrangement periods plus independent filtered comparison|Full native period basis and compactification/MHS maps
metric-attachment-response|object-metric|Under an actual new comparison track D3, closedness and the 4+80 harmonic split; compute metric adjoints and best approximation and verify any claimed response commutation with exact residuals.|Reuse the existing nonzero best-approximation discrepancy as a control, change constraint-row weights or moving frames, and test loss of the 80 modes.|Block Schur/completion response analysis; differential/metric transport with exact operator norm bounds|New addressed comparison preserving separate differential, metric and attachment data
poly-work2-polynomial-extension|work2-radius|Construct polynomial extension and quantitative integral correction under a native higher or geometric comparison, calculate all coefficients/attachment defects and transport the full splitting fibre.|Test v0 completion defect and the closed quadratic period; reject field syzygy or real shadow as integral descent and do not require the affine route exclusively.|Integral chain-homotopy transfer and extension class; direct geometric/cellular construction with exact Smith and period certificates|Native integral extension/correction map and higher/geometric transport
eml-raw-jet-execution|eml|Execute a memoized raw shared-DAG jet evaluator on actual strict inputs, retaining node-domain certificates and value/J/H receipts; independently compare to the affine target and resource bounds.|Assert success from the Lean affine identity or repeat the interrupted expanded expression as if complete; include forbidden-log and mixed-Hessian controls.|Forward-mode shared jets with exact structural simplification; reverse/forward mixed differentiation and interval-certified numerical comparison|Completed actual-DAG derivative receipt with domain/resource evidence
eml-flat-cutoff-compilation|eml|Define a separate flat C-infinity cutoff type and exact derivative/effective bound producer, compose it with the affine EML branch and construct a globally smooth flow adapter with compact support.|Try compiling nontrivial flat boundary behavior from finitely many analytic exp/log gates; test derivative continuity at support seams.|Typed smooth primitive extension with explicit bump bounds; geometric local-flow gluing with independently supplied cutoff jets|Native cutoff producer, derivative bounds and global smooth composition
recorder-simultaneous-routing|recorder-fold|Route every admitted source box simultaneously using the actual recorder table and a common smooth flow, verify disjoint neighborhoods/observer avoidance and retained inverse/history, then supply nonlinear chain comparison.|Place two individually routable boxes in conflict or shrink history margins after n steps; reject single-box curl and endpoint prism as closure.|Disjoint support scheduling with exact separation budgets; ambient isotopy/extension with full neighborhood and forcing controls|Simultaneous all-box routing, true table and nonlinear chain adapter
compiler-general-five-fillers|quadric-compiler|For arbitrary declared ruling triple parameters construct the degree5 filler and verify its exact degree4 boundary, H4 choice shifts and seams over the full registered family.|Use a fixed-Q or special triple solution and alter one parameter/choice; retain the unfilled residual rather than claiming generality.|Parametric product cellular contraction; relative chain lifting with explicit H4 obstruction test|General ruling-triple integral 5-chain producer
compiler-general-seven-fillers|quadric-compiler|Construct ambient degree7 fillers for the declared general composition family, calculate degree6 residuals and dependence on all lower choices, and verify literal native boundaries.|Run the special (2,2),(1,2),(2,1) filler outside its parameters or omit a seam; expose the unresolved general ambient residual.|Higher cellular prism induction; explicit obstruction/coherence calculation with retained choice torsors|General ambient integral 7-chain producer
compiler-gale-correspondence|proposed-geometry|Write the literal Gale coordinate-product graph and orthogonal equations on declared source/target varieties; compute its full rational cohomological action and supplied algebraic cycle images.|Use an abstract tensor or period-only identity and test missing properness/base loci/cycle producers; reject a partial action as full comparison.|Explicit graph closure and cycle push-pull; independent cohomological reconstruction followed by algebraic producer check|Actual Gale graph, equations and full declared cycle/cohomology maps
compiler-multi-rees-degeneration|proposed-geometry|Name the log-CY/valuation data, construct the multi-Rees algebra and family, verify finite generation, flatness and irreducibility, then carry actual cycles through specialization.|Choose arbitrary tropical weights or a non-finitely-generated valuation and test flatness/cycle failure; do not cast a tropical shadow as geometry.|Explicit finite generator/Groebner Rees calculation; semistable degeneration with separately certified valuation comparison|Actual multi-Rees family, hypotheses and native cycle specialization
compiler-genus2-jacobian-gluing|proposed-geometry|Build stable sheaf gluing on the declared genus-two compactified universal Jacobian, specify stack quotient/rigidification and stability, and compute the full target cycle map.|Exchange unmarked rank6 and marked rank15 targets or derivative Jacobian tensors; test boundary stability and lost automorphism data.|Explicit sheaf charts with descent and clutching cycles; separate marked/unmarked stack comparisons with full cycle generators|Actual compactified Jacobian sheaf/stack gluing and complete target cycle map
compiler-definable-algebraization|proposed-geometry|Verify exact definability/properness/integral variation hypotheses for a declared incidence graph, reconstruct algebraic ideals/equations and give the actual guarded compiler comparison.|Apply GAGA without properness or infer effective cycles/chains from existence; retain effectivity and ideal-recovery debt.|Primary theorem with constructive ideal extraction on explicit examples; independent algebraic graph closure and variance check|Exact theorem hypotheses, actual equations/ideals and compiler maps
hermitian-integral-saturation|proposed-geometry|On a declared Hermitian receiver construct actual cycles and finite-cover descent maps, compute the integral intersection/class lattice and saturation index, then compare to full target cohomology/Picard.|Infer integral equality from rank or rational span of the 27-line special fibre; retain E6/index3 and descent denominators.|Exact Smith/discriminant and primitive embedding analysis; integral cycle class/etale comparison with separate cover descent|Full declared Hermitian cycle comparison and integral saturation certificate
ricci-integral-period-heat-bridge|ricci|Combine actual integral cycle representatives and time-scale quantization with the product heat model through a named metric/complex/spectral map and normalized RDIC trace/domain, proving the stated convergence.|Use an unbounded varying fibre cycle or zero-time limit to falsify uniform vanishing/gap/determinant extrapolation; retain cyclewise scope.|Cyclewise estimates plus explicit spectral conditional expectation; stronger compactness/representative control with independent resolvent adapter|Native integral-period and spectral/normalized-domain comparison
"""


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n")


def main():
    if (OUT / "manifest.json").exists():
        raise SystemExit("Freeze already exists. Validate it; do not rewrite frozen questions.")
    scope = json.loads(baseline_bytes("planning/after-theory356/scope-v2.json"))
    regs = [json.loads(line) for line in baseline_bytes("discovery-frontier/commitments-v1.jsonl").decode().splitlines()]
    specs = {}
    for line in SPEC_TEXT.strip().splitlines():
        parts = line.split("|")
        assert len(parts) == 6, parts
        cid, family, primary, hostile, alternatives, missing = parts
        assert cid not in specs
        specs[cid] = (family, primary, hostile, alternatives.split("; "), missing)
    ids = [r["commitment_id"] for r in regs]
    assert len(ids) == len(set(ids)) == 64
    assert set(specs) == set(ids) == set(scope["carried_commitment_ids"]) == set(scope["must_attempt_commitment_ids"])
    files = {"discovery-frontier/commitments-v1.jsonl", "planning/after-theory356/scope-v2.json", "next-campaign-after-theory356-v2.md", "atlas-deltas/theory356/atlas/manifest.json", "atlas-deltas/theory356/grammar-manifest.json", "theory356-coordinate-delta.json"}
    rows = []
    shared376 = set(ids[20:27])
    for reg in regs:
        cid = reg["commitment_id"]
        family, primary, hostile, alternatives, missing = specs[cid]
        profile = PROFILES[family]
        files.update(profile["evidence"])
        inputs = [{"input_id": name, "research_sort": sort, "description": desc, "authority": "inherited-written-local-result-with-own-guards", "evidence_refs": profile["evidence"], "native_binding_claim": False} for name, sort, desc in profile["inputs"]]
        obligation = {"producer_id": cid + ":missing-producer", "research_sort": "ReceiverLocalProducerOrComparison", "description": missing, "status": "unsupplied-or-unverified-at-question-freeze", "profile_residual": profile["missing"]}
        common = {"required_inputs": [x["input_id"] for x in inputs] + [obligation["producer_id"]], "execution_status": "proposed-not-executed", "claim_scope": "Only the exact receiver and tested guards; partial results preserve the original registered scope."}
        tests = [dict(common, test_id=cid + ":construction-or-comparison", kind="substantive-receiver-construction-or-compatibility", description=primary, success_evidence="Literal receiver maps/objects, exact equations or justified analytic/domain arguments with residuals and provenance; root adjudication required."), dict(common, test_id=cid + ":hostile", kind="hostile-guard-and-information-loss-control", description=hostile, success_evidence="Exact rejected guard, counterexample or justified bounded failure; a failed bounded probe never proves impossibility.")]
        row = {
            "schema": "Theory357ProspectiveReceiverQuestion-v1",
            "question_id": "T357Q-" + cid,
            "commitment_id": cid,
            "registration_sequence": reg["sequence"],
            "registration_sha256": digest(canonical(reg)),
            "original_question": reg["question"],
            "original_completion_test": reg["completion_test"],
            "inherited_status": reg["status"],
            "registered_facets": reg["facets"],
            "registered_dependencies": reg["dependencies"],
            "registered_origins": reg["origin"],
            "registered_watch_inputs": reg["watch_inputs"],
            "registered_lines": reg["lines"],
            "scope_id": scope["scope_id"],
            "campaign_baseline_commit": BASELINE,
            "inherited_scope_baseline_commit": INHERITED,
            "receiver_family_id": family,
            "dependence_family_ids": ["theory356-source376-shared-origin"] if cid in shared376 else [],
            "family_guard": "Receiver grouping and shared origin are dependency bookkeeping, not claims of independence, effective sample size or separate mathematical advances.",
            "existing_receiver_inputs": inputs,
            "missing_producer_obligations": [obligation],
            "guards": list(dict.fromkeys(reg["guards"] + profile["guards"])),
            "proposed_tests": tests,
            "alternate_angles": alternatives,
            "prospective_search": {
                "receiver_to_mechanism": "Query the original question, actual input sorts, missing producer and falsifier before selecting a constructor; seek multiple compatible and hostile alternatives.",
                "mechanism_to_receiver": "Return any selected source mechanism to this exact receiver with roles, coefficients, guards, losses and cheapest substantive probe; changed receivers become separate guarded questions.",
                "inherited_suggestions_disclosed": True,
                "suggestion_blind_or_first_origin_credit": False,
            },
            "authority": "prospective-question-not-proof-or-producer",
            "automatic_promotions": 0,
            "composable": False,
            "freeze_boundary": {"author_new_theory357_source_or_mirror_reads": 0, "question_probes_executed": 0, "source_conditioned_constructor_selected": False, "existing_receiver_mathematics_and_inherited_suggestions_visible": True},
            "completion_boundary": "Retain the exact original question/completion test. A selected test, local example, changed receiver or source theorem cannot close the broad commitment; root adjudication alone records closure.",
        }
        row["question_sha256"] = digest(canonical(row))
        rows.append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "questions.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows))
    families = {
        "schema": "Theory357QuestionDependencies-v1",
        "receiver_groups": [{"receiver_family_id": name, "commitment_ids": [r["commitment_id"] for r in rows if r["receiver_family_id"] == name], "input_evidence": value["evidence"]} for name, value in PROFILES.items()],
        "shared_origin_groups": [{"dependence_family_id": "theory356-source376-shared-origin", "commitment_ids": [r["commitment_id"] for r in rows if r["commitment_id"] in shared376], "guard": "Seven related Theory356 computational ports are one source-dependent family. Typed receiver questions remain distinct. Do not count companion receipts as independent discoveries or training examples."}],
        "independence_claim": "none; no mathematical-family total or effective-sample-size estimate is asserted",
        "automatic_promotions": 0,
    }
    write_json(OUT / "families.json", families)
    manifest = {
        "schema": "Theory357AllCommitmentQuestionFreeze-v1",
        "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope_id": scope["scope_id"],
        "question_author": "/root/frontier_backlog_audit",
        "campaign_baseline_commit": BASELINE,
        "inherited_scope_baseline_commit": INHERITED,
        "baseline_pin_meaning": "Committed opening evidence is pinned by git blob even if concurrent campaign work changes the workspace.",
        "question_count": len(rows),
        "all_carried_and_must_attempt_ids_preserved": True,
        "source_boundary": "This question author read existing receiver mathematics and inherited planning only; no newly selected Theory357 literature or mirror material was read before this freeze. Other lanes' source releases are not asserted to be globally blind.",
        "suggestion_blind": False,
        "first_origin_discovery_claim": False,
        "probes_executed": 0,
        "automatic_promotions": 0,
        "native_bindings_created": 0,
        "atlas_grammar_or_commitment_changes": 0,
        "baseline_pins": [pin(path) for path in sorted(files)],
        "questions": [{"commitment_id": r["commitment_id"], "question_sha256": r["question_sha256"]} for r in rows],
        "output_pins": [{"path": "campaign-code/theory357/questions/" + name, "bytes": len((OUT / name).read_bytes()), "sha256": digest((OUT / name).read_bytes())} for name in ("questions.jsonl", "families.json", "freeze.py", "validate.py", "README.md")],
    }
    write_json(OUT / "manifest.json", manifest)
    print(json.dumps({"questions": len(rows), "questions_sha256": digest((OUT / "questions.jsonl").read_bytes()), "manifest_sha256": digest((OUT / "manifest.json").read_bytes()), "baseline": BASELINE}))


if __name__ == "__main__":
    main()

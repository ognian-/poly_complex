#!/usr/bin/env python3
"""Build an ADVISORY Theory367 publication inventory; write only beside this file.

This helper resolves and pins existing artifacts. It does not run a mathematical
checker, create a native interface, adjudicate evidence, or publish repository
state. Root must review every proposed component and adapt the serializer.
"""
from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from pathlib import Path

OUT = Path(__file__).resolve().parent
REPO = OUT.parents[2]
BASE = "campaign-code/theory367/"
PREFIX = "t367-"
FIRST_WORK = 41841
SCOPE = BASE + "execution-scope-v1.json"
ASSIGNMENT = BASE + "scope-design/assignment-view-v1.json"
G = BASE + "geometry/"
C = BASE + "clock-object/"
H = BASE + "higher-history/"
O = BASE + "orthogonal/"
RG = BASE + "review/math-geometry-root/"
RH = BASE + "review/math-higher-clock/"


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


@lru_cache(maxsize=None)
def read(path):
    return json.loads((REPO / path).read_text())


@lru_cache(maxsize=None)
def pin(path):
    raw = (REPO / path).read_bytes()
    return {"path": path, "bytes": len(raw), "sha256": sha(raw)}


def ref(path, pointer):
    value = read(path)
    for token in pointer.lstrip("/").split("/") if pointer else []:
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return {"manifest": pin(path), "json_pointer": pointer,
            "canonical_sha256": sha(canonical(value)),
            "full_record_preserved": True,
            "referenced_record_does_not_grant_authority": True}


def write(name, value):
    target = OUT / name
    assert target.parent == OUT
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    return pin(str(target.relative_to(REPO)))


def scientist(slug, title, group, proof, parent, result, guard, debt, evidence,
              authority, hostile, section=None, extra_proofs=(), related=()):
    """Separate mathematical witness authority from this helper's authority."""
    guards = list(guard)
    return {
        "slug": slug, "title": title, "group": group, "proof": proof,
        "proof_section": section, "parent_slug": "question-" + parent,
        "original_question_ids": [parent, *related],
        "relation_kind": "proposed-scoped-receiver-discovery",
        "result": result, "debt": debt, "hostile_controls": list(hostile),
        "adjudicated_by": None, "requires_root_adoption": True,
        "authoritative": False, "automatic_promotions": 0,
        "metadata": {
            "authority": "Advisory publication proposal; root adjudication pending",
            "authority_witness": authority,
            "facet_id": "t367-" + slug, "guards": guards,
            "semantic_executable": False, "status": "partial",
            "local_result_does_not_close_original_parent": True,
            "proposed_native_execution": False,
        },
        "evidence": [pin(proof), *[pin(p) for p in extra_proofs],
                     *[pin(p) for p in evidence]],
        "written_contract": {
            "coefficient_domain_branch_variance": guards,
            "operation": result,
            "effectivity_and_native_boundary":
                "Reconstruct the pinned written proof on its literal receiver. "
                "Exact receipts witness only their stated inputs; this inventory "
                "does not run or certify any native port.",
        },
    }


def components():
    return [
        scientist(
            "all-u-original-signed-cut", "All-u signed rate cut for the original Gamma-GEM density, CDF and score",
            "clock", C + "positive-cut-evaluator-proof-v1.md", "foxh-positive-heat-producer",
            "For the unchanged exponent Psi and every u>0, the branch boundary gives "
            "an absolutely integrable signed rate inversion for f_u, f'_u, survival "
            "and CDF, with explicit low/high-rate tail bounds. Density positivity "
            "uses the original positive law or the independent convolution argument.",
            ["Original Gamma-GEM law, u>0 and x>0; no finite-law substitution.",
             "Marked positive-real cut; the entire analytic ball has Re(b)>0.",
             "A nonnegative rate mixture is proved only for 0<u<2; all-u inversion is signed.",
             "Differentiation and Fubini require the displayed absolute bounds.",
             "Outward numerical interval receipts are separate from the analytic theorem."],
            "An actual sampler, arbitrary-precision operational certification, higher/right Mellin strips and a native original-poly law channel remain pending.",
            [C + "operational-receipt-v1.json", RH + "clock-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Receiver-local analytic proof reviewed independently; changed finite outward Sage/FLINT controls are computational witnesses, not kernel proofs.",
            ["Signed rates must not be recast as a positive mixture for every u.", "A requested tolerance alone does not certify an arbitrary requested precision."],
            section="Signed cut inversion and endpoint estimates",
            related=["gamma-stein-jump", "semigroup-difference-regularity"]),
        scientist(
            "original-Psi-removable-tail-evaluator", "Original Psi with removable endpoint and explicit tail sandwich",
            "clock", C + "positive-cut-evaluator-proof-v1.md", "foxh-positive-heat-producer",
            "The literal Psi integral has an entire removable endpoint factor and a "
            "positive-integrand evaluator; its omitted tail is trapped between "
            "(1-exp(-R))T_R and T_R, T_R=log(1+3s/(4R^2))/2.",
            ["Unchanged Psi and positive real s,R; retain the original scaling 3/4.",
             "Endpoint removal is analytic, not deletion of a singular summand.",
             "The tail sandwich and positive integrand have distinct validation roles."],
            "The evaluator is not a new clock law, a native entropy response, or a complete equality decision procedure.",
            [C + "operational-receipt-v1.json", RH + "clock-controls-receipt-v1.json"],
            "Written receiver-local analytic argument with finite outward evaluation receipts and independent review.",
            ["Changing the argument scaling changes the law.", "A midpoint evaluation without outward bounds does not certify the sandwich."],
            section="Original Psi removable endpoint",
            related=["rdic-normalized-diffuse-gamma"]),
        scientist(
            "first-left-Mellin-continuation", "First effective left continuation of the original Mellin transform",
            "clock", C + "positive-cut-evaluator-proof-v1.md", "foxh-positive-heat-producer",
            "Subtracting the explicit high-rate leading term extends the literal "
            "Mellin transform holomorphically/meromorphically to the first left strip "
            "-u/2-1<Re(w)<1/2, with an explicit O(r^(-u/2-1)) remainder bound.",
            ["0<u<2, marked positive-real branch and the displayed strip.",
             "Finite port excludes w=-u/2 and w=-1; analytic pole/cancellation issues remain separately marked.",
             "Outside the literal moment strip, continuation values are not finite moments.",
             "Saved real-slice intervals may be wide and do not imply achieved accuracy."],
            "Higher left strips, right logarithmic continuations, cancellation at excluded poles and tighter numerical certification remain open.",
            [C + "operational-receipt-v1.json", RH + "changed-mellin-supplement-v1.json", RH + "advisory-packet-v2.json"],
            "Reviewed holomorphic subtraction and remainder proof; changed finite real-slice interval checks are separate.",
            ["The u=1,w=-3/4 continuation is not a convergent literal moment.", "No port may silently evaluate the excluded poles."],
            section="First continued Mellin strip"),
        scientist(
            "selected-TV-compact-Stein", "Selected-clock total variation certificate and compact Stein domain",
            "clock", C + "positive-cut-evaluator-proof-v1.md", "gamma-stein-jump",
            "For selection w_a(x)=1-exp(-a x), the exact conditional law on "
            "[epsilon,R] has TV error at most [w_a(epsilon)F(epsilon)+S(R)]/A. "
            "The selected density/score gives integration by parts on C_c^infinity((0,infinity)).",
            ["a,u>0, 0<epsilon<R and A=1-exp(-u Psi(a))>0.",
             "Score w'_a/w_a+f'_u/f_u requires a positive density certificate at the evaluation point.",
             "Stein identity uses compact support in the positive interior; no unmarked boundary terms.",
             "Truncation is an explicit conditional law with quantified omitted mass."],
            "A random sampler, unrestricted Stein domain and original RDIC/native response adapter are not supplied by this conditional-TV proof.",
            [C + "selected-TV-receipt-v1.json", RH + "clock-controls-receipt-v1.json"],
            "Written probability/analytic proof plus one saved outward conditional-TV receipt; not a native sampling test.",
            ["Event mass A is not a pointwise floor for w_a.", "Leaving the compact interior requires new boundary analysis."],
            section="Selected density, score and finite TV envelope",
            related=["gamma-stein-charts"]),
        scientist(
            "Fermat-rank1-quantile-common-selection", "Actual Fermat rank-one quantile and common-selection Jacobian comparison",
            "clock", C + "Fermat-quantile-phase-state-proof-v1.md", "object-variety-law-adapter",
            "On the actual pinned Fermat graph cube, Pi=F_u^(-1)(4 Re(z1)+1/2) "
            "pushes the uniform cube to the original clock law. The full graph "
            "Jacobian J in [1,964/961] yields the same likelihood envelope "
            "after applying one common nonnegative Borel selection kernel.",
            ["Retained Fermat sheet, literal cube and marked null quantile endpoints.",
             "Uniform cube prior and graph-volume prior are distinct; retain J=det(H).",
             "The quantile derivative has rank one and loses five tangent directions.",
             "Selection kernel must be identical on the compared laws.",
             "Effective brackets use strict CDF certificates and rational-pair dovetailing, not an equality oracle."],
            "A full metric/heat intertwiner, operation-stable variety law, original native poly adapter and sampler remain pending.",
            [C + "quantile-receipt-v1.json", RH + "clock-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Actual receiver-local pushforward and conditional likelihood proof; finite quantile brackets and rank controls are computational witnesses.",
            ["A rank-one law producer cannot be cast as a full-tensor heat map.", "Using different selection events invalidates the common-kernel envelope."],
            section="Actual Fermat cube and conditional Jacobian",
            related=["t356-source-cube-prior", "object-jacobian-metric-gamma-rdic"]),
        scientist(
            "anchored-phase-order-UCP-reference", "Actual anchored square-phase normal state and explicitly changed UCP reference",
            "clock", C + "Fermat-quantile-phase-state-proof-v1.md", "gamma-native-finite-ancilla",
            "The original anchored branch state on L^infinity(K) crossed C3^4 "
            "obeys omega<=M tau while omega composed E=tau retains all 81 "
            "displacement coefficients. A separate normal UCP phase/branch "
            "average has an explicit tilted cube reference whose pushforward is tau.",
            ["0<r<1/3; original weighted graph measure, normalized Z and square-phase density.",
             "Anchor k0 contributes factor three; the uniform branch is an explicitly changed producer.",
             "All81 fixed-algebra coefficients are retained by E.",
             "Complete order applies to tensoring a separately supplied normal ancilla state, not an arbitrary entangled or nonnormal state.",
             "Anchored omega is nonfaithful on the full algebra.",
             "The UCP reference is the displayed tilted cube measure, not the unchanged uniform cube prior."],
            "Heat intertwining, faithful anchored state, arbitrary entangled complete order and a native original-poly/RDIC response map remain pending.",
            [C + "exact-port-receipt-v1.json", RH + "clock-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Independently reviewed normal density/order and reference-preserving UCP proof; exact rational constants are finite arithmetic witnesses.",
            ["Uniform-branch factor one cannot be assigned to the anchored factor-three state.", "UCP compression does not preserve multiplication."],
            section="Square phase, anchored state and tilted reference",
            related=["rdic-normalized-diffuse-gamma", "object-jacobian-metric-gamma-rdic"]),
        scientist(
            "Gamma-event-mass-order", "Actual Gamma-event phase order from positive event mass",
            "clock", C + "Fermat-quantile-phase-state-proof-v1.md", "gamma-native-finite-ancilla",
            "Selection by the actual event w(Pi)=1-exp(-Pi) gives an order "
            "bound M_anch/A, because E[Jw]>=A=1-exp(-u Psi(1))>0. "
            "The proof retains every E coefficient and the chosen clock law.",
            ["Original anchored branch and original Gamma-GEM event selection.",
             "A is total event mass, not a uniform lower bound for w(Pi).",
             "Keep J>=1, full graph normalization and separately normal product ancilla.",
             "This event is different from the Gaussian wedge, whose explicit pointwise bounds are separate."],
            "A faithful selected full-algebra state, independent heat-time producer and native entropy response remain pending.",
            [C + "operational-receipt-v1.json", RH + "Gamma-selected-order-review-v1.json", RH + "advisory-packet-v2.json"],
            "Written conditional order proof with independent Gamma-event rational checks; no event-mass floor inference.",
            ["w(Pi) approaches zero, so replacing A by a pointwise floor is invalid.", "Shared cube time and phase are correlated."],
            section="Actual Gamma-event order",
            related=["gamma-diffuse-torus-subordination"]),
        scientist(
            "weighted-invariant-trial-ceiling", "Strict full-metric invariant spectral trial ceiling",
            "clock", C + "fullmetric-spectrum-force-controls-proof-v1.md", "gamma-relative-optimal-entropy",
            "The original weighted full inverse tensor and centered trial "
            "exp(6 pi i theta1) give lambda_inv<9 on guarded radii including "
            "1/27 and1/8, while retaining the lower bound and branch minimum "
            "min(3q,lambda_inv). Monotone Psi transports the spectral interval.",
            ["0<r<1/3; use H=I+aa^T+bb^T, not a diagonal surrogate.",
             "Trial variance guard C^4/4<1 must hold for the displayed denominator.",
             "Center with the original weighted mean and retain generator conventions.",
             "Saved radius1/6 does not satisfy this strict-ceiling conclusion.",
             "This is a Rayleigh upper bound and a lower bound, not an eigenpair or optimal entropy constant."],
            "Exact spectrum/eigenfunction, optimal relative or complete entropy constant, Ricci comparison and a named normalized RDIC receiver remain open.",
            [C + "exact-port-receipt-v1.json", RH + "clock-controls-receipt-v1.json"],
            "Reviewed full-tensor Rayleigh proof with changed exact rational controls.",
            ["Omitting the weighted mean changes the trial variance.", "A strict trial ceiling does not prove entropy optimality."],
            section="Full inverse tensor and weighted spectral trial",
            related=["ricci-spectral-rdic-bridge", "ricci-normalized-spectral-trace-choice"]),
        scientist(
            "cosine-nonlumpability-shared-clock", "Actual cosine nonlumpability and shared-clock phase correlation",
            "clock", C + "fullmetric-spectrum-force-controls-proof-v1.md", "cosine-metric-gamma-native-adapter",
            "Two points with the same scalar cosine have different full-metric "
            "generator values, excluding this autonomous scalar heat quotient. "
            "On the shared Fermat cube, a clock/phase event has joint probability "
            "1/2 versus the independent-product value1/4.",
            ["Actual full graph metric, 0<r<1/3 and points(0,0,0),(0,1/6,1/6).",
             "Common deck cosine factor and generator conventions must be retained.",
             "Scalar pushforward probability still exists; the obstruction concerns autonomous heat lumping.",
             "Shared cube clock and phase are one joint producer; independent subordination needs a separate input.",
             "Finite Fourier operator-system UCP compression is not a multiplicative algebra map."],
            "A changed or enriched heat receiver, independent clock producer and full native cosine/EML/RDIC interface remain pending.",
            [C + "exact-port-receipt-v1.json", RH + "clock-controls-receipt-v1.json"],
            "Exact receiver-local generator separation and event counterexample, independently reviewed.",
            ["Same cosine does not imply same generator value.", "The partial-shift product diag(0,1,1) differs from the full product identity."],
            section="Cosine and multiplication hostiles",
            extra_proofs=[C + "Fermat-quantile-phase-state-proof-v1.md"],
            related=["gamma-diffuse-torus-subordination", "metric-attachment-response"]),
        scientist(
            "constructed-force-work-coercivity", "Actual constructed fluid force, work balance and coercivity guard",
            "clock", C + "fullmetric-spectrum-force-controls-proof-v1.md", "376-rdic-smooth-core",
            "For the literal smooth divergence-free compact flow, defining "
            "f=u_t+(u dot grad)u-nu Delta u gives the exact force-work energy "
            "balance. A loading trajectory defeats unforced decay. The source "
            "director estimate has common coercivity floor min(mu,1).",
            ["Chosen constructed smooth flow and retained forcing; this is not a prescribed-force existence solver.",
             "Use divergence-free/boundary or compact support hypotheses in integration by parts.",
             "Director polar/global-angle winding and boundary assumptions remain marked.",
             "For mu>1, min(mu,1) is the valid common floor, not mu.",
             "Source PDE and actual recorder/solenoidal receiver are separate."],
            "Whole prescribed forcing, simultaneous recorder-to-PDE routing, global sensing and native original-poly observer/chain producer remain open.",
            [C + "exact-port-receipt-v1.json", RH + "clock-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Written constructed-flow identity and exact coercivity hostile; independently reviewed source-domain guards.",
            ["A loading trajectory can increase energy despite bounded energy and eventually periodic force.", "An unforced source decay theorem cannot erase force work."],
            section="Forced energy and source coercivity",
            related=["recorder-native-chain-forcing-observer"]),
        scientist(
            "cubic4-all-cycle-RR-parity", "All-cycle cubic-fourfold parity from K0 and Riemann-Roch",
            "geometry", G + "cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md", "hermitian-integral-saturation",
            "Every integral codimension-two cycle x on a smooth cubic fourfold "
            "satisfies deg(x^2)=deg(h^2 x) modulo2, by a perfect K0 leading-cycle "
            "lift, twist-difference Riemann-Roch and integral virtual fourth Chern class.",
            ["Smooth cubic fourfold over the declared field and integral CH^2, including singular representatives and signed cycles.",
             "Imported K0 leading-cycle, intersection/RR and virtual-Chern integrality foundations are explicit proof dependencies.",
             "Degrees are numerical intersection degrees; no Hodge-target membership is inferred.",
             "Lean verifies only the conditional integer parity kernel, not those geometric foundations."],
            "A CH-generator theorem, native integral crystalline map and specified rational Hodge-target producer remain separate.",
            [G + "cycle-parity-exact-receipt-v1.json", RG + "advisory-packet-v2.json", O + "selective-Lean-receipt-v1.json"],
            "Independently reconstructed written all-cycle geometric proof conditional on stated standard foundations; selective Lean arithmetic kernel only.",
            ["Restricting parity only to smooth surface representatives would miss the all-cycle quantifier.", "Finite lattice checks cannot replace virtual Chern integrality."],
            section="All-cycle parity foundation",
            related=["hodge-cubic329-producer-growth"]),
        scientist(
            "Hermitian-full-numerical-saturation", "Actual Hermitian full numerical cycle lattice saturation",
            "geometry", G + "cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md", "hermitian-integral-saturation",
            "For the actual Hermitian cubic over the algebraic closure of F2, "
            "the retained rank23 plane lattice of determinant4 is the whole "
            "numerical integral cycle lattice. All three possible half-lattice "
            "cosets violate all-cycle parity after rational-span reduction.",
            ["Literal Hermitian equation, actual891 planes, retained23 basis and actual Gram matrix.",
             "Inherited rational-span theorem plus all-cycle parity are necessary inputs.",
             "Three actual half-cosets have paired defects(22,7),(12,5),(14,5).",
             "Numerical cycle lattice equality does not assert CH-generation or integral Hodge/crystalline realization."],
            "The full Chow group, Hodge target, Frobenius-saturated crystalline realization and other Hermitian dimensions remain open.",
            [G + "cycle-parity-exact-receipt-v1.json", "campaign-code/theory366/geometry/hermitian-frobenius-receipt-v1.json", RG + "independent-Sage-receipt-v1.json"],
            "Written numerical saturation deduction with all actual cosets independently checked over exact Sage arithmetic.",
            ["One forbidden coset does not exhaust a discriminant group of size4.", "A rational span alone does not prove integral numerical saturation."],
            section="Three half-lattice cosets and numerical closure"),
        scientist(
            "weighted-CM7-60-global-models", "Sixty actual weighted CM7 global proper word models",
            "geometry", G + "weighted-CM7-toric-choice-and-nearby-proof-v1.md", "compiler-multi-rees-degeneration",
            "The literal weighted node z xi=t1 t2^2 t3^3 admits all60 retained "
            "word models by global prefix-ideal blowups, with360 chart identities "
            "and300 overlaps. Each total space is proper, regular and semistable "
            "over the marked triple base.",
            ["Actual CM7 node and weighted monomial(1,2,3), not an equal-exponent surrogate.",
             "Global pulled exceptional Cartier ideals and prefix order ensure properness.",
             "Retain word choices, all six charts and order-seven graph markings.",
             "A common graph normalization is not automatically regular.",
             "This triple-base model is distinct from its subsequently ramified DVR base change."],
            "A complete native multi-Rees/log-CY valuation comparison, nonisotrivial producer, primitive CM extension and marked Fermat84 periods remain pending.",
            [G + "weighted-toric-exact-receipt-v1.json", G + "advisory-packet-v2.json", RG + "advisory-packet-v2.json"],
            "Written global blowup/properness argument plus literal monomial chart and overlap controls independently reviewed.",
            ["Local toric identities alone do not certify global properness.", "Ramification can make a regular chart singular."],
            section="Global prefix blowups",
            related=["compiler-global-retained-choice", "compiler-cm-primitive-field-extension"]),
        scientist(
            "weighted-positive-DVR-full-nearby", "Positive DVR refinement and the full CM7 nearby motive",
            "geometry", G + "weighted-CM7-toric-choice-and-nearby-proof-v1.md", "compiler-multi-rees-degeneration",
            "For every positive arc t_i=epsilon_i s^n_i, the weighted thickness "
            "r=n1+2n2+3n3 is resolved by proper prefix blowups of a b=s^r. "
            "Regular SNC charts s=A B have multiplicity one; all r tails and "
            "r nodes cancel in the full nearby expression, giving [C7].",
            ["Positive integers n_i, units epsilon_i and the declared characteristic-zero DVR receiver.",
             "Raw a b=s^n is singular for n>1; resolve it subsequently before applying the nearby formula.",
             "Charts retain a=s^k A,b=s^(n-1-k)B and proper prefix ideals.",
             "Use the full motivic component/intersection formula, not a conclusion from H1 rank.",
             "Tree semistable comparison gives N=0; no unseen native period labels are manufactured."],
            "Global log-CY/valuation functor, independent primitive CM family and full Fermat integral/SNC period realization remain pending.",
            [G + "weighted-DVR-refinement-receipt-v2.json", RG + "independent-controls-receipt-v1.json", RG + "advisory-packet-v2.json"],
            "Written arbitrary-thickness resolution and motivic cancellation; changed exact thickness controls witness chart arithmetic.",
            ["Applying a semistable formula to unresolved a b=s^n is invalid.", "H1 rank does not determine the full nearby motive."],
            section="Subsequent DVR refinement and full nearby formula",
            related=["poly-snc-integral-weight-comparison", "affine-pochhammer-full-period-producer"]),
        scientist(
            "genus2-three-CH2-closure-maps", "Three actual genus-two codimension-two closure maps",
            "geometry", G + "genus2-three-boundary-cycle-maps-v1.md", "compiler-genus2-jacobian-gluing",
            "On the actual unmarked rigidified fine universal compactified "
            "Jacobian of dimension5, two separating boundary graph closures "
            "and the non-locally-free Pic^(-1) closure give three proper "
            "dimension3 pushforwards to CH^2. Fixed-degree isogeny graphs "
            "instead have dimension2 and codimension3.",
            ["Complex DM stack, rational Chow, unmarked rigidified fine chamber sigma0 with chi=-1.",
             "Finite graph quotients and branch inversions are retained.",
             "Use proper closures; the open maps alone do not provide Chow pushforwards.",
             "The unique PT-label reducer and actual localization degree execution remain guarded.",
             "Existence of three maps does not imply nonzero classes, independence or the full six-class basis."],
            "Actual stack localization/degree certificates, nonvanishing and independence, full declared-target comparison and marked15-label clients remain pending.",
            [G + "genus2-cycle-check-receipt-v1.json", G + "advisory-packet-v2.json", RG + "advisory-packet-v2.json"],
            "Written actual dimension/properness/chamber argument with receiver-local independent guard review.",
            ["A base-curve/fibre isogeny graph is CH^3 here, not a fourth CH^2 slot.", "An open boundary correspondence cannot be pushed forward without a proper closure."],
            section="Actual three closure maps and isogeny dimension"),
        scientist(
            "literal329-sixparameter-unit-obstruction", "Literal cubic329 triangular six-parameter unit obstruction",
            "geometry", G + "literal329-sixparameter-plane-obstruction-v1.md", "cubic329-planes-away-directrix",
            "Substitution into the pinned cubic of the triangular six-parameter "
            "plane graph yields ten coefficients generating the unit ideal, "
            "with an explicit rational multiplier certificate; this graph family "
            "contains no plane over any characteristic-zero extension.",
            ["Literal pinned cubic and graph[u,v,w,au+bv+cw,dv+ew,fw].",
             "All ten actual coefficients and rational certificate multipliers must be retained.",
             "Characteristic zero and triangular six-parameter chart only.",
             "The full nine-parameter mod101 search stopped after120seconds without a certificate.",
             "The other19 Grassmannian charts and arbitrary independent surfaces are not excluded."],
            "The complete nine-parameter chart, remaining Grassmannian charts and an independent codimension-two algebraic producer remain open.",
            [G + "triangular329-receipt-v1.json", G + "triangular329-unit-certificate-v2.json", G + "fullchart329-budget-stop-v3.json", RG + "independent-Sage-receipt-v1.json"],
            "Explicit characteristic-zero unit-ideal proof and independent literal exact substitution; bounded full-chart attempt remains inconclusive.",
            ["A six-parameter triangular obstruction does not exclude all planes.", "A bounded inconclusive modular computation cannot be promoted to a unit certificate."],
            section="Literal coefficient unit certificate",
            related=["hodge-cubic329-producer-growth", "hodge-cubic329-target-membership"]),
        scientist(
            "marked-moment-lost-fibres-oriented-span", "Actual marked moment map, lost fibres and oriented T3 span",
            "root", O + "moment-poly-full-proof-v1.md", "categorical-moment-floer-adapter",
            "The actual signed cubical X=T4^(3) maps to L=S1 times S2 with "
            "lost ranks3,5,83. All91 module splitting choices are retained; "
            "every retraction has a nonzero product defect. The genuine "
            "oriented T3 correspondence is j_* q^! with explicit integral signs.",
            ["Unchanged81/324/486/324 cells; no original degree-four cell is added.",
             "Integral boundary and cup formulas, actual top cycles B_v and marked omitted root.",
             "B_v are ambient boundaries but are not boundaries in the three-skeleton.",
             "Poincare duality is used on the oriented P and L, never assumed on X.",
             "Module splitting is not a ring splitting; the full parameter fibre is Z^3 times Z^5 times Z^83."],
            "An original native fourth attachment, continuous section, Floer/response object and full period/categorical comparison remain pending.",
            [O + "moment-poly-matrices-v1.json", O + "moment-poly-exact-controls-v1.json", RG + "independent-controls-receipt-v1.json"],
            "Independently reconstructed actual CW chain/cup and oriented umkehr proof with changed exact cycle and splitting controls.",
            ["A rank count cannot reconstruct the signed correspondence.", "A module retraction cannot remove the e-times-b ring defect."],
            section="Marked chains, all91 splittings and oriented span",
            related=["retained-splitting-parallel-transfer", "metric-attachment-response"]),
        scientist(
            "all-ordinary-moment-maps-lose80", "All ordinary S1 times S2 maps lose the eighty marked top classes",
            "root", O + "moment-poly-full-proof-v1.md", "categorical-moment-floer-adapter",
            "The actual48 signed producer family spans coordinate sectors4,6,4. "
            "Every ordinary map X to S1 times S2 kills all80 marked top classes, "
            "because its degree-three image is a cup of lower coordinate classes. "
            "A quantum square obstruction is retained only conditionally.",
            ["Ordinary continuous maps to the specified L receiver; no claim about all enriched targets.",
             "Full marked top cohomology has84 classes, with80 additional beta_v.",
             "The48 family includes all specified permutations/orientations, but the80-loss proof quantifies over every ordinary map.",
             "Quantum obstruction assumes b*b=q times1 with q nonzero/invertible in the declared coefficient domain.",
             "No Floer computation, HF nonvanishing or categorical adapter is inferred from that conditional relation."],
            "An actual Floer/response construction, enriched target preserving all marks and continuous-map naturality for such a target remain pending.",
            [O + "moment-poly-exact-controls-v1.json", RG + "independent-controls-receipt-v1.json", RG + "advisory-packet-v2.json"],
            "Written universal ordinary-map cup obstruction; quantum consequence is conditional on an unconstructed relation.",
            ["The48-producer span alone does not prove a universal obstruction.", "A formal quantum relation does not calculate Floer cohomology."],
            section="All ordinary maps and conditional quantum guard"),
        scientist(
            "integral-unit-sign-derived-Tor", "Actual integral unit-sign Smith modules and derived coefficient comparison",
            "root", O + "sign-field-derived-comparison-proof-v1.md", "discrete-lie-boundary-building",
            "The genuine integral unit character rho=(-1)^n0 gives the actual "
            "Smith factors1 and2. Its three-skeleton top cohomology is "
            "noncanonically Z^81 plus(Z/2)^3. Derived F2 coefficients recover "
            "ranks1,4,6,84 through Tor; ordinary tensoring misses the extra terms.",
            ["Changed integral local system is the unit sign rho, not unchanged nonunit wrap2 transport2.",
             "Actual cubical incidence, square-zero boundaries and all four Smith matrices.",
             "The free-plus-torsion splitting is noncanonical.",
             "Derived base change uses Tor; compare full and truncated receivers separately.",
             "Cover pull/transfer uses the retained deck action and gauge; no integral half-projector."],
            "A native boundary/building equivalence, integral isomorphism with unchanged wrap2 and faithful noncentral group transport remain pending.",
            [O + "integral-sign-exact-receipt-v1.json", RG + "independent-Sage-receipt-v1.json", RG + "advisory-packet-v2.json"],
            "Actual Smith receipt independently reconstructed with integral and changed-field controls; derived Tor proof is written.",
            ["Nonunit wrap2 transport2 cannot be silently replaced by the unit sign.", "Plain tensor of integral cohomology does not compute derived F2 cohomology."],
            section="Integral sign and derived coefficient modules"),
        scientist(
            "central-torus-index2-span", "Actual central torus degree-two finite-index span",
            "root", O + "sign-field-derived-comparison-proof-v1.md", "discrete-lie-boundary-building",
            "The actual Gm square/identity correspondence has integral cocharacter "
            "image2Z and a degree-two central span. It realizes the retained "
            "finite-index feature with an explicit characteristic guard.",
            ["Actual central algebraic torus and maps square/identity.",
             "Characteristic different from2 is required for the finite etale interpretation.",
             "In characteristic2 squaring is inseparable and the etale degree-two guard fails.",
             "Integral image is2Z, not an arbitrary integral half-map.",
             "No noncentral reductive building, arithmeticity or full twisted group comparison follows."],
            "A declared noncentral building map, integral sign/torus realization equivalence and native Lie boundary comparison remain pending.",
            [O + "integral-sign-exact-receipt-v1.json", O + "source-sign-field-before-constructor-v1.json", RG + "advisory-packet-v2.json"],
            "Written actual torus morphism/cocharacter calculation and independently reviewed characteristic/effectivity guards.",
            ["The degree-two finite-etale claim fails in characteristic2.", "Index2 does not provide an integral division-by-two operator."],
            section="Actual central torus finite-index span"),
        scientist(
            "Milnor-graded-Frobenius-crystalline-contrast", "Actual graded Milnor Frobenius versus finite crystalline kernel and cokernel",
            "root", O + "sign-field-derived-comparison-proof-v1.md", "t356-source-inseparable",
            "On the actual rational function field over Fp, Frobenius acts on "
            "Milnor degree d by p^d, with retained valuation flag residue1. "
            "Prime-to-p coefficients make it invertible, while modp kills "
            "positive degree. Actual P1 Frobenius has crystalline scalarp "
            "and finite-cut kernel/cokernel torsion.",
            ["Actual field input, ordinary Milnor degree and supplied tame valuation flags.",
             "Modulo ell require ell prime to p; integral Frobenius is not inverted.",
             "Absolute ordinary differentials vanish under Frobenius; this is not the Milnor-symbol observer.",
             "Crystalline H2 twist/degree differs from Milnor grading.",
             "Finite crystalline cone keeps both kernel and cokernel; no étale/infinite/solid limit is inferred."],
            "A native mixed field/crystalline comparison, full grading-compatible cochain map and target geometric realization remain pending.",
            [O + "integral-sign-exact-receipt-v1.json", O + "source-sign-field-before-constructor-v1.json", RG + "advisory-packet-v2.json"],
            "Receiver-local graded-symbol and P1 degree calculation with actual source/residue guards; distinct finite derived receivers retained.",
            ["Differential Frobenius zero does not mean Milnor symbols have zero residue.", "A finite quotient alone omits the torsion cone kernel."],
            section="Milnor grading and actual P1 Frobenius"),
        scientist(
            "projective-all-finite-higher-Nygaard", "Actual projective all-finite higher Nygaard cones with semilinear naturality",
            "root", O + "projective-higher-Nygaard-proof-v1.md", "prismatic-filtered-native-receiver",
            "For actual formal P^d over O_C, sector i has finite higher cut "
            "cone W(k)/p^(s(r-i)) in degree2i when i<r, and zero cone above "
            "the wall. The Frobenius-twisted identification phi_s=sigma^(-s) "
            "and comparison p^(a'-a)sigma^(s-s') give all wall-crossing maps.",
            ["C is complete algebraically closed nonarchimedean over Qp; k is its actual residue field, not an assumed Fp.",
             "Pinned projective Raynaud foundation and primary2604.03062v1 Example3.55 supply W(-i)[-i], total degree2i.",
             "Raynaud F=sigma,V=p sigma^(-1) differ from crystalline F=p^i sigma.",
             "Finite positive r,s only; retain twists, internal/external grading and semilinearity.",
             "phi_s is W-linear only after its supplied Frobenius twist.",
             "For torsion W/p^A, both kernel and cokernel have length min(A,s(r-i)); quotient-only is false.",
             "W-length is not finite Zp cardinality when actual k is not finite; an Fp scalar port is an arithmetic specialization."],
            "Infinite/solid limits, arbitrary singular schemes, native filtered poly/Chow/Milnor realization and integral geometric comparison remain pending.",
            [O + "projective-Nygaard-exact-receipt-v1.json", O + "source-projective-Raynaud-foundation-v1.json", O + "source-higher-Nygaard-before-constructor-v1.json", RG + "advisory-packet-v2.json"],
            "Independently reconstructed written projective calculation and semilinear refinement; finite arithmetic controls are distinct from geometry.",
            ["A fixed Fp scalar calculation is not a geometric replacement for actual k.", "Dropping sigma twists breaks naturality; dropping torsion kernels breaks cone cohomology."],
            section="All finite sectors and wall crossings",
            extra_proofs=[O + "projective-higher-Nygaard-naturality-refinement-v2.md", O + "primary-2604.03062v1.html"],
            related=["t356-source-filtration"]),
        scientist(
            "full95-integral-truncated-Milnor-adapter", "All95 integral poly cohomology classes in an actual truncated Milnor field ring",
            "root", O + "native-Milnor-full-integral-adapter-proof-v1.md", "t356-source-inseparable",
            "The whole actual H*(X;Z), ranks1,4,6,84, injects as an integral "
            "unital graded ring into KM_*(F2(t0,t1,t2,t3))/(degrees>=4). "
            "xi_i maps to{t_i}; every marked beta_v maps to{P_v(t0),t1,t2}, "
            "with80 retained distinct monic irreducibles. Actual coordinate "
            "and P_v valuation flags give the block identity4+80 in top degree.",
            ["Unchanged X=T4^(3), its actual integral cups and duals to B_v, and retained omitted root79.",
             "Actual F2 rational field and integral defining Milnor/Steinberg relations; no reduction of coefficients modulo2.",
             "Degree>=4 target ideal is essential: source xi01 times xi23 vanishes, but the untruncated symbol has residue1.",
             "All80 monic P_v have degree>=2, constant1 and retained coefficients/labels; use actual residue fields F2[t0]/P_v.",
             "Tame boundaries are supplied field maps, not a surrogate identity matrix.",
             "Degree-three multiplication by8 is only a supplied graded endomorphism on beta_v, not actual torus-doubling naturality.",
             "The Y=(P1_F2)^4 Chow images of these80 flags span only one rank-one direction."],
            "General native Milnor equality solver, singular-cochain/DGA map, actual continuous-map Frobenius naturality, full Chow/Hodge/crystalline realization and metric/law state adapter remain pending.",
            [O + "native-Milnor-marked-flags-receipt-v1.json", O + "native-Milnor-proposal-v2.json", O + "Milnor-source-before-construction-v1.json", RG + "Milnor-independent-receipt-v2.json", RG + "advisory-packet-v2.json"],
            "Written actual full95 integral ring/residue proof with independently executed Sage irreducibility, finite-extension unit tests and actual tame flags; inventory itself runs no native mathematics.",
            ["Untruncated degree-four coordinate residue1 rejects the same-assignment ring map.", "Milnor flags do not produce80 independent Chow classes.", "No actual torus-doubling action on beta_v is claimed."],
            section="Full95 ring injection and all marked valuation flags",
            related=["t356-source-filtration", "categorical-moment-floer-adapter", "compiler-global-retained-choice"]),
        scientist(
            "general5-pole-phase-kernel-chain", "Literal general-five pole/phase kernel and actual integral filler",
            "higher", H + "advisory-proof-v1.md", "compiler-general-five-fillers",
            "For every positive integer ruling triple in the named A(k,l) "
            "receiver, the full pole/phase correction E has dE=dD and F#E=0. "
            "The pointed cone G5=F#cone(D-E) has boundary the registered Z4.",
            ["Positive integer exponents and convex positive exponent domain.",
             "Both poles, phase seams, identical target apices and full simplex maps are retained.",
             "Integer phase periodicity is used exactly; coefficients are integral.",
             "No original Work2 fourth cell is added by this ambient singular filler."],
            "Other boundary families, original native C4, all retained comparison choices and a universal weak-globular/coherator model require separate maps.",
            [H + "general5-kernel-seam-receipt-v1.json", H + "general5-named-realizations-supplement-v1.json", RH + "independent-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Independently reconstructed full-map integral singular proof with changed unequal-triple exact controls.",
            ["Separate pole terms do not vanish without the full correction and apex match.", "Homology rank alone is not the actual filler."],
            section="1",
            related=["compiler-general-higher-fillers", "exterior-schreyer-general-transfer"]),
        scientist(
            "actual-ambient7-shuffle-filler", "Actual ambient-seven signed shuffle and full-map transport",
            "higher", H + "advisory-proof-v1.md", "compiler-general-seven-fillers",
            "The registered factor maps give G7=G5 times p#K+rpm K times G5+H "
            "with boundary the actual ambient associativity Z6. The formula "
            "retains every signed shuffle, K boundary cancellation and H transport.",
            ["Named actual A,K,H and retained ambient comparison.",
             "Integral signed shuffle and full simplex-map product boundary formula.",
             "The finite descriptor has a deterministic expansion; saved full expansion checks are bounded witnesses.",
             "Different A/filler choices require their own retained comparison."],
            "An original native fourth attachment, arbitrary ambient comparison, universal coherator transport and efficient unrestricted expansion remain open.",
            [H + "general7-transport-receipt-v1.json", H + "filler-resource-supplement-v1.json", RH + "full-seven-expansion-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Written complete-map product proof and independent full112560-map expansion of a changed bounded fixture.",
            ["A factor-count agreement without complete target maps cannot certify the chain.", "Ambient filler does not supply a missing native C4."],
            section="2",
            related=["compiler-general-higher-fillers", "openai312-elementary-expansion"]),
        scientist(
            "central-Laurent-derived-nonformality", "Actual central Laurent retract and derived nonformality",
            "higher", H + "advisory-proof-v1.md", "group-tree-path-presentation",
            "The true central quotient Heisenberg Laurent complex retracts "
            "integrally with full i,p,h equations, but derived augmentation "
            "ranks1,2,2,1 differ from the hypothetical split ranks1,3,3,1. "
            "Every ordinary Heisenberg-to-original-pi1=Z4 map kills its central commutator.",
            ["Actual R'=Z[T^+-1,Y^+-1], true central specialization z=1 and row conventions.",
             "Bounded free model and regular-pair hypotheses are retained.",
             "All di,id,dp,pd,pi=1 and1-ip=dh+hd identities are required.",
             "Ordinary group/space map obstruction concerns the specified abelian target only."],
            "Changed/enriched/groupoid/derived receivers, noncentral building maps, full source syzygy/native comparison and legal group transformations remain pending.",
            [H + "central-coherence-receipt-v1.json", RH + "independent-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Independently reconstructed full Laurent chain homotopy, derived rank obstruction and ordinary pi1 argument.",
            ["Ordinary homology Z,Z,0,0 does not imply a split Laurent derived object.", "An enriched receiver is not ruled out by abelian-target commutator loss."],
            section="3",
            related=["exterior-schreyer-general-transfer", "t356-source-filtration"]),
        scientist(
            "initialized-base49-reachability", "Initialized exact base49 ready-checkpoint reachability",
            "higher", H + "advisory-proof-v1.md", "376-fold-full-tail-history",
            "For the literal16-symbol/eight-control machine and complete "
            "rational ready checkpoints, reverse ordered records followed by "
            "independent forward microstep and affine-endpoint replay is sound "
            "and complete on the guarded initialized checkpoint domain.",
            ["Fixed named machine, base49, full tape/history, initial head0 and literal absolute seam.",
             "Separately constant rational two tails with complete cell encodings; retain terminal control guards.",
             "Validate raw string size, exact rational types and positive capped integer budgets before invoking the mathematical function.",
             "Saved limits:8192 rational bits,1024 prefix cells,256 work steps,140000 microsteps.",
             "A resource stop means unknown, never unreachable."],
            "Arbitrary machines/tails, native all-box chain routing, prescribed forcing/PDE sensing and full compiler transition faithfulness remain open.",
            [H + "initialized-reachability-receipt-v2.json", RH + "independent-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Written fixed-domain soundness/completeness with257 fixtures and4556 endpoint squares; independent longer-prefix replay, not universal machine decidability.",
            ["Four forged seam-valid histories are rejected by initialized complete replay.", "Malformed or oversized representations are outside the admitted receiver."],
            section="4",
            related=["376-object-retained-transition", "dispatch-recorder-native-compiler-adapter", "recorder-simultaneous-routing"]),
        scientist(
            "mixed32-global-modular-optima", "Thirty-two actual mixed multistar global modular optima",
            "higher", H + "advisory-proof-v1.md", "work2-original-nonuniform-radius",
            "Thirty-two changed mixed/multistar inputs have exact primal/dual "
            "global modular certificates on the original324/486/85 receiver. "
            "Five signed subset-cut hostiles demonstrate that restricted "
            "{-1,0,1} cut probes miss primitive closed-cycle dual optima.",
            ["Literal retained original boundary coefficients and all85 periods.",
             "Saved32 inputs only; full arbitrary mixed family is not exhausted.",
             "Primitive integral closed duals, exact rational centered primal and objective equality.",
             "Restricted subset-cut failure is scoped to the stated probe family."],
            "Whole mixed/global84 phase optimum, general circuit classification, all-degree extension and native polynomial relift remain pending.",
            [H + "mixed-multistar-receipt-v1.json", RH + "independent-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Exact original-receiver primal/dual certificates independently checked; finite fixture family only.",
            ["Roots(0,1,2) yield subset bound1/38 versus optimum2/19.", "Numerical solver agreement cannot replace closed integral dual certificates."],
            section="5",
            related=["ordered-circuit-work2-relift"]),
        scientist(
            "dense84-exact-upper-gap-witnesses", "Three dense all84 offset-window witnesses with exact remaining gaps",
            "higher", H + "advisory-proof-v1.md", "work2-original-nonuniform-radius",
            "Three saved dense all84 proposals reconstruct exact g,h,J "
            "equations and upper witnesses11/152,37/494,11/152. Retained "
            "lower bounds5/456,1/494,1/19 leave gaps7/114,18/247,3/152.",
            ["Three literal saved inputs, all84 offsets, original324 equations and85 periods.",
             "Chosen offset windows4,9,11; bounded numerical MILP optimum reports remain proposals.",
             "Exact reconstructed branches prove upper witnesses, not exhaustive global optimality.",
             "Lower and upper bounds must be reported together with their nonzero gaps."],
            "An exact exhaustive window/network argument or a matching global dual certificate is required; whole all84 optimum stays open.",
            [H + "global84-window-receipt-v1.json", RH + "independent-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Exact upper-branch and period witnesses; global numerical optimality explicitly remains candidate authority.",
            ["The solver's optimal status is not an exact global theorem.", "None of the three saved exact lower bounds matches its upper witness."],
            section="5"),
        scientist(
            "inverse-enriched-xpowerx-polynomial-fibre", "Complete inverse-enriched x-to-the-x polynomial fibre and differential field",
            "higher", H + "advisory-proof-v1.md", "hsi-polynomial-fibre-fold",
            "For X=x,L=log x,A=x^x,W=W0(log x),I=exp W on x>1, the "
            "complete polynomial kernel is(L-WI), with faithful R[X,W,I,A]. "
            "Nested-growth proof and exact derivatives give the admitted "
            "rational differential field and actual inverse branch laws.",
            ["Real x>1, positive principal Lambert W0 and retained atom signature.",
             "Generic rational denominators need their own nonvanishing guards.",
             "All-degree polynomial kernel is distinct from arbitrary composition/primitive closure.",
             "Inverse laws A(I)=x,I(A)=x hold on the declared branch x>=1.",
             "Admitting primitives/inverses changes the old log/exp nongenerator invariant."],
            "Generic EML generator classification, HSI-only unital derivability, larger primitive/composition signatures and complex branch transport remain open.",
            [H + "enriched-inverse-fibre-receipt-v1.json", RH + "operation-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Independently reconstructed all-degree nested-growth proof and changed differential-ideal controls.",
            ["An old atom-signature invariant need not survive primitive/inverse enrichment.", "Real principal-branch identities do not yield branch-free complex identities."],
            section="6",
            related=["eml-generator-laws", "eml-generator-completeness-invariant"]),
        scientist(
            "supplied-smooth-effective-operations-undecidable-equality", "Effective supplied smooth operations with undecidable germ equality",
            "higher", H + "advisory-proof-v1.md", "eml-generator-completeness-invariant",
            "Supplied computable smooth germ representations support effective "
            "operations using derivative moduli and inverse lower bounds. A "
            "uniformly computable flat diffeomorphism family reduces equality "
            "with identity to nonhalting, excluding a generic equality decider.",
            ["Full computable C-infinity local germ representation with derivative moduli.",
             "Inverse effectivity requires a supplied positive derivative lower bound.",
             "Dense values alone do not supply the representation or inverse algorithm.",
             "Halting family is local near|x|<1/4 and keeps f'>1/2.",
             "This obstruction does not decide equality in the original finite EML syntax; unequal germs remain semidecidable."],
            "Finite original EML normalization/generator classification and a complete admitted-operation syntax remain separate open parents.",
            [H + "enriched-inverse-fibre-receipt-v1.json", RH + "operation-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Independently reconstructed uniform computability/effectivity argument and halting reduction; no smooth equality native port.",
            ["All Taylor coefficients can agree while local functions differ.", "A finite rational checkpoint equality decision is not a generic smooth germ equality decision."],
            section="7",
            related=["hsi-polynomial-fibre-fold", "eml-generator-laws"]),
        scientist(
            "weighted-PDE-adjoint-source-hostile", "Fresh weighted PDE source norm and adjoint-compatibility hostile",
            "higher", H + "advisory-proof-v1.md", "recorder-native-chain-forcing-observer",
            "The fresh source's printed norm index set is empty at its literal "
            "indices. For L=partial_x^2+sin(x)partial_x on the circle, the actual "
            "adjoint stationary density is exp(-cos x); an ordinary-mean-zero "
            "cosine pulse leaves a nonzero stationary projection, obstructing the unguarded decay transfer.",
            ["Exact pinned source premise and literal printed indices before any repair.",
             "Circle drift receiver, adjoint density and weighted compatibility, not ordinary mean alone.",
             "This hostile is separate from the actual incompressible solenoidal constructed-force identity.",
             "Repair the norm and stationary-projection premise before using a prescribed-force inverse theorem."],
            "Corrected source norm, adjoint-compatible inverse and an actual prescribed-force native recorder/chain/PDE adapter remain pending.",
            [H + "source-read-supplement-v1.json", H + "enriched-inverse-fibre-receipt-v1.json", RH + "operation-controls-receipt-v1.json", RH + "advisory-packet-v2.json"],
            "Source-verified premise defect and independently reconstructed exact adjoint equation/projection counterexample.",
            ["Ordinary mean-zero forcing does not kill the weighted stationary projection.", "A source counterexample cannot be declared a counterexample to a different incompressible receiver."],
            section="8",
            related=["376-rdic-smooth-core"]),
    ]


def question_context(science):
    scope = read(SCOPE)
    rows = []
    attempts = {}
    collections = [
        ("geometry", G + "full-coverage-applications-v2.json", "parents"),
        ("clock", C + "full-coverage-v1.json", "parents"),
        ("higher", H + "parent-attempts-v1.json", "records"),
    ]
    for owner, path, key in collections:
        for i, row in enumerate(read(path)[key]):
            parent = row.get("parent", row.get("commitment_id"))
            assert parent not in attempts
            attempts[parent] = (owner, ref(path, f"/{key}/{i}"))
    root_path = O + "root-receiver-applications-v1.json"
    root_parents = read(root_path)["parents"]
    if isinstance(root_parents, dict):
        for parent in root_parents:
            assert parent not in attempts
            attempts[parent] = ("root", ref(root_path, "/parents/" + parent))
    else:
        for i, row in enumerate(root_parents):
            parent = row.get("parent", row.get("commitment_id"))
            assert parent not in attempts
            attempts[parent] = ("root", ref(root_path, f"/parents/{i}"))
    assert len(attempts) == 63
    for i, q in enumerate(scope["questions"]):
        cid = q["commitment_id"]
        owner, attempt = attempts[cid]
        related = [s["slug"] for s in science if cid in s["original_question_ids"]]
        rows.append({
            "commitment_id": cid, "question": q["question"],
            "completion_test": q["completion_test"],
            "original_registered_next_action_ref": ref(SCOPE, f"/questions/{i}/original_registered_next_action"),
            "full_opening_record": ref(SCOPE, f"/questions/{i}"),
            "full_assignment_parent": ref(ASSIGNMENT, "/parents/" + cid),
            "entire_retained_guards_ref": ref(SCOPE, f"/questions/{i}/retained_guards"),
            "entire_remaining_question_ref": ref(SCOPE, f"/questions/{i}/remaining_full_question"),
            "exact_missing_operand_ref": ref(SCOPE, f"/questions/{i}/exact_missing_operand"),
            "source_ids_ref": ref(SCOPE, f"/questions/{i}/source_ids"),
            "watch_inputs_ref": ref(SCOPE, f"/questions/{i}/watch_inputs"),
            "watch_lines_ref": ref(SCOPE, f"/questions/{i}/watch_lines"),
            "owner": owner, "final_owner_attempt_ref": attempt,
            "related_scientific_proposal_slugs": related,
            "local_result_closes_parent": False, "proposed_parent_status": "partial",
            "authority": "Advisory continuity inventory; original full context referenced without duplication; root full-question adjudication pending",
            "automatic_promotions": 0,
        })
    return {"schema": "Theory367QuestionContextPublicationProposal-v1",
            "automatic_promotions": 0, "authoritative": False,
            "requires_root_adoption": True, "complete_contexts": True,
            "context_representation": "Pinned complete original/assignment and final-owner records, not compressed replacement histories",
            "scope": pin(SCOPE), "assignment": pin(ASSIGNMENT), "rows": rows}


def coord(slug, carrier, coefficient, kind, scope, proof, values, axes, evidence=()):
    return {"slug": slug, "carrier": carrier, "coefficient": coefficient,
            "kind": kind, "scope": scope, "proof": proof, "values": values,
            "axes": [{"name": n, "labels": labels} for n, labels in axes],
            "evidence": [pin(p) for p in evidence],
            "automatic_promotions": 0, "authoritative": False,
            "requires_root_adoption": True,
            "semantic_executable": False}


def coordinates():
    m = read(O + "native-Milnor-marked-flags-receipt-v1.json")
    polynomial_rows = m["marked_extra_cohomology_generators"]
    quant = read(C + "quantile-receipt-v1.json")["rows"]
    dvr = read(G + "weighted-DVR-refinement-receipt-v2.json")["weighted_arc_controls"]
    return [
        coord("Hermitian-three-half-cosets", "ActualHermitianCubicNumericalCycles", "Z", "Three actual parity-defect pairs", "Numerical lattice only; actual three discriminant cosets, no CH-generation", G + "cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md", [[22,7],[12,5],[14,5]], [("coset",["half1","half2","half3"]),("degree",["square-numerator","h2-pairing-numerator"])], [RG + "independent-Sage-receipt-v1.json"]),
        coord("Hermitian-plane-lattice", "ActualHermitianPlaneGramLattice", "Z", "Plane count, rank, determinant and index", "Actual891 plane rational span with full numerical saturation; not full CH", G + "cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md", [891,23,4,1], [("invariant",["planes","rank","determinant","numerical-index"])], [G + "cycle-parity-exact-receipt-v1.json"]),
        coord("weighted-CM7-word-chart-counts", "ActualWeightedNodeGlobalBlowups", "Z", "Retained weight and exact global word chart counts", "Global triple-base models before positive-DVR subsequent resolution", G + "weighted-CM7-toric-choice-and-nearby-proof-v1.md", [1,2,3,60,360,300], [("count",["weight-t1","weight-t2","weight-t3","words","charts","overlaps"])], [G + "weighted-toric-exact-receipt-v1.json"]),
        coord("genus2-closure-codimensions", "ActualUnmarkedRigidifiedFineJacobian", "Z", "Actual target and producer dimensions/codimensions", "Complex rational Chow, chi=-1 fine chamber; counts are maps, not nonzero or independent class ranks", G + "genus2-three-boundary-cycle-maps-v1.md", [[5,3,2],[5,3,2],[5,3,2],[5,2,3]], [("producer",["separating-graph1","separating-graph2","non-locally-free","isogeny-graph"]),("dimension",["target","closure","codimension"])], [G + "genus2-cycle-check-receipt-v1.json"]),
        coord("literal329-triangular-bound", "LiteralPinnedCubic329TriangularGraph", "Z", "Exact obstruction and bounded larger-search parameters", "Six-parameter unit certificate over characteristic zero; full nine-parameter run inconclusive, other19 charts untouched", G + "literal329-sixparameter-plane-obstruction-v1.md", [6,10,1,9,120,19], [("parameter",["triangular-parameters","coefficients","unit-ideal","full-chart-parameters","full-chart-budget-seconds","other-charts"])], [G + "triangular329-unit-certificate-v2.json",G + "fullchart329-budget-stop-v3.json"]),
        coord("moment-marked-lost-and-span", "ActualX3ToS1TimesS2MarkedCupReceiver", "Z", "Lost ranks and actual48 producer span ranks", "Actual integral cells/cups; ordinary target maps lose80; no native C4 or Floer inference", O + "moment-poly-full-proof-v1.md", [[3,5,83],[4,6,4]], [("observer",["lost-rank","producer-family-span"]),("degree",["H1","H2","H3"])], [O + "moment-poly-exact-controls-v1.json"]),
        coord("integral-unit-sign-Smith", "ActualIntegralUnitSignCubicalIncidence", "Z", "Actual nonzero Smith-factor counts", "Changed unit sign, separate from nonunit integral wrap2", O + "sign-field-derived-comparison-proof-v1.md", [[80,1],[240,3],[240,3],[80,1]], [("coboundary",["d0","d1","d2","d3"]),("factor",["ones","twos"])], [O + "integral-sign-exact-receipt-v1.json"]),
        coord("unit-sign-derived-field-truncation", "ActualUnitSignThreeSkeletonDerivedCoefficients", "Z", "Derived field cohomology dimensions", "Rows are field-specific derived dimensions, not ordinary tensor of cohomology", O + "sign-field-derived-comparison-proof-v1.md", [[1,4,6,84],[0,0,0,81]], [("coefficient",["F2-derived","F3-derived"]),("degree",["H0","H1","H2","H3"])], [O + "integral-sign-exact-receipt-v1.json"]),
        coord("central-derived-augmentation-nonformality", "ActualHeisenbergCentralLaurentDerivedAugmentation", "Z", "Actual versus hypothetical split augmentation ranks", "Laurent derived comparison, not a general groupoid obstruction", H + "advisory-proof-v1.md", [[1,2,2,1],[1,3,3,1]], [("receiver",["actual-derived","hypothetical-split"]),("degree",["H0","H1","H2","H3"])], [H + "central-coherence-receipt-v1.json"]),
        coord("full95-Milnor-source-grading", "ActualIntegralX3CohomologyToTruncatedMilnorF2Field", "Z", "Full source grading and retained root/flags", "Integral graded ring; target degrees>=4 quotient is compulsory; no Chow or continuous-map Frobenius naturality", O + "native-Milnor-full-integral-adapter-proof-v1.md", [1,4,6,84,95,80,79], [("mark",["H0","H1","H2","H3","total-rank","extra-top-flags","omitted-root"])], [O + "native-Milnor-marked-flags-receipt-v1.json",RG + "Milnor-independent-receipt-v2.json"]),
        coord("full80-Milnor-literal-polynomial-bits", "ActualRetainedIrreduciblePrimeFlags", "Z", "Literal binary coefficient encodings of all80 marked primes", "Each bit encoding belongs to its actual beta_v label; degree>=2, constant1, actual irreducibility and residue fields retained in the pinned receipt", O + "native-Milnor-full-integral-adapter-proof-v1.md", [r["polynomial_bits"] for r in polynomial_rows], [("marked-beta",[str(r["cohomology_label"][1]) for r in polynomial_rows])], [O + "native-Milnor-marked-flags-receipt-v1.json",RG + "Milnor-independent-receipt-v2.json"]),
        coord("projective-P1-finite-Nygaard-lengths", "ActualProjectiveRaynaudWittSectors", "Z", "Example W(k)-lengths at r=3,s=2", "Actual W(k)-lengths for P1 sectors, not finite Zp cardinalities unless a separate finite residue specialization is supplied", O + "projective-higher-Nygaard-naturality-refinement-v2.md", [6,4], [("sector",["i0-degree0","i1-degree2"])], [O + "projective-Nygaard-exact-receipt-v1.json"]),
        coord("initialized-checkpoint-fixed-domain", "LiteralBase49InitializedReadyCheckpoints", "Z", "Literal machine and saved exact-check counts", "Fixed initialized machine; malformed/budget-stopped inputs do not decide unreachable", H + "advisory-proof-v1.md", [16,8,49,257,4556], [("count",["symbols","controls","base","saved-inputs","endpoint-squares"])], [H + "initialized-reachability-receipt-v2.json"]),
        coord("initialized-checkpoint-resource-guards", "LiteralBase49BudgetedRepresentation", "Z", "Saved representation and execution caps", "Positive capped integral resources; a stop is unknown and these caps are not universal mathematical limits", H + "advisory-proof-v1.md", [8192,1024,256,140000], [("budget",["rational-bits","prefix-cells","work-steps","microsteps"])], [H + "initialized-reachability-receipt-v2.json"]),
        coord("dense84-upper-lower-open-gaps", "ActualOriginalAll84DenseOffsetWindowFixtures", "Q", "Exact saved upper witnesses, lower bounds and unresolved gaps", "Saved windows only; numerical global optimum reports are not exact certificates", H + "advisory-proof-v1.md", [["11/152","5/456","7/114"],["37/494","1/494","18/247"],["11/152","1/19","3/152"]], [("fixture",["offset4","offset9","offset11"]),("bound",["upper","lower","gap"])], [H + "global84-window-receipt-v1.json"]),
        coord("clock-r1over27-normal-order", "ActualAnchoredAndExplicitUniformSquarePhaseStates", "Q", "Saved rational order constants", "Original weighted r=1/27; anchored and changed uniform producers distinct; Gaussian wedge distinct from Gamma event", C + "Fermat-quantile-phase-state-proof-v1.md", ["17642405/1506848","17642405/4520544","88212025/6027392"], [("producer",["anchored","changed-uniform","anchored-Gaussian-wedge"])], [C + "exact-port-receipt-v1.json"]),
        coord("clock-r1over27-weighted-spectral-bounds", "ActualFullMetricWeightedInvariantTrial", "Q", "Saved lower/trial-upper/flat-comparison values", "Full inverse tensor and weighted centering; no eigenpair or entropy optimum", C + "fullmetric-spectrum-force-controls-proof-v1.md", ["663552/74305","6396198912/711470375",9], [("bound",["lower","trial-upper","flat-comparison"])], [C + "exact-port-receipt-v1.json"]),
        coord("actual-clock-finite-quantile-brackets", "ActualOriginalGammaGEMQuantile", "Q", "Saved finite outward-certified rational brackets", "Each row retains its actual u and q via label; finite brackets do not create a sampler or arbitrary-accuracy theorem", C + "Fermat-quantile-phase-state-proof-v1.md", [[r["q"],r["lower"],r["upper"]] for r in quant], [("u-q",["u="+r["u"]+",q="+r["q"] for r in quant]),("parameter",["q","lower","upper"])], [C + "quantile-receipt-v1.json"]),
    ]


def links():
    rows = [
        ("cubic4-all-cycle-RR-parity", "Hermitian-full-numerical-saturation", "All-cycle parity rejects each of the three actual half-lattice cosets; rational span remains a separate necessary foundation.", "written-proof-dependency"),
        ("weighted-CM7-60-global-models", "weighted-positive-DVR-full-nearby", "Positive DVR base change changes local thickness and requires subsequent proper resolution before the full nearby formula.", "guarded-geometric-refinement"),
        ("marked-moment-lost-fibres-oriented-span", "all-ordinary-moment-maps-lose80", "Actual marked cups and top duals support the universal ordinary-target loss proof beyond the48 producer family.", "written-receiver-dependency"),
        ("all-ordinary-moment-maps-lose80", "full95-integral-truncated-Milnor-adapter", "A changed enriched field-symbol target preserves all80 marks that every ordinary S1 times S2 target loses; no target equivalence or native cochain map is claimed.", "changed-receiver-construction"),
        ("Milnor-graded-Frobenius-crystalline-contrast", "full95-integral-truncated-Milnor-adapter", "Integral Milnor degree gives scalar2^d on the actual field target; degree-three scaling of beta_v remains formal and is not actual torus-doubling naturality.", "guarded-grading-crosslink"),
        ("Milnor-graded-Frobenius-crystalline-contrast", "projective-all-finite-higher-Nygaard", "Actual P1 geometric degree and finite torsion cones contrast with Milnor grading; twists and kernel/cokernel prohibit an automatic native cast.", "distinct-receiver-comparison"),
        ("integral-unit-sign-derived-Tor", "central-torus-index2-span", "Degree-two pull/transfer and central cocharacter index provide compatible finite-index features under explicit coefficient and characteristic guards, without integral division by two.", "guarded-feature-comparison"),
        ("central-Laurent-derived-nonformality", "integral-unit-sign-derived-Tor", "Both require genuine derived base change rather than ordinary homology or tensor; they are distinct complexes with distinct coefficients.", "orthogonal-derived-method-crosslink"),
        ("general5-pole-phase-kernel-chain", "actual-ambient7-shuffle-filler", "The actual integral five-chain is a factor of the retained full-map seven-chain shuffle formula.", "written-chain-construction-dependency"),
        ("mixed32-global-modular-optima", "dense84-exact-upper-gap-witnesses", "Exact primitive dual certificates in selected mixed families supply a method to attack, but do not close, the dense all84 certificate gaps.", "bounded-successor-method"),
        ("all-u-original-signed-cut", "first-left-Mellin-continuation", "Explicit high-rate asymptotics and a subtracted remainder extend the original transform on its marked branch.", "analytic-proof-dependency"),
        ("original-Psi-removable-tail-evaluator", "Gamma-event-mass-order", "The unchanged Psi defines the positive event mass A used in the order bound; event mass does not supply a pointwise floor.", "guarded-normalization-dependency"),
        ("all-u-original-signed-cut", "selected-TV-compact-Stein", "Original density/CDF/tails supply the exact conditional-TV envelope and compact-interior score identity.", "analytic-probability-dependency"),
        ("Fermat-rank1-quantile-common-selection", "anchored-phase-order-UCP-reference", "The actual quantile and common Jacobian selection feed the retained phase-state construction; rank-one pushforward does not transport the full heat tensor.", "guarded-object-construction"),
        ("anchored-phase-order-UCP-reference", "Gamma-event-mass-order", "Keep the original anchored factor3 and all81 coefficients when applying actual Gamma-event selection.", "conditional-state-refinement"),
        ("weighted-invariant-trial-ceiling", "cosine-nonlumpability-shared-clock", "The same full inverse tensor supports a spectral trial ceiling and rejects the proposed scalar autonomous heat quotient.", "shared-receiver-independent-consequences"),
        ("cosine-nonlumpability-shared-clock", "Gamma-event-mass-order", "Actual shared cube law remains correlated; an independently supplied heat clock would be a changed producer, even when event normalization is certified.", "hostile-independence-guard"),
        ("constructed-force-work-coercivity", "weighted-PDE-adjoint-source-hostile", "Constructed incompressible flow and weighted prescribed-force inverse are different receivers; retain force work and adjoint compatibility before any proposed transport.", "distinct-receiver-source-guard"),
        ("inverse-enriched-xpowerx-polynomial-fibre", "supplied-smooth-effective-operations-undecidable-equality", "A concrete finite enriched polynomial fibre is decidable by its relation, while general supplied smooth-germ equality remains undecidable; changed signatures must remain explicit.", "typed-domain-contrast"),
        ("initialized-base49-reachability", "supplied-smooth-effective-operations-undecidable-equality", "Exact finite initialized checkpoint decisions and generic smooth equality have different inputs and success criteria; neither automatically casts to the other.", "effectivity-boundary-comparison"),
        ("weighted-positive-DVR-full-nearby", "full95-integral-truncated-Milnor-adapter", "Both retain explicit global marks and valuation data, but CM7 nearby geometry does not identify its cycles with the Milnor beta_v flags.", "orthogonal-retained-choice-crosslink"),
    ]
    return [{"source": s, "target": t, "meaning": m, "authority_kind": a,
             "adjudicated_by": None, "requires_root_adoption": True,
             "semantic_executable": False, "automatic_promotions": 0}
            for s,t,m,a in rows]


def recovery_groups(science):
    families = [
        ("Original-clock signed cut, removable Psi and first continued Mellin strip", [0,1,2]),
        ("Selected-clock TV envelope and compact Stein domain", [3]),
        ("Actual Fermat quantile, full Jacobian and common selection", [4]),
        ("Anchored square-phase state, order and explicit UCP reference", [5]),
        ("Actual Gamma-event mass and anchored order", [6]),
        ("Full-metric weighted invariant spectral trial", [7]),
        ("Cosine nonlumpability, shared clock and multiplication hostiles", [8]),
        ("Constructed fluid work balance and coercivity guards", [9]),
        ("All-cycle cubic parity and actual Hermitian numerical saturation", [10,11]),
        ("Weighted CM7 global proper word models", [12]),
        ("Positive-DVR subsequent resolution and full nearby motive", [13]),
        ("Actual genus-two proper CH2 closure maps and codimension guards", [14]),
        ("Literal cubic329 triangular unit obstruction and bounded full-chart debt", [15]),
        ("Marked moment chain/cups, all91 splittings, oriented span and universal80 loss", [16,17]),
        ("Integral unit sign, derived Tor and central torus index2 span", [18,19]),
        ("Full95 truncated Milnor adapter and actual graded Frobenius contrast", [20,22]),
        ("Actual projective higher Nygaard sectors and semilinear wall crossings", [21]),
        ("General-five full pole/phase kernel and integral cone", [23]),
        ("Actual ambient-seven complete-map shuffle transport", [24]),
        ("Central Laurent retract, derived nonformality and ordinary commutator loss", [25]),
        ("Initialized base49 exact complete-history reachability", [26]),
        ("Mixed exact modular optima and dense all84 open certificate gaps", [27,28]),
        ("Inverse-enriched x-to-the-x all-degree polynomial fibre", [29]),
        ("Supplied computable smooth operations and equality undecidability", [30]),
        ("Fresh weighted PDE premise and adjoint compatibility hostile", [31]),
    ]
    works=[]
    for number,(title,indices) in enumerate(families,FIRST_WORK):
        rows=[science[i] for i in indices]
        works.append({"proposed_work_number":number,"title":title,
                      "proof":rows[0]["proof"],
                      "component_slugs":[r["slug"] for r in rows],
                      "proof_paths":list(dict.fromkeys(r["proof"] for r in rows)),
                      "additional_evidence_paths":list(dict.fromkeys(p["path"] for r in rows for p in r["evidence"])),
                      "remaining_debts":[r["debt"] for r in rows],
                      "recoverable_family_not_independent_training_examples":True,
                      "no_work_record_written":True,"requires_root_adoption":True,
                      "automatic_promotions":0})
    assert sorted(s for w in works for s in w["component_slugs"])==sorted(r["slug"] for r in science)
    return works


def schemas_and_contracts(science):
    schemas=[]; contracts=[]
    for i,c in enumerate(science,1):
        name="Theory367Written"+"".join(x[:1].upper()+x[1:] for x in c["slug"].split("-"))
        inputs=["LiteralMarkedReceiver367_"+str(i),"RetainedGuards367_"+str(i)]
        output="ScopedWrittenResult367_"+str(i)
        schemas.append({"name":name,"inputs":inputs,"output":output,
                        "guards":c["metadata"]["guards"],"proof":c["proof"],
                        "executor":None,"component_slug":c["slug"],
                        "semantic_executable":False,"requires_root_adoption":True,
                        "automatic_promotions":0})
        contracts.append({
            "id":"mechanism-t367-"+c["slug"],"name":"t367-"+c["slug"],
            "input_sort":inputs,"output_sort":output,
            "operation":c["result"],"guards":c["metadata"]["guards"],
            "written_proof_witness":pin(c["proof"]),
            "root_written_proof":None,"adjudicated_by":None,
            "authority":"Advisory written contract; root receiver-local adoption pending",
            "authority_witness":c["metadata"]["authority_witness"],
            "semantic_executable":False,"native_input_inferred":False,
            "falsifier":c["hostile_controls"],"remaining_debt":c["debt"],
            "text":c["title"]+". "+c["result"]+" Guards: "+" ".join(c["metadata"]["guards"])+" Remaining: "+c["debt"],
            "automatic_promotions":0,"requires_root_adoption":True,
        })
    return schemas,contracts


def shape(value):
    if not isinstance(value,list):return []
    if not value:return [0]
    tails=[shape(v) for v in value]
    assert all(t==tails[0] for t in tails),"ragged coordinate"
    return [len(value),*tails[0]]


def main():
    science=components()
    assert len(science)==32
    science_pin=write("scientific-components-proposal-v1.json", {
        "schema":"Theory367ScientificComponentsPublicationProposal-v1",
        "authoritative":False,"requires_root_adoption":True,
        "automatic_promotions":0,"count":32,"components":science,
        "root_main_integration_witness":pin("theory367-main-integration.md"),
        "native_tests_run_by_this_helper":0,
    })
    contexts=question_context(science)
    context_pin=write("question-context-proposal-v1.json",contexts)
    question_rows=[]
    for i,c in enumerate(contexts["rows"]):
        question_rows.append({
            "slug":"question-"+c["commitment_id"],"parent_slug":"question-"+c["commitment_id"],
            "title":c["question"],"proof":c["final_owner_attempt_ref"]["manifest"]["path"],
            "relation_kind":"proposed-full-original-question-continuity",
            "debt":"The complete original question and its remaining operand stay pending in the pinned context and final owner pass; local results do not close the full parent.",
            "adjudicated_by":None,"requires_root_adoption":True,"authoritative":False,"automatic_promotions":0,
            "metadata":{
                "authority":"Advisory complete-context continuity proposal; root full-question adjudication pending",
                "commitment_id":c["commitment_id"],"question_context":context_pin,
                "question_context_pointer":f"/rows/{i}",
                "full_original_question_ref":c["full_opening_record"],
                "full_current_remaining_operand_ref":c["final_owner_attempt_ref"],
                "semantic_executable":False,"status":"partial",
                "complete_original_context_preserved":True,
                "local_result_does_not_close_original_parent":True,
                "guards":["Keep the entire pinned original question, completion test, current assignment/facets and final owner attempt.","No source-scoped or local result closes the broader parent automatically."]},
        })
    schemas,contracts=schemas_and_contracts(science)
    contract_doc={"schema":"Theory367MechanismContractsPublicationProposal-v1",
                  "automatic_promotions":0,"adjudicated_by":None,"authoritative":False,
                  "requires_root_adoption":True,
                  "authority_boundary":"Written-only advisory contracts; no executor, native input inference or automatic promotion; root must bind the actual reviewed proof and receiver.",
                  "contracts":contracts}
    contract_pin=write("mechanism-contracts-proposal-v1.json",contract_doc)
    coords=coordinates(); crosslinks=links(); works=recovery_groups(science)
    slugs={c["slug"] for c in science+question_rows}
    assert len(slugs)==95
    for c in science:
        assert c["parent_slug"] in slugs
        for parent in c["original_question_ids"]:
            assert "question-"+parent in slugs
            c.setdefault("metadata",{})["full_original_question_contexts"]=[
                {"path":context_pin["path"],"json_pointer":f"/rows/{i}","manifest":context_pin}
                for i,row in enumerate(contexts["rows"]) if row["commitment_id"] in c["original_question_ids"]
            ]
    for link in crosslinks:assert link["source"] in slugs and link["target"] in slugs
    for c in coords:
        dims=shape(c["values"]);assert dims==[len(a["labels"]) for a in c["axes"]]
        c["shape"]=dims
        c["value_digest"]=sha(canonical(c["values"]))
    inventory={
        "schema":"Theory367AdvisoryPublicationInventory-v1",
        "authority":"Engineering serialization aid; no authority promotion",
        "authoritative":False,"requires_root_adoption":True,"automatic_promotions":0,
        "title":"Actual retained receivers, full95 Milnor adapter and guarded higher/clock/geometric discoveries",
        "first_work":FIRST_WORK,"next_after_proposed_works":FIRST_WORK+len(works),
        "counts":{"scientific_components":len(science),"original_question_components":len(question_rows),"total_components":len(slugs),"written_schemas":len(schemas),"written_mechanism_contracts":len(contracts),"coordinates":len(coords),"crosslinks":len(crosslinks),"recovery_work_groups":len(works)},
        "schema_compatibility":{
            "publication_spec_reference":pin("theory366-publication-spec.json"),
            "publisher_reference":pin("campaign-code/theory366/root/publish.py"),
            "question_context_reference":pin("theory366-question-context-v1.json"),
            "mechanism_contract_reference":pin("theory366-mechanism-contracts-v1.json"),
            "adoption_changes_required":["Root must manually adjudicate every component and set adjudicated_by=root only after review.","Root must bind main_review to the actual pinned Theory367 integration and adapt the n=366 serializer to n=367.","Written schemas keep executor=null. Runtime-prep ports, if adopted separately, need their own typed operational contracts; do not infer them from written schemas.","Root must preserve question-context and final owner references in serialized nodes/residuals, rather than use this short debt label as the full debt.","Coordinates are guarded evidence views, not new producer theorems or independent training families."],
        },
        "scope_pins":[pin(SCOPE),pin(ASSIGNMENT),pin(RG+"advisory-packet-v2.json"),pin(RH+"advisory-packet-v2.json")],
        "context":context_pin,"mechanism_contracts":contract_pin,
        "components":science+question_rows,"schemas":schemas,"coordinates":coords,
        "links":crosslinks,"coherences":[],"works":works,
        "excluded_automatic_casts":["Written proof to native port","Arithmetic Fp port to actual complete-algebraically-closed-C geometry","Numerical lattice to Chow/Hodge target","Full95 Milnor symbols to80 independent Chow classes","Degree-three scalar8 to actual torus-doubling on beta_v","Conditional quantum square to computed Floer theory","Bounded full9 cubic search to all-plane obstruction","Numerical MILP status to global84 exact optimum","Unit sign to unchanged integral nonunit wrap2","Generic smooth equality impossibility to finite EML equality impossibility"],
        "validation_boundary":"This builder validates only inventory cardinality, references, serialization and coordinate shapes. It does not replay mathematics or run native ports.",
    }
    inv_pin=write("publication-inventory-v1.json",inventory)
    # The 366 serializer will deliberately reject this until root fills its review
    # and per-component adjudication. That rejection is an authority guard.
    fragment={"schema":"Theory367PublicationSpecAdvisoryFragment-v1",
              "automatic_promotions":0,"title":inventory["title"],"first_work":FIRST_WORK,
              "main_review":None,"active_search":None,
              "guards":["ADVISORY ONLY: main_review and root adjudication have not been supplied.","All written schemas are nonexecutable.","Keep original63 questions and full residual references."],
              "components":inventory["components"],"schemas":schemas,"coordinates":coords,
              "links":crosslinks,"coherences":[],"works":works,
              "advisory_inventory":inv_pin,"requires_root_adoption":True}
    fragment_pin=write("publication-spec-fragment-v1.json",fragment)
    paths=sorted({p["path"] for c in science for p in c["evidence"]}|
                 {c["proof"] for c in question_rows}|
                 {SCOPE,ASSIGNMENT,"theory366-publication-spec.json","campaign-code/theory366/root/publish.py","theory366-question-context-v1.json","theory366-mechanism-contracts-v1.json"})
    receipt={"schema":"Theory367AdvisoryPublicationInventoryShapeReceipt-v1",
             "status":"PASS","authority":"Engineering reference/shape verification only",
             "automatic_promotions":0,"authoritative":False,
             "native_tests_run_by_this_helper":0,"mathematical_claims_promoted":0,
             "checks":["32science+63originalquestions=95 unique slugs","All63 owner attempts referenced exactly once with complete original and assignment context","32 written schemas have executor=null","32 written contracts have semantic_executable=false and native_input_inferred=false","All component proof/evidence paths exist and are pinned","Every crosslink endpoint exists","All coordinate shapes match explicit axis labels","25 coherent recovery groups cover every science component once; numbering41841..41865","No atlas/grammar/default/work-record/ledger/commit writes; output directory only"],
             "counts":inventory["counts"],"owner_parent_counts":{g:sum(c["owner"]==g for c in contexts["rows"]) for g in ["geometry","clock","higher","root"]},
             "artifact_pins":[science_pin,context_pin,contract_pin,inv_pin,fragment_pin],
             "builder_pin":pin(str(Path(__file__).resolve().relative_to(REPO))),
             "input_pins":[pin(p) for p in paths],
             "frozen_review_pin":pin(RG+"advisory-packet-v2.json")}
    write("inventory-shape-receipt-v1.json",receipt)
    print(json.dumps({"status":"PASS","counts":inventory["counts"],"first_work":FIRST_WORK,"last_work":FIRST_WORK+len(works)-1,"next_work":FIRST_WORK+len(works),"authority":"advisory engineering aid; no native tests or promotion"},indent=2))


if __name__ == "__main__":
    main()

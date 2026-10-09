"""Preserve every owner reference; apply new mathematics to all201 incidences."""
from pathlib import Path
import importlib.util
import sys
sys.dont_write_bytecode=True
import json,gzip
from hashlib import sha256
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("scope_common",ROOT/"campaign-code/theory367/scope-design/common_v1.py")
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
owner=c.read("campaign-code/theory367/scope-design/geometry-context-v1.json")
atlas=c.read("campaign-code/theory367/scope-design/assignment-view-v1.json")
cache={}

def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
def ref_read(r):
    return c.resolve_ref(atlas["scopes"],r,cache)
def write(name,data):
    with (OWN/name).open("x") as f:
        json.dump(data,f,indent=2,sort_keys=True,ensure_ascii=False);f.write("\n")
    return pin(OWN/name)

RR="cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md"
TORIC="weighted-CM7-toric-choice-and-nearby-proof-v1.md"
GENUS="genus2-three-boundary-cycle-maps-v1.md"
PLANE="literal329-sixparameter-plane-obstruction-v1.md"
GUARD="remaining-operand-guard-receipt-v1.json"
MOMENT="campaign-code/theory367/orthogonal/moment-poly-full-proof-v1.md"
NYGAARD="campaign-code/theory367/orthogonal/projective-higher-Nygaard-proof-v1.md"
SIGN="campaign-code/theory367/orthogonal/sign-field-derived-comparison-proof-v1.md"
HIGHER="campaign-code/theory367/higher-history/advisory-proof-v1.md"

# One actual mathematical argument per unique facet. Parent-specific applications
# below are composed with it; neither layer substitutes a shorter question.
# Tuple: new attempt/argument; result files; fresh exact-primary binding;
# decisive unresolved operand or guarded boundary.
F={
"t361-actual-deck-crossed-carrier-seams":(
 "Test the constructed ordinary moment umkehr span as a changed-carrier adapter: it has actual oriented arrows and primitive response, but no faithful density/form-domain/entropy interface. Therefore its transfer is topology, not the source analytic expectation.",
 [MOMENT],"root orthogonal source manifests; source-selection-v1.json",
 "Actual form-domain/state/expectation comparison on the originally declared carrier remains absent."),
"t361-cm-elliptic-cube-map-resolution":(
 "Try transporting the resolved degree-nine graph through the new weighted CM7 model. The only supplied new arrow lands in C7 (H1 rank6), not in the elliptic-cube source or compact Fermat H3. Degree-nine normalization additionally contains 1/9, forbidden at prime3.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Physical push10x74/pull74x10, all exceptional contributions and prime3/field/marking comparison remain missing."),
"t361-complete-root-pair-graph-products":(
 "The new R_w->C7 arrow pulls back literal order7 graph divisors and compares their six marked loops for every word. It supplies actual same-carrier graph transport, not a cycle realizing a physical integral vector in Fermat GL10/84 or a standing fourfold tensor.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "No R_w/E-product-to-standing-target correspondence or physical native marking was constructed."),
"t361-elliptic-cone-compact-cycle-correspondence":(
 "Attempt a normalization-gluing replacement using the new genus2 kernels. Their Euler -1 sheaves land in dimension5 Jbar2 and define CH2 closures. They are not line-incidence cylinders on the Fermat threefold and have no loop pairing with its index243 quotient.",
 [GENUS,GUARD],"source-selection-addendum-v1.json",
 "All cone positions and integral Fermat cylinder coordinates, plus separate affine seam filling, remain missing."),
"t361-elliptic-cone-cylinder-pairing":(
 "Compare numerical lattice saturation mechanisms: RR proves parity for compact cubic4 CH2 degrees, while cone cylinders are Fermat3 H3 cycles with skew pairing. The latter has neither the dimension nor intersection form of the Hermitian proof; no sum-image saturation transfers.",
 [RR,GUARD],"source-selection-v1.json; source-selection-addendum-v1.json",
 "Named ten/thirty-cone integral matrices, their total Smith image and two-primary index are still required."),
"t361-full-rootcurve-product-family-obstruction":(
 "The sixparameter literal329 plane probe tests a genuinely larger geometric family than the inherited diagonal chart and proves its coefficient ideal unit. This excludes that family over every characteristic0 extension, but provides no Fermat root-family-external cone or physical quotient vector.",
 [PLANE,GUARD],"source-selection-frontier-v1.json",
 "Actual cycle outside the exhausted root family, with marked image and affine correction, remains open."),
"t361-full2540-retained-complement-fibre":(
 "All60 weighted word choices admit actual proper maps to B_tau and C7; normalization of their graph gives proper comparisons. Their common H1 identification does not choose a Fermat complement. The new moment family has all91 integral module choices with a universal nonzero ring defect.",
 [TORIC,MOMENT,GUARD],"source-selection-toric-v1.json; root orthogonal source manifests",
 "Full Fermat/conic ordinary complement and parallel fibres need their actual physical/MHS comparison."),
"t361-integral-compactification-primitive-image":(
 "Regular weighted charts give primitive rank6 CM7 loop comparison and unimodular tree incidence after DVR refinement. A tree has no graph torsion, but this different compactification has no inverse chains for the affine Fermat rank84 boundary extension.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Marked compact singular cycles, inverse chains and all integral boundary weights on the declared Fermat open remain absent."),
"t361-noncritical-auxiliary-polynomial-graph-compiler":(
 "New global coherent ideals I_E+P_k O and their five projective blowups supply literal effective equations and proper maps for the actual weighted CM7 receiver. This is a positive algebraic compiler pilot beyond a local graph. Simpson's nonintegrable horizontal distribution supplies no effective global period ideal.",
 [TORIC],"source-selection-v1.json; source-selection-toric-v1.json",
 "No metric/state/Floer or arbitrary expression-to-equations/native adapter follows from this toric pilot."),
"t361-producer-compact-boundary-defect-extension":(
 "Apply the new explicit order-nine section rejection: every element killed by3 in Z9 has mod3 image0, so a homomorphic section cannot lift the separate boundary generator. Neither compact Hermitian numerical saturation nor genus2 CH2 closures provides its missing physical five directions.",
 [GUARD,RR,GENUS],"source-selection-v1.json; source-selection-addendum-v1.json",
 "The named compact mod3 directions and actual boundary gluing in Z9+Z3^4 remain missing."),
"t361-source-filtered-localization-strictness":(
 "The fresh filtered CM source requires both complementary projectors to preserve filtration. New phi=diag(1,q), F1=span(1,1) exact controls reject a slope projector that preserves phi but not F1. The root supplies all finite projective Nygaard cones and actual chain reductions, a positive geometric finite-cut case.",
 [GUARD,NYGAARD],"source-selection-frontier-v1.json; root orthogonal source manifests",
 "Arbitrary native filtered extension/Rees map and its strictness are not emitted by projective finite-cut or rational semistable comparisons."),
"t361-source-torsion-derived-cone":(
 "Apply the root's actual projective finite-cut functor: W/p^a contributes adjacent kernel and cokernel under multiplication by p^b. New finite geometric source maps preserve the cone; Euler lengths cannot replace those connecting data.",
 [NYGAARD,SIGN],"root orthogonal source manifests",
 "General native finite Nygaard complexes, uniform off-degree bounds and functorial comparison remain guarded outside supplied projective sectors."),
"t361-source-transfer-pairing-index":(
 "RR plus all3 actual Hermitian cosets now decides that exact numerical lattice without transfer or characteristic0 lifting. It cannot cancel a Fermat degree3 image index: the smooth cubic4 symmetric CH2 pairing is a different coefficient/dimension receiver.",
 [RR,GUARD],"source-selection-v1.json; source-selection-addendum-v1.json",
 "Actual Fermat marked transfer/pairing, prime3 saturation and integral deck image remain open."),
"t361-source-two-parameter-conic-family":(
 "The weighted three-base pilot has six dependent factors and honest regular charts; it is not an independent pair of conic valuations. Genus2 two-node kernels construct sheaves rather than native triangulated F_i or T-cone vertex chains. Rees source finite generation is one min-filtration only.",
 [TORIC,GENUS,GUARD],"source-selection-v1.json; source-selection-addendum-v1.json",
 "All full conic field/mark/choice, affine, target and native sort/port operands remain required; no independent valuation claimed."),
"t362-actual-genus4-cm-order-and-parallel-splitting":(
 "Compare actual genus4 CM-order input with the new genus3 primitive C7 graph action and genus2 stack cycles. They are distinct CM/weight/chamber receivers. The two-sided filtered-projector hostile blocks inferring parallel splitting from a common slope/type description.",
 [TORIC,GENUS,GUARD],"source-selection-frontier-v1.json",
 "No full conic field descent, 81-equivariant common resolution, primitive target adapter or physical splitting was produced."),
"t362-conic-integral-two-primary-generation":(
 "New Hermitian parity is specifically a two-primary numerical CH2 obstruction on the smooth char2 fourfold. Conic/root compact Fermat generation remains its inherited input with a skew H3 lattice; the new theorem cannot identify integral deck/native bases on it.",
 [RR,GUARD],"source-selection-v1.json; source-selection-addendum-v1.json",
 "Physical integral coordinates/deck saturation, affine nonsplit extension and other-target maps remain separate."),
"t363-exact-conic-hyperplane-chow-comparison":(
 "The weighted family gives actual Q proper maps and K7-equivariant graph pullbacks. Their divisors live on C7 products; no correspondence identifies them with the actual conic/hyperplane Chow projector. Integral averaging at order81 is explicitly rejected.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Native/integral conic marks, field descent, full retained splitting and literal target maps remain open."),
"t363-kummer-affine-collar-section-charges":(
 "All positive CM7 arcs are resolved with actual thickness n1+2n2+3n3, multiplicity1 covers and every tail/node correction. These Kummer data remove the local toric singularity; they are not Fermat collar charges or triangulated intersection-transport chains.",
 [TORIC,GUARD],"source-selection-toric-v1.json",
 "Actual native84 chain coordinates, T-cone vertex construction and mixed-Hodge/nonsplit Z9 comparison remain missing."),
"t363-physical-root-conic-coprime-generation":(
 "Accept completed compact coprime generation as input; test its proposed extension using the new order81 Reynolds and Z9 controls. Rational full-deck idempotence has denominator81 and no integral same-open MHS inverse; coprime compact generation does not address either control.",
 [GUARD,TORIC],"source-selection-frontier-v1.json; source-selection-toric-v1.json",
 "Integral deck/physical maps and affine boundary extension remain unconstructed; no old compact generation rerun."),
"t364-equivariant-averaged-chow-projector-lift":(
 "The new rational Reynolds control verifies idempotence on an 81-permutation module yet maps a basis element to denominator81. Therefore Q Chow averaging and Q Artin descent cannot be read as integral/native projector lifts. The new toric comparisons retain their actual fields.",
 [GUARD,TORIC],"source-selection-frontier-v1.json; source-selection-toric-v1.json",
 "Actual integral/native/field/MHS comparison of retained conic choices remains absent; quadratic Artin factors retained."),
"t364-equivariant-reynolds-hermite-chow-choice":(
 "Compare full toric word graph correspondences with ordinary retained complements. Proper arrows retain choices; equality of their CM7 H1 maps does not equate conic Hermite sections. The filtered slope projector hostile and denominator81 control reject automatic section transport.",
 [TORIC,GUARD,MOMENT],"source-selection-frontier-v1.json; source-selection-toric-v1.json",
 "Full physical conic field/parallel fibre and 81-equivariant common resolution remain open."),
"t364-exact-fermat-deck-chow-matrix-algebra":(
 "Attempt full integral lift of the rational matrix algebra via averaging. Exact 81-permutation idempotence is rational only, while weighted C7 graph action supplies six actual loops over K7, not physical GL10/74 or deck-saturated integral Fermat matrices.",
 [GUARD,TORIC],"source-selection-frontier-v1.json; source-selection-toric-v1.json",
 "No integral physical deck marking, broader primitive CM field adapter or standing target correspondence."),
"t364-fermat-graph-hodge-tensor-compiler":(
 "A fresh actual329 coefficient substitution excludes the sixparameter plane family by a rational unit identity. C7 graph-divisor pullbacks are actual K7 cycles, but no marked pairing maps them to329/octic/KS. Fresh OG6 KS has dimension6 and its own polarization; source proximity supplies no bridge.",
 [PLANE,TORIC,GUARD],"source-selection-frontier-v1.json",
 "Literal target correspondence and independently certified coefficient decomposition remain missing; exotic class claim absent."),
"t364-fermat-graph-matrix-tensor-cycle-compiler":(
 "New regular maps and graph pulls realize retained C7 products, rather than merely vectors. A rank6 actual loop frame cannot be renamed the physical Fermat10/74 frame; integral/deck/MHS arrows are missing even though rational abstract matrix actions are inherited.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Actual geometric integral source/target marking and conic projector comparison remain absent."),
"t364-joint-intersection-all-S-affine-lift":(
 "New genus2 normalized node-evaluation kernels are literal coherent sheaves with CH2 closure maps. The source Gm toroidal bundle need not globally split. It gives no native Fermat intersection chain, and its loop scalar is not a collar section charge.",
 [GENUS,TORIC,GUARD],"source-selection-addendum-v1.json; source-selection-v1.json",
 "Triangulated F_i/intersectiontransport/native84 and T-cone vertex affine maps remain missing."),
"t364-joint-snc-all-conic-affine-lifts":(
 "New weighted reduced boundary is the coordinate SNC divisor ab*tj*tk=0 and the DVR graph is unimodular. This verifies the local geometric antecedent on CM7, not a filtered chain inverse on the exact affine Fermat open; nonsplit Z9 remains a hostile.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Actual full same-open integral/native/MHS inverse, index3^73 and all retained choices remain open."),
"t365-CM7-triple-Rees-degeneration-question":(
 "Execute all60 weighted words through five global ideals I_E+P_k O. All360 charts are regular; all300 consecutive localized maps commute with z,xi and base parameters. Positive DVR arcs refine thickness n1+2n2+3n3 with multiplicity1 covers and full component/node cancellation.",
 [TORIC],"source-selection-toric-v1.json; source-selection-v1.json",
 "Exact local weighted regular-family operand supplied; independent logCY multi-Rees/native/nonisotrivial broader parent remains pending."),
"t365-closed-periodic-moment-Floer-question":(
 "Root's actual oriented span supplies an ordinary module response and universal ring defect. If the proposed quantum square is q unit with q invertible, sending its generator to a square-zero ordinary class is impossible. This tests the bridge; it does not compute HF or supply quilts.",
 [MOMENT],"root orthogonal source manifests",
 "Actual branes, common potential, Novikov/spin/local systems and regular continuation/quilt maps remain missing."),
"t365-fermat-integral-deck-gluing-question":(
 "New degree9/order81 rational controls fail integral prime3 inverses exactly. The Hermitian lattice theorem is numerical char2 CH2 and cannot be cast as an integral primitive H3 or full-deck physical map on Fermat3.",
 [GUARD,RR],"source-selection-v1.json; source-selection-frontier-v1.json",
 "Physical GL10/74-to10/native84 cycle realization and all full81 integral invariance remain missing."),
"t365-full-deck-common-resolution-question":(
 "All retained weighted words have actual common proper graph-normalization comparisons, with regularity not claimed for an unsubdivided common graph. This positive pilot does not construct the full81 conic common resolution; order81 averaging remains nonintegral.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Actual conic integral/native/field/MHS common resolution and Q Artin comparisons remain open."),
"t365-full-deck-same-affine-SNC-question":(
 "The new local log-semistrable chart certifies a different same-family proper modification. Its pure constant H1 with N=0 cannot repair the affine Fermat rank84 filtered extension or inverse chains; the explicit order-nine section hostile survives.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Actual integral/native/MHS chain map on the exact original affine open remains missing."),
"t365-full-native-twisted-cohomology-question":(
 "Root constructs the genuine integral sign system on actual addresses. Derived F3 change matches wrap2 top81; derived F2 change gives ordinary top84 through Tor. Neither equality of ranks nor the auxiliary fullT4 fourth degree permits an original degree4 cell or coefficient-algebra cast.",
 [SIGN,HIGHER],"root orthogonal source manifests; higher-history source-before-constructor-v1.json",
 "Receiver-preserving group/local-system/building/native adapters and all integral filtration comparisons remain separate."),
"t365-hermitian-discriminant-gluing-question":(
 "Represent arbitrary singular codim2 cycles by perfect rank0,c1=0 K0 classes, derive RR finite differences without lifting, and exclude all3 actual halfcosets. The characteristic2 all-cycle numerical premise is supplied; N=Lambda with det4 on the exact smooth fourfold.",
 [RR],"source-selection-v1.json; source-selection-addendum-v1.json",
 "Local numerical gluing question answered advisory; Chow-generation, crystalline/native and other-target maps not claimed."),
"t365-original-native-coefficient-twist-question":(
 "Root's integral sign character has unit transport -1 and noncanonical top Z81+Z2^3. Mod3 it gives actual wrap2; integral wrap2 transport2 is nonunit. Therefore integral flat-local-system laws cannot be moved to wrap2, and ordinary unital products are not transported by rank matching.",
 [SIGN,HIGHER],"root orthogonal source manifests; higher-history source-before-constructor-v1.json",
 "Actual coefficient/group/local-system/building algebra and native receiver comparison remains missing."),
"t365-primitive-cyclotomic-genus3-question":(
 "The weighted nodal family transports actual primitive C7 loops and K7 graph divisors through every retained word, with full nearby correction. It remains constant genus3. New genus2 stack CH2 cycles cannot replace its genus3 H1, and no standing target correspondence is supplied.",
 [TORIC,GENUS,GUARD],"source-selection-toric-v1.json; source-selection-addendum-v1.json",
 "Broader primitive CM target/field correspondences and literal329/octic/KS coefficients remain open."),
"t365-standing-target-literal-operand-question":(
 "Actual329 sixparameter coefficient ideal is unit and has a complete rational certificate; full9parameter pivot012 mod101 computation exceeded120seconds. No allplane conclusion, new surface or certified target coefficient follows. Fresh KS OG6 is explicitly a different receiver.",
 [PLANE,GUARD],"source-selection-frontier-v1.json",
 "Other literal plane/surface families and actual marked target correspondence remain open."),
"t366-CM7-full-nearby-normalization":(
 "After resolving the actual weighted factors, each positive DVR arc has C7 plus r rational tails and r nodes, r=n1+2n2+3n3. Open components contribute [C7]+r(L-1); all node terms r(1-L) cancel. All multiplicities1 imply trivial cyclic covers.",
 [TORIC],"source-selection-toric-v1.json; source-selection-v1.json",
 "New local regularity/DVR correction supplied; no independent base valuations, native other-target map or nonisotrivial comparison."),
"t366-CM7-nodal-middle-comparison":(
 "Actual proper R_w->B_tau->C7 pulls back the six inherited loops away from infinity and their Hodge forms. Its order7 formulas commute on all charts. Common word comparisons give identity6 on that retained middle; the cusp map still kills it.",
 [TORIC,GUARD],"source-selection-toric-v1.json; source-selection-frontier-v1.json",
 "Physical native marks, independent logCY valuation and nonisotrivial or standing-target correspondences remain missing."),
"t366-Fermat-integral-choice-middle-projector":(
 "Accept the integral point/line projector as fixed input. Try transferring the new C7 or Jbar2 cycles: neither supplied arrow enters its physical H3 or same-open affine complex. Degree9/order81 rational denominators and the nonsplit boundary guard prohibit inferring those missing maps.",
 [TORIC,GENUS,GUARD],"source-selection-toric-v1.json; source-selection-addendum-v1.json",
 "Actual physical GL10/84, fullG81 integral invariance, primitive H3 cycle realization and affine MHS splitting remain missing."),
"t366-Hermitian-Frobenius-gluing-restriction":(
 "RR all-cycle parity now rejects the current fixed halfcoset (square14,h2degree5), and both other geometric cosets. No Frobenius-cycle lifting or definition overF2 is required. Coset parity is invariant under Lambda because h2 is characteristic and dual pairings are integral.",
 [RR],"source-selection-v1.json; source-selection-addendum-v1.json",
 "Exact numerical fixedcoset operand supplied; no integral Chow generation, cycle effectivity or char0 lift."),
"t366-actual-derived-P1-cone-Rees-strictness":(
 "Root extends the actual P1 pilot to all finite projective d,r,s with free cone differentials p^(s(r-i)) and actual reduction chain maps. Pullback degreeD=p has kernel/coker of orderp on finite H2 sectors; no inverse exists there.",
 [NYGAARD,SIGN],"root orthogonal source manifests",
 "General native filtered comparison, infinite towers and product/solid limits remain missing."),
"t366-all84-modular-initial-rays":(
 "Apply the higher-history full84-window result to the period producer: three dense phase inputs now have actual native J,h and all85 modular periods, while exact primal/dual gaps remain nonzero. This is broader executed input coverage, not a universal optimizer or a geometric affine chain source.",
 [HIGHER],"higher-history source-before-constructor-v1.json",
 "Exact global branch/exhaustion certificates and literal full84 affine geometric periods remain open."),
"t366-closed-moment-global-product":(
 "The root's actual48 maps and oriented spans preserve spherical response only as module correspondence, retain all91 module choices and universally lose80 top classes. Quantum square q unit contradicts a unital adapter to ordinary square-zero b if q invertible.",
 [MOMENT],"root orthogonal source manifests",
 "Actual Floer Kunneth/product, brane/Novikov/spin choices and original response maps are still required."),
"t366-general-integral-exterior-resolution":(
 "The actual sign coefficient comparison shows why a formal exterior algebra cannot replace native cochains. Higher-history's actual Laurent Heisenberg resolution has a nonzero triple Massey operation despite exterior cohomology; integral coefficient change requires Tor.",
 [HIGHER,SIGN],"higher-history source-before-constructor-v1.json; root orthogonal source manifests",
 "General efficient/minimal graded recipes and actual higher native/geometric comparison remain open; no termination/field-division claim."),
"t366-genus2-universal-boundary-monodromy":(
 "Construct three actual unmarked CH2 closure maps by two codim2 graph gluings and nu_*Pic^-1 on the nodal divisor. Their dimensions3 and Euler -1 are exact. Special isogeny graphs lie in CH3; five total candidate maps are not five independent classes.",
 [GENUS],"source-selection-addendum-v1.json; source-selection-v1.json",
 "All six unmarked/fifteen marked cycle maps, localization relations and same-stack target pairings remain open."),
"t366-literal329-vertical-plane-incidence":(
 "Strictly enlarge the diagonal plane family to six triangular parameters and exclude all its characteristic0 extension-valued planes by a unit identity. The full9parameter pivot012 computation over101 is bounded inconclusive after120seconds; other19 charts and surface families remain.",
 [PLANE],"source-selection-frontier-v1.json",
 "No complete plane classification, new marked surface or target pairing supplied."),
}
assert set(F)==set(owner["operative_facet_records"])

# Exact application to the named receiver. This sentence distinguishes the
# consequence on every parent even when one result is shared by many facets.
P={
"poly-affine-period-compactification": "Apply to the exact affine Fermat open: supplied C7/Jbar2/char2 Chow maps have no arrow into its native84 filtered complex, so this attempt leaves full affine periods and boundary MHS open.",
"poly-snc-integral-weight-comparison": "Apply to the exact integral-weight receiver: actual weighted CM7 SNC and numerical Hermitian parity are positive local operands, but neither supplies native Fermat chain inverse or integral full81 deck/MHS comparison.",
"affine-pochhammer-full-period-producer": "Apply to all84 oriented affine branches including resonance: toric/genus2 cycles do not land on the declared forms; higher-history full84 modular corrections are native cochains and need a separate geometric cycle/period map.",
"hodge-cubic329-producer-growth": "Apply to enlargement of Qh2+Q[S] on literal329: the new plane chart is exactly excluded and no new surface pairing is supplied; special-char2 numerical saturation cannot be lifted without an actual cycle family.",
"hodge-cubic329-target-membership": "Apply to a certified rational Hodge target on329: a unit plane ideal is a geometric obstruction only; no target vector, actual surface map or decomposition coefficients are supplied.",
"compiler-global-retained-choice": "Apply to the global compiler: retain all weighted word maps, genus2 chambers/closures, and root's actual moment span/complement fibre. These positive pilots carry choice data but do not identify different native/Floer/field receivers.",
"retained-splitting-parallel-transfer": "Apply to the entire splitting fibre: actual moment module retractions have91 free parameters and a universal product defect; toric common maps identify C7 loops only. Full original Fermat/conic/native parallel comparison stays open.",
"hodge-kuga-satake-tensor": "Apply to the exact polarized/twisted KS tensor: fresh OG6 gives a different hyperkahler carrier and abelian factor. No actual i,p,E_source,E_target,b or cycle from the supplied Fermat/C7/Jbar2 carriers enters the requested target.",
"compiler-multi-rees-degeneration": "Apply to the actual multi-Rees question: the dependent weighted node now has regular proper charts and full DVR correction. One min-filtration and constant C7 do not supply independent logCY valuations or a nonisotrivial native filtered family.",
"compiler-genus2-jacobian-gluing": "Apply to the same unmarked sigma0,chi-1 stack: three further literal CH2 maps are supplied. Conic/C7 cycles and isogeny CH3 do not substitute for the missing localization/pairing relations or marked rank15 target.",
"compiler-definable-algebraization": "Apply to equation recovery: explicit global toric ideals and chart morphisms provide an actual effective proper algebraic pilot. No Simpson period witness, integrable horizontal distribution, arbitrary effective ideal or native response was recovered.",
"hermitian-integral-saturation": "Apply to the actual smooth char2 cubic4 numerical lattice: all-cycle RR excludes every halfgluing and proves N=Lambda(det4). Source span and inherited Gram remain foundations; Chow generators, other fibres and target/native comparisons stay open.",
"compiler-gale-higher-target-cycle-producer": "Apply to a stronger target from the first Gale receiver: C7 graph pullbacks and Jbar2 closures are actual new geometric maps, but the source-to329/octic/KS bridge and certified target pairings still do not exist.",
"compiler-cm-primitive-field-extension": "Apply to broader primitive CM field/type: actual K7 action and constant genus3 loops survive all weighted models. Neither a different CM target nor its graph/field descent is constructed; slope data alone fails the new filtered-complement control.",
"cubic329-planes-away-directrix": "Apply to the literal plane problem: a strictly larger sixparameter chart is empty over every characteristic0 extension. Full9parameter and other charts/surfaces remain pending; no allplanes or producer-spanning claim.",
}
assert set(P)==set(owner["primary_parents"])

def resultpins(files):
    return [pin(OWN/f if "/" not in f else f) for f in files]
def querypin(kind,identity):
    p=ROOT/"campaign-code/theory367/scope-design/runs/prospective-v1/queries"/kind/(identity+".receipt.json")
    if p.exists():
        z=json.loads(p.read_text())
        return dict(state="completed_actual_backend_probe",receipt=pin(p),
                    full_payload=pin(p.with_name(identity+".json.gz")) if p.with_name(identity+".json.gz").exists() else None,
                    chronology="breadth/feedback only unless explicitly listed in constructor-choice-v1.json")
    return dict(state="not_completed_when_author_packet_froze",
                frozen_question_portfolio="campaign-code/theory367/scope-design/prospective-portfolio-v1.json",
                chronology="No preselection or backend-success claim; independent mathematical pass is recorded here.")

refs_checked=0
parents=[]
for pid in owner["primary_parents"]:
    p=atlas["parents"][pid]
    full=ref_read(p["full_parent"]);refs_checked+=1
    # All fields/guards/variants remain in the full parent. Validate every
    # grouped reference, including old attempts and watches, rather than thinning it.
    refs_checked+=c.check_references(p,atlas["scopes"],cache)
    parents.append(dict(parent=pid,complete_parent_ref=owner["parent_records"][pid],
        original_full_question_ref=p["field_references"]["question_and_completion"]["question"],
        original_full_completion_ref=p["field_references"]["question_and_completion"]["completion_test"],
        entire_remaining_operand_ref=p["field_references"]["question_and_completion"]["current_parent_remaining_operand"],
        substantive_new_pass=P[pid],primary_source_before_constructor_investigation="source-investigation-v1.json",
        result_ids=sorted(set(p["current_operative_facet_ids"])&set(F)),
        actual_query=querypin("parent",pid),full_parent_disposition="pending",
        reopening="Supply an actual missing receiver map/target pairing, change a stated guard, or independently refute the new local argument; retain every historical variant.",
        automatic_promotions=0))

incidences=[]
facet_summary=[]
for fid,meta in owner["operative_facet_records"].items():
    history=atlas["facet_records"][fid]
    for variant in history["variants"]:
        ref_read(variant["full_record"]);refs_checked+=1
    fnew,files,sources,debt=F[fid]
    facet_summary.append(dict(facet_id=fid,primary_owner=meta["primary_owner"],
        complete_history_ref=meta["all_full_historical_variants"],
        historical_variants_read=len(history["variants"]),
        full_current_interpretations_ref=meta["full_current_interpretations"],
        current_result_pins=resultpins(files),new_attempt=fnew,
        fresh_primary_binding=sources,remaining_full_operand_refs=meta["full_operand_refs"],
        exact_residual=debt,actual_query=querypin("facet",fid),
        local_authority="author advisory / exact finite controls / imported source foundation, as separated in referenced proofs",
        original_parent_closure=False,automatic_promotions=0))
    for original in meta["owner_receiver_interpretations"]:
        full=ref_read(original["full_interpretation"]);refs_checked+=1
        assert full["facet_id"]==fid
        pid=original["parent"];assert pid in P
        operand=full["current_remaining_operand"]
        operandref=c.reference(original["full_interpretation"]["json_pointer"]+"/current_remaining_operand",operand,
                               original["full_interpretation"]["scope_key"])
        ref_read(operandref);refs_checked+=1
        incidences.append(dict(parent=pid,facet_id=fid,primary_owner=meta["primary_owner"],
            entire_interpretation_ref=original["full_interpretation"],
            entire_remaining_operand_ref=operandref,
            shared_result_argument=fnew,receiver_specific_application=P[pid],
            result_pins=resultpins(files),fresh_primary_binding=sources,
            prior_actual_parent_query=querypin("parent",pid),
            guard_rejection_or_residual=debt,
            falsifier="An actual map satisfying this exact remaining operand, or an explicit failure of the referenced receiver-local proof/guard, invalidates this separator.",
            reopening="Revisit this incidence when that actual producer/guard changes; broader parent and every historical variant remain carried.",
            parent_closed=False,automatic_promotions=0))
assert len(incidences)==201

# New pass for each candidate packet, preserving every variant and all literal
# embedded CP/P tests by reference. The detailed auxiliary table below applies
# each of those tests rather than assuming a shared heading is a pass.
CAND={
"t361-actual-nodal-conic-cover": "Try the new explicit genus2 two-node evaluation-kernel gluing as a model for the seven-node conic cover. It builds different sheaf strata, not the rank3 bundle, normalized Fano incidence or branch equations on Y. P1/P2/P3 remain missing there; graph complexity1 cannot stand in for the full seven-node incidence.",
"t361-cm-rational-projector-successor": "Apply the new weighted C7 graph pullbacks to current CP obligations: actual rank6 transport and full nearby correction are supplied, but no literal target bridge or physical74/10/84 matrix. Degree9 and order81 denominators reject integral casts. Complete CP1-9 and action1-5 are preserved and individually passed below.",
"t361-conic-fold-gluing-and-current-search": "Compare all retained weighted word graphs and the root's full91 module-complement fibres with this fold candidate. They retain actual choices but no seven-node normalized-Fano graph or initialized recorder adapter. Prospective current question freeze is respected; no later facet result is preselection origin.",
"t361-conic-incidence-compact-three-local": "Attempt to use the new all-cycle RR numerical obstruction to decide conic integral incidence. It has the wrong dimension and symmetric Chow pairing; the degree9 projector is not3-local. The source's conditional Nagel-Saito identity still needs its literal receiver hypotheses and physical matrices.",
"t361-conic-marked-affine-comparison": "Apply the new regular weighted SNC charts and complete DVR correction as an affine-model probe. They land on constant C7 and carry a rank6 pure middle, not on the Fermat open with rank84 and Z9+Z3^4. Explicit order-nine section and full81 Reynolds controls reject automatic affine repair.",
"t361-conic-normalized-quotient-field-guards": "Keep the actual S quotient maps/anti-sigma/polarization coefficient4 fields as fixed inputs. New C7 K7 graph action and genus2 PT chambers neither identify a marked E-power nor descend the conic cover. New filtered complementary-projector control requires both F-preserving halves, beyond type/rank agreement.",
}
candidates=[]
for fid in owner["pending_candidate_records"]:
    cand=atlas["pending_candidates"][fid]
    for v in cand["variants"]:
        ref_read(v["full_record"]);refs_checked+=1
    candidates.append(dict(candidate=fid,all_full_variants_ref=owner["pending_candidate_records"][fid],
        all_variants_read=len(cand["variants"]),substantive_new_pass=CAND[fid],
        all_literal_tests="Every embedded CP1-9/P1-9/action1-5 remains intact in the original variant; applicable tests have individual auxiliary rows.",
        current_result_pins=resultpins([TORIC,GENUS,GUARD]),actual_query=querypin("candidate",fid),
        disposition="pending exact declared receiver operands",automatic_promotions=0))

A={
"CP1": "Use inherited resolved smooth graph/AB=9Delta as input, then try the actual weighted graph comparison. It is a proper map to C7, not a replacement graph X<-M->X or target bridge. No degree9 graph replay; normalization1/9 stays rational.",
"CP2": "Inherited exact middle projector is input. The actual dependent weighted regular-family/fullnearby operand is now supplied by60words and positive DVR corrections, without constructing an independent target or integral/native pi3 lift.",
"CP3": "Retain inherited unmarked Q cancellation. New order7 graph pullbacks are K7-labelled; an unmarked projector's descent does not descend each chosen CM graph. No target-field bridge supplied.",
"CP4": "Retain inherited27 geometric elliptic centers and Q Artin factors. New rational-tail corrections are components of an actual CM7 family, not a replacement by15 split Tate pieces or a cancellation of the quadratic Artin contribution.",
"CP5": "New constant genus3 frame has H1rank6, whereas inherited Fermat H3rank10 is V(-1)^5. Rank/type description is not a cycle correspondence; no actual five-factor Chow decomposition or physical mark is manufactured.",
"CP6": "Actual weighted proper C7 projection pulls back graph and Poincare divisors, preserving K7 fields and full nearby class. This extends its own geometric transport; inherited scoped X^r*E^s algebraicity remains scoped and cannot supply standing target maps.",
"CP7": "Exact degree9 rational normalization fails at prime3; new actual C7 rank6 frame has no supplied GL10/74 arrow. Missing push10x74/pull74x10/native84 and total Smith image remain named.",
"CP8": "New SNC ab*tj*tk charts and unimodular DVR tree certify the actual C7 model. Full81 averaging has denominator81; Z9 has no mod3 group section. Thus same-open Fermat filtered inverse/full ordinary complement comparison is still absent.",
"CP9": "Fresh literal329 sixparameter plane ideal is unit, full9parameter attempt bounded inconclusive. Fresh OG6 KS has its own dimension6 polarized target. No supplied i,p,E_source,E_target,b or octic map crosses these receiver boundaries.",
"P1": "Attempt new projective blowup-ideal method on the conic-bundle requirement. It proves properness/flatness for weighted CM7, not the seven rank1 fibre charts or rank3 bundle transitions of actual Y=Bl_L X. Original global base-locus check is still required.",
"P2": "New normalized genus2 evaluation kernels and weighted nodes have explicit sheaf/chart maps. They are not the fixed seven glued Fano nodes T,T,S and do not verify x2/y2 branches, involution or cover-field normalization there.",
"P3": "New proper graph arrows R_w->C7 and stack closures have literal variance but no line-incidence blowdown I_j->X. No Tate twist, transpose sign or existing cone family is inferred from this different carrier.",
"P4": "Use current exact degree9/3-local coefficient guard: 1/9 is inadmissible in Z_(3). It does not contradict the conditional Nagel-Saito 2-denominator identity, whose actual hypotheses/operator summands still require proof on Y. No rational identity is automatically a physical free-Betti surjection.",
"P5": "New Hermitian numerical saturation cannot identify Fermat skew cylinder matrices. The missing physical ten/thirty-cone total Smith image and named mod3 direction/2-primary index remain the decisive computation, with no claimed line cycle from an abstract vector.",
"P6": "Actual C7 SNC/fullnearby correction is supplied but no Fermat compact-cylinder seam correction. The current nonsplitZ9 section control survives; compact production cannot close the affine boundary.",
"P7": "New K7 order7 action is primitive genus3 and the genus2 PT stack is separate. Neither changes the actual conic S order3 quotient, anti-sigma/polarization coefficient4 or Q/K/cubic-extension field; full explicit maps and kernels retained.",
"P8": "All60 toric words and the root's all91 module choices give concrete retained-choice pilots. A tree's incidence rank has no nonabelian seven-node graph/groupoid/fold meaning without an actual adapter; full gluing and norm-kernel data remain.",
"P9": "The actual prospective parent/facet backend receipts are pinned as available and245questions were frozen. Constructor-choice-v1 records completed parent inputs only; later facets/candidate queries cannot be retroactively preselection evidence or root promotion.",
"action-1": "Inherited AB=9Delta is fixed. New actual weighted proper graph maps and fullnearby correction remain C7-specific; literal target bridge missing and degree9 integral inverse rejected.",
"action-2": "Preserve Q Artin factors and unmarked projector descent. New K7-marked graph action cannot silently descend chosen CM marks or replace quadratic Artin factors by split Tate centers.",
"action-3": "New integral C7 six-loop comparison is actual same-carrier data, not physical Fermat10/74 maps. Full81 rational Reynolds test rejects averaging as an integral embedded-lattice identification.",
"action-4": "Weighted C7 graph/Poincare divisors supply actual transport on that family. Literal329 sixparameter emptiness adds an obstruction; it supplies no correspondence for standing329/octic/KS or broader CM targets.",
"action-5": "All toric word comparisons and root's full91 module-retraction fibre retain choices. Universal moment ring defect and filtered projector hostile reject interpreting a rational projector as an integral/native/MHS inverse.",
}
A.update({
"Fermat-clock-quantile": "New geometry yields actual regular algebraic C7 maps, not a probabilistic clock/quantile coupling. The different native state/entropy receiver requires an actual form-domain and kernel-law adapter.",
"directed-moment-poly-pinch": "Root now supplies48 actual addressed maps/spans and all91 module splittings, universally losing80 top classes. This is a new integral ordinary geometric compiler operand, with actual Floer/native fold response still guarded.",
"history-family-ranking": "Export new local proof/countercontrols as one family per construction, not360charts or81basis entries as independent trajectories. Actual source/question chronology is frozen; ranking never promotes mathematics.",
"square-angular-normal-state": "A toric algebraic node and proper maps do not produce a normal state or canonical original-law coupling. Preserve density, carrier, angular measure and actual state-map guards; root moment topology is not that analytic adapter.",
"t365-closed-moment-relative-Maslov-route": "Actual root oriented umkehr span preserves a spherical module response but gives no relative Maslov class, brane or quilt data. Ordinary and Floer products remain separately typed.",
"t365-wrap2-mod3-local-system-route": "Root's genuine integral sign character specializes to actual wrap2 only mod3. Derived mod2 change has Tor and ordinary top84; integral transport2 is nonunit, so no integral flat cast.",
"current-mechanism-diversity-test": "Four new geometric mechanisms have distinct checkers/receivers: RR lattice parity, weighted toric charts, genus2 sheaf closures and actual329 coefficient ideal. They remain four families with guards; candidate count and source matches are not success.",
"history-family-cap-test": "360chart/300overlap and81Reynolds controls are companion observations of their parent construction, not independent training examples. Pin constructor family ancestry; full lineage holdouts remain root trajectory responsibility.",
"source-and-guard-nonpromotion-test": "Every row keeps authority/source provenance, and no source or learned proposal changes atlas. Actual missing native/Hodge arrows stay pending even after successful local computations.",
"Floer-response-and-quantum-guard": "Root's conditional b*b=q invertible guard blocks an ordinary square-zero product adapter. No actual HF, common potential or continuation/quilt maps was computed.",
"directed-family-producer-span": "Root48family detects primitive ranks4,6,4 and universally loses80top; new C7 actual loops do not enlarge the unchanged moment-target ceiling without a different carrier/operation/native adapter.",
"genuine-span-correspondence-response": "Root actual P=T3 with inclusion j and degree1 q->S1*S2 supplies umkehr s=j_*q! and g_*s=id, with Poincare duality only on supplied manifolds. This replaces an abstract span by actual arrows, not a topological inverse.",
"lost-class-choice-fibre": "Root actual kernels/cokernels3,5,83 include all80original B_v; module choice fibre Z3*Z5*Z83 is retained, while any ordinary moment-target top pullback annihilates B_v.",
"marked-native-cellular-g": "Root actual addressed48cellular matrices preserve chain/cup/sign/primitive pairings on unchanged original81/324/486/324; no original fourth cell, Floer receiver or recorder identification added.",
"module-versus-ring-splittings": "Root every91parameter module retraction has defect e*b independently of choices, hence no continuous/ring section. Weighted C7 graph comparisons retain their separate choice data without claiming such inverse.",
"retained-fold-compiler-data": "Actual moment/span lost fibres and all60toric words are concrete compiler records. Actual fold/recorder dispatch/native history arrow is still required before transport; topology does not discharge that missing interface.",
})
aux=[]
for key in owner["auxiliary_test_route_action_records"]:
    rec=atlas["auxiliary_requests"][key]
    identity=rec["identity"];assert identity in A
    refs_checked+=c.check_references(rec,atlas["scopes"],cache)
    if "literal_segment" in rec:
        text=ref_read(rec["literal_text_carrier"])
        sg=rec["literal_segment"];segment=text[sg["start"]:sg["end"]]
        assert c.digest(segment)==sg["canonical_sha256"]
    aux.append(dict(request=key,complete_full_request_ref=owner["auxiliary_test_route_action_records"][key],
        entire_current_operand_ref=rec.get("operand"),substantive_new_pass=A[identity],
        source_and_results=[pin(OWN/"constructor-choice-v1.json"),pin(OWN/GUARD),pin(OWN/TORIC),
                            pin(OWN/GENUS),pin(OWN/PLANE),pin(MOMENT),pin(SIGN),pin(NYGAARD),pin(HIGHER)],
        actual_query=querypin(rec["kind"],identity),disposition="local construction or guarded separator; entire original parent pending",
        falsifier="Supply the exact named missing arrow/physical mark/product/pairing, or exhibit a failed exact argument.",
        reopening="The literal full request and current operand are conserved and watched; no automatic closure.",
        automatic_promotions=0))
assert len(aux)==31

result=dict(schema="Theory367GeometryCompleteApplications-v2",
    frozen_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,authoritative=False,
    complete_context=pin("campaign-code/theory367/scope-design/geometry-context-v1.json"),
    complete_assignment=pin("campaign-code/theory367/scope-design/assignment-view-v1.json"),
    scope_reference_registry=atlas["scopes"],original63parents_survive_in_root_scope=True,
    supersedes_author_working_snapshot=pin(OWN/"full-coverage-applications-v1.json"),
    supersession_reason="Actual DVR refinement formulas/proper maps and new chart receipt were made fully explicit after root feedback; current result hashes are repinned.",
    additional_DVR_producer=pin(OWN/"weighted-DVR-refinement-receipt-v2.json"),
    counts=dict(primary_parents=15,primary_operative_facets=38,owner_attached_facets=46,
                receiver_facet_incidences=201,pending_candidates=6,auxiliary_requests=31,
                CP_tests=9,P_tests=9,projector_actions=5,full_references_validated=refs_checked),
    parents=parents,facets=facet_summary,receiver_facet_applications=incidences,
    candidates=candidates,auxiliary_tests_routes_actions=aux,
    chronology="Source pins and completed pertinent parent calls precede constructor-choice-v1; later facet/candidate/auxiliary receipts are breadth/feedback only.",
    root_shared_results_read=[pin(MOMENT),pin(NYGAARD),pin(SIGN),pin(HIGHER)],
    full_scope_closures=0,
    invariant="No local example closes its broader parent, and no full historical question, guard or interpretation is dropped.")
print(json.dumps(dict(output=write("full-coverage-applications-v2.json",result),counts=result["counts"])))

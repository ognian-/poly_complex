"""Complete receiver-local geometry packet; no global record mutation.

Each original incidence retains its canonical full reference and every variant.
The map below is actual fresh source/constructor application, not broad closure.
All current watches here are the standalone metadata arm only; full owner Source
intake and post-publication watches remain root obligations.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver

def read(p):return json.loads((R/p).read_text())
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),sha256=sha256(b).hexdigest(),bytes=len(b))
def save(name,x):
    with (O/name).open('x') as f:json.dump(x,f,indent=2,ensure_ascii=False,sort_keys=True);f.write('\n')

Q='continuous-Q-full95-proof-v1.md'
V='affine-arrangement-integral-periods-proof-v1.md'
C='CM7-comparison-and-mixed-switch-proof-v1.md'
FIX='reconstruction-corrections-v1.md'

# New tested application of each literal receiver. Remainders below are not
# substitutes for the original full tests, which are retained verbatim by ref.
F={
't361-actual-deck-crossed-carrier-seams':(Q,'The relative cell pinches keep every based whisker and attaching boundary. They give a map on the marked cubical carrier but no crossed-deck action on those paths: choosing complex roots lexicographically breaks Galois/deck symmetry. Thus the seam receiver cannot be inferred from the existence of f.'),
't361-cm-elliptic-cube-map-resolution':(C,'The new mixed receiver has codimension3 on dimension10, while the resolved degree9 elliptic-cube maps have physical H3 source74 and target10. The CM7 opposite pair contributes weight2 and rank6 H1; no graded map removes that extra pair. Relative unit-slice degree1 is not the requested prime3 transfer.'),
't361-complete-root-pair-graph-products':(C,'External multiplication now constructs an actual six-slot mixed cycle, rather than another graph-rank count. Its 24 coefficient components are independent on A_prime times C7 squared. Every standing-target or native application still needs its own actual graded push/pull; a 95-class topological injection into Q has no such arrow.'),
't361-elliptic-cone-compact-cycle-correspondence':(V,'Test the proposed new affine periods as possible cone-cycle images. V is an open of A3, so positive-codimension ordinary CH(V) is zero; its e_a u1u2 classes cannot be ordinary cone divisor images on V. The actual cones and their compact target must be connected through a supplied proper/relative correspondence.'),
't361-elliptic-cone-cylinder-pairing':(V,'The 95 unit residue tori provide an exact integral primitive witness on V, but their dimensions and coordinates differ from the ten/thirty elliptic cylinder marking. No Smith saturation statement transfers without the literal cylinder-to-V or Fermat comparison; the new determinant1 controls only this receiver.'),
't361-full-rootcurve-product-family-obstruction':(V,'The roots of all80 lifted primes now give 569 genuine complex punctures and independent residue classes. This is a new arrangement family, not a cycle outside the exhausted compact rootcurve family. Chow vanishing prevents treating its abundant topological classes as new compact surface producers.'),
't361-full2540-retained-complement-fibre':(Q,'The new pullback has a primitive95 evaluation left inverse as an abelian-group observer. All choices of root order, paths and relative sphere insertions are retained, and this observer is not a multiplicative return. It therefore supplies a faithful probe without replacing the full ordinary2540/parallel complement fibres.'),
't361-integral-compactification-primitive-image':(V,'The new integral torus residues prove primitive95 in a different nonproper arrangement. The generic projective section is flatwise transverse, yet SOME minimal CW skeleton is not a filtered compactification map to the fixed Fermat open. There is no change to its integral boundary extension.'),
't361-noncritical-auxiliary-polynomial-graph-compiler':(V,'The literal localization Q[x,y,z,1/(xyz(1-x-y-z) product Pv)] supplies effective equations for one receiver. Its de Rham forms are Q-defined before 2pi-i comparison normalization. It does not solve effective elimination for a general definable period ideal or implement metric/Floer/compiler dispatch.'),
't361-producer-compact-boundary-defect-extension':(V,'Principal-divisor Gysin maps vanish on V because restrictions of the three coordinate classes are surjective. This exact zero-extension calculation is specific to disjoint parallel divisors and does not kill the old compact mod3 boundary defect in Z9 plus Z3^4. The same-open gluing operand is retained.'),
't361-source-filtered-localization-strictness':(V,'Ordinary integral deletion/residue is exact here, but it is not strictness of a specified mixed-Hodge filtered chain inverse. The fresh lowest-weight-cycle source distinguishes ordinary cohomology from the algebraic image; the new logarithmic receiver has no filtered comparison to the old open.'),
't361-source-torsion-derived-cone':(V,'Free integral residue quotients in this particular arrangement require no divisions or torsion cones. This does not imply native Nygaard complexes are free or control infinite off-degree bounds: no Frobenius or filtered derived functor from V was supplied.'),
't361-source-transfer-pairing-index':(C,'The CM7 unit slice has an actual degree1 relative diagonal; thus its marked loop comparison is integral without 1/7. The fresh Hermitian transfer uses degree(pi) on numerical cycles and only prime-to-p inversion. Neither arrow is the degree9 Fermat physical transfer, so prime3 saturation remains receiver-specific.'),
't361-source-two-parameter-conic-family':(C,'Sixty proper graph closures compare weighted CM7 choices over the dependent base tau=t1 t2^2 t3^3. Their restriction is taken over S=A3, with three base equations. This explicit relative geometry does not construct independent conic valuations or the nodal cover field/branch maps.'),
't362-actual-genus4-cm-order-and-parallel-splitting':(C,'The compositum degree24 is proved from actual K4 and K7 quadratic subfields. This does not identify the genus4 conic CM order: coefficient extraction on a fixed carrier is distinct from descent of a conic branch field or physical parallel splitting. The latter original guards remain active.'),
't362-conic-integral-two-primary-generation':(V,'The primitive95 matrix now has determinant1 because each chosen root normal torus has period1. It cannot erase a two-primary conic index: these tori have no actual incidence pushforward into the compact lattice. The fresh numerical transfer source likewise distinguishes integral saturation from rational span.'),
't363-exact-conic-hyperplane-chow-comparison':(V,'On the new affine receiver all ordinary positive-codimension cycles vanish. This rules out using its log periods as a replacement hyperplane/line-incidence Chow operator. A proper compact receiver and variance-correct correspondence must precede any conic-hyperplane comparison.'),
't363-kummer-affine-collar-section-charges':(Q,'Actual based sphere collars now exist in the cubical X2 and all569 relative insertions preserve attaching maps. These collars are topological whiskers, not Kummer seam fillings in the exact affine Fermat open, so they carry no old native84 collar charge or nonsplit Z9 comparison.'),
't363-physical-root-conic-coprime-generation':(V,'The 569 roots are distinct by mod2 irreducibility and coprimality over Q; all root plane residues are independent over Z. Coprime polynomial roots alone do not yield the actual physical root/conic cycle map. The exact winding matrix is scoped to V and cannot promote a compact generation index.'),
't364-equivariant-averaged-chow-projector-lift':(C,'Every CM7 word survives the common-open identity comparison. Averaging those comparisons is unnecessary on the unit slice and has no asserted global idempotence. Exceptional components can contribute off that slice, and the fresh common-refinement source requires its own carrier and relative boundary data.'),
't364-equivariant-reynolds-hermite-chow-choice':(Q,'A primitive abelian evaluation observer is available after a chosen root ordering. No canonical action on whiskers or pinched cells makes it equivariant, and no coefficient averaging units were supplied. The primitive minor proves neither a Reynolds-Hermite choice nor a ring section.'),
't364-exact-fermat-deck-chow-matrix-algebra':(C,'Actual CM7 graph divisors and the K4 switch may now be externally multiplied, with K4K7 coefficients and retained signs. The resulting rank24 rational coefficient span is a different algebra from the full81 Fermat deck matrix algebra; it supplies no integral identification or field descent.'),
't364-fermat-graph-hodge-tensor-compiler':(C,'The external-product cycle is a true degree6, codimension3 tensor. A codimension2 cubic329 or KS tensor needs an actual degree-changing correspondence and certified coefficient decomposition. This grading test rejects the tempting transfer before any standing target is claimed.'),
't364-fermat-graph-matrix-tensor-cycle-compiler':(C,'The new mixed tensor uses entire divisor kernels with retained rational Betti normalization. Its 24 rational components follow from a separable embedding matrix, not from relabelling K-valued geometric endomorphisms. The physical conic/Fermat marking and integral deck action remain absent.'),
't364-joint-intersection-all-S-affine-lift':(V,'The new local residue tori are explicitly embedded and evaluate all95 classes. They do not triangulate the F_i intersection-transport cylinders or give their seam corrections on the old affine open; identical integer periods on different spaces do not supply an all-S affine lift.'),
't364-joint-snc-all-conic-affine-lifts':(V,'All projective flats, including infinity, satisfy the section guard; the hostile a=1 fails at a rank4 point. This is a new compactification guard check, not the same-open integral/native/MHS inverse. The original index3^73 and nonsplit boundary choices are unchanged.'),
't365-CM7-triple-Rees-degeneration-question':(C,'Proper closures now give actual comparison arrows among all60 weighted models and preserve the common-slice order7 graphs. The base is still tau=t1 t2^2 t3^3 with dependent valuations and genus3 canonical degree4. The fresh radial-corners theorem is not an algebraic logCY multi-Rees theorem.'),
't365-closed-periodic-moment-Floer-question':(Q,'The singular pullback is a strict ordinary DGA map and can be composed with ordinary moment pullback. Neither actual branes nor Novikov/virtual data occur in its construction. A quantum sphere square or quilt continuation cannot be inferred from this ordinary cup identity.'),
't365-fermat-integral-deck-gluing-question':(Q,'The new integral injection keeps all80 cubical boundary classes and the four coordinate top classes without adding C4. It supplies no action-compatible geometric GL10/74/native84 matrix. The meridian ordering is an explicit non-equivariant choice, so full81 integral invariance is not repaired.'),
't365-full-deck-common-resolution-question':(C,'The CM7 fibre product gives a proper common-open correspondence and a correct relative degree1 slice restriction. Its model is not an 81-equivariant resolution of Fermat/conic choices. Global exceptional intersections and the conic Artin comparison are separate missing inputs.'),
't365-full-deck-same-affine-SNC-question':(V,'V is the section of a punctured product with a fully checked infinity arrangement, but it is not the exact previous affine Fermat open. Flatwise genericity yields a minimal-CW existence theorem, not a same-open SNC chain map or integral deck comparison.'),
't365-full-native-twisted-cohomology-question':(Q,'Strict singular-cochain functoriality works with constant Z coefficients on Q and X. No representation of their fundamental groups or equivariant local-system map was specified. Hence it is not a receiver-preserving native twisted complex/building adapter.'),
't365-hermitian-discriminant-gluing-question':(V,'The fresh Hermitian numerical push/pull formula can test indices only on its smooth projective finite-flat receiver. V is nonproper with positive-codimension CH zero, so it cannot furnish the missing numerical-to-Chow kernel or characteristic-zero lift. The proved determinant4 lattice is left as input.'),
't365-original-native-coefficient-twist-question':(Q,'The geometric f fixes an actual basepoint and supplies pullback on ordinary singular cochains. To twist it one must choose a representation of pi1(X) and its pulled-back local system; no arbitrary original coefficient/group algebra or native building comparison follows.'),
't365-primitive-cyclotomic-genus3-question':(C,'The actual CM7 opposite-pair divisor is used with the admitted polarization, and the old four-map cycle gives a mixed six-slot class over a degree24 compositum. It is not a pure K7 four-slot source or another primitive type. The rank6 simple H1 still rejects a map from the old elliptic factors.'),
't365-standing-target-literal-operand-question':(V,'The new affine full95 carrier cannot enlarge a positive-codimension ordinary cycle space because its CH groups vanish. The mixed CM cycle is CH3 on another tenfold. Both tests leave literal cubic329/octic/KS equations, marked tensor and actual correspondence as explicit operands.'),
't366-CM7-full-nearby-normalization':(C,'All60 model correspondences restrict to the same six marked loops on the declared unit slice. The curve diagonal has degree1 and retains the whole slice, but equality there does not compute integral nearby-cycle maps on positive DVR arcs or all exceptional tail/weight restrictions.'),
't366-CM7-nodal-middle-comparison':(C,'The relative specialization transports actual middle order7 curve graph divisors with multiplicity1. Embedded in R_w squared those curve divisors have codimension7, not middle codimension4; the correct slice operation cannot be renamed a global middle-dimensional projector or other-target map.'),
't366-Fermat-integral-choice-middle-projector':(Q,'Continuous f yields singular DGA pullback for all95 classes and preserves the finite cup hostile. It does not turn the ordinary Fermat point/line projector into a physical integral map; no fullG81 equivariant normalization is induced by the chosen root paths.'),
't366-Hermitian-Frobenius-gluing-restriction':(V,'New integral residue periods over C have no Frobenius action or crystalline filtration. The fresh Hermitian source explicitly localizes at p and requires finite flat projective maps; its degree formula cannot promote a characteristic-zero effective cycle or integral Chow generation from fixed numerical cosets.'),
't366-actual-derived-P1-cone-Rees-strictness':(V,'The deletion proof splits finite free abelian residue sequences for a specific arrangement. It gives no inverse-limit/solid product comparison or strict filtered Rees functor. The source lowest-weight warning is a changed guard against silently using ordinary cohomology for those derived receivers.'),
't366-all84-modular-initial-rays':(V,'The new95 unit torus periods involve rationally defined log polynomial forms, not the84 affine Fermat character forms. All569 roots are certified without numerical quadrature, but no modular branch or resonant Pochhammer cycle is supplied for that separate receiver.'),
't366-closed-moment-global-product':(Q,'Composition of actual ordinary singular pullbacks is available after f, with strict Alexander-Whitney cup naturality. It has no Floer Kunneth theorem, virtual regularity, brane data or quantum square comparison; those original product/response tests remain distinct.'),
't366-general-integral-exterior-resolution':(V,'The explicit residue basis gives one torsion-free exterior-with-square-zero-graph presentation over Z, truncated at3. This is a receiver-local positive example and does not give a general efficient minimal graded resolution or native higher operation on arbitrary inputs.'),
't366-genus2-universal-boundary-monodromy':(V,'The fresh genus2 theorem establishes rational Chow/even-cohomology comparison for the actual proper compactified Jacobians, with CH2 dimensions6 and15 on different stacks. No monodromy or target intersection for the three retained closures is computed by it; dimensional existence cannot certify those closures.'),
't366-literal329-vertical-plane-incidence':(V,'An arrangement affine section is not a plane in the pinned cubic. CH2(V)=0 eliminates this new receiver as an ordinary surface producer. The full Grassmann charts and independent actual cubic surface must still be searched with their exact polynomial equations.'),
't367-Hermitian-full-numerical-saturation':(V,'Fresh numerical finite-flat push/pull gives degree(pi) after projection, but its primes and Chow kernel stay separate. On V the elementary integral Chow calculation supplies a hostile: large integral topological rank alone says nothing about numerical or Chow generation on a proper Hermitian carrier.'),
't367-cubic4-all-cycle-RR-parity':(C,'The mixed tensor produces codimension3 on a tenfold. Even degrees of all numerical codimension2 cubic-fourfold cycles neither apply to that tensor nor transport it to cubic329. A characteristic-zero cycle family and its actual marked target pairing remain prerequisites.'),
't367-faithful-receiver-ring-return-and-equivariant-normalization':(Q,'Actual meridians, relative spheres and based collars now lift the finite shadow to continuous f and strict singular pullback. The primitive95 evaluation gives an additive observer. Root/path choices lack a supplied equivariant action, and the full-product81 cup defects forbid a multiplicative return to that enlarged receiver.'),
't367-full95-integral-truncated-Milnor-adapter':(Q,'The faithful95 map now has a geometric and strict singular-cochain producer on Q. A second literal arrangement V has primitive95 actual periods, but CH-positive vanishing blocks ordinary higher cycle images there. Torus doubling on beta_v requires a separately constructed naturality square, not merely the coordinate exterior factor2.'),
't367-full95-punctured-torus-three-skeleton-pinch-hypothesis':(Q,'All570 meridian marks,569 interior positive relative pinches,80 actual sphere boundaries and all3998 cellular columns are supplied. Each insertion is fixed on the full attaching boundary; all9025 marked cups and the primitive95minor agree. Strictness is on singular cochains only; the nonclosed finite-cell hostile remains true.'),
't367-genus2-three-CH2-closure-maps':(V,'The new source cycle-class isomorphism provides a six-dimensional rational CH2 target on the unmarked stack and a fifteen-dimensional target on the marked stack. It supplies no labelled intersection matrix for ZA,ZB,ZN, and nonzero rank alone cannot show any of their three images is nonzero or independent.'),
't367-literal329-sixparameter-unit-obstruction':(V,'The flatwise generic section proof uses linear arrangement equations and an explicit a!=1 guard. It cannot solve the nonlinear nine-parameter plane ideal in cubic329. The new CH(V)=0 hostile also rules out an affine-log surface shortcut; the old six-parameter unit certificate remains exact but bounded.'),
't367-marked-moment-lost-fibres-oriented-span':(Q,'The new f may feed actual moment g by continuous composition, giving an ordinary variance-correct singular pullback. It does not invert g: the rank91 lost/splitting fibre and its product defect remain. The fresh oriented-pinch source emphasizes keeping all signs and attaching maps, not turning a span into a ring section.'),
't367-native-moment-receiver-composition':(Q,'There is now an actual topological composition Q -> X -> L for the supplied moment map, and its singular pullback preserves ordinary cups. There is no executable native dispatch for the new infinite singular model, no categorical response and no reduction of the retained91 choices.'),
't367-weighted-CM7-60-global-models':(C,'All3600 actual proper graph closures are defined in the B_tau fibre products and all216000 slice compositions are diagonals after RELATIVE specialization over A3. Word labels, six loop marks and order7 divisor cycles remain. Absolute refined pullback is rejected by excess3, and global exceptional composition remains open.'),
't367-weighted-positive-DVR-full-nearby':(C,'Degree1 comparison on the common unit slice adds genuine integral loop transport to the weighted models. It cannot compute all thickness-r tail maps on t_i=epsilon_i s^n_i, since that slice avoids the central fibre. The new graph closures define candidates for such transport, with exceptional corrections still required.'),
}

PARENTS={
'affine-pochhammer-full-period-producer':'V supplies all95 integral unit log periods by explicit local normal tori. The forms and carrier differ from the actual affine Fermat84 character forms, so the resonant boundary/SNC extension completion test remains open.',
'compiler-cm-primitive-field-extension':'The old four actual biquadratic maps now extend by external product with an actual CM7 opposite pair, yielding a degree24-coefficient six-slot CH3 class. This mixed example does not answer all primitive CM fields/types or construct a pure primitive new four-slot source.',
'compiler-definable-algebraization':'V has literal rational localization equations and the CM7 graph closures have proper algebraic arrows. These positive effective examples do not compute a general definable period ideal or make Simpson algebraization effective.',
'compiler-gale-higher-target-cycle-producer':'The mixed cycle has correct dimension10/codimension3 and24 rational components. A stronger Gale or standing CH2 target requires a supplied graded correspondence; no coefficient projection substitutes for it.',
'compiler-genus2-jacobian-gluing':'Fresh rational Chow/even-cohomology comparison establishes target availability on the two actual stacks, not nonvanishing of the three closures. All six/unmarked or fifteen/marked labelled images, relations and intersections remain required.',
'compiler-global-retained-choice':'Continuous f realizes the95 shadow with all paths/pinches retained, and all60 proper CM7 choices have relative unit-slice comparison. Global exceptional cycle transport, full conic/Fermat fields and categorical dispatch remain pending.',
'compiler-multi-rees-degeneration':'The common-open graph closures add actual correspondences among weighted models. Their tau base valuations remain dependent, and the correct relative specialization proves only the unit-slice comparison; finite-generation/independent logCY/nonisotrivial native requirements persist.',
'cubic329-planes-away-directrix':'The new affine cohomological carrier has zero CH2, and the mixed tensor is CH3 on another receiver. Neither supplies a plane outside the directrix family. The complete Grassmann plane system and independent cubic surface remain open.',
'hermitian-integral-saturation':'Fresh finite-flat numerical transfer supplies exact degree and prime guards. It does not determine the integral Chow-to-numerical kernel, and V demonstrates why topological integral rank cannot replace such a kernel. Preserve the determinant4 numerical result.',
'hodge-cubic329-producer-growth':'No new ordinary positive-codimension cycle on V exists; the actual mixed CM cycle lives on a tenfold. Thus no enlargement of Qh2+Q[S] follows without an actual target correspondence and marked pairing.',
'hodge-cubic329-target-membership':'The new graded tensor and affine periods are independently characterized on their own receivers. No rational target coefficient certificate or cubic329 correspondence has been supplied, so target membership remains a separate original question.',
'hodge-kuga-satake-tensor':'No actual polarized/twisted KS correspondence follows from a degree24 six-slot tensor or a primitive95 topological injection. Its exact i,p,E_source,E_target,b and field/degree operands are retained.',
'poly-affine-period-compactification':'There are now literal V periods and a separate Q->X producer. A theorem about SOME minimal CW model does not identify these carriers; no same-open Fermat MHS map, native84 marking or compact boundary cycle is inferred.',
'poly-snc-integral-weight-comparison':'Integral winding periods and all projective flat guards are exact on V; relative CM7 slice comparison is integral. Neither supplies the native/Fermat filtered inverse, full81 deck action or nonsplit boundary extensions on the old open.',
'retained-splitting-parallel-transfer':'The primitive95 evaluation is an additive observer and the actual topological composition respects cups in the forward direction. It does not provide a ring inverse, equivariant averaging, or remove the rank91/full2540 retained ordinary and parallel choices.',
}

AUX={
'cp-action.action-1':'Compare new relative diagonal degree1 with the inherited AB=9Delta. They have different actual graphs and transfer denominators; no prime3 identity is supplied by the CM7 slice.',
'cp-action.action-2':'K4/K7 coefficient extraction on a fixed complex carrier does not descend the chosen graph or erase the Q Artin factors of the27 elliptic blowups.',
'cp-action.action-3':'The rank6 simple CM7 weight1 receiver has no Hodge map from the elliptic weight1 factors. Mixed tensor multiplication does not furnish a marked H3 five-factor Chow isomorphism.',
'cp-action.action-4':'The new genuine divisor product extends the actual CM switch to six slots, but is codimension3 on another carrier. Scoped X-powers elliptic algebraicity cannot be promoted to a standing octic/KS map.',
'cp-action.action-5':'Primitive95 evaluation on Q is additive; the finite cellular strict-cup hostile and the retained ring-section product defect prevent treating it as the old affine/MHS complement comparison.',
'cp-test.CP1':'The new cycle uses proper fibre-product graph closures. Its correct relative specialization uses three base equations; absolute six-equation pullback has excess3. This directly tests the original guard against silently treating every graph pullback as transverse.',
'cp-test.CP2':'The new slice diagonal acts integrally with degree1 but is not a global middle projector. In the absolute product its codimension4 and embedded curve-divisor codimension7 must be retained; rational q=Bpi3A/9 remains the separate correctly graded operator.',
'cp-test.CP3':'No Galois-equivariant choice of the569 meridian paths is claimed. The actual K4K7 tensor has rational coefficient components but its geometric graph marks need not descend, preserving the original unmarked/marked descent distinction.',
'cp-test.CP4':'All60 CM7 labels persist even when their slice diagonals agree. Agreement of a restricted cycle does not erase geometric component counts or Q Artin factors of the27 elliptic centers.',
'cp-test.CP5':'The new degree24 tensor is built from rank2 elliptic legs plus rank6 CM7 legs and has weight6. It cannot identify H3(X) with five elliptic motives merely from dimensions; actual marked lifting maps remain required.',
'cp-test.CP6':'Entire CM7 pair divisors can be externally multiplied by actual K4 switch kernels. All24 rational coefficient components are independent by disjoint supports and a separable embedding matrix; actual F_*F*=9^r remains tied to the old resolved map, not this product.',
'cp-test.CP7':'The95 determinant1 witness is on Q/V, not the requested74/10 integral geometric basis. No GL10 push/pull matrix or index243 saturation is obtained from its period unit rows.',
'cp-test.CP8':'The new affine V has no same-open map to Fermat and its ordinary CH-positive groups vanish. Its integral log periods therefore leave the3^73 index, Z3 boundary and nonsplitZ9 extension untouched.',
'cp-test.CP9':'The mixed cycle is CH3 and weight6 on dimension10. A literal CH2 standing target needs an actual degree-changing correspondence and independent coefficient certificate; neither is named by a rank match.',
'prym-test.P1':'The weighted CM7 ideals are global and projective, but their fibre product is not Y=Bl_L(X). The seven conic rank1 charts and rank3 bundle transitions cannot be imported from the dependent toric base.',
'prym-test.P2':'All60 weighted words compare on a unit slice without forgetting labels. That comparison says nothing about the seven nodal cover gluings, x^2/y^2 local maps or their exact branch field/involution.',
'prym-test.P3':'Relative Gamma specialization has variance and degree1 on actual C7. Absolute refined pullback is excluded by excess3, showing why the conic incidence operators need their own actual Tate twist, transpose signs and source-to-target intersections.',
'prym-test.P4':'No1/7 appears in relative slice loop comparison;1/7 does appear in Fourier coefficient cycles and1/9 in the old transfer. This separates integral loop transport from the Z_(3)-surjective conic middle operation rather than inheriting it.',
'prym-test.P5':'The new primitive95 period matrix lives on V/Q. There is no actual incidence pushforward into the conic compact marking, so a named missing mod3 direction or two-primary index cannot be read from it.',
'prym-test.P6':'Actual topological collars in X2 are supplied for569 sphere insertions. They are not the chain corrections around D for compact conic cylinders; no same-open affine lift or nonsplit-boundary cancellation follows.',
'prym-test.P7':'Fresh genus2 rational Chow comparison uses finite graph quotients with rational coefficients. It does not provide the fixed conic cover quotient polarization/intersection or integral branch descent; the source existence theorem has different receiver hypotheses.',
'prym-test.P8':'The continuous Q->X producer realizes the entire95 cohomological shadow with no C4 installed. Its infinite singular-cochain model has no native encoder/decoder, history transition or fold dispatch implementation.',
'prym-test.P9':'The metadata watch preserves the full current raw pool and family display. This retrieval can propose a target map, but cannot certify the old conic field/mark/branch or promote any target tensor automatically.',
'topology-test.Floer-response-and-quantum-guard':'The constructed pullback is strict for ordinary singular Alexander-Whitney cup. The sphere quantum square belongs to a different product with brane/Novikov/virtual data, none of which is supplied by that strictness.',
'topology-test.directed-family-producer-span':'All80 boundary spheres now have explicit forward producers from Q. That does not contradict the old universal inability of X->S1xS2 ordinary products to detect these boundaries: the two maps have opposite directions and different receivers.',
'topology-test.genuine-span-correspondence-response':'Actual continuous Q->X can be composed with the supplied oriented moment span while retaining every path/pinch. Its variance is pullback on cochains; no reversed ring retraction or Floer push/pull is silently added.',
'topology-test.lost-class-choice-fibre':'The new primitive95 observer retains all80 boundary-dual rows. Composing through moment g still loses ranks3,5,83 and has the original91 splitting choices; the injection into Q is not an inverse to g.',
'topology-test.marked-native-cellular-g':'Independent addressing reconstructs all3998 Q->X columns from literal cubical faces. This adds a new incoming producer to the actual cubical X, but does not claim a new executable native map for an infinite singular model or alter the supplied X->L map.',
'topology-test.module-versus-ring-splittings':'The95 evaluation witnesses define an integral abelian left observer. Full Q4 has81 degree4 cup defects and the finite dual fails on nonclosed cochains, so multiplicative returns and canonical transferred operations remain guarded.',
'topology-test.retained-fold-compiler-data':'Complex root order, planar paths, based sphere collars and569 individual insertion cells are retained explicit choices. A typed fold/recorder adapter must carry those and the old91 complements through its own transitions before native dispatch is claimed.',
'new-route.directed-moment-poly-pinch':'The actual new continuous incoming Q->X map may feed the directed moment map, and singular pullbacks compose strictly. The full original route retains all marked cellular, lost-fibre, span, compiler and Floer tests; this forward composition does not close them.',
}

CAND={
't361-actual-nodal-conic-cover':'The new CM7 relative specialization supplies a concrete excess-intersection hostile for the proposed conic graph pullbacks. It has no normalized Fano T,T,S cover or seven glued nodes, so all literal P1-P9 tests survive unchanged.',
't361-cm-rational-projector-successor':'Mixed K4K7 divisor construction is an actual new tensor test, but its codimension3 is distinct from the old rational middle Chow projector q. It neither supplies physical GL10/74 maps nor changes the1/9 and Q Artin guards.',
't361-conic-fold-gluing-and-current-search':'The actual Q geometry now carries root/pinch choices, and current metadata preserves the prospective raw pool. No conic branch-to-fold transition adapter exists; absolute origin/full-tail and every nodal-cover test remain original operands.',
't361-conic-incidence-compact-three-local':'Relative CM7 diagonal degree1 is integral on its own slice. No literal conic incidence matrix or3-local surjection follows, especially with Fourier1/7 and old transfer1/9 distinguished; retain all P1-P9 tests.',
't361-conic-marked-affine-comparison':'The explicit95 V residue periods are on a different affine open and CH-positive vanishes. There is no actual correction for conic cylinders crossing D and no native84/MHS comparison; preserve all original affine and nonsplit-extension tests.',
't361-conic-normalized-quotient-field-guards':'K4K7 has degree24 and supports are independently checked, but coefficient extension is not geometric quotient descent. This tests the field distinction without inferring conic branch field, normalization degree or polarization from mixed tensors.',
}

def main():
    c=read('campaign-code/theory368/scope-design/geometry-context-v1.json')
    a=read('campaign-code/theory368/scope-design/assignment-view-v1.json')
    resolver=Resolver(a['scopes'])
    meta=read('campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json')
    assert meta['status']=='PASS' and meta['completed_requests']==298 and meta['full_Source_calls']==0
    watches={r['request_id']:r for r in meta['requests']}
    consult=read('campaign-code/theory368/geometry/complete-reference-consultation-v1.json')
    variants={r['facet_id']:r for r in consult['facet_context']}
    assert set(F)==set(c['operative_facet_records']) and set(PARENTS)==set(c['parent_records'])
    assert set(AUX)==set(c['auxiliary_test_route_action_records']) and set(CAND)==set(c['pending_candidate_records'])
    current_boundary='Actual current standalone metadata-only retrieval; full owner Source lanes and later post-publication Source watches remain root obligations. Ranking/source proximity gives no theorem or constructor.'
    common=[pin(O/FIX),pin(O/'geometry-exact-receipt-v1.json'),pin(O/'fresh-source-discovery-v1.md'),
            pin(O/'source-selection-v1.json'),pin(O/'source-surprise-addendum-v1.json'),pin(O/'primary-Chow-source-pins-v1.json')]
    def attempt(text,proof,remain,watch,kind='source-mechanism',disp='explained-unchanged-receiver'):
        return dict(kind=kind,receiver_local_work=text,evidence=[pin(O/proof),*common,watch['raw']],
            authority='New written receiver-local reconstruction/source investigation; exact finite antecedents separate. Advisory until root adjudication; no automatic promotion.',
            atlas_disposition=disp,remaining_operand=remain,
            reopening_conditions=['Supply the exact receiver-local missing operand below; changed coefficient, domain, branch, marking, orientation or grading requires comparison.',
                'A watched actual source/producer/guard change requires another later pass; metadata proximity alone does not change mathematical authority.'],
            changes=dict(lines=[],inputs=[],commitment_ids=[]),blocked=False,
            current_metadata_boundary=current_boundary)
    def base(watch):
        return dict(parent_closed=False,full_parent_closed=False,actual_current_watch=watch['raw'],
                    current_watch_boundary=current_boundary,full_Source_watch_still_pending=True)
    parents=[]
    for cid in c['parent_records']:
        p=a['parents'][cid];full=resolver.resolve(p['full_parent']);w=watches['parent.'+cid]
        proof=C if cid in ('compiler-cm-primitive-field-extension','compiler-multi-rees-degeneration','compiler-gale-higher-target-cycle-producer') else Q if cid in ('compiler-global-retained-choice','retained-splitting-parallel-transfer') else V
        row=base(w);row.update(parent=cid,full_original_parent_ref=p['full_parent'],
            original_question=p['question'],completion_test=p['completion_test'],
            preserved_guards=dict(full_original_parent=p['full_parent'],all_fields=p['every_parent_field_reference'],
                 original_tests_and_full_scope_retained=True,new_receiver_guard=PARENTS[cid]),
            all_original_facet_ids=p['all_facet_ids'],all_current_operative_facet_ids=p['current_operative_facet_ids'],
            substantive_attempt=attempt(PARENTS[cid],proof,p['completion_test'],w))
        parents.append(row)
    applications=[]
    for fid,f in c['operative_facet_records'].items():
        proof,text=F[fid];hist=variants[fid]
        for rr in f['owner_receiver_interpretations']:
            v=resolver.resolve(rr['full_interpretation']);cid=rr['parent'];w=watches['facet.'+fid]
            remain=v.get('current_remaining_operand',v.get('remaining_operand',a['parents'][cid]['completion_test']))
            row=base(w);row.update(parent=cid,facet_id=fid,full_original_interpretation_ref=rr['full_interpretation'],
                all_historical_variants_consulted=True,full_historical_variants=hist['full_variant_refs'],
                preserved_guards=dict(original_guard_occurrences=hist['preserved_guard_occurrences'],
                    original_tests_and_operands=hist['preserved_tests_and_operands'],
                    full_current_receiver=rr['full_interpretation'],
                    new_native_guard=text,coefficient='Z for Q/V; rational/K4K7 cycle coefficients for mixed CM; no integral normalization inferred'),
                substantive_attempt=attempt(text+' Receiver '+cid+': '+PARENTS[cid],proof,
                  dict(original_remaining_operand=remain,original_parent_completion_test=a['parents'][cid]['completion_test'],
                       retained_scoped_debt=text),w,
                  kind='construction' if fid in ('t367-full95-punctured-torus-three-skeleton-pinch-hypothesis','t367-weighted-CM7-60-global-models','t367-full95-integral-truncated-Milnor-adapter') else 'source-mechanism',
                  disp='guarded-candidate' if fid in ('t367-full95-punctured-torus-three-skeleton-pinch-hypothesis','t367-weighted-CM7-60-global-models','t367-full95-integral-truncated-Milnor-adapter') else 'explained-unchanged-receiver'))
            applications.append(row)
    candidates=[]
    for fid in c['pending_candidate_records']:
        p=a['pending_candidates'][fid];w=watches['candidate.'+fid]
        vals=[resolver.resolve(v['full_record']) for v in p['variants']]
        row=base(w);row.update(facet_id=fid,full_original_candidate_refs=[v['full_record'] for v in p['variants']],
            all_historical_variants_consulted=True,preserved_guards=dict(original_full_tests_and_variants=[v['full_record'] for v in p['variants']],new_receiver_guard=CAND[fid]),
            substantive_attempt=attempt(CAND[fid],V,dict(full_original_tests=[v['full_record'] for v in p['variants']],broader_parent_tests='All original P1-P9 or CP1-CP9 remain with original carrier and authority.'),w))
        candidates.append(row)
    auxiliary=[]
    for ident in c['auxiliary_test_route_action_records']:
        p=a['auxiliary_requests'][ident];w=watches[ident];operand=resolver.resolve(p['operand'])
        proof=C if ident.startswith(('cp-','prym-')) else Q
        row=base(w);row.update(request_id=ident,full_original_auxiliary_ref=c['auxiliary_test_route_action_records'][ident],
            preserved_guards=dict(all_original_literal_fields=p,original_operand=operand,new_receiver_guard=AUX[ident]),
            substantive_attempt=attempt(AUX[ident],proof,dict(original_operand=operand,original_full_request_ref=c['auxiliary_test_route_action_records'][ident]),w))
        auxiliary.append(row)
    manual=[]
    for ident in c['inherited_manual_source_action_records']:
        p=a['inherited_manual_source_actions'][ident];w=watches['manual-source-action.'+ident]
        resolver.resolve(p['full_action'])
        text='Use the actual four admitted biquadratic maps, with their complete divisor kernels and actual k4=4sqrt2 nu_i nu_j, then externally multiply by the actual normalized CM7 opposite graph divisor. This supplies CH3 on the dimension10 mixed carrier, coefficients in degree24 K4K7 and24 independent rational coefficient classes. The sign of the alternate six-map pushforward is minus after15 odd swaps. It is a new marked mixed extension, not a pureK7 four-slot or standing target construction.'
        row=base(w);row.update(request_id=ident,full_original_action_ref=p['full_action'],preserved_guards=dict(original_full_action=p['full_action'],new_receiver_guard=text),
            substantive_attempt=attempt(text,C,'All primitiveCM types/fields; pure primitive receiver with actual source maps; cubic329/octic/KS graded target correspondences; numeric/integral Betti and polarization marking.',w,'construction','guarded-candidate'))
        manual.append(row)
    historical=[]
    for fid,ref in c['all_other_historical_facet_records'].items():
        h=variants[fid];resolver.resolve(ref)
        historical.append(dict(facet_id=fid,full_record=ref,all_historical_variants_consulted=True,
            full_variant_refs=h['full_variant_refs'],preserved_guard_occurrences=h['preserved_guard_occurrences'],
            preserved_tests_and_operands=h['preserved_tests_and_operands'],
            applicability='Fresh Q/V/CM7 inputs were compared against the full historical record. No identification of carriers, fields, coefficient algebras or filtrations is supplied; historical proof/hostile remains unchanged. Any watched new actual producer with those missing maps requires reopening.',
            historical_only_no_operative_incidence_discarded=True))
    packet=dict(schema='Theory368OwnerReceiverCoverage-v1',owner='geometry',automatic_promotions=0,
        frozen_at_utc=datetime.now(timezone.utc).isoformat(),parent_attempts=parents,
        receiver_facet_applications=applications,candidate_attempts=candidates,auxiliary_attempts=auxiliary,
        manual_action_attempts=manual,all_other_historical_applicability=historical,
        complete_assignment=pin('campaign-code/theory368/scope-design/assignment-view-v1.json'),
        complete_geometry_context=pin('campaign-code/theory368/scope-design/geometry-context-v1.json'),
        full_reference_consultation=pin(O/'complete-reference-consultation-v1.json'),
        metadata_current_watch_receipt=pin('campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json'),
        source_authority_boundary=current_boundary,all_broad_parents_pending=True,
        source_variant_conservation=dict(full_assignment_historical_facet_ids=221,full_assignment_variants=1508,
            geometry_touching_historical_facet_ids=83,geometry_full_variants=519),
        evidence_basis=common,global_mutations=0,Source_instances=0,Git_writes=0)
    assert len(parents)==15 and len(applications)==221 and len(candidates)==6 and len(auxiliary)==31 and len(manual)==1
    resolver.verify_document(packet)
    save('geometry-complete-coverage-v1.json',packet)
    # Run the canonical portable checker without writing outside this owner.
    from audit_coverage_v1 import audit
    all_audit=audit(['campaign-code/theory368/geometry/geometry-complete-coverage-v1.json'],True)
    own_problems=all_audit['problems'];assert not own_problems,own_problems
    own_missing=[x for x in all_audit['missing']['parents'] if a['primary_parent_owner'][x]=='geometry']
    own_missing_inc=[x for x in all_audit['missing']['receiver_incidences'] if a['primary_parent_owner'][x[0]]=='geometry']
    assert not own_missing and not own_missing_inc
    receipt=dict(schema='Theory368GeometryCompleteLocalCoverageReceipt-v1',status='PASS',automatic_promotions=0,
        packet=pin(O/'geometry-complete-coverage-v1.json'),counts=dict(parents=15,receiver_incidences=221,candidates=6,auxiliary=31,manual=1),
        canonical_checker=pin('campaign-code/theory368/scope-design/audit_coverage_v1.py'),
        canonical_global_audit_status=all_audit['status'],canonical_checker_problems=own_problems,
        all_geometry_primary_missing=own_missing,all_geometry_incidence_missing=own_missing_inc,
        other_owners_pending_not_a_local_failure=True,current_watch_boundary=current_boundary,
        root_mathematical_adjudication_still_required=True,official_ledger_closure_still_required=True,
        whole_campaign_closure_claimed=False,all_parent_tests_preserved=True,
        authority='Structural coverage/reference check only; text quality and mathematics are root-adjudicated.')
    save('geometry-coverage-receipt-v1.json',receipt)
    print(dict(status='PASS',parents=15,incidences=221,candidates=6,auxiliary=31,manual=1,global_status=all_audit['status']))

if __name__=='__main__':main()

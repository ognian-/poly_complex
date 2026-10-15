# Theory419 independent geometric review

Advisory only. `automatic_promotions = 0`. Root remains the sole adjudicator.
This review covers the proposed octic records 77/79/88, the NS cellular and
Prym part of 89, and the stated P15 ideal completion. It does not review the
full120 module in 83 or all mathematical claims in the geometry packet.

The reviewed conclusions have no unresolved mathematical blocker within their
stated receivers. Their authority is a written receiver-local proof supported
by exact computations and selective independent reconstruction. None is a
Lean proof, an original integral marking, or a general Hodge reconstruction
algorithm. The candidate packet still requires root integration and corrected
current-operand metadata.

## Octic exceptional transfer

I checked the actual Theory404 center geometry against its local base ideal
`(Aw,Bz,zw)` and the Theory295 group lifts. The two second centers are indeed
unchanged by the first blowup: the restricted center ideal is Cartier. Their
strict transforms occupy opposite exceptional directions. The final 512
projective lines retain their permutation action; their H0 and H2 have no
additional normal-direction character. The blowup summand maps are natural
under the lifted holomorphic actions because Gysin is complex oriented and
the exceptional tautological Chern class is invariant. This agrees with the
explicit blowup maps in [Schreieder, Theorem 2.4.1 and section 2.4.2](https://www.math.uni-bonn.de/people/schreied/thesis.pdf).

The four character exclusions can be reconstructed without trusting their
aggregate dimensions. For odd n, the selected coordinates are
`(t0,t1,f2,f3)=(-n,-n,2n,2n)`. At the first center the deck constraints force
`f0=f1=0`, excluding primitive T cohomology; the ambient line is killed by
the minus factor. At the w=B second center and the final center, the finite
w=0 permutation representation requires `t0+t1=0`, contrary to `-2n`.
At the z=A second center the only potentially nontrivial Kunneth term gives
surface-curve character `(-2n,2n,2n)`, which fails the sum-zero condition.
The other two Kunneth lines are killed. These arguments retain all component
permutations and explain the actual zero selected exceptional space.

The relative centers are smooth and proper on the stated smooth parameter
base. Rational idempotent ranks in their local systems are locally constant,
so the Fermat calculation extends on that connected base. The minus factor
is self-adjoint and idempotent *after* the group average: its square lies in
the averaged group. It is not a standalone order-two operator on arbitrary
cohomology. This justifies the orthogonality statement used in the pairing
comparison.

For selected v, `p*v=q*q_*p*v`; hence the proper degree64 map gives
`Gamma_* Gamma* v=64v`. Equality of source and target selected ranks supplies
the other inverse identity. The strict-transform versus total-pullback
qualification is essential: their cohomological difference lies in the
exceptional kernel, which the selected projector kills. No Chow equality,
unselected inverse, or integral unimodularity follows.

## Two explicit equation cycles and the de Rham input

`independent_octic_and_ideal_v2.py` verifies the actual weighted elliptic
curve equation and the differential identity by polynomial reduction in
`Q[d,z,x]/(d^4-2d^2+2,z^8-x^8-1)`. This uses implicit differentiation and
cleared polynomial identities, independently of the producer function-field
implementation. Erasing the second holomorphic character fails the check.
Both actual holomorphic coefficients are nonzero.

The graph's mixed class represents the degree6 isogeny on elliptic H1 under
the cup pairing. Its two opposite-type terms have nonzero coefficients since
the holomorphic and antiholomorphic eigenvalues have product6. Pullback by
the actual degree16 quotients and projection with the two disjoint Fermat
surface characters leaves four distinct nonzero source characters. There
is a unique tensor origin for each, so cancellation cannot remove them.
The nonzero classes `D0+i D1` and `D0-i D1` have disjoint character supports;
their pairing is -1/2. Therefore the two rational projected graph-surface
classes are independent. The selected transfer preserves that independence.

The argument that they span V1 uses more than a dimension match: the cycle
families have flat classes along the actual rigidified isogeny germ, their
origin classes lie in the exhausted rational four-space of Theory293, and
Theory294 characterizes its flat Hodge plane along this germ. The retained
origin map and matching d branches are necessary; tangent slope alone would
not identify the branch. With those inherited inputs the spanning inference
is valid. The exact ordered 2 by 2 rational change of basis is still missing.

The analytic Gauss–Manin argument is also coherent. Form reduction fixes the
connection; the actual map fixes its first pullback row to `(lambda,0)`.
Functorial horizontality and nonzero target off-diagonal connection entry
then determine the second row uniquely. The saved residual and determinant6
check that formula. This is a de Rham comparison on the specified open and
branch. Relative endpoint terms and integral Betti normalizations remain.
I inspected this derivation and implementation, but did not claim an
independent reconstruction of the full rational second-row matrix.

## Independent NS intersection and Prym reconstruction

The based paths in the certified Theory416 proposal are upper-whiskered
counterclockwise puncture loops. Their planar order -1,0,1 agrees with the
outer permutation, and their lifted rose compactifies by actual ramified
disks. This identifies the cells with the named cover rather than an abstract
genus49 surface. The right deck action preserves the cyclic order, extends
over the caps, and induces the stated chain maps.

The independent cup calculation uses a different construction from the
producer's vertex formula. I solve for closed graph cochains dual to its
named integral cycles, subdivide every face edge at a midpoint, and cone the
face to a center. The Alexander–Whitney triangle cup formula sums to

    - sum_edges c(edge) * (d(potential_before_edge) + d(edge)/2).

This reconstructs the full cup matrices from face boundaries. The result
is the inverse of the saved homology intersection matrix when using the
`rotation after reversal` face-walk orientation. Those walks orient the
caps oppositely to the positive thickened ribbon. Reversing the cap
fundamental orientation yields the usual `-J^-1` relation for dual
cochains. Thus there is no substantive sign discrepancy, but that global
orientation choice must accompany any later period/positive-polarization
comparison. All five quotient pairings are integral and unimodular.

The original central double cover's eta is independently reconstructed
from actual lifted edge endpoints. It kills capped boundaries, is nonzero,
and annihilates the index-two pushforward lattice. Its actual primitive
anti-kernel has rank48 and restricted elementary divisors2. This proves the
stated induced type `(2)^24` on the connected Prym and the integral half form.
The source formula `K-perp/K` applies to this embedded kernel with the actual
intersection form; its hypotheses were read in source2609.17703v1.

The extension is checked separately in `independent_tower_v2.py`, without
importing producer routines. Direct dart successor formulas reconstruct all
five quotient face sets. Their face-cone cup products agree with the saved
forms. The four pushforward kernels have types `(1,1,1,2)`,
`(1,1,1,2,2,2,2,2)`, `(2)^12`, `(2)^24`. Riemann–Hurwitz gives branch degrees
8,8,0,0, and the edge-switch cochains fail compact closure on exactly eight
faces for each ramified map. The compact mean/detail ranks therefore have
actual branch geometry behind them. They are rational orthogonal summands,
not an integral direct sum or a product of principally polarized varieties.

## The P15 ideal is complete in its precise receiver

The regularity argument is valid for this smooth abelian threefold embedded
by L of type(1,4,4). Positive twists give 4-regularity of `i_*O_A`; the saved
degree4 full-rank minor and previous degrees2,3 give normal generation.
The ideal is 5-regular, while `H4(I_A)=H3(O_A)` blocks 4-regularity. Higher
ambient groups introduce no extra exception in P15. Propagation and
multiplication use [Stacks, regularity lemmas 33.35.10–12](https://stacks.math.columbia.edu/tag/08A2).

I independently substituted every one of the 392 inherited generators into
the exact characteristic-zero factor ring, using an absolute number-field
presentation and embedded Singular normal forms. All vanish. At a different
good split prime151, with c=56 and zeta3=32, a separate Singular `std`
calculation gives quotient dimensions128,432,1024,2000 in degrees2–5.
All required factor minors remain nonzero. Exact containment supplies the
lower bound, modular rank the upper bound, and 5-regularity propagates ideal
equality. Thus the 8 quadrics and 384 cubics really generate the full
saturated characteristic-zero ideal. A characteristic-zero Groebner degree
bound does not follow from the modular basis. There are exactly256 required
additional cubic generators; an explicit minimal subset and syzygies remain.

## Other bounded checks and limitations

I checked the actual same-W reciprocal branch equations and their retained
formal inverses, and the CM11 infinity blowup formulas. They preserve their
finite-order/global distinctions. In particular order-zero CM11 horizontal
exceptionals carry the functions ±2r and cannot be discarded from localization
or Bockstein constructions. The original compact Gysin map remains a separate
input. I also checked the CM15 product-carrier obstruction: simplicity of
the fourfold target forces Hom(J5,X15)=0, so a map from C5^2 times an independent
carrier factors through the other Albanese factor. This does not exclude
general codimension-two correspondences or nonproduct carriers.

The crystalline constructors, full120 module, cubic order5 computations,
CM19 full automorphism classification, and other geometry claims did not
receive a full independent computation in this bounded review. Reading the
packet does not grant them independent reconstruction authority.

Remaining original interfaces include the ordered octic marking matrix,
original24 Pham/period normalization, integral saturation and denominator
bounds, bad-fiber extension, original NS18/K3 H2/product134 cochain and cup
maps, positive period metrics, explicit intermediate quotient equations,
polarized product-isogeny data, same-object global Ext and reduced
semiregularity, and original CM11 localization/Bockstein chains. The distinct
coupled fivefold polarization has not been replaced by type(1,4,4).

The historical `actual_receiver` field in candidate v2 still called the
selected inverse correction missing. Root was notified to qualify this as
predecessor text in the next operative packet. No mathematical result should
reopen that completed selected operand or silently close a broader parent.

# Theory410 geometry: actual maps, nonfree deformation modules, and retained descent

Baseline `e75655eaac64d1431cc09ae1f9b03b33b9396e29`. The root froze the blind packet before opening mathematical execution. The prospective geometry queries precede constructor choice; source reads are pinned separately. This is an advisory written and computational packet, not an authoritative atlas change or a kernel-checked Lean proof. All 27 original tests and their full literal consumers remain attached. Completed NS174, integral Hodge40, the six actual W image rings, actual old Hermitian maps, and earlier CM exclusions are inputs rather than new discoveries. No broad parent is closed by a local construction.

## 1. The same nonzero W: Ext1 and a genuine resolution overlap

At the six previously identified completed boundary points, use the actual normalization-pushforward module B=k[[r,k]] over R=k[[r,u,v,s]], with image u=rk, v=k^m, s=k^(m+1). There are four m=2 and two m=3 points. Let T be the companion matrix for k^m=v on 1,k,...,k^(m−1). The inherited finite resolution is the matrix Koszul complex of uI−rT and sI−vT. Its exactness, and the fact that this is the normalization module rather than O_W, are necessary inputs.

After applying Hom_R(-,B), set D=(kI−T)^t and e=(1,k,...,k^(m−1))^t. Then ker D=Be. The quotient P/Be, P=B^m, is free, using the projection π which subtracts the first coordinate times e. A degree-one cocycle (a,b) satisfies D(k^m a−r b)=0. Since (r,k^m) is a regular sequence in B, its images in P/Be have the form (r z,k^m z). Thus cocycles are freely parametrized by (z,b0,c0) in B^(m−1)⊕B². Boundaries give the presentation

    E = vertical_stack(πD, r row0(D), k^m row0(D)).

Removing column0 through the exact relation Ee=0 and performing unit pivots reduces E to the single relation

    (m k^(m−1), −r, −k^m)^t.

Adding k/m times the first row to the third splits off a free coordinate. The remaining quotient B²/(m k^(m−1),−r) is the ideal (r,k^(m−1)), via the row (r,m k^(m−1)). Therefore

    Ext1_R(B,B) = B ⊕ (r,k^(m−1)).

The exact program checks m=2,3 and a changed algebraic control m=4. The new information for m=3 cannot be replaced by the old m=2 example. The double dual is B², and its quotient by Ext1 has length m−1. The six specified points therefore contribute local defect lengths summing to8. This is not an increase of8 in a global Ext dimension: global sections and local-to-global differentials have not been computed. The formula uses characteristic zero, or at least invertibility of m; the row operation is invalid in characteristic dividing m.

There is also an actual overlap with a smooth graph resolution. On r≠0, k=u/r and the module is cyclic, with regular sequence

    f=v−(u/r)^m,  g=s−(u/r)^(m+1).

The old presentation on the generator row (1,k,...,k^(m−1)) has last A relation −r f. Its first m−1 C relations are k^j(g−k f); its last is k^(m−1)g−(v+k^m)f. These exact identities identify the finite normalization resolution with the graph Koszul description on this open. They supply a concrete gluing operand, but do not cover r=0, every self-intersection, the full Atiyah cocycle, or the global reduced Kuranishi image. The conductor-localization mechanism of2609.12854 is used on the actual W module; the perfect-object requirement of Buchweitz–Flenner is retained. No compactified-Jacobian curve module substitutes for W.

## 2. An explicit odd isogeny to the twisted Weil-restriction target

Retain the actual Hermitian curve H:X^28+Y^28+Z^28=0 over K=F729, with multiplicative generator g, i=g^182, c=g^13. The old maps p:H→C7 and q:H→E have degrees56 and98, where C7:y²=x^7−1 and E:y²=x³−x. Write U=(X/Z)^14, V=(Y/Z)^7, W=U/i. Then

    q=(2(W+1)/V², 4(W+1)/V³),  W²=V⁴+1.

The actual correspondence F_M=q_* M_* p* for M=M12 M23 is divisible by2 as a homomorphism; φ=F_M/2 is the inherited actual integral map, with norm9 and a fully evaluated 2×6 matrix on J7[2]. This division is via quotient factorization, not division of coordinate functions.

Put α=g^91, so α⁴=−1, and let

    j:E→E′, (x,y)↦(α²x,α³y),  E′:y²=x³+x.

Set γ=jφ and ψ=γ+γ^(27). Coefficient conjugation has order2 on K/F27, so ψ is an actual homomorphism J7→E′ over F27. Its Weil-restriction adjoint is an actual F3 homomorphism

    f:J7→Res_F27/F3(E′),

whose geometric components are ψ,ψ^(3),ψ^(9). This is now an explicit correspondence recipe for the target that previously had a Tate-theoretic existence proof.

Here is a check independent of merely asserting descent. In the E′[2] basis transported by j, Frobenius3 is J=[[1,1],[0,1]]. Let A be the inherited full source Frobenius matrix and G the actual φ matrix. Then

    C=G+J G A^(−3),
    B=vertical_stack(C,J C A^(−1),C A^(−2)).

The exact program verifies J C A^(−3)=C, rank B=6, and BA=T B for the cyclic twisted target Frobenius T. A positive-dimensional kernel would have a positive-dimensional reduced abelian identity component and hence nonzero geometric2-torsion, since the characteristic is3. Thus injectivity on full2-torsion forces a finite kernel. Equal dimensions make f an isogeny. Its finite kernel has no2-primary part, so its degree is odd, including possible3-primary inseparability. Adding twice an actual γ before taking the trace is a changed-valid construction with the same mod2 certificate. Dropping the trace loses the supplied F27 descent; replacing E′ by E changes the target Frobenius and invalidates this argument.

The norm is also newly evaluated for this particular trace. Direct rational-function identities give

    j^(-1) j^(27) = −iota,  iota(x,y)=(−x,i y),
    q^(27)=T0−q,  T0=(0,0).

The translation T0 disappears on Jacobians. The lift L=diag(1,g^26,1) satisfies qL=iota q. Hence, after identifying E′ with E through j,

    ψ = (F_M+F_N)/2,  N=L M^(27).

The actual fixed-point intersection computation on all56×98 deck products gives mixed H1 trace−12, Rosati pairing−6, and norms36 for F_M and F_N. Consequently ψψ†=[15]. Eight exact fixed-scheme controls check the fast trace rule; all nonsemisimple cases use the fixed-scheme computation. This scalar15 is the norm of one elliptic map, not the degree of f. The full quaternionic composition matrix, exact odd degree, expanded half-map equations, delta7 quotient, and original NS/state receiver are still pending. The complex polarized singular-value formula from2610.06518 is not transferred to this finite-field setting without its hypotheses.

## 3. CM15: complementary quotient maps on one real donor

On D30:y²=x^30−1 over Q(i), define

    q+(x,y)=(x²,y),  q−(x,y)=(x^(−2), i y/x^15)

with target C15:z²=t^15−1. Both maps have degree2. For ω_j=t^(j−1)dt/z, j=1,...,7, their pullbacks have coefficients2 and−2/i and characters respectively

    {2,4,...,14},  {13,11,...,1}.

Together these are all14 holomorphic characters of D30. Under x↦−x the two subspaces have opposite eigenvalues. Invariance of the cup pairing forces cross pairings to vanish. Thus Φ=(q+_*,q−_*):J(D30)→J15² is an actual polarized isogeny with ΦΦ†=2I and degree2^14. D30×D30 now supplies four independent actual H1 maps to the same J15; this is an executed complementary-Prym mechanism from2609.32065.

It still does not produce the required exceptional switch. For a map to J15 formed from a q+ + b q−, the pushed curve class is2(a²+b²)[C15], because its alternating form has that scalar and zero cross term. Product/Pontryagin surfaces from the two donor factors therefore remain multiples of the old paired-support class. All twelve exceptional supports vanish on this declared family. Nonproduct surfaces, non-tautological cycles and other maps remain live. Independent H1 maps are a necessary operand, not proof of a nonzero exceptional class.

## 4. CM19: a complete residue filter and a recovered historical guard

The new census treats every λ∈F191\{0,1}, with exact degree-one and degree-two extension character counts. For188 of the189 residues the discriminant is nonsquare and trace²/determinant is nonintegral. The existing rank-one E-linear criterion therefore excludes the specified CM19 factor after finite extensions for donors with those good reductions. This is a new complete residue filter, not a universal donor exclusion.

The unique residue not excluded by that conjunction is96=1/2 mod191. Historical reopening matters here: Theory402 already constructed the exact harmonic λ=1/2 donor as v²=s^38+1 and found the two quotient CM types {2,4,...,18} and {1,3,...,17}. All18 E-linear relabelings fail the required type {1,2,4,5,7,8,9,13,16}; Theory392 also rejects the standard C19 type. That old construction receives no new execution credit. The census does not turn it into a new eligible donor. Nor does congruence λ≡96 identify every rational λ with1/2. The remaining residue class, other primes and donor families are explicit reopening conditions.

## 5. CM11: a real Kummer cover and a descent separator

The completed55-term Bloch prechain with boundary4D, and trace boundary4T, is an input. On its actual C11² carrier introduce

    y²=x^11−1, t²=s^11−1, z⁴=x−s,

on the open x−s≠0. The function x−s has valuation1 along the generic diagonal, so this is a degree4 Kummer cover, not a globally trivial fourth power. In characteristic3 its derivative4z³ is a unit on the open. Over F9 the deck generator is z↦i z; Frobenius3 sends i to i^(-1), so the descent/orientation action must be retained. Replacing the function by its reciprocal changes the Kummer class sign. Actual changed-point checks are included.

The required ζ11 and μ4 coexist over F59049. However, evaluating a quartic character there on an F243 scalar gives only1, because (3^10−1)/4=61(3^5−1). Thus those finite-point evaluations cannot select the global etale detector; the cover itself is nontrivial. The proper oriented Gysin realization of all55 terms in the frozen detector basis and the integral Bockstein comparison remain uncomputed. Boundary4T alone does not select a preimage, consistently with the root blind separator.

The source2609.29011 supplies a useful orthogonal Kummer warning, executed on the actual C11 rather than a generic invented curve. C11 and its quadratic twist y²=2(x^11−1) have F243 point counts364 and124. Their Weil polynomials are T^10+24T^5+243 and T^10−24T^5+243; hence the Jacobians are not F3-isogenous. Their Kummer quotients are F3-isomorphic: over F9 the twist cocycle is[-1], which acts trivially after quotienting by inversion. A Kummer match therefore cannot identify the original F3 etale/coefficient receiver. No false assumption that Aut(C11)={±1} is used.

## 6. Semilinear A5 and original C11 receivers

The new C11 pass restores the coefficient Frobenius that an F3 matrix alone hides. On the original marked rank10 crystal after unramified extension, F=Aσ and V=Bσ^(-1), with A and B defined over F3 modulo3 and nilpotency5 there. Thus F^5(M)⊂3M and V^5(M)⊂3M. The additive geometric series give inverses to1−F and1−V on the complete Witt lattice. They are continuous Z3-linear operators, generally not W(F3^d)-linear. Exact F3-linear models in extension degrees1,2,3,5 check this distinction.

For r≥1 the original Nygaard domain is N^r=3^(r−1)V(M). Under its additive parametrization by M, inclusion−F/3^r becomes3^(r−1)V−1, again invertible. This proves only that specified linear/additive Nygaard model. It does not construct a total filtered crystalline complex, singular Witt tower, full95 map, or solid/physical receiver.

For actual A5=J(y²=x^5−1), the inherited de Rham F has cube zero. Its positive exterior powers are nilpotent after any finite unramified residue extension, so their additive1−F maps are invertible. In exterior degree0 the map is1−σ, whose F3 kernel and cokernel both have dimension1, independently of extension degree. The cokernel is measured by the finite-field trace. Treating σ as the identity instead would give dimension d and fails the changed d=2,3,4 tests. The positive-degree unscaled integral statement follows by completeness; no divided-F Nygaard or total chain conclusion is inferred for A5.

## 7. The actual octic thick crossing is a singular blowup

The changed octic boundary has the actual regular-sequence ideal(q,z^8), not its reduced support(q,z). Its blowup charts are qv=z^8 and q=z^8u. The first is an A7 surface singularity; the second is smooth. The regular toric resolution has consecutive rays

    (1,0),(8,1),(7,1),...,(1,1),(0,1).

Adjacent determinants are1. In the indicated exceptional order the intersection matrix has diagonal−1,−2,...,−2 and adjacent entries1. The full ideal pulls back with exceptional multiplicities8,7,...,1. Its square is therefore−8. Replacing the divisor by the reduced exceptional sum gives−1 and loses7. Changed exponents n=1,3 verify the formula−n. This is a direct normal-cone/multiplicity implementation of2609.18454 on the actual changed boundary. It supplies local refined-intersection data; it does not identify all global blowup divisors or the original24 marked columns.

## 8. Same moment carrier: universal holonomy detects derived specialization

Work on the SAME local cotangent moment Lagrangian L=T5×S2, with the previously supplied local brane hypotheses. Over R=F2[q,q^(-1)], take the rank-one system with holonomy(q,1,1,1,1). Its cellular complex is the Koszul complex of(q−1,0,0,0,0), tensored with H*(S2). There is an explicit contraction h satisfying dh+hd=(q−1)I. Hence every generic specialization q≠1 is acyclic.

Over R the cohomology consists of32 copies, in the recorded degrees, of R/(q−1). At q=1, derived specialization of the free complex has64 Betti generators. Ordinary specialization of its cohomology sees only32; the missing32 are the Tor contribution. This is a precise bridge between local-system variation and derived base change on an actual recurring carrier. It does not establish a physical response, the six constrained insertions, original ambient bubbling control or a quilt/Cech comparison. The local-system differential mechanism from1712.02252 is executed, while its global Floer hypotheses remain guards.

## 9. A fixed nodal theta line really descends

Specialize the actual Ferrand nodal construction to normalization E:y²=x³−x, p=O and q=(0,0). The compactified parabolic normalization chart is P(O_E⊕P_q), P_q=O_E(q−O). Its boundary sections are identified after translation τ_q of the base. Explicitly

    τ_q(x,y)=(−1/x,y/x²),  τ_q²=id,  div(x)=2q−2O.

The inherited projective chart parametrizes lines; therefore O(1)|S_q=P_q^(-1). Here, specifically because q has order2, div(x) gives the retained identification P_q^(-1)≅P_q. The candidate

    Θ=O_P(V)(1)⊗π*O_E(O)

has boundary restrictions O_E(O) and, after pullback by τ_q, τ_q*O_E(q)=O_E(O). These are actual line-bundle identities. Choosing their nonzero scalar identification gives descent through this fixed Ferrand pinch. O(1) alone fails: its restrictions are O and the nontrivial P_q. Tensoring by a rigidified base Pic0 line is a changed-valid family, but the boundary scalar remains data.

This construction uses the actual conductor descent and rigidification mechanisms of2609.12854 and2610.01829. It does not establish a simultaneous cusp-jet descent, identify a complete fine moduli stack, or produce the original universal15/6 map. The explicit q2-torsion isomorphism cannot be silently dropped for arbitrary q, and this curve-moduli chart is distinct from the fourfold W module.

## 10. Cubic329: all proper CI links preserve the old span

Let S be the supplied cubic scroll in the literal cubic fourfold. Suppose a proper complete-intersection liaison by divisors of degrees d,e decomposes, with all fundamental-cycle multiplicities retained, as current surface plus residual. Then

    [current]+[residual]=de h².

If the current class is a h²+b[S], the residual is(de−a)h²−b[S]. Induction proves that every finite chain of such proper CI links starting at S stays in Z h²+Z[S], regardless of the link degrees. The changed sequences in the program check the recurrence; the unbounded statement is the written induction, not a finite search claim. This sharpens the previous two-example obstruction. It says nothing about excess links, arbitrary component selections, non-CI operations or non-tautological categorical objects. An actual outside-span surface remains a live producer request.

## 11. Changed root and crosslane producers

The root fixed-catalog Chow theorem is a substantial new input. In the subgroup generated by348 divisor×fixed-F products, two fixed point axes and W,sigmaW, vanishing integral Hodge134 coordinates force both graph coefficients to vanish by primitive transverse independence, then both axes and the divisor c1 classes by Kunneth. Since Pic0(K3)=0 and integral c1 is injective, the divisor relations are principal. This gives an additive Chow-valued inverse on that exact352-generator catalog, with312 integral relations. The explicit q_anti0/q_anti1 witness supplies one real relation family. It does not identify arbitrary CH2, replace the fixed points, or make correspondence composition functorial. In particular equal cohomological characters of Pic0-twisted W sheaves or A-translates do not automatically put their Chow differences in this catalog. Fold may use the catalog equality test only after verifying that membership.

The integral and analytic lanes now supply an actual compact curve quotient Jac(C6)→B=E_zeta², with connected kernel and induced alternating type(2,12), while preserving its original lattice marks. B alone cannot map with rank4 to compiler A=Eplus(non-CM)×Eomega: Hom(E_zeta,Eplus)=0. However, the separately verified actual trigonal map from w=v², w³=x(x²−1)(x²−4), gives Eplus coordinates

    T=(w²+c²x²)/(c x w),
    Z=(x⁴−4)(w+c x)/(c² x w²),  c³=3,
    Z²=(T+2)(T³−3T+10/3),
    pullback(dT/Z)=(2c/3) dx/v²−(2c²x/3) dx/v⁴.

This map has degree8 on C6 and lies in q2/q4, not q3. Pairing it with a primitive q1/q5 Eomega quotient gives a surjective Jac(C6)→A at the actual symmetric λ0. This is actual mixed-sector geometric H1 existence, while effective Eomega equations, its normalized identification with compiler Eomega, all original integral134 pullbacks, cochain/cup comparison and generic λ transport remain. There is no scalar target deck action on non-CM Eplus. The CM15 and simple CM19 receivers still require their particular factors: maps from B land only in CM3-compatible isogeny factors, not arbitrary required exceptional supports.

For common conic fields, the geometry lane preserves its bounded13-minute monolithic factorization attempt as an attempt with no nonexistence conclusion. The root subsequently produced four exact first-family roots inside the existing degree64 second-conic field, with the fixed complex embedding checked by disjoint high-precision balls. That changes the practical constructor route: use one shared-place seed and its actual symmetry orbit, rather than force every root into a large extension. The root has now completed both literal retained-target ideals in the same K192 complex place: each has quadratic kernel1, cubic kernel4, a smooth conic, prime saturated multiplicity-one ideal, and all28 degree6 residue functionals matching the original22 marks. These completed outputs are pinned in the consumer file. This is a real individual inverse construction beyond signed NS recipes. It still does not establish family monodromy or specialization of the full18/84/134 markings. Independent root review remains required.

## 12. Remaining frontier and authority

The strongest new receiver operands are the nonfree same-W Ext1 modules and real resolution overlap, the actual twisted trace isogeny with norm15, complementary CM15 donor maps with an explicit exceptional-support obstruction, and the universal-holonomy derived-specialization calculation. Arithmetic Kummer descent, semilinear Frobenius, the octic thick blowup and fixed nodal theta descent make previously implicit guards executable as exact research programs.

Full global W Ext/Atiyah/reduced obstruction, full original marked cochains, effective mixed elliptic maps, CM exceptional nonproduct cycles, the CM11 oriented realization, global octic24 columns, original Floer responses and universal conductor/solid interfaces remain persistent. Routing thousands of inherited consumers through these mathematical families adds zero independent execution credit. There is no new native operation, registered service or Lean theorem in this geometry packet; separately callable services require root adoption and their own positive/changed-valid/hostile contract tests.

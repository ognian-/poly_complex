# Theory315 — coherent relative Thom chains and a local algebraic comparison

This is a constructive extension of the finite Theory314 geometry, at
baseline `6ad629b9e1cdc4e23a3ef273299922ff79f950f2`. The independent
[blind reopening](theory315-orthogonal-blind.md) preceded source intake.
`automatic_promotions=0`; main receiver-local adjudication is separate.

## 1. The actual larger receiver

Let B be the oriented non-product derived-star 4-ball of Theory314, with
its explicit reverse-inclusion barycentric order. Its 20,161 nonempty
simplices, integral transported Thom cocycles and coordinate face strata
are unchanged. Write R for its literal boundary subcomplex, not a newly
asserted geometric boundary on each simplex. For every retained address I
fixing zero, one or two coordinate poles define

    C_I = C_*(B intersection F_I; Z)
          / C_*(R intersection F_I; Z).                     (1)

Each fixed face retains its address even when its chain group is zero.
The executable also supplies the absolute version R=empty. In contrast
to Theory314's small generated admissible submodule, (1) accepts every
integral simplicial chain of the supplied face stratum, including chains
whose individual boundaries fail proper-intersection admissibility.
It therefore needs coherent face operations rather than false strict
interchange. This is a changed receiver, not a claimed extension of the
general admissible-chain moving theorem.

The relative modules are free on the simplices not contained in R. A
canonical representative is obtained by deleting R-supported simplices.
Every operation below preserves the quotienting subcomplex separately;
there is no choice-dependent representative or hypothetical contraction.

## 2. Native cup-one correction and its boundary compatibility

For closed integral 2-cochains alpha,beta put

    H(0123) = alpha(013) beta(123) - alpha(023) beta(012).     (2)

Then

    dH = alpha cup beta - beta cup alpha.                    (3)

For completeness, the five summands of dH on01234 are

    alpha124 beta234 - alpha134 beta123
      - alpha024 beta234 + alpha034 beta023
      + alpha014 beta134 - alpha034 beta013
      - alpha014 beta124 + alpha024 beta012
      + alpha013 beta123 - alpha023 beta012.

Substitute `alpha_ijk=alpha_0jk-alpha_0ik+alpha_0ij` and the corresponding
beta identities for triples not containing0. All terms cancel except
`alpha012 beta234-beta012 alpha234`. This is a universal identity in a
commutative coefficient ring. The new Lean kernel checks exactly this
coefficient calculation; the implementation additionally checks all100
pairs from a spanning set of closed cochains on the standard4-simplex.

Use the inherited front cap

    gamma cap [v0,...,vk] = gamma([v0,...,vr]) [vr,...,vk].

Its elementary boundary expansion gives

    boundary(gamma cap c)
      = (-1)^r (gamma cap boundary c - dgamma cap c).

Consequently `h=H cap`, of chain degree-3, obeys

    boundary h + h boundary
      = beta_cap alpha_cap - alpha_cap beta_cap.             (4)

This supplies both an explicit homotopy and its full boundary compatibility,
not merely agreement on cycles or agreement of scalar observers.

### Support and relative descent

The transported cocycles have terminal support: a nonzero alpha(ijk) puts
vk in its selected face, after which every later vertex remains in that
face. The first term of(2) puts v3 in both selected faces. The second puts
v3 in alpha's face and v2 in beta's face, hence also v3 and its tail in
beta's face. Thus h lands literally in the face intersection. All caps and
h produce suffixes of their input simplices, so inputs in any supplied
relative subcomplex remain there. This proves descent to(1).

The finite model satisfies these premises over Z by the inherited explicit
transported cocycles and vertex order. The general two-coordinate theorem
requires closedness, support and preservation as premises; it does not
claim that an arbitrary triangulation or arbitrary cochains satisfy them.

## 3. The all-chain corrected total differential

Let p be the number of fixed coordinate directions. A k-chain has total
degree `k+p`. Let f be the cubical alternating zero-minus-infinity cap
operator. For p=0 define h_tot to have corner component

    (h_tot)_(z=e,w=e') = epsilon_e epsilon_e' h_(e,e'),
    epsilon_0=+1, epsilon_infinity=-1;

and let h_tot vanish on the already fixed components. Equation(4) implies

    f^2 = boundary h_tot + h_tot boundary.

The corrected differential is

    D = (-1)^p boundary + f - h_tot,       D^2=0.             (5)

Each summand has total degree-1. The closed even caps commute with ordinary
boundary, so its signed cross terms with f cancel. The correction raises
p by2, so its boundary cross terms are exactly the negative of the displayed
f-square. Products f h_tot, h_tot f and h_tot^2 vanish because they would
fix more than the two available directions. This proves(5) on the whole
absolute complex and, term by term, on every preserved relative quotient.

No all-dimension or all-number-of-coordinates theorem is inferred: with
three directions there are new face/homotopy terms, requiring additional
coherence. Nor does(5) alone identify the resulting homology with a general
geometric invariant or with the cohomology computed by Kimura's limit model.

### The correction is necessary on an actual relative chain

For Theory314's hostile top simplex s and corner vertex v the exact results
remain

    beta_cap alpha_cap s=0, alpha_cap beta_cap s=+[v],
    hs=0, h boundary s=-[v].

Thus the uncorrected total differential squares to `-[v]`. The vertex v is
not in R, so merely passing to the relative quotient does not remove the
failure. The actual boundary homotopy cancels it in(5).

By contrast, hB=0 because a 1-chain cannot be supported in the
zero-dimensional corner, and h boundary B=0 follows from(4) and the
previously constructed commuting caps of B. Hence the old submodule
generated by B, its boundary, the two face disks, their boundaries and
the corner retains its old strict differential. The new law is carried
by explicit coherence on new chains; no old ontology is rewritten.

## 4. An actual algebraic-to-relative-chain comparison

Fix distinct finite integers a,b, with |a|,|b|<=100 in the service. On
`X=P1_x` let `f(x)=(x-a)/(x-b)`. In the algebraic cube
`square=P1_z minus{1}`, let W be the graph of f. Its closure in
`P1_x times P1_z` has homogeneous equation, using x=X1/X0 and z=Z0/Z1,

    Z1 (X1-a X0) = Z0 (X1-b X0).                          (6)

The Möbius determinant is a-b, nonzero. The projection to each factor is
an isomorphism; its inverse parametrization is
`j(z)=((bz-a)/(z-1),z)`. The fibres at z=0,infinity are the distinct
simple points x=a,b. At z=1 equation(6) forces X0=0, so the deleted point
is exactly x=infinity. Therefore W is an actual admissible integral
codimension-one higher-Chow chain in `z^1(P1,1)`, and

    d_cube W = [a]-[b].                                   (7)

This uses the same elementary graph construction already present in the
Theory312/313 calibration; it is not claimed to be a new rational-equivalence
theorem. The new constructor supplies its explicit boundary comparison into
a named relative topological receiver.

Use the oriented octahedral2-sphere K from Theory313. Under radial projection
to the unit sphere and `z=(X+iY)/(1+Z)`, north is0, south is infinity and
the equatorial vertex0 is1. This identification is orientation preserving
near north and globally semialgebraic. Composing with j yields the actual
triangulated graph closure, relative to its deleted point j(1).
The oriented fundamental chain eta has eight triangles and ordinary
boundary0. The normal Thom cocycles have values+1 on(0,1,north) and-1
on(0,1,south). Taking the inherited oriented coefficients into account,

    T0 cap eta=+[north], Tinfinity cap eta=+[south].

The cubical face difference is therefore exactly the image of(7). Sending
W to eta and its two point faces to their displayed vertices gives a chain
map from the following explicitly regraded free two-term generator complex:
place W in degree2 and its point faces in degree1, with differential(7)
unchanged. These are not the ordinary Bloch cube degrees1,0. The target uses
total degree k+p, hence eta has degree2 and the fixed-face vertices degree1.
This explicit unsigned regrading is not the conventional suspension (which
would change the differential sign). With this grading, the map lands
in the relative Betti/face total complex. The ordinary-boundary column is
zero on eta and the points, while the cubical boundary is nonzero. This is
a genuine, explicitly realized forward comparison over Z on a supplied
local model. It supplies no inverse from arbitrary PL chains, no relation
between the non-product ball and a Chow class, and no general moving map.

## 5. Executable and formal authority

`apoly/theory315_geometry.py` exposes `RelativeThomComplex` for all native
chain states and `receive_packet` for exact JSON input. The latter accepts
only `Theory315RelativeChainInput-v1`, model `theory314-derived-ball`, four
distinct-pair integral endpoints bounded by100, the named relative
subcomplex boundary/empty, and either a named ball/boundary/hostile chain
or collected explicit vertex-ID rows. It reconstructs endpoint maps and
the native model, rather than treating raw input as a verified earlier
service envelope. Booleans, floats, duplicate rows, invalid order/support,
wrong addresses, unknown fields and forged model names are rejected.

The frozen JSON retains all433 vertices, all20 nonzero native h table
entries, stratum ranks, the actual hostile relative differential and its
boundary-homotopy output, and both algebraic graph and topological boundary
data. The verification totals are:

- 80,644 homotopy identities and80,644 literal support checks;
- 20,228 absolute and10,116 relative basis-generator D-square checks;
- 30,336 separate relative-subcomplex preservation checks;
- 20 nonzero homotopy cases and2 genuinely noncommuting simplices.

All10 unit tests pass, including omission of the correction, failure after
dropping cocycle closedness, nontrivial integer combinations and exact
receipt regeneration. Run the absolute-path Sage/Python wrapper documented
in Theory314; direct invocation without its compatibility wrapper was
rejected by the host loader, not by a mathematical check.

`EnvLean/Theory315Geometry.lean` compiles two kernels: the cup-one
coefficient identity and the abstract corrected two-face square in an
endomorphism ring. Their reported axioms are respectively
`propext, Quot.sound` and `propext`, with no sorry/admit/custom axiom.
They do not formalize the ambient geometry, native tables, relative
quotient construction, or algebraic cycle comparison. Those retain their
written-proof and exact-computation authority.

Residuals: a functorial subdivision comparison; triple and higher
coherence; a homology identification for a larger global coherent model;
and an algebraic return on anything beyond a supplied algebraic generator.
No categorical-Kähler or other standing hard gate is discharged.

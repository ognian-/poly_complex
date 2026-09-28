# Theory301 Hodge — native CI joins in every even Fermat-octic dimension

Advisory receiver-local proof for main-agent adjudication. Campaign baseline
`c065ac3cb28cd67a4290a3fbb00431c21958ef73`; `automatic_promotions=0`.
The Theory301 blind halo was frozen before this lane used the read-only mirror.

**Outcome.** On the complex Fermat octic hypersurface

    X_N = {x0^8+...+x_(N-1)^8=0} in P^(N-1), N even, N>=2,

every rational middle Hodge class is represented by a signed rational
algebraic cycle. More concretely, all primitive rational Hodge blocks are
spanned by diagonal translates of explicit, integral, saturated ambient
complete intersections: points, a new explicit curve on the octic surface,
the inherited fourfold CI in plus coordinates, and their actual joins.
This supplies an all-dimensional native cycle compiler for a **classical
known Fermat case**, not historical priority, general Hodge, integral Hodge,
or a theorem for arbitrary smooth deformations. It returns literal equations
and graph-operation recipes, not a numerically calibrated period/cycle basis.

The compositional argument uses a primary CI class theorem whose ambient
hypersurface must be smooth but whose cycle **need not be smooth**. We prove
the ideal, radicality, regular-sequence, saturation and containment hypotheses
for these joins; a singular cone hostile is explicitly checked. We do not
assume a join smooth, import an unaudited generic-join scalar, or use the
source's defective deletion converse.

## 1. Inputs and the all-N classification

Necessary inherited mathematical input is the Fermat primitive Betti
decomposition into one-dimensional character lines

    alpha in {1,...,7}^N, sum(alpha)=0 mod8,
    Hodge type (N-1-k,k-1), k=sum(alpha)/8.

The equivariant rational Betti comparison and coefficient-Galois argument
are the same general Fermat input used in Theory293 section2 and reviewed
in Theory300. They are not consequences of the new enumeration. For N=2,
the eight reduced points give the primitive seven-dimensional reduced H0
representation directly. A rational orbit under units U={1,3,5,7} is Hodge
exactly when every unit-multiple residue sum is 4N. Orbit sizes are their
actual distinct sizes, not automatically phi(8)=4.

Set d1=n1-n7, d2=n2-n6, d3=n3-n5. Direct subtraction for ANY N gives

    sum(alpha)-4N = -3d1-2d2-d3,
    sum(3alpha mod8)-sum(alpha) = 2(d1+2d2-d3).

Negation accounts for units7 and5. Solving the two displayed equations
gives d2=d3=-d1. Consequently the exact criterion is

    n1-n7 = n6-n2 = n5-n3.                         (1)

Remove disjoint opposite pairs (1,7), (2,6), (3,5), including (4,4).
Condition(1) persists. The remainder has n4<=1 and, for d=d1>0, exactly
d copies each of1,5,6 and no2,3,7. For d<0 it has |d| copies each of2,3,7.
For d=0 it is empty: otherwise the only entry is4, contradicting even
remaining length. In either sign its remaining length is 3|d|+n4; evenness
forces n4=|d| mod2. Thus it splits as follows:

- |d| even: |d|/2 six-blocks of multiset(1,1,5,5,6,6) or(2,2,3,3,7,7).
- |d| odd: one four-block(1,5,6,4) or(2,3,7,4), then (|d|-1)/2 six-blocks.

Each removed pair and each remaining block is itself a rational Hodge
character. This is an unbounded written proof, not an inference from a
finite range. The native producers needed are now genuinely just 2,4,6
coordinates; the rest of the proof constructs them and proves their joins.

## 2. Three exact seed ideals in standard plus coordinates

Fix eta^8=-1 and a^4=2 in C; either root choice works. Use interleaved
Jacobian row order H=(f1,g1,...), variable order as written, and standard
projective residue Omega. Only nonzero support is needed for generation;
no absolute Betti/period-column normalization is inferred.

### 2.1 The point on X_2

    f=x0-eta*x1,
    g=sum_(j=0)^7 x0^(7-j)*(eta*x1)^j,
    f*g=x0^8+x1^8.

The homogeneous ideal(f) is prime and saturated, with projective scheme
one reduced point. The interleaved determinant is

    P2=8 sum_(j=0)^6 eta^(j+1)*x0^(6-j)*x1^j.             (2)

Its coefficient for every character(r,8-r), 1<=r<=7, is
8eta^(8-r), nonzero. In dimension0 the actual eight points already span
H0, so no positive-dimensional source theorem is needed at that endpoint.

### 2.2 An explicit smooth curve on X_4

    f1=x0^2-a*x1*x2,
    g1=x0^6+a*x0^4*x1*x2+a^2*x0^2*x1^2*x2^2+a^3*x1^3*x2^3,
    f2=x3^4-i*(x1^4+x2^4),
    g2=x3^4+i*(x1^4+x2^4).

Because a^4=2, f1g1+f2g2=sum_(j=0)^3 xj^8 exactly. The ideal is an ambient
CI of multidegree(2,4), hence projective degree8 and dimension1.

Here is an explicit smoothness argument, supplemented by exact four-chart
Groebner checks. On the curve, grad(f1) cannot vanish: that would force
x0=x1=x2=0 and then x3=0. If x3 is nonzero, its grad(f2) coordinate makes
the two gradients independent. If x3=0, f2 forces x1,x2 nonzero, and f1
then forces x0 nonzero. A dependence grad(f2)=t grad(f1) forces t=0 from
the x0 coordinate, which contradicts grad(f2) nonzero.

For later join-ideal control we also prove primeness, not just smoothness.
Let B=C[x1,x2,x3]/(x3^4-i(x1^4+x2^4)). Its projective plane quartic is smooth
and irreducible: distinct positive-degree plane components would meet and
give a singular point. Its affine cone is normal, since a hypersurface is
S2 and this cone is regular away from its codimension2 vertex. At any of
the four height-one components of x1=0, x2 is a unit and x1 has valuation1
(x3^4-i*x2^4 has distinct roots). Thus a*x1*x2 is not a square in Frac(B).
The monic quadratic x0^2-a*x1*x2 is irreducible over that field. Its quotient
is free of rank2 over B and embeds in the resulting quadratic field, so
the seed ideal is prime. Its height2 regular sequence has CM quotient of
dimension2 and positive irrelevant depth, so the ideal is saturated.

The exact interleaved determinant is

    P4=256i*[a^3*x0*x3^3*(x1^6*x2^2-x1^2*x2^6)
              +a^2*x0^3*x3^3*(x1^5*x2-x1*x2^5)
              +a*x0^5*x3^3*(x1^4-x2^4)].               (3)

Every displayed exponent is <=6, so none vanishes in the Fermat Jacobian
ring C[x]/(xj^7). In particular

    coefficient_(5,0,4,3)(P4)=-256ia !=0,
    corresponding character alpha4=(6,1,5,4).            (4)

All four distinct unit multiples of alpha4 occur in(3). The other two
terms form the short orbit of(4,2,6,4); they are allowed and later removed
by the desired rational orbit projector. This is an actual degree8 curve
with nonzero target class, not a formal residue polynomial presumed rational.

### 2.3 The inherited six-coordinate CI, now in plus coordinates

Write U=x0^4+x3^4 and V=x1^4+x4^4. Set

    f1=x2^2-a*x0*x3,  g1=sum_(j=0)^3 x2^(6-2j)*(a*x0*x3)^j,
    f2=x5^2-a*x1*x4,  g2=sum_(j=0)^3 x5^(6-2j)*(a*x1*x4)^j,
    f3=U+iV,          g3=U-iV.

Then sum fi*gi=sum xj^8. This is exactly the Theory293 CI transported from
its signed equation using y2=eta*x2,y5=eta*x5 and a_plus=a_signed*eta^2;
indeed a_signed^4=-2 gives a_plus^4=2. No bare signed-coordinate permutation
is silently used.

For an independent local ideal argument, B=C[x0,x1,x3,x4]/(U+iV) is the
normal integral affine cone over a smooth quartic surface. The height-one
divisors x0=0 and x1=0 are prime, since each is an irreducible smooth plane
quartic cone. At x0=0 the valuation of a*x0*x3 is1 and that of a*x1*x4 is0;
at x1=0 these roles reverse. Thus the two square classes are independent
in Frac(B)^*/Frac(B)^*2. Adjoining their square roots produces a field of
degree4. The monic quadratic quotient is free of rank4 over B and embeds
in this field, proving primeness of the displayed ideal. Equivalently the
three polynomials form a regular sequence: impose the nonzero quartic in
the four base variables and then each monic quadratic in a new variable.
Its CM quotient has dimension3, so the homogeneous ideal is saturated.

Its degree is16 and the determinant P6 has the nonzero coefficients

    character alpha6=(1,1,6,5,5,6): 2048ia^2,
    character 3alpha6=(3,3,2,7,7,2): 4096ia^2.             (5)

The full exact36-term Jacobian support is in the JSON. All four unit
multiples occur; use the component with unit1 for the positive multiset
and unit3 for the negative multiset. Selecting such a component does NOT
apply coefficient-Galois automorphisms to cycles: both are already present
in the same actual CI class. The same observation applies to(3).

## 3. Actual joins and the singular-CI authority gate

For disjoint coordinate blocks let I_b be any permuted seed ideals above.
The sum ideal I=sum I_b is a literal homogeneous ideal in all N variables.
Its affine scheme is the product of the integral affine seed cones.
Finite-type integral schemes over the algebraically closed field C are
geometrically integral, so their product is integral. Consequently I is
prime; we have the exact ideal of the scheme, not merely equations vanishing
on an unknown component. The concatenated regular sequences remain regular
after flat scalar extension over C. They contain sum N_b/2=N/2 equations,
so their CM quotient has dimension N/2>0. Positive irrelevant depth gives
saturation. Therefore Z=Proj(C[x]/I) is an actual integral ambient CI of
dimension N/2-1=(dim X_N)/2 and multidegree the concatenated seed degrees.

Geometrically this is the projective join: the closure of points
[t1*z1:...:tb*zb] with zb in the seed varieties. Nonzero coordinates in
every block form a dense open subset of the product of cones, and the
closure includes the zero-block endpoints. The sum ideal above gives its
actual reduced saturated scheme. In general this join is singular. For
example the point/curve join is a cone; at the point vertex the two curve
equations have zero gradients and the three-equation Jacobian has rank1.
The companion checks that hostile exactly.

Each block has F_b=sum f_bj*g_bj. Their sum is the smooth Fermat equation
F=sum_j xj^8 (smoothness follows immediately from its partials8*xj^7).
Thus all hypotheses of Villaflor Loyola, arXiv1812.03964v5, main CI theorem
(`intro.tex`, label `cycleclass`) are satisfied. That theorem requires a
smooth even-dimensional X, an ambient CI Z with its exact defining ideal,
and F=sum fi*gi. It does **not** require Z smooth. Its following discussion
and `s3.tex` Proposition `cont` explicitly extend the period formula by
continuity from smooth Z. We apply precisely this stated generality, not a
smooth-cycle formula to a singular join by analogy.

With standard Omega it identifies

    [Z]_prim = -(m!)/8 Res(P_Z*Omega/F^(m+1)),
    m=N/2-1, P_Z=det Jac(f1,g1,...).                       (6)

In contiguous seed-variable order the Jacobian is block diagonal, hence

    P_Z=product_b P_b.                                    (7)

For an addressed variable permutation there is its determinant sign. The
exact test includes a nontrivial address permutation and checks this sign.
Any chosen supported character from each factor concatenates to a supported
character of(7): variables are disjoint, so there is a unique contributing
product for the target monomial, its coefficient is a product of nonzero
numbers, and every exponent stays<=6. No cancellation or Jacobian-ideal
annihilation can occur. Formula(6) proves this is an actual nonzero cycle
component. We use (6) only on N>=4; N=2 was treated by actual points.

This is a receiver-local proof of forward algebraic support composition.
The corpus lane separately checks Duque Franco–Villaflor Loyola,
arXiv2312.17222, the generic forward-join theorem. Its normalization is not
needed here. The deletion argument in 2609.27301 `s03.tex:266+` is explicitly
excluded: a pure character not equal to its negative has zero self-pairing,
so division by its self-intersection is not licensed. Neither that converse
nor any claimed general deletion construction enters this proof.

## 4. From support to every rational Hodge class

For any target alpha satisfying(1), section1 gives an addressed block
decomposition. Use(2),(4),(5), choosing unit1 or3 for the exceptional
orientation, and substitute each seed variable into its recorded target
coordinate. Sections2–3 give an actual integral CI Z_alpha with a nonzero
alpha component. Its field of definition is algebraic over Q; rational
Betti cycle coefficients do not assert arithmetic descent of its equations.

Let G=(mu8)^N/mu8 and O be the distinct unit orbit of alpha. The diagonal
graph combination

    p_O=(1/|G|) sum_(g in G) [sum_(beta in O) chi_beta(g)^(-1)] g^*

has rational coefficients: the bracket is coefficient-Galois invariant.
It is an actual signed rational correspondence on X_N and a degree-middle
cohomological projector; Chow idempotence is not asserted. Apply it to the
actual cycle. Since its alpha component is nonzero, rationality forces all
coefficient-Galois conjugate components nonzero. Equivalently the rational
G-representation on this multiplicity-one orbit is simple. The Q[G]-span of
p_O[Z_alpha] is therefore all of V_O. Thus the finite family of rational
cycles p_O*g^*Z_alpha spans every rational class in that orbit block.

This uses the actual distinct orbit cardinality. The examples(4,4),(2,6)
and alpha4 have sizes1,2,4, respectively. No free-orbit count is imported.
Although the compiler returns a family and exact construction recipe, it
does not calculate the coefficients expressing an arbitrary numerically
specified Betti class in that family. Such calibrated basis coordinates
remain separate. For the cohomological existence theorem any rational
linear combination of spanning rational cycle classes is a rational cycle.

The primitive blocks exhaust rational middle Hodge by section1. For N>=4
add the actual ambient linear-section class h^m. This proves the theorem.
For N=2 all eight actual points span H0. Other cohomological degrees of
positive-dimensional smooth hypersurfaces are the standard Lefschetz ambient
ones; the new contribution and compiler scope here are the middle classes.

Any signed Fermat form sum epsilon_j*xj^8 is transported by
y_j=eta*xj where epsilon_j=-1, and y_j=xj otherwise. Its inverse transports
cycles back. More generally nonzero diagonal coefficients can be absorbed
in chosen eighth roots over C; no singular zero-coefficient case is included.
This contains the specific signed Theory300 fibre, but not its non-Fermat
deformations. All inherited generic-family and integral-half debts persist.

## 5. Exact validation and bounded numerical receipts

The companion independently checks both multiplicity identities on every
ordered character at N=2,4,6 and verifies the literal block routes against
the computed seed supports. It also enumerates every character multiset
through N=16, weights each by N!/product n_r!, and checks the all-N compiler.
The resulting primitive rational Hodge ranks are

| N | dim X | rational Hodge rank | pair-free rank |
| --- | --- | --- | --- |
| 2 | 0 | 7 | 0 |
| 4 | 2 | 175 | 48 |
| 6 | 4 | 5881 | 180 |
| 8 | 6 | 219871 | 0 |
| 10 | 8 | 8710537 | 33600 |
| 12 | 10 | 358198369 | 69300 |
| 14 | 12 | 15120204295 | 0 |
| 16 | 14 | 650725327231 | 24216192 |

These are exact bounded corroboration, not formal proofs of the algebraic
geometry or extrapolation to all N. Tests also cover residual multiplicities
1..25 in both orientations, an N=200 pair recipe, strict type/sum/parity
guards, the complex-middle/nonrational hostile(1,1,4,6,6,6), short orbits,
signed coordinate changes and all surface-seed coordinate permutations.

Run with the audited absolute launcher, since it changes the current directory:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex \
    /home/ogi-agent/.local/bin/glibc-local-run \
    /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
    -m unittest discover -s /home/ogi-agent/github/poly_complex/tests \
    -p 'test_theory301_hodge.py' -v

The public `compile_character(tuple)` is uncapped mathematically and returns
an exact deterministic recipe; callers may impose their own resource cap.
`recipe_equations(tuple)` constructs the literal unprojected CI equations
and F=sumfg cofactors. No claim of complete numerical period computation is
made by either function. `automatic_promotions=0` is retained.

## 6. Pins, unchanged clients, and successor

Necessary inherited pins:

    theory300-hodge.md eccd425287f2a3efedf26d6db25237f1c543b4966c086347b254fdae3d075a81
    theory300-hodge.json 827821ae613df379c75536ce0540705b23b1d41bbb73cd79bb9ef2227d52063d
    theory300-review-hodge.md ce1fd2d57655abc2d41bd1f31f5c9f1726384d19d5237551811c61c3f5dfca2b
    theory293-hodge.md dea4a1a03432a68b884b980994e2ea0a2d3eeb19b627d2d14e1a16a6e19d3d8b

Read-only primary source pins are in the JSON:1812.03964v5/source.tar,
members intro.tex and s3.tex, and2609.27301/source/sections/s03.tex.
The original joins source is a separate corpus-lane audit, not a hidden
premise of the block-CI proof. Main integrates that source receipt and
independent mathematical review; this packet does not promote itself.

Unchanged: general Hodge, all-deformation transport, integral Hodge or
integral halves, effective representatives of arbitrary signed classes,
minimal denominator, integral lattice saturation, arithmetic Q-descent,
absolute graph/period calibration, Chow injectivity or idempotence, and all
unrelated benchmark hard gates. No bounded failure is a global no-path claim.

Strongest successor: exploit the literal low-degree CI equations to study
which Fermat Hodge blocks deform as actual cycles, with a receiver-local
infinitesimal/persistent-family test and an explicit comparison to the
inherited non-Fermat family. A secondary computational successor is exact
Gram/intersection and denominator control for selected joined rational
orbit frames. Neither is inferred from all-dimensional rational generation.

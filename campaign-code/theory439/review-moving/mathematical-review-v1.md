# Independent moving-cycle and degree64 resolution review

Verdict: PASS, advisory to root, within the exact scopes in the two mathematical
proofs. The new moving coefficient bound128, all-eight component marking,
componentwise tangent obstruction and explicit smooth degree64 resolution are
supported. Integral moving representatives of8v1,8v2, optimal moving denominators,
integral Chow descent, singular specialization and marked exceptional pullback
coefficients remain open.

Independent code rebuilds native polynomial transformations and the homogeneous
graph from418 coefficient inputs; reconstructs the complete-intersection Jacobian
rather than importing the new tangent checker; computes the original residue-frame
matrix; and principalizes the monomial base ideal by exponent transformations
rather than calling the supplied blowup checker. These finite calculations support
the geometric arguments below and do not constitute formal proof or admission.

## Actual stabilizer and coefficient collection

For the512-element diagonal group, the three additional congruences defining K
leave128 elements. Writing D=B+4d0 and H=B+2h0 reduces the group condition to
Q/2=d0+h0 modulo2. On the native cubic/quartic weighted coordinates, actual
substitution gives(Ts,Xs,Ys)→(epsilon Ts,Xs,Ys) and
(Tt,Xt,Yt)→(a epsilon Tt,a²Xt,a³Yt), with a=zeta^(3B).

The independent check constructs the actual pinned homogeneous Nx,Dx,Ny,Dy.
Their source T exponents are even. Consequently the two graph generators scale
by a² and a³epsilon, and the saturation denominator scales by a. All scalars
are units. Both plane-octic equations are unchanged, so the saturated ideals
are literally invariant. Taking projective closure, the ruled image and the
reduced fundamental cycle preserves this equality. This is stronger than a
cohomological stabilizer, and is enough to collect the cycle recipe. Maximality
of K is unnecessary and unproved.

Each K-coset gives the same actual cycle. The four shifted group blocks are
disjoint: their defining group characters differ by0,4,2,6 modulo8. Each has
four K-cosets, so multiplying each coefficient by128 changes denominator16384
to128 and gives16 displayed terms for either basis target. The independent
changed target(p,q)=(1/2,3/5) gives denominator1280, consistent with
lcm(den((q−p)/128),den((q+p)/128)). The8v basis bound is16. These are sufficient
bounds for this displayed cycle, not optimality or integral existence.

Equality with the old rational cycle preserves its proved field descent on the
retained component. A Galois-invariant cycle over a characteristic-zero algebraic
extension descends by collecting actual prime-support orbits; separability gives
multiplicity1 upon geometric base change, so this operation adds no denominator.
This concerns the invariant rational cycle, not the individual seed or integral
Chow descent. New quadratic-field claims for every transported basis are not made.

## Eight components, two base branches

Independently substituting y→zeta^delta*y into all native coordinate polynomials
agrees with d→zeta^delta*d and t→(-1)^delta*t. For odd delta, omitting the base
sign change fails even the plane-octic equation. The corresponding map from the
new target to the retained target is therefore an actual algebraic family map,
whose pullback transports the marked class.

The historical original residue matrix, including its character exponents and
volume factor, gives exactly the stated J. Independent reconstruction verifies
J⁴=−I and J⁸=I. Its even powers preserve V1; odd powers map V1 to the second
plane. The maps preserve8Z⁴ and transport the actual integral8(v1,v2) columns.
This supports four marked sheets over each of two mirrored base branches,
not eight distinct Hodge branches. It does not remove independent monodromy,
singular-domain or arbitrary-branch obligations.

## Whole-class cancellation and component obstruction

[Villaflor Loyola, Corollary8.2](https://arxiv.org/html/1812.03964v5) identifies
the degree-d Hodge-locus tangent condition for complete-intersection-type cycle
classes with annihilation of their residue polynomial modulo the hypersurface
Jacobian ideal. Here the smooth signed Fermat equation has Jacobian ideal
(x0⁷,...,x5⁷); the required tangent degree is8. An actual flat family of a
component must satisfy this condition, even if its later supports cease being
complete intersections. The criterion alone is not sufficient for deformation.

The independent reconstruction differentiates the actual six interleaved
polynomials(f1,g1,f2,g2,f3,g3), checks their contraction is the signed Fermat
equation, and computes all128 phased/permuted residue polynomials. It finds64
individual tangent kernels of each slope+1 and−1. The retained slope is neither,
so all128 individual components are obstructed. Combining the exact26-term C1
and28-term C2 integral coefficients cancels the full residue obstruction;
changing the slope to2 makes both products nonzero. The complete polynomial
calculation avoids mistaking an e-projected cancellation for a full-class result.

Thus the chosen supports cannot move componentwise along that tangent. This
leaves alternative supports and non-componentwise deformations of the combination
open. A first-order tangent pass also does not identify the original marking.

## Complete smooth principalization

The source has dimension4. At z=w=0, the relevant coordinates x,y,u,v are units.
At A=B=0 on the smooth Fermat surface, C,D are units, so A,B are regular local
parameters. The actual scheme base ideal is(Aw,Bz,zw). Away from the crossing,
the ideals reduce to(z,A) or(w,B); if one of A,B is a unit, the corresponding
specialization of the crossing ideal applies. If z,w are both nonzero there
is no base point. This accounts for the whole source, not merely a dense chart.

Blowing up the64 disjoint copies of T gives, in z=wr, residual ideal(A,Br,wr).
The strict surface center is(A,r); the symmetric center is in the other chart.
They are disjoint: over their former crossing they occupy the opposite ends
of the first exceptional P1. Each strict transform remains its original smooth
surface because its intersection with the first center is a Cartier divisor.
This gives the stated eight copies of each product surface,16 in total.

The second blowup's chart r=Av has a unit residual. In A=ra the residual is
(a,B,w). On the symmetric chart it is(b,A,z). Where r is invertible,
r'=1/r, A=ra, b=rB and z=rw identify these ideals up to the same unit r.
The two affine residual curves consequently glue to one P1 over each of the
8×8×8 points. They are512 disjoint smooth codimension3 centers. The independent
monomial-chart computation verifies all three final blowup charts have unit
residual. Omitting the final blowup leaves a genuine base locus.

The [Stacks affine-chart and universal-property results](https://stacks.math.columbia.edu/tag/01OF)
justify this principalization mechanism. The six transformed sections now define
a proper morphism from a smooth projective source, with the inherited generic
degree64. One can also recover that degree directly: fix generic ratios y/x and
v/u from the target; the two plane-octic equations give eight independent
choices each for z/x and w/u. Each pair uniquely recovers(A:B:C:D), and its
Fermat equation is exactly the target equation after multiplication by z^8w^8.
Thus there are64 distinct generic source points. No singular source or target
family is included.

The [standard blowup decomposition](https://irma.math.unistra.fr/~lfu/Activities/supporting%20files/Nie_Blow%20up%20formulas%20and%20smooth%20birational%20invariants.pdf),
formula1.19 and Proposition3.8, applies to these actual centers. Each codimension2
surface contributes H2(center)(−1); each codimension3 P1 contributes
H2(P1)(−1) and H0(P1)(−2). Thus only the final1024 summands are asserted Tate.
The other centers' rational(2,2) contributions reduce to divisor classes, but
the marked coefficients have not been evaluated. The legitimate morphism
identity p_*p^*=64id does not license the unresolved rational-map shortcut or
an integral inverse image of8vi without those coefficients.

## Singular boundary

For s=±2 and t²≠4, the first binary octic has four double roots; the remaining
Jacobian equations force x2=x3=x4=x5=0. The claimed etale local coordinate is
valid because its derivative at each root is nonzero. The binary derivatives
in b,c have no common projective zero when t²≠4: if both coordinates are
nonzero, their two equations force t²=4. They form a homogeneous degree7
regular sequence of length49. Together with a⁷,d⁷ and the linear u derivative,
the local Jacobian length is7×49×7=2401. At t=±2 the binary factor is a square
and the singular locus has positive dimension, so the isolated claim fails.

At either root of ell²−3, the other displayed denominator factors are units;
the target branch remains away from t²=4 because its d_t^8 is finite and
nonzero. The source smoothing parameter s²−4 has order4. This identifies an
explicit ramified local receiver, not its regular/semistable model or cycle
specialization. Those remain separate from the smooth degree64 resolution.

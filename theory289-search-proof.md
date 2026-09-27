# Theory289 — finite bimodule-valued cocycle extensions

Authority: complete receiver-local algebraic reconstruction, advisory until
main-agent adjudication. Exact finite computations are companions, not proofs
of the native H, geometric, analytic, solid or standing benchmark claims.

## 1. The certified family and all guards

Let A be a unital associative Q-algebra and M a unital A-bimodule. The two
actions need not agree. They must obey

    (ab)m=a(bm), (ma)b=m(ab), (am)b=a(mb), 1m=m=m1.

Let f:A×A→M be Q-bilinear, normalized by f(1,a)=f(a,1)=0, and satisfy

    a f(b,c) - f(ab,c) + f(a,bc) - f(a,b)c = 0.             (C)

Define B=A⊕M as a vector space, with

    (a,m)(b,n)=(ab, an+mb+f(a,b)).                         (P)

These data are supplied, not inferred from a paper title, source card,
matching coordinate or proposed presentation. The executable subfamily has
1≤dim A,dim M≤4 and exact reduced rational scalar pairs with |numerator|≤128
and 1≤denominator≤32. All table shapes, units, base associativity, left/right
action laws, mixed compatibility, normalization and (C) are checked on bases.
Multilinearity then extends those identities to all vectors. There is no
automatic quotient or implicit repair of a rejected table.

## 2. Product, unit, quotient and square-zero ideal

Expand ((a,m)(b,n))(c,p) and (a,m)((b,n)(c,p)). Their A-coordinates agree by
associativity. Terms involving m,n,p agree respectively by the right, mixed
and left module laws. The remaining difference of M-coordinates is

    f(a,b)c+f(ab,c)-a f(b,c)-f(a,bc),

which is minus (C). Thus B is associative. Normalization and unitality give
unit (1,0). The maps m↦(0,m) and (a,m)↦a give the exact sequence

    0 → M → B → A → 0,

and the kernel is a two-sided ideal with M²=0, directly from (P). This is a
vector-space-split extension; an algebra section is a separate question.
The executable additionally checks the full extension associativity and
unit identities, and every product of ideal basis vectors, without relying
only on the input guard flag.

No centrality is assumed: the commutator of (a,0) with (0,m) is
(0,am-ma). The returned noncentral witness is one exact nonzero coordinate
of this difference, bound to the supplied tables.

## 3. Algebra splitting is an exact coboundary equation

Every Q-linear section of B→A has the form s(a)=(a,h(a)) for a unique linear
h:A→M. It is unital precisely when h(1)=0. Equation (P) shows that it is
multiplicative precisely when

    delta(h)(a,b)=a h(b)-h(ab)+h(a)b = -f(a,b).            (S)

Writing h on basis vectors turns (S) and h(1)=0 into a finite rational
linear system Ch=b. The executor returns its full coefficient matrix,
right side and equation labels. Exact RREF supplies either:

- one section, with all free variables set to zero and the solution-space
  dimension; or
- a dual witness y with yᵀC=0 and yᵀb=1, proving that no such section exists.

Both certificates are checked directly against the original system after
elimination. A failed section solve is a proved obstruction in this exact
finite rational receiver, not a budget-stop or a missing producer.

Alternate proof route when (S) is solvable: Phi(a,m)=(a,m-h(a)) identifies
B_f with the untwisted semidirect product B_0 by an algebra isomorphism
inducing the identity on A and M. Substitution reduces the multiplicativity
defect of Phi to f+delta(h), which vanishes. Its inverse is
(a,n)↦(a,n+h(a)). The triangular example tests this gauge equation on every
pair of full extension basis vectors.

## 4. Regular action and exact variance

For x∈B, let L_x(y)=xy and R_x(y)=yx. Associativity gives

    L_(xy)=L_x L_y, R_(xy)=R_y R_x, L_x R_y=R_y L_x.

The executor independently verifies all three matrix identities on basis
pairs. Same-order right composition is a hard input rejection, not a
convention chosen because one commutative example happens to pass.

The full regular observer separates elements, because L_x(1)=x=R_x(1).
The certificate retains the exact element vector, full extension table,
sparse selected action matrix and the unit-evaluation witness. Consequently
zero regular action is exactly zero element; no cutoff or omitted-projective
qualification is required for these fully finite supplied tables.

This extends a certified family, not an arbitrary rewriting engine. The old
central-dual-path service remains unchanged and callable. On its shared
one-vertex/no-arrow finite input, the epsilon action is exactly the new
two-dimensional central extension action, verified by direct matrix equality.

## 5. Constituents lose the middle, even when the algebra splits

The quotient A and ideal M of the regular B-module are each B-modules via
the projection B→A: the square-zero ideal acts by zero on both. Their direct
sum therefore kills every (0,m). On B itself, (0,m)(1,0)=(0,m), and also
(1,0)(0,m)=(0,m). Every nonzero ideal element is detected by either regular
observer and lost by both constituents.

In fact, for M≠0 the displayed exact sequence is nonsplit as left B-modules
and as right B-modules. If a left B-linear section existed, s(1)=(1,v) for
some v. For nonzero m, linearity would give

    (0,m)s(1)=s((0,m)·1_A)=s(0)=0,

whereas (P) makes the left side (0,m). The right-module proof is identical
with multiplication reversed. This uses no nonzero f and no centrality.
Thus algebra splitting, vector-space splitting and B-module splitting are
different questions. The executor reports them separately.

Observer comparisons do not claim an improvement over direct coordinates:
the input element vector already decides whether the element is zero.
The improvement is only the exact diagnosis and repair of an inadequate
chosen action observer.

## 6. Concrete positive and hostile examples

Central split control: A=Q, M=Q, usual actions, f=0. Then B=Q[epsilon]/epsilon²
has an algebra section, but its regular-module extension is nonsplit.

Central nonsplit control: A=Q[x]/x², M=Qm with x acting by zero on both sides,
and f(x,x)=m, all normalized values otherwise zero. Then B=Q[t]/t³ under
x↦t,m↦t². Any h(x)=lambda m has delta(h)(x,x)=0, so (S) cannot equal -m.
The returned dual linear-system witness proves the same obstruction.

Noncentral split control: A=Qe0⊕Qe1, M=Qn, with e0 n=n=n e1 and all other
idempotent actions zero. Take f=0. The ideal is noncentral, because
e0 n-n e0=n. It is detected by the middle regular action and killed by both
constituents. Left and right regular matrices are different and obey opposite
right composition.

Combined noncentral/nonsplit example: A has basis e0,x,e1 with unit e0+e1,
orthogonal idempotents, e0x=x=xe0 and x²=0. Set M=Qm⊕Qn. The vector m has
both actions through the e0 augmentation; n has left e0 and right e1 action.
All x-actions are zero. Put f(x,x)=m. The cocycle law holds: only the
e0-corner augmentation acts on m; basis substitution verifies the remaining
triples. Noncentrality survives through n, while the equation at (x,x)
again obstructs every algebra section. No change of centrality convention
can erase that witness without changing the actual supplied receiver.

Nonzero but split cocycle: A is the upper-triangular 2×2 algebra with basis
e0,e1,u and e0u=u=ue1. Let M be the regular bimodule, g(u)=e0 and
g(e0)=g(e1)=0. The nonzero values of f=delta(g) are

    f(u,e0)=e0, f(u,e1)=-e0, f(u,u)=u.

The normalized table passes all guards and has section h=-g. This prevents
the erroneous rule “nonzero cocycle means nonsplit algebra”.

Noncocycle hostile: for the off-diagonal A=Q×Q bimodule above, the normalized
table f(e0,e0)=n, f(e0,e1)=f(e1,e0)=-n, f(e1,e1)=n has
delta(f)(e0,e0,e0)=n, so it is rejected before extension construction. Other
frozen hostiles independently break base associativity, the unit, and mixed
module compatibility. None is quotiented into a different algebra.

## 7. Native boundary and strongest next producer

The concurrent native noncentral conormal proposal involves
Omega_nc(H/T) tensor_H Omega_nc(H/L), with its own H-actions and cocycle.
This finite Q executor neither constructs that H nor binds those modules to
the finite tables. A valid future adapter must supply a named finite quotient
or representation, both action maps, coefficient transport, images of the
native cocycle, and proofs that all relevant relations commute with the map.
An arbitrary finite table with the same words “square zero” is not that
adapter. Centralizing an unequal-action bimodule can lose information.

The strongest search successor is a reviewed producer of these object-bound
native finite tables, followed by a test of whether its image retains the
target commutator or extension class. Current missing-producer status is
distinct from the exact finite nonsplitting certificates above.

All fifteen standing benchmark gates retain their native requirements.
No source proximity, matrix equality, finite section, or agent agreement
promotes a theorem automatically. `automatic_promotions = 0`.

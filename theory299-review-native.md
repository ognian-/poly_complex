# Theory299 independent native and continuous-receiver review

Advisory skeptical review at baseline
`f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`;
`automatic_promotions=0`. Reviewed the submitted native proof and code,
the necessary Theory291 source-automorphism/whole-ideal receiver proof,
Theory297's parameterized native embeddings, and Theory298's actual
H[Y] injection/right-action table. No new corpus intake was used here.

**Verdict:** the four bounded mathematical advances withstand independent
reconstruction. No mandatory repair was found. This accepts a moved
admissible input, a strict *restricted* localization enlargement, an
infinite second-layer family, and a one-way continuous A-infinity
quasi-isomorphism into a new smooth nonformal receiver. It does not accept
the unpaid homology comparison, a full right-H presentation, or a cast
to the old face-natural simplicial gauge.

## 1. Moved product: all staircase faces, but changed boundary

I independently enumerated the actual staircase triangulation: for each
of24 coordinate permutations, start at the zero vertex and turn on
coordinates in order to obtain the five vertices of a4-simplex. Enumerate
all its nonempty vertex subsets, then identify affine faces by coordinate
equalities and0/1 constants. This construction, different from the
submitted free-block enumeration, gives exactly151 patterns with counts

```
dimension:  0   1   2   3  4
patterns: 16  65  55  14  1.
```

Each free block is an independent affine parameter; its order imposes no
additional equation on the complex affine face. Reconstructing the graph
polynomials directly from t=x/(x-1) and y=f/(f-1), all604 restrictions
for(m,n) in{1,2}² meet properly. This independently confirms that the
submitted check is not merely a real-point sample or a check of the full
diagonal alone.

The algebraic criterion is appropriate. In a polynomial UFD, two nonzero
nonconstant polynomials have a codimension-one common component exactly
when they have a nonconstant common factor. Otherwise their intersection
has codimension at least2 or is empty. A nonzero constant makes it empty;
a zero polynomial requires separate treatment. For a one-dimensional
face, coprimality means the intersection is empty, as codimension2 needs.
The submitted code distinguishes these cases. Clearing the graph
denominators introduces no extra affine component because the numerator
and denominator are coprime for both stretches1 and2.

The cubical boundary calculation is also correct in the inherited
orientation. In coordinate2 the zero face contributes with minus sign
and the pole face with plus sign. For C the pole t=1 is removed; for C'
the pole t=2 is not. Thus

```
d(C'-C)=-2[-2]+2[2]+2[-1] !=0.
```

This is a chain-level obstruction to dH=C'-C, not merely a failure to
find H. It is essential that no such comparison or retraction is claimed.
Output scaling leaves the common zero t=-1, at cube coordinate1/2,
so the cited face(r,0,r,0) genuinely defeats that tempting repair. The
bounded positive-power family should not be extrapolated to all powers.

## 2. Restricted right-field localization and its strictness

Theory298's N=H[Y]e is an actual injected submodule of I/I², not a
polynomial algebra assumed to model the whole conormal. On it, right
b is Y while right s and theta are the left scalars g and1-theta.
The actual conjugation beta on K0=F(s,theta) respects every relation in
this field. Extension from polynomial to rational elements needs a small
argument that is present implicitly in the packet: for nonzero k in K0,

```
((beta(k)^(-1))*n) * k = n.
```

Because right multiplication by k is bijective on the full H-bimodule,
its inverse must take n to this element of N. Thus N is right-K0 stable,
including its inverses; this is not the false general inference that an
invariant subspace of an invertible operator is automatically invariant
under its inverse.

Since b is transcendental over K0, nonzero q(b) with q in K0[Y] really is
a nonzero field element. Its action is beta(q)(Y), and adjoining its
inverse gives exactly the displayed localization at nonzero
beta(K0)[Y] polynomials. Multiplying a finite putative relation by a
common right denominator is legitimate because the right K0(b) actions
commute with one another and with the left H action. It reduces to the
inherited H[Y] injection, proving injectivity on the named closure.

The strictness witness is sound. If1/(Y-g) lay in the old localization
with F[Y] denominators, some nonzero q in F[Y] would satisfy q(g)=0.
But g=s+bu and b is transcendental over L with s,u in L and u nonzero.
For degree d, the coefficient of b^d in q(s+bu) is its nonzero leading
coefficient times u^d. Thus no such q exists. The old rational module is
not right-H stable. This does not identify the closure under H elements
outside the named K0(b), nor arbitrary denominators in H[Y].

## 3. Actual second-layer products and parity

The parameterized receiver is inherited from actual field automorphisms,
not chosen numeric coefficient matrices. The Theory291 proof sends every
ideal element into upper triangular entries advancing at least two
indices, so its five-by-five level2 instance annihilates the **whole I³**.
This whole-ideal premise is needed to detect classes modulo I³.

Independently writing the relevant diagonal values and even-column
increments gives

```
e=lambda*(E02+E14+E24),   B22=b-lambda/u.
```

The sole two-ideal-step path from0 to4 is0→2→4. Hence
`(e B^i e)04=lambda²(b-lambda/u)^i`. For a left H coefficient, the
index-zero diagonal is the original coefficient, independent of lambda;
other lift entries cannot contribute to that extreme component. The
highest lambda coefficient in a finite relation is therefore
a_M(-1/u)^M. The infinite characteristic-zero field F and descending
degree argument prove all finite left-H relations trivial. The finite
review code checks i=0,...,7, but the polynomial proof supplies the
unbounded family statement.

The degree parity relation also has the correct sign. Using the exact
e theta=(1-theta)e on both ends gives

```
e B^i e theta-theta e B^i e =-e[B^i,theta]e in I³.
```

Thus right theta acts as theta on these second-layer classes, while it
acts as1-theta on the first-layer module. A coefficient-central model
would lose genuine multiplication data. No freeness of the entire
conormal tensor algebra or whole-layer spanning follows from this family.
Ordinary I-adic continuity of finite quotient receivers remains distinct
from analytic/2-adic coefficient continuity and solid realization.

## 4. New Heisenberg receiver and higher product

The stated transformations are the free lattice action on the Heisenberg
group in these coordinates; their central commutator is the unit z shift.
The quotient is a compact oriented3-manifold, with the fundamental cube's
twisted faces. Direct pullback verifies a=dx,b=dy,c=dz-xdy under all three
generators and dc=-ab.

The finite DGA has only the nonzero basic differential c→-ab. Its
cohomology representatives are1,a,b,ac,bc,abc. The claimed inclusion into
smooth forms is a quasi-isomorphism for the stated concrete reason:
the fundamental group's abelianization gives H¹ dimension2; Poincare
duality gives dimensions of H²,H³; the actual y=0 and x=0 tori distinguish
ac and bc by their periods; and abc integrates to1. The tori are legitimate
quotient submanifolds, not an untwisted cube-face assumption. These
topological premises are not proved by a finite exterior-algebra rank test.

With U=-c,V=c and the declared convention, aV+Ua=2ac. Its period on
the y=0 torus is2. The indeterminacy vanishes since aH¹ and H¹a have only
the products a² and ab up to sign, both zero in cohomology. Consequently
the triple Massey product is genuinely nonzero in the smooth receiver.

The displayed contraction is exact on all eight basis elements. In
particular H(ab)=-c gives dH(ab)=ab and Hd(c)=c, while all other basis
elements are retained by the projection. The side conditions hold.
For the stated unshifted convention, transferred m3(a,b,a)=2[ac], with
both summands contributing+[ac]. No comparison with the previous shifted
gauge has been assumed.

## 5. Continuous comparison: what extends and what does not

The finite-dimensional invariant algebra and its cohomology have continuous
contraction maps. Homotopy transfer gives finite-arity Taylor maps from
cohomology to that invariant algebra; composing with its strict smooth
inclusion gives a **one-way A-infinity quasi-isomorphism into Omega(M)**.
The packet does not construct a continuous reverse contraction on all
smooth forms, and no such stronger claim is needed for its result.

For smooth forms on compact M, differentiation and wedge are continuous
in the usual complete C-infinity Frechet topology. Their continuous
multilinear maps extend through the completed projective tensor product
at a fixed finite input length. The finite-dimensional transferred input
spaces create no additional completion difficulty. The direct-sum-over-
lengths choice then makes the bar constructions locally finite on each
input word: only finitely many output lengths arise. Formal h coefficients
also use finite convolution at each coefficient. This justifies the stated
continuous extensions and identities coefficientwise; it does not create
an infinite-word completion or authorize evaluation at h=1.

A global ordered simplicial triangulation and the old face-natural gauge's
evaluation on it are still absent, exactly as recorded. The new smooth
receiver and finite DGA cannot be automatically cast to that client.
Similarly, these real coefficients and formal h have not been identified
with the native fields, solid category or ideal I.

## 6. Validation and authority

The independent suite imports no submitted Theory299 implementation.
Six tests pass in2.681s, including the separately generated151 actual
staircase face patterns, all604 moved-family restrictions, graph coordinate
reconstruction, the boundary/output-scale controls, an independently
assembled level2 receiver, the coefficient-transcendence leading term,
twisted-face invariance, finite contraction and Massey sign. The submitted
four tests also pass in0.315s. All runs used PYTHONDONTWRITEBYTECODE=1.

Reviewed source and test hashes are pinned in the JSON. No source download,
corpus write, atlas/grammar mutation, formal verification, integral homology
comparison, full right-H closure or analytic native coefficient map is
claimed by this advisory review. Main adjudication remains authoritative.

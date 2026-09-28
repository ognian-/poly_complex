# Theory312 independent skeptical review: rank laws and varying graphs

Advisory review at repository HEAD
`d8cb5070dbdf54c1c982ce7a113cd8b2526fc82a`, 2026-09-28. The graph lane's
mathematical dependency baseline is closed Theory311
`a8e34abb06b52b73d01df9eea2d00b88af38cc32`. This fresh reviewer read
`AGENTS.md`, both complete manuscripts, their implementations and tests,
the rank Lean file, and the inherited native resolution/variable-channel
arguments necessary for the new graph proof. Exact reviewed-file digests
are frozen in the companion JSON. No source manuscript, implementation,
atlas, grammar, corpus, or old evidence was edited by this reviewer.
`automatic_promotions=0`.

## Verdict and scope

No mathematical correction was required in the reviewed scope. The rank
claims survive independent derivation, including the entire relevant lower
component ambiguity, not just the advertised examples. The graph claims
survive the support, sign, ramification, branch, and normalization attacks.
The executable checks pass, but acceptance below is based on the displayed
mathematics as well as execution, not assertions returned by the producers.

This is an independently reconstructed advisory packet for main-agent
adjudication. It is not an atlas promotion, a full formal transfer proof,
a reconstruction of every inherited resolution chart, or a general
obstruction/Hodge decision procedure. The named receiver, coefficient,
map, root-cover, and exceptional-exclusion guards remain mandatory.

## 1. Rank producer attacks

### Typed interchange and the nonabelian input

The substitutions `(a,e,e,b)`, `(e,a,b,e)`, and `(a,b,e,c)` in interchange
give equality, commutativity, and associativity without assuming the last
law. The two-element projection control really has interchange but no
common two-sided unit. Quaternion multiplication really has the common
unit but fails interchange. Neither omitted hypothesis is cosmetic.

For the central quotient `Q8 -> V4`, lift-conjugation is well defined
because two lifts differ centrally. The Peiffer identity provides the
exact interchange cancellation: writing lower labels `(h,g),(k,l)` and
upper labels `(u,boundary(h)g),(v,boundary(k)l)`, one side is

    u ((boundary(h)g) acts on v) h (g acts on k)
      = u h (g acts on v) (g acts on k)
      = u h (g acts on (vk)).

This is the other composite. On the doubly based kernel `{+1,-1}` both
operations are total with the same identity. On `End(g)` for nonidentity
`g`, horizontal composition changes the base to `g^2=1`, so using the
same untyped argument there would be invalid. The complete 65,536-case
executable check corroborates this reconstruction; the formal EH kernel
does not pretend to formalize the crossed module itself.

### All-arity ideal criterion and the chosen inclusion

From `pi=1`, the columns of `1-ip` span exactly `ker p`: they lie there,
and every kernel vector is fixed by `1-ip`. Thus the implementation's
left/right tests against every ambient basis vector certify the actual
two-sided ideal condition. They do not test merely a preferred basis of
examples.

For any binary tree with at least three leaves, at least one root input
comes from a non-leaf subtree. Its outgoing `h` puts it in `ker p` by
`ph=0`. The ideal property puts the root product there, and `p` kills it.
Signs cannot alter membership in a linear ideal. This is an all-arity
proof, independent of the arity-six computational cutoff. No additional
`h(ker p) subset ker p` hypothesis is needed. Quotient multiplication
passes associativity, Leibniz, and the unit `p(1)` from A to B.

The alternative `h mu(i,i)=0` criterion is equivalent to closure of
`i(B)` under multiplication under the stated chain/contraction identities:
apply `dh+hd=1-ip` to `mu(ix,iy)`. The first term vanishes by the
hypothesis, and the second vanishes by Leibniz and the same hypothesis
on `(d_B x,y)` and `(x,d_B y)`. Conversely, closure and `hi=0` suffice.
Neither sufficient criterion was improperly stated as necessary.

The four-generator example is a valid associative, not graded-commutative,
DGA: the odd generator has `x^2=v`, so graded commutativity must not be
silently imposed. All triple products of nonunit generators vanish and
Leibniz is consistent with `du=v`. Its ideal kernel is `span(u,v)`,
its cohomology has ranks `(1,1)`, and the chosen inclusion fails
multiplicativity exactly at `(x,x)`. The retained comparison component
`L2(x,x)=-u` and vanishing transferred higher products coexist without
contradiction. The Whitney polynomial `t^2-t` supplies the exact hostile
`I(f dt)=-1/6`, blocking this particular ideal route only.

### Complete ternary ambiguity, reconstructed independently

In `Lambda(a,b,c,t), dc=ab`, the degree-two cohomology basis can be ordered
`(ac,bc,at,bt)`. The four distinct slots
`f2(a,b),f2(a,a),f2(b,a),f2(b,b)` each range over all
`H1=span(a,b,t)`. Because both differentials vanish and the binary
products agree, arity two restricts none of these twelve parameters.
There is also no inserted-product term on the two tested triples, since
`aa=ab=ba=bb=0` in H.

Let `u,v,w,z` be the t-coefficients in those four slots, respectively.
The complete relevant ambiguity is then

    first triple:  u at - v bt,
    second triple: w bt - z at.

The other eight parameters act by zero. Thus the full pair-image has
rank4, not rank12; the image on either triple is `span(at,bt)`, rank2.
In row order `(ac,bc,at,bt)` for the first and then second triple, the
only nonzero entries of the 8-by-12 ambiguity matrix, with zero-based
indices, are

    (2,2)=1, (3,5)=-1, (7,8)=1, (6,11)=-1.

The tree signs give `L2(a,b)=-c`, `L2(b,a)=c`, whence
`b3(a,a,b)=ac` and `b3(b,b,a)=-bc`. Consequently the residual vector is
`(1,0,0,0,0,-1,0,0)`. The ac observer in the first block and bc observer
in the second annihilate the entire ambiguity and return `(1,-1)`.
An independent standard-library rational elimination, importing neither
producer, gives ambiguity rank4 and augmented affine rank5. This excludes
zero for every f2, and `delta f3=0` cannot repair it. In the common H2
quotient by `span(at,bt)`, the two named classes have rank2.

The scope fixes `f1=id` and the named strict cohomology target. It does
not exclude every larger strict replacement DGA. Associativity of the
cohomology ring is compatible with this obstruction, and ordinary E43
commutativity fails at `a*t=at`, `t*a=-at` over Q. No graded/ungraded
or strict/coherent identification was smuggled into the conclusion.

## 2. Graph arithmetic attacks

### Mixed graph signs and the principal witness

The graph has self-intersection zero as a fibre of `Q-phi(P)`. The other
intersections are `Gamma.V=1`, `Gamma.H=n`, and `V.H=1`, yielding
`D_phi^2=-2n` and `D_phi.D_psi=deg(phi-psi)-n-m`. The diagonal cup tensor
is `-e tensor f+f tensor e`; moving the middle H1 classes past one another
gives the Koszul minus sign. These independently give the same square
and the negative dual `-D_phi/(2n)`. Normalization by degree changes the
square to `-2/n`, not to a constant.

The principal function in the manuscript has the claimed divisor. Each
nonzero kernel point contributes `[R]+[-R]-2[O]` through `x-x(R)`;
inversion-paired points occur twice in the product, while a two-torsion
point has a double zero. In both cases the total is exactly
`2(sum_K[R]-n[O])`. This cancels the vertical kernel fibres of
`x_F(Q)-x_F(phi(P))` and proves `D_phi+D_{-phi}=0` in rational divisor
correspondences, rather than only at the Betti level. The inverse statement
is correctly confined to the pi1-sandwiched block.

### Literal maps and branch guards

The generic fibre of `C_s -> H_s` has four x choices and two z choices,
so its degree is8. Exactly the eight z-zero points have stabilizer2,
giving ramification8; the genus identity is `40=8*4+8`.
Each H-to-elliptic map has degree2 and four fixed points over
`v^2=+c` or `-c`. Their W values are nonzero because
`c^2(c^2-s)!=0` follows from `c^4=s^2-4` and `s^2!=4`.
Thus the native composite has degree16 and ramification
`8+8*4=40`. Nothing here is étale.

The involution `v -> c/v` separates the plus/minus H1 images by opposite
eigenvalues, so their trace matrix is `16 I`. The native order-four deck
matrix mixes the channels; a single channel is not a deck subreceiver.
Projection to either conjugate eigenline halves each channel pairing,
giving8. The subsequent normalization requires two such half-factors.

The displayed degree-two formula is the quotient by the actual rational
two-torsion point `(0,0)`. Substitution gives the stated target with
`t=-s` and the same fourth root c. Its differential is `-sqrt(-2)`,
and composing with the map at `-s` has differential -2 and fixes the
origin, hence is `[-2]`. The exact rational-coordinate check also passes.
The root change `c -> ic` requires the explicitly displayed scaling to
the corresponding branch; the manuscript does not silently identify
root-labelled curves by equality of j-invariants.

### Exact sixteen-character support and native normalization

An independent enumeration began with all primitive surface residues,
not the producer's selected support. For opposite first entries `(2,6)`
or `(6,2)`, the final two entries must sum to8, giving fourteen entries.
For `(2,2)` or `(6,6)`, there are six possibilities each, but the
all-unit-conjugate Tate condition leaves only `(2,2,6,6)` and its
conjugate. Thus the deck-compatible total is26, the divisor-supported
total is16, and the six rational orbits have sizes `2,2,2,2,4,4`.

The actual line equations lie on the signed surface. Adjunction gives
self-intersection -6, and different lines in one family meet transversely
exactly when one label agrees. In a nontrivial Fourier mode, each of the
two matching-label sums is -1, so the line projector pairing is
`(-6-1-1)/64=-1/8`. This produces all sixteen components. A rational
divisor cannot populate a non-Tate rational orbit; this is not an inference
that arbitrary complex (1,1) character components are rational classes.

Combining the independently identified factors gives, per full orbit O,

    source square = (-2n) * 8 * 8 * (-1/8) * |O|
                  = 16n|O|,
    native square = source square / 64 = n|O|/4.

The final divisor64 comes from the inherited resolved native map on its
nonzero-first-pair receiver, not from the degree256 product of curve maps.
The current cycle lies in that receiver, so the exceptional-exclusion
hypothesis is actually available. For two graphs the same calculation
gives `-(|O|/8) B(phi,psi)` after native transport.

For a size-two orbit, powers of the A-coordinate have exponents2,6;
their nontrivial trace is0. For a size-four orbit, powers of the indicated
surface coordinate run through the four odd residues; the first three
nontrivial traces are0. Independent exact reduction modulo `zeta^4+1`
therefore recovers the diagonal Gram matrix `(n|O|/4)I` and the stated
cup duals. No positive Gram claim was inferred from a negative elliptic
square without retaining the negative surface pairing as well.

### Rank and unchanged accounting

For each of the sixteen surface characters, K invariance retains one
multiplicity eigenline on each curve and a full two-by-two elliptic H1
tensor. This gives receiver rank64. The multiplicity/surface invariant
factor is rational Tate of rank16, so rational middle Hodge classes are
sixteen copies of `Hom(J_s,J_t) tensor Q`, of dimensions0,16,32 in the
nonisogenous, isogenous non-CM, and isogenous CM cases respectively.
Actual Hom-basis graphs and orbit translates supply these classes; one
chosen graph need not span the second CM Hom direction.

Every selected surface orbit is Tate. Hence these graphs remain inside
the inherited6300 receiver and give no increase of10635 or decrease
of4072. The negative statement is exactly about a pulled elliptic divisor
times a surface divisor. It does not exclude non-decomposable cycles in
the non-Tate complement. Diagonal and anti-diagonal constructions are
locus-bound, not uniform for every parameter pair.

## 3. Execution and remaining debt

Executed successfully against the frozen digests:

- Standard Python rank suite: 13 tests, no failures.
- Audited exact Python graph suite: 11 tests, no failures.
- `./lean-env.sh lake env lean EnvLean/Theory312RankCore.lean`: success;
  EH and tree-root kernels have no axioms, affine separation uses only
  `propext`.
- A separately written, in-memory standard-library calculation reproduced
  the twelve-parameter matrix/rank obstruction, 26-to16 support, six orbit
  sizes, and exact rational degree-one orbit Grams without importing either
  Theory312 implementation.

Still outside this review's proved/formal scope: generic nonzero-differential
Hom-complex obstruction solving, arbitrary-arity lower-component moduli,
formal transfer/2-categorical constructions, a non-Tate varying-varying
cycle producer, integral image/effectivity, absolute period calibration,
and full varying-curve decomposition/monodromy. Reopening triggers are a
changed coefficient field, weakened contraction/ideal hypotheses, changed
f1/strict target, changed native receiver or unresolved exceptional sector,
new root/map choices without adapters, or an attempted uniform-rank gain.
The main campaign, not this bounded review lane, is responsible for the
separate recurring benchmark, corpus, and trajectory-policy receipts.

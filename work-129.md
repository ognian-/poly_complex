# Work 129 — group-per-dimension and rank-factorization pilot

Work 129 tests whether the division/difference/sign-XOR network from Work 128
meets useful adjacent algebraic maps.  The answer is positive at two exact
but deliberately nongeometric scopes: a bounded abelian chain/simplicial
coordinate model and a nonabelian crossed-module/internal-groupoid control.
It also gives a sharp obstruction to interpreting a nonzero semantic rank
skip as two consecutive chain differentials, and an explicit private split
repair whose semantic readout is not itself a differential.

The immutable campaign root is the full Work-123 commit
`94f3f619047176746d0155f31ec6dce429e13dbd`; the direct predecessor is the
Work-128 commit `546d8246cfe0681412987c4b76795121c7e4d36b`.
Historical Audit 4, Work 85/97, and Audit 8 bytes and statuses remain
unchanged.

## 1. Literal grading and scope

The finite linear pilot is over `F3`, with chain-linearization degrees
`0,1,2`.  Its bounded simplicial image is checked in ordinary simplicial
degrees `0..4`; these five integers are a plain grading, not five
representation ranks.  Comparing chain and simplicial coordinates is one
arrow of literal rank `representation:1`.  No construction in this work has
a geometric rank, carrier cell, active-face or attaching-map witness, or
`Phi` comparison.

The nonabelian lane uses ordinary group multiplication, conjugation, and
right division.  Its abstract group theorems are not an application of
abelian Dold--Kan.  The EML lane uses the positive and negative ordinary
subspaces of the real line.  These scopes stay separate even when their
coordinate formulas look alike.

## 2. Contractible `F3` chain and bounded Gamma coordinates

In ordered bases `(c)`, `(p+,p-)`, `(z)`, take

```text
C2 = F3  --d2=(1,1)^T-->  C1 = F3^2  --d1=(2,1)-->  C0 = F3.
```

Then `d1*d2=0`.  The explicit contraction

```text
h0(z)=(0,z),        h1(p+,p-)=p+
```

satisfies the three degreewise contraction equations, so this particular
chain is contractible.  The coefficient `(2,1)` is the reduction modulo
three of the integral row `(-1,1)`; Work 129 does not identify the integral
and `F3` maps before that declared coefficient change.

The coordinate `Gamma(C)` pilot enumerates the relevant order-preserving
surjections in simplicial degrees zero through four.  Its dimensions and
cardinalities are

```text
degree:       0   1    2      3         4
dimension:    1   3    6     10        15
cardinality:  3  27  729  59049  14348907.
```

All 19 face, 20 degeneracy, and 40 mixed simplicial identities in the stated
cut are checked, for 79 identities total.  Normalization has dimensions
`(1,2,1,0,0)`, all positive faces vanish on normalized coordinates, and the
remaining differentials are the original `d1,d2` matrices.  This is a
bounded coordinate implementation inspired by the Dold--Kan `Gamma`
construction, not a new proof of the general categorical equivalence.

There is also an involution

```text
tau2(c)=c,   tau1(p+,p-)=(p-,p+),   tau0(z)=-z.
```

It is a chain involution.  Its induced coordinate matrices square to the
identity in all five checked degrees and commute with all 14 checked faces
and 10 checked degeneracies.

## 3. A basis-sensitive ETP control

The frozen Work-125 eight-law panel distinguishes a binary operation from a
pointed interdefinition of it.  On the exact finite controls:

| operation | selected-law profile |
|---|---|
| multiplication on `S3` | `{E4512}` |
| multiplication on `C3` | `{E43,E4512}` |
| multiplication/XOR on `C2` | `{E40,E43,E4512}` |
| right division on `C3` | `{E40}` |
| right division on `S3` | `{E40}` |

Associativity is universal for group multiplication.  For right division
`Q(x,y)=x*y^-1`, the abstract theorem `Q(x,x)=Q(y,y)=1` proves E40 for every
group, while exact `C3` valuations refute each of the other seven selected
laws.  Multiplication and right division define one another after adjoining
and charging a unit, but they are not thereby identical as constant-free
one-operation ETP signatures.  This is why atlas nodes must retain both the
operation basis and its constants.

## 4. Nonabelian crossed-module control

For any group `G`, the identity boundary `G -> G` with conjugation action
satisfies equivariance and the Peiffer identity.  It induces the explicit
internal groupoid with arrow group `G semidirect G`, source `(h,g)|->g`,
target `(h,g)|->h*g`, and the usual vertical composition.  Lean proves the
group laws, source/target homomorphism properties, vertical identities and
inverses, and interchange.

For `S3`, exhaustive execution checks the six objects and 36 arrows and all
46,656 typed interchange cases.  A trivial-action control fails the Peiffer
identity on a concrete noncommuting pair.  This earns a genuine nonabelian
group-per-dimension example; it does not turn a general simplicial group into
a crossed module or identify group levels with geometric cell dimensions.

## 5. Direct-skip obstruction and private split repair

A universal argument rules out every nonzero direct semantic skip `J` as a
composite of consecutive chain differentials: the latter composite is zero
by the chain condition.  The one-middle-coordinate attempt makes this
failure literal, leaving the nonzero `1 by 1` composite `[1]`.

The successful repair is entirely over `F3`.  The original coordinate
inventory is

```text
degree 2: (x)       degree 1: ()        degree 0: (y),
```

and the repaired inventory is

```text
degree 2: (X,W)     degree 1: (p+,p-)   degree 0: (Y,Ybar).
```

Thus four coordinates are inserted: one lift copy, the middle phantom pair,
and one target copy.  In these ordered bases,

```text
d2(X,W)       = (X+W, X+W),
d1(p+,p-)     = (p+-p-, -p++p-),
lift(x)       = (x,0),
readout(p+,p-)= p+.
```

The repaired differentials square to zero, and exact inclusion, collapse,
and degreewise homotopy identities exhibit the displayed coordinate repair
as a deformation-retract calculation.  They are individual coordinate
identities, not a packaged categorical `ChainHomotopyEquiv`: the zero middle
components are only implicit where not displayed.

The non-chain semantic triangle is nevertheless exact:

```text
readout(d2(lift(x))) = x = J(x).
```

The readout is explicitly not a chain differential: its codomain differs
from the repair differential's, and its row `(1,0)` differs from the relative
differential row `(2,1)`.  Chosen relative
coordinate matrices realize the earlier contractible `F3` pilot after the
displayed section/projection base changes.  Degree two uses the `W` axis and
degree one uses `(p+,p-)`; in degree zero, the `Ybar` coefficient is the
coordinate on `ker(q0)=span(-Y+Ybar)`, not a claim that the raw `Ybar` axis is
a subcomplex.  No quotient object or induced quotient differential is
constructed, so this is not reported as a literal quotient equality.  In
particular, acyclicity belongs to this relative coordinate complex, not to
the semantic skip.

## 6. EML obstruction and ray charts

The Work-127 operation cannot itself be a homomorphism of additive groups:
at the source identity it gives

```text
E(0,1)=exp(0)-log(1)=1 != 0.
```

This is a universal identity obstruction, not merely a failed numerical fit.
On each nonzero real ray, however, logarithm gives an honest ordinary-subspace
homeomorphism to the additive line.  Positive reciprocal and negative
reciprocal both become coordinate negation, and zero belongs to neither
chart.  These are adjacent representation arrows of rank
`representation:1`; they do not make EML a global group object and do not
cross the singular point at zero.

## 7. Release commitments

The frozen production/formal commitments are

```text
apoly/group_rank_factorization.py
  7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8
env-lean/EnvLean/GroupRankFactorization.lean
  a4695324f9199dca7709941ae075e1d05998f28ca6f28114b69d72ceb0f131d8
experiments/exp144_group_rank_factorization.py
  11c392572250f7e372eb9c0af5244b57c055911e54ef6e4431b0ab78c29716e0
```

The exact child and aggregate digests are

```text
9bbc5b939c1205dfebdd7ec27a73c251a4a20813d561d6accc2ad10be3cd5ad4
1ddf499150048e1c35b7acbb28869489b8cf1fb6b1b815f118c5da12b8fe484d
30717bb37f0dfa87244174c45d85500be052352bd2b744b2874a6960eec90014
4d9a44640d265db92751b2b4a2f732a074d4f7ea4f92557afec0d3a8831b2383
d0b69fccebe155d4bb2f38d27c2e6f14f86548a5931472851e9a37f87922c475
b41fa5221051af4d50a5c62a06795b79e40773af41dabe33c7280d8c7fd53f4c
f058bd1899e5580275c2bd07f625f0a649a6a64558149a167e6ef260ba21305b
fd579ff32437ebf6ef9a6825f2b3a26621b6c328dce7c1c4bedf4b89296150d2
report: 5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b
```

The formal module rebuilds in an initially absent target with warnings as
errors.  Its 37 ordered axiom queries consist of 19 exact
`{propext, Classical.choice, Quot.sound}` sets, 12 exact `{propext}` sets,
and six empty sets; no proof escape occurs.  Experiment 144 ordinary and
genuinely fresh executions each report
`98 PASS, 0 FAIL (40 adversarial checks)`.  Independent
semantic/formal/release review passes after making grading fields
context-only, correcting the relative-kernel coordinate, replaying Work 128
transitively, and proving the semantic readout distinct from both displayed
differentials.  Its separate mutation audit rejects all 21 resealed and
fail-closed attacks.

## 8. Gate B and Work-130 handoff

Gate B passes at the algebraic/representation scope: adjacent maps exist in
the abelian `Gamma` pilot and the nonabelian crossed-module control, while
the nonzero-skip obstruction and four-coordinate split repair sharply state
what an adjacent factorization costs.  The ray charts add honest topological
arrows, but no lane supplies geometric cells.

Work 130 should compare the surviving paths in a typed atlas.  In particular,
it should test a coefficient-parametric bridge between the Work-124 globular
tower and this chain pilot, retain right division/difference/sign-XOR as a
pointed heap spine, and ask whether a group-completed face-decoration module
can organize candidate `ker(Phi)` translations.  Any such lattice result
must remain separate from the positive monoid of realizable carrier faces and
must cross a fresh certified-carrier gate before becoming a geometric move.

Work 129 claims no general Dold--Kan implementation or completeness theorem,
no nonabelian Dold--Kan equivalence, no universal group at every geometric
dimension, no literal quotient construction, no packaged chain homotopy
equivalence, no factorization of the semantic skip by chain differentials,
no global EML group homomorphism, no zero-crossing logarithmic chart, no
carrier realization, no geometric rank, no `Phi` theorem, no Work-97
reconnection, and no historical audit-status change.

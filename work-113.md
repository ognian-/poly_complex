# Work 113 — universal Morse-localized classification

Status: complete; independent geometry, theory, and replay-integrity review
passed.  Every exact Work-80 finite
oriented regular semantic sphere now has an executable, choice-carrying
tree--cotree matching and a full integral strong deformation retract to a
polynomially weighted critical complex.  A choice-carrying generating
multigraph and free typed zigzag syntax are explicit; the proof-irrelevant
`EqvGen` object-component quotient is equivalent to `im(Phi)`.

Artifacts:

- `apoly/morse_localization.py` — exact semantic cellular adapter, universal
  tree--cotree choice verifier, perfect matching and Hasse order, integral
  `p/i/h` contraction, complete arithmetic cochain transfer, Work-86 normal
  key, generated paths, choice roofs, and no-natural-root witness;
- `env-lean/EnvLean/MorseLocalizedClassification.lean` — rank-derived Hasse
  acyclicity, critical-vector arithmetic, pairing transfer, the Type-valued
  choice-carrying generator and free zigzag syntax, the exact equivalence of
  typed-zigzag existence with `Relation.EqvGen`, injective Work-86 polynomial
  replay, and the literal equivalence of components with `im(Phi)`;
- `experiments/exp128_morse_localization.py` — the no-argument 149-check
  provenance, matrix, quantifier, mutation, formal, and source-hash gate;
- `theory-3.md`, `theorem-ledger-3.json`, `audit-6-coverage.md`, and
  `audit-6-reviews.json` — versioned integration surfaces; and
- this Work log.

## 1. Exact global theorem

Let `S` be any exact `SemanticSphere` admitted by Work 80.  Thus `S` is a
finite connected oriented regular polygonal cellulation of `S^2`: every edge
has two opposite face incidences, every vertex link is a circle, distinct face
closures satisfy the polyhedral intersection axiom, the dual graph is
connected, and

```text
V - E + F = 2.
```

For every explicit rooted primal spanning tree `T` and root face `q`, the
primal edges outside `T` form a complementary dual spanning tree `T*`.
Pairing every nonroot vertex with its `T` parent edge and every nonroot face
with its `T*` parent edge produces an acyclic matching with critical vector

```text
(critical vertices, critical edges, critical faces) = (1,0,1).
```

The production builder does more than report a matching.  It constructs
integral chain maps and a homotopy

```text
p : C_*(S) -> N(Phi(S)),
i : N(Phi(S)) -> C_*(S),
h : C_*(S) -> C_*(S)[1]
```

and replays, entry by entry over `ZZ`,

```text
p i = id,
id - i p = d h + h d.
```

Here `N(Phi(S))` has one degree-zero generator, no degree-one generator, one
degree-two generator, zero differential, fundamental two-cycle `omega`, and
the polynomial weight `Phi(S)` on `omega`.  It is an algebraic free chain
complex with a polynomial cochain.  It is not a Work-80 regular semantic
sphere and not a vertex-product geometric object.

Define `M_poly/generated-certified-tree-cotree-sdr/v1` to have the admitted
semantic originals and only the coefficient-table normals realized by those
originals as vertices.  Its directed generators are the typed certified
contractions above.  Lean separately constructs a free Type-valued zigzag
syntax with choice-carrying contraction, expansion, and composition terms,
and proves that existence of such a zigzag is equivalent to the
proof-irrelevant relation `Relation.EqvGen`.  No category laws, path quotient,
or hom-set construction are asserted.  At the object-component level,

```text
X ~Morse Y  iff  coeff(X)=coeff(Y),
S ~Morse S' iff  Phi(S)=Phi(S')        for semantic originals S,S',

pi0(M_poly_generated) ~= im(Phi).
```

The last equivalence is constructed on the actual quotient, not inferred
from a common scalar evaluator.  Lean defines a quotient map to the realized
coefficient image, proves Work-86 polynomial replay injective, transports that
image to the literal `Set.range spherePhi`, and composes the two equivalences.
It derives original-object classification using `Quotient.exact` and proves
coefficient equality iff semantic-`Phi` equality on raw boundaries.

## 2. Why every primal tree has a complementary dual tree

The executable constructor first builds a primal breadth-first spanning tree
and independently verifies the complement in the dual graph.  The universal
mathematical reason is the planar tree--cotree theorem, and in this exact
domain it has a short proof.

Euler gives

```text
|E \ T| = E-(V-1) = F-1.
```

If the dual subgraph on `E \ T` were disconnected, take a nonempty proper
union of its face components.  Every edge in the boundary of that union would
belong to `T`.  Closed opposite face incidence makes that boundary a nonzero
mod-two cycle in the primal graph, impossible in a tree.  Hence the complement
is dual-connected; with `F-1` edges it is a dual tree.

The certificate does not trust this prose during replay.  It stores every
primal and dual parent, both depth tables, the exact edge partition, the
matching, and a complete topological order of the directed Hasse graph.  It
also sends the matching to the independent frozen Work-8 checker.  All edges
are used exactly once.  Alternating paths in the vertex--edge stratum descend
the primal tree, while face--edge paths follow the rooted dual tree; after a
path drops through a primal edge it cannot re-enter rank two.  The stored
strict Hasse order supplies a direct global acyclicity certificate.  Lean
proves abstractly that a strict rank along every directed edge excludes a
nonempty directed cycle.

## 3. Full integral deformation retract

Let the oriented cellular boundary matrices be

```text
d1 : ZZ^E -> ZZ^V,
d2 : ZZ^F -> ZZ^E,
z  = (1,...,1)^t in ZZ^F.
```

The Work-80 orientation guarantees `d1*d2=0` and `d2*z=0`.  Let `r` be the
root vertex and `q` the root face.  The maps in degrees zero and two are

```text
p0 = (1,...,1),       i0 = e_r,
p2 = e_q^t,           i2 = z.
```

For each vertex, the corresponding column of `h0 : ZZ^V -> ZZ^E` is the
signed primal-tree path from `r` to that vertex.  Therefore

```text
d1*h0 = I_V - i0*p0.
```

Write `R=E\T`, and delete the root-face column from `d2`.  The matrix

```text
A = d2[R, F\{q}]
```

is the reduced signed incidence matrix of the dual tree, so `det(A)=+-1`.
Set

```text
B = I_E - h0*d1,
h1[F\{q},:] = A^(-1) B[R,:],
h1[q,:] = 0.
```

The inverse is integral.  Exact replay verifies

```text
d2*h1 + h0*d1 = I_E,
h1*d2 = I_F - z*e_q^t.
```

Together these are the stated SDR identities in every degree.  This repairs a
specific limitation of the historical `apoly/morse.py`: its reduced matrices
and `eq37_holds` Boolean did not expose `p`, `i`, or `h`, and therefore were
insufficient as the trust boundary for a localization arrow.

## 4. Complete cochain transfer

The source arithmetic cochain stores one exact entry for every semantic face;
a missing key is rejected rather than read as zero.  With row vector `mu`,

```text
mu_M = mu*i2 = sum_F mu(F) = Phi(S),
p2*z = 1.
```

The certificate additionally stores `kappa=mu*h1` and checks

```text
mu - (mu*i2)*p2 = kappa*d2.
```

Thus the transferred normal cochain pulls back to a cochain cohomologous to
the complete source cochain; no false assertion of strict cochain preservation
is made.  Work 86 normalizes `U(S)` by literal factor swaps, occurrence swaps,
opposite-pair cancellations, and births.  Its canonical coefficient table is
the normal-object key and replays to the same `Phi`.  Polynomial equality is
therefore not being used as a substitute rewrite transcript.

## 5. Choices and comparison roofs

The deterministic executable default chooses identifier-minimal roots and a
lexicographic breadth-first tree, but callers may supply any valid primal tree
and roots.  Different choices give different contraction digests.  If `q` and
`q'` are two choices for the same sphere, Work 113 retains the typed zigzag

```text
N(Phi(S)) --rho_q^(-1)--> S --rho_q'--> N(Phi(S)).
```

The Python path certificate and Lean `choiceComparisonZigzag` retain both
choice terms.  No equality with the empty zigzag, uniqueness, path
independence, category law, contractibility, or coherence is inferred from
the component theorem.

This is necessary, not cosmetic.  The labelled canonical zero tetrahedron has
the orientation-preserving, label-preserving double transposition

```text
(0 1)(2 3),
```

which fixes no vertex.  An automorphism-natural chosen vertex root would have
to be fixed by this automorphism, a contradiction.  The executable witness
and the generic Lean fixed-point argument both retain this obstruction.

## 6. Exact relation to Work 112

Work 112 proved that literal `v3.1` preserves polygon spectra and that its
zero-`Phi` fibre contains countably many literal components.  Work 113 does
not retract that theorem.  It adds genuinely algebraic normal objects and
certified SDR arrows to a new relation.

In particular, the canonical literal zero object and the all-zero cube have
different literal polygon spectra and are not `v3.1`-connected, but both have
an explicit Work-113 contraction to the same zero-weight critical normal.
The same holds for the cancellation and all-zero prism obstruction families.
Consequently any comparison from literal components to the Morse-localized
components collapses the already proved countable zero-fibre family.  Such a
comparison cannot be component-injective.

## 7. Verification and commitments

The focused gate completes

```text
exp128              149 PASS, 0 FAIL
cellular             cc7ed1a2d555c2d2f0520aa45e673ba001dc90074d52ca851581d5a93a3ad0e8
tree-cotree          720e3a71c0e0077550d7f32d8ea29398eb906907128df30cec7a31bfaecfdff9
integral SDR         146b1ac9b331d945e0bbeff00a07531d62fff1a0e05812a7707ef91758a7b982
zero normal          677253c2a26471004083833c1abecd843fe2a17ce1379669182eef37fc957709
literal collapse     e98d54ebf5543c83176287cc9cb28f19fed89e78e478709faef8dea4e045cea6
choice roof          f5ebbf4e7d77544b63b8fb31bec4fd0e3b82a191cdc3b6b49fe0c01138bbd62c
root obstruction     df005a3e54f83aaa1c8c8c7d46c3733972df916e8f43d030a5d46c2f230827f1
report               3a41ff7b3fd7cb9ba217f6301b058a89145e3310dfa3c255415c5ef409476f05.
```

Stable source commitments are

```text
production  8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3
Lean        58bc4c4a50fdd8a3c79eea92bd39aee3f83de9c6bc036ba211e27651d94c7429.
```

Normal execution and execution from fresh external Python, XDG, bytecode, and
temporary cache roots both complete with `149 PASS, 0 FAIL` and the same
certificate/report digests.  Independent geometry and theory replays reproduce
the count and commitments.

The gate covers eight varied source shapes, semantic polygons rather than
fine triangles, orientation reversal, sparse reindexing, all sixteen
tetrahedral spanning trees, all sixteen tetrahedral root pairs, a 16-gonal
prism, and a degree-20 monomial.  It attacks boundary signs, missing cochain
entries, Boolean coefficients, roots, parents, edge partitions, matchings,
Hasse orders, determinants, every load-bearing SDR matrix, the cochain
homotopy, transferred weight, normal rank/differential, path composability,
component Booleans, comparison identity/coherence, naturality, relation scope,
and retained nonclaims.  Re-sealed Boolean substitutions are rejected in
identifier, cycle, depth, parent, Hasse, critical-vector, transfer, and root
slots.  Polynomial commitments are compared to freshly generated canonical
syntax before use and parsed only by an AST whitelist; a forged evaluator
string is rejected without execution.

## 8. Retained boundary and next scope

Work 113 proves a global classification of the explicitly generated
Morse-localized object-component relation.  It supplies a free typed zigzag
presentation but no category or quotient-groupoid structure.  It does not
prove:

- a literal `v3.1` path or a reflection of SDR arrows to vertex-product
  geometry;
- a faithful, conservative, or component-injective comparison back to the
  literal category;
- that the algebraic critical normal is a regular semantic sphere;
- a canonical root, tree, contraction arrow, comparison, or natural
  normalization on unrooted objects;
- discrete hom-sets, contractible fibres, a hom-set classification, or
  coherent comparison loops;
- convergence, path bounds, double/globular coherence, or finite derivation
  type;
- arbitrary interior-carrier normalization or the Work-82 external PL
  adapters; or
- faithful geometric realization of the Work-86 occurrence rules.

Proceed to Work 114.  Construct the exact comparison map from literal `v3.1`
components to the Morse-localized quotient, prove its image and fibres, and
state the residual original-category moduli without confusing their collapse
under localization with literal connectivity.

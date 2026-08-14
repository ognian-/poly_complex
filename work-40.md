# Work 40 — defect, Orlik–Terao, and toric move algebra

Status: complete and independently adversarially reviewed.

This work implements the opportunity identified in `audit-2.md` §§5.1, 5.4,
6.1, and 6.2.  It is an exact finite algebra experiment, not a claim that all
triangulation fibers, realization spaces, or higher rewrite groupoids have
been classified.

Artifacts:

- `apoly/defect_algebra.py` — reusable exact routines;
- `experiments/exp55_defect_toric.py` — deterministic assertion suite;
- this work record.

`apoly/__init__.py` did not need an export change: the experiment imports the
new submodule directly.

## 1. Universal signed-face valuation

Let `M = N^(X)` and let a signed face occurrence carry
`(epsilon, alpha) in {+1,-1} x M`.  The implemented signature is

```text
c_K(alpha) = sum_{F with exponent alpha} epsilon_F,
```

stored sparsely as an integer dictionary.  The code verifies exactly that

```text
c_(K disjoint-union L) = c_K + c_L,
c_(-K)                  = -c_K,
c_(K product L)         = c_K * c_L
```

where the last product is convolution under exponent addition.

### Factorization theorem

Suppose `v` is additive on disjoint face occurrences, reverses sign under
orientation reversal, and the contribution of a positive face depends only
on its exponent `alpha`.  Write that contribution as `w(alpha)`.  Then

```text
v(K) = sum_F epsilon_F w(alpha_F)
     = sum_alpha c_K(alpha) w(alpha).
```

Thus `v` factors uniquely through `c_K`.  This is a direct proof: split `K`
into its face occurrences by additivity, apply sign cancellation, and group
equal exponents.  `face_local_valuation` and `evaluate_signature` are the two
sides of this identity; exp55 checks them on signed, cancelling, disjoint,
reversed, and product examples.

This universality is only for **additive, sign-cancelling, face-local**
valuations.  It says nothing about invariants retaining incidence, gluing,
ordering, topology, or path data.

### Correct no-go scope

`finite_complete_no_go` checks all three hypotheses of the finite no-go
statement:

1. every supplied move preserves `Phi`;
2. the move graph connects every equal-`Phi` fiber;
3. the candidate invariant is constant on every move edge.

Only then does it construct `Ibar` with `I = Ibar o Phi`.  In exp55 a
face-local valuation factors through the one complete signature fiber.  Raw
presentation size distinguishes a cancellation insertion, and is rejected
because it is not move-invariant.  Distinguishing equal-`Phi` presentations
therefore refutes an invariance or completeness hypothesis; it does not evade
the theorem.  The factor is unique on the finite image of `Phi` occurring in
the supplied objects; the theorem does not choose an extension to a larger
declared codomain.

## 2. Coefficient-sensitive circuit and Orlik–Terao algebra

For an exact rational representation matrix `A`, the module enumerates every
minimally dependent column set and normalizes its null vector to primitive
integer coefficients.  For a circuit relation

```text
sum_i lambda_i a_i = 0,
```

it builds

```text
D_lambda = sum_i lambda_i product_(j in C, j != i) x_j.
```

On the algebraic torus it verifies symbolically

```text
D_lambda = (product_(j in C) x_j) (sum_(i in C) lambda_i / x_i).
```

Consequently all circuit polynomials vanish at a nonzero point `x` exactly
when the reciprocal vector `(1/x_i)` annihilates every relation, equivalently
lies in the row space of `A`.  The closure of this torus locus is the
reciprocal linear space; the circuit polynomials are its Orlik–Terao
generators.  The experiment directly checks the torus equivalence, not a
scheme-theoretic closure theorem in arbitrary generality.

### Non-unimodular represented example

Exp55 uses

```text
    [1 0 1 1]
A = [0 1 2 3].
```

It has four primitive circuits:

```text
(1,2,-1,0), (1,3,0,-1), (1,0,-3,2), (0,1,1,-1).
```

Their circuit polynomials are

```text
-x0*x1 + 2*x0*x2 + x1*x2,
-x0*x1 + 3*x0*x3 + x1*x3,
 2*x0*x2 - 3*x0*x3 + x2*x3,
-x1*x2 + x1*x3 + x2*x3.
```

The reciprocal vector `(2,5,12,17) = (2,5)A` gives the torus point
`(1/2,1/5,1/12,1/17)`, where all four defects vanish.  Replacing
`(1,2,-1)` by its sign pattern `(1,1,-1)` fails at this same point, providing
an explicit coefficient-sensitivity witness.  On the exact 256-point torus
grid `{−1,1,−1/2,1/2}^4`, reciprocal-rowspace membership agrees with
simultaneous circuit vanishing at all 256 points (two points lie on the
reciprocal plane).

For ground order `0<1<2<3`, the minimal broken circuits are

```text
{1,2}, {1,3}, {2,3}.
```

The exact reverse-variable lexicographic Groebner basis has those three
squarefree leading monomials.  Hence the NBC/initial Stanley–Reisner Hilbert
series is

```text
H(t) = (1 + 2t)/(1-t)^2,
```

and direct standard-monomial counts in degrees `0..6` are

```text
1, 4, 7, 10, 13, 16, 19.
```

Exact subset-rank enumeration identifies the underlying support matroid as
`U_(2,4)` and gives

```text
T_M(x,y) = x^2 + 2x + 2y + y^2,
chi_M(q) = q^2 - 4q + 3 = (-1)^2 T_M(1-q,0).
```

These two polynomials, like the NBC complex, depend only on represented
matroid ranks and not on the magnitudes of the circuit coefficients.

This repairs the sign-only/circuit-count shortcut.  Circuit coefficient
magnitudes control the Orlik--Terao equations and their torus locus.  The NBC
complex and its Hilbert series instead depend on the ordered underlying
matroid (circuit supports), not those magnitudes.  A raw circuit count
determines neither kind of data.

## 3. Signed signature matrices and exact Markov/Graver bases

`SignatureColumn` implements

```text
B_l(e_F) = epsilon_F X^(alpha_F)
```

as an explicit integer column.  Opposite orientations are supported.  For
the small signed example `B=[1,1,-1]`, the full Graver basis has the following
three representatives modulo the symmetry `g <-> -g`:

```text
(1,-1,0), (1,0,1), (0,1,1).
```

The standard signed-vector Graver basis contains both signs of each listed
representative.  The deterministic minimal Markov basis needs only two:

```text
(1,-1,0), (1,0,1).
```

### Exact signed-unit basis theorem

For any matrix whose column has one nonzero entry, equal to `+1` or `-1`,
rows decouple.  Its primitive conformal kernel moves are exactly:

- `e_i-e_j` for same-row, same-sign columns;
- `e_i+e_j` for same-row, opposite-sign columns.

These support-two primitive moves are the Graver basis (with both signs, or
one representative per sign pair in the implementation).  The full Graver
set is also a generally nonminimal Markov basis: cancel positive/negative
column pairs, then redistribute mass inside each equal-sign row group.
Conversely, any kernel vector with larger support or coefficient has one of
these as a proper conformal submove, so it is not Graver-primitive.

A smaller deterministic Markov basis chooses star edges inside each sign
class and one root positive-negative cancellation when both signs occur.  In
a row containing `m` columns this is a signed spanning tree with `m-1` moves;
removing an edge disconnects it.  Thus the implementation separately returns
an inclusion-minimal Markov basis and the complete finite Graver set modulo
sign for this matrix class, neither by a bounded-norm search.

## 4. The work-10 hexagon toric fiber

For labels `[1,a,b,1,1,1]`, all 20 candidate positive oriented triangles are
columns of `B_l`.  The monomial rows, in exponent order, are

```text
1, b, a, ab
```

with column-class sizes

```text
4, 6, 6, 4.
```

Therefore

```text
shape(B_l) = 4 x 20,
rank(B_l) = 4,
rank_Z ker(B_l) = 16,
chosen minimal Markov basis size = (4-1)+(6-1)+(6-1)+(4-1) = 16,
|Graver/{+/-}| = C(4,2)+C(6,2)+C(6,2)+C(4,2) = 42.
```

The 42 unoriented Graver representatives (84 signed vectors) themselves form
a valid but nonminimal Markov basis.

The work-10 triangulations `T0` and `T9` both map to signature
`(1,1,1,1)`, corresponding to `ab+a+b+1`.  Their difference is an
eight-support integer-kernel macro move.

The complete nonnegative fiber over `(1,1,1,1)` has

```text
4 * 6 * 6 * 4 = 576
```

lattice points.  Exact BFS uses the 16-move minimal Markov basis to connect
all 576 points.  The explicit polygon-triangulation filter retains only two
points: `T0` and `T9`.  Even the induced atomic Graver graph on those two
geometric points has no edge.  The endpoint macro decomposes into four Graver
swaps, but its three
proper intermediate vectors all fail the triangulation filter:

```text
geometric flags = True, False, False, False, True.
```

This is the required geometric counterexample:

> lattice-fiber connectivity does not imply connectivity inside the
> realization subspace.

The classified macro has geometrically valid endpoints, but its atomic
algebraic decomposition is not a geometric path.  Finding minimal geometric
lift gadgets remains open.

The deterministic four swaps (removed face to added face) are

```text
345 -> 045,  235 -> 234,  015 -> 014,  125 -> 124,
```

one within each of the `1,b,a,ab` signature rows.

## 5. Exact defect cochain and semantic debt

On the 14-vertex, 21-edge hexagon flip graph, exp55 uses the source-minus-
target convention

```text
D(u->v) = Phi(u)-Phi(v) = dPhi(u->v).
```

Thus every path integral telescopes to its endpoint difference.  All six
pentagonal and all three square 2-faces of this associahedron are checked,
but this is an exact-cochain identity, not evidence that a scalar cycle is
filled by a higher cell.

For `T0` and `T9`:

- no path exists in the individually zero-defect flip subgraph;
- the balanced path `T0->T1->T3->T9` has debts
  `0, 1-b, 1-a, 0` and height `2`;
- exact bottleneck search proves the minimax height is also `2` and returns
  that path;
- if the classified endpoint kernel macro is admitted as one move, its debt
  height is `0`, although its Graver decomposition leaves geometry.

Exactness makes accumulated debt at a vertex path-independent:

```text
r(v) = Phi(T0)-Phi(v).
```

Therefore minimax debt is a finite bottleneck path problem with vertex weight
`||Phi(T0)-Phi(v)||_1`, not an enumeration of all walks.

Equivalently, `T0` and `T9` first merge in the zero-dimensional sublevel
connectivity filtration at threshold `2`.  This is the informative persistent
datum extracted here; no full barcode or Reeb-graph classification is claimed.

## 6. Scalar defect ideal for the selected hexagon graph

The 21 flip edges of this specific hexagon graph, each given the experiment's
chosen orientation, give six distinct nonzero defect polynomials in
`QQ[a,b]`.  Their ideal has reduced Groebner basis

```text
I_R = <a-1, b-1>.
```

Every triangulation potential reduces to the same quotient class `4` in
`QQ[a,b]/I_R`.  This quotient has the universal property only relative to the
supplied 21 scalar relations on this graph.  It is not a rule-scheme ideal for
other polygons or contexts.  It does not prove:

- that those flips are sound before quotienting;
- that the rule family is complete for equal signatures;
- that arbitrary toric-fiber points are realizable;
- that cycle telescoping supplies coherence cells;
- that relations or syzygies among defects have been classified.

## 7. Exit condition and reproducibility

The Work 40 exit pair is resolved precisely:

- `T0,T9` have equal signature and are disconnected by zero-defect flips;
- their difference is classified in `ker_Z(B_l)` and decomposes into four
  Graver generators;
- the algebraic decomposition is certified obstructed geometrically because
  every proper intermediate fails the exact triangulation filter;
- the original geometric flip graph still connects them by a balanced path
  of minimax semantic-debt height `2`.

Verification command:

```bash
source /home/ogi/miniforge3/bin/activate apoly
python -m py_compile apoly/defect_algebra.py experiments/exp55_defect_toric.py
python experiments/exp55_defect_toric.py
git diff --check -- apoly/defect_algebra.py experiments/exp55_defect_toric.py work-40.md
```

Deterministic output summary:

```text
39 assertions passed
4 represented circuits; 3 minimal broken circuits
B_l: 4x20, kernel rank 16
16 moves in the chosen minimal Markov basis
42 Graver representatives modulo sign (84 signed vectors)
576 algebraic fiber points; 2 geometric points
4 atomic swaps in the macro decomposition
21 flip edges; 9 telescoping 2-faces (6 pentagons + 3 squares)
minimax semantic-debt height 2
I_R = <a-1,b-1> in QQ[a,b] for the selected 21 edges
```

## 8. Independent adversarial review

A separate read-only mathematical review reran the original 37 assertions and
an independent threshold-connectivity calculation.  Two subsequent exact
subset-rank regressions add the Tutte and characteristic polynomials displayed
above.  It found no blocking error and confirmed the minimax debt height `2`.
Five precision issues were raised
and are resolved in the final text and API contract:

- `signed_unit_graver_basis` returns one representative from each `{g,-g}`
  pair; the full signed Graver set has both signs;
- the 42 representatives form a valid nonminimal Markov basis, while the
  chosen inclusion-minimal spanning-tree basis has 16 moves, so no unique
  “the Markov basis” cardinality is asserted;
- Orlik--Terao coefficients control equations and the torus locus, whereas the
  NBC complex/Hilbert series depends only on ordered circuit supports;
- `universal_defect_ideal` is universal only for the selected 21 hexagon edges
  over `QQ[a,b]`, not for every polygon or rule context; and
- `finite_complete_no_go` constructs a unique factor on the observed finite
  image of `Phi`, without choosing an extension to a larger codomain.

The resulting stage is complete and adversarially reviewed within this exact
finite/algebraic scope.  The geometric-realizability caveat is witnessed, not
merely stated: 574 of 576 algebraic fiber points are non-geometric, and every
proper intermediate of the four-Graver endpoint decomposition fails the
triangulation filter.

# Work 74 — sharing, extended formulations, and the PIT boundary

Status: complete and independently reviewed after correction of the initial
fanout witness.

This Work turns the proposed sharing dictionary into two exact theorems and
one controlled obstruction.  Strictly positive ADD/MUL circuits have
recursive Newton semantics, and the corresponding point/Balas/Minkowski
construction gives an explicit extended formulation with two inequalities
per **unrolled ADD occurrence**.  This is the size of the supplied
construction, not a lower bound.  For

```text
p_n = product_i (1+x_i),
```

both the direct cube formulation and this recursive construction have `2n`
inequalities, while the factored circuit has `2n-1` operations.  This proximity
is real under the standard inequality-only convention, but it is not a
general DAG-size theorem.  Literal lift sharing succeeds on one interval
fixture and fails on a separate three-dimensional fixture; a reusable-lift
compatibility theorem is therefore additional data.  Equations also add a
large convention-dependent overhead.

PIT and equality in the scalar evaluator kernel are explicitly
interreducible by linear-size syntax maps.  The further passage to geometric
move connectivity remains conditional on a typed, polynomial-size, sound,
kernel-complete encoding that the project does not currently have.

Artifacts:

- `apoly/circuit_polyhedra.py` — typed positive/PIT syntax, recursive Newton
  certificates, literal extended formulations, cube reports, sharing audit,
  reductions, and connectivity contracts;
- `experiments/exp89_sharing_ef_pit.py` — 112 exact polyhedral, arithmetic,
  adversarial, and regression checks;
- the FKPT source pin established by Work 68;
- this Work log.

## 1. Exact cancellation-free Newton semantics

The Newton layer accepts one-output binary circuits with positive integer
constants and only `ADD` and `MUL`.  At every reachable node it constructs the
polytope recursively:

```text
NP(positive constant) = {0},
NP(x_i)                = {e_i},
NP(f+g)                = conv(NP(f) union NP(g)),
NP(f*g)                = NP(f) + NP(g).
```

The output vertices are checked against an independent exact expansion of the
evaluated polynomial.  Positivity is load-bearing.  Zero and negative
constants, negation, malformed references, nonbinary gates, and undeclared
variables are rejected.  A cancellation such as `x+(-x)` remains a valid PIT
instance in the separate integer-circuit type, but it cannot enter the
positive Newton theorem.

For `p_n`, `n=0,...,8`, the recursive polytope is exactly `[0,1]^n` and has all
`2^n` support points.  These are bounded exact checks plus a general recursive
certificate for the declared positive syntax; they do not assert Newton
semantics for cancellation-capable circuits.

## 2. Literal extended formulations and the counting convention

Every formulation stores all rational variables, inequalities, equations,
and projected coordinates.  Point leaves use coordinate-fixing equations and
no inequalities.  `ADD` uses the homogenized Balas construction with two
nonnegative mixing weights; `MUL` uses independent lift copies and a
Minkowski-sum projection.  Sage constructs the rational H-polyhedron and
checks the projected vertex hull exactly.

The primary size convention is the standard extension-complexity convention
used by the pinned FKPT source:

```text
size = number of inequalities; equations are excluded.
```

Under that convention, the supplied unrolling construction has the exact
formula

```text
2 * (number of ADD occurrences in the unrolled formula).
```

Equations are never hidden: an adversarial control also counts all displayed
constraints.  Thus a claim made under the inequality-only convention cannot
be reused under a convention that charges equations.

## 3. The exact cube panel

For every `n=0,...,8`, the report separately counts literal support, reachable
DAG nodes, explicit COPY nodes, the unrolled formula, and both extended
formulations.  For `n>0`:

```text
support points                         2^n
factored DAG operations               2n-1
reachable DAG nodes                   3n
explicit-COPY operations              3n-2
explicit-COPY reachable nodes         4n-1
unrolled operation occurrences        2n-1
direct cube inequalities              2n
recursive EF inequalities             2n
recursive EF equations                4n^2
recursive EF variables                4n^2+n
all displayed constraints             4n^2+2n.
```

The `n=0` row is the explicit point convention.  Sage validates both the
direct `0<=x_i<=1` H-form and the recursive projection exactly for every row.

The upper bound `xc([0,1]^n)<=2n` is supplied directly by the cube H-form.  For
`n>0`, equality `xc([0,1]^n)=2n` is imported only from the Work-68 FKPT pin via
the slack-matrix/nonnegative-rank theorem.  The tempting argument that facets
of a projection must come from facets of the extension is marked invalid and
fails certificate replay.

At `n=3`, for example, the circuit has five operations and the EF has six
inequalities, but 42 displayed constraints if equations are charged.  The
near equality is therefore an exact statement in one declared convention,
not a convention-free identification of circuits with formulations.

## 4. What sharing does and does not buy

In the factored `p_n` DAG, the only fanout is the constant point leaf.  A point
lift has zero inequality cost, so inlining it is harmless and the unrolled
ADD count equals the reachable ADD count `n`.

The first nonpoint-fanout diamond has

```text
5 reachable operations,       3 reachable ADD nodes,
11 unrolled operations,       8 unrolled ADD occurrences.
```

The generic unrolling construction uses 16 inequalities and projects exactly
to `[0,4]`.  The initial implementation incorrectly promoted that count to a
necessity result because identifying lift variables loses one differently
scaled lift pair.  Independent review constructed the literal fully shared
Balas H-form with six nonnegativity inequalities and five equations; it is
bounded and still projects exactly to `[0,4]`.  Losing one lift pair therefore
does not imply losing a projected point.

A separate three-dimensional control supplies the genuine obstruction.  Put

```text
S = conv(0,e_x),    L = conv(S,e_y),    R = conv(S,e_z),
output = L+R.
```

The unrolled circuit has four ADD occurrences, eight inequalities, and exact
Newton vertices

```text
0, e_z, e_y, e_y+e_z, e_x+e_z, e_x+e_y, 2e_x.
```

The literal six-inequality shared lift forces the two occurrences of `S` to
have the same homogenizing scale.  Its exact projection has only
`0,e_y+e_z,2e_x`, so it loses four vertices.  This proves that literal
identification of a nonpoint lift can fail; it does **not** prove that every
nonpoint fanout must be unrolled, that eight inequalities are minimal, or
that no other shared formulation exists.  Reusable EF substructure needs its
own compatibility theorem.

## 5. PIT is exactly the scalar-kernel shadow

The PIT syntax allows integer constants, `ADD`, `MUL`, and `NEG`, with no
polynomial expansion performed by the structural reduction map.  The two
decision problems are

```text
PIT:             does eval(C)=0?
scalar kernel:   does eval(L)=eval(R)?
```

They are definitionally interreducible:

```text
C  |->  (C,0),             additive overhead 1 node,
(L,R)  |->  L-R,           additive overhead 2 nodes.
```

Exact bounded certificates check both yes- and no-instances.  The theorem is
about the evaluator-kernel quotient of the typed circuit syntax.  It does not
depend on the positive Newton layer and does not turn the bounded verifier
itself into a complexity-theoretic PIT algorithm.

## 6. Why geometric connectivity is still conditional

To reduce scalar-kernel equality to connectivity under geometric moves one
still needs all of:

1. a total typed encoding from arithmetic circuits to geometric objects;
2. a polynomial bound on encoded objects and move instances;
3. soundness of every encoded move for circuit evaluation; and
4. kernel completeness: equal evaluations imply move connectivity.

None of those four encoding obligations is discharged here.  Work 67's exact
three-object fixture replays the obstruction: `a,b,c` have equal scalar
semantics, the single move `a<->b` is sound, yet `c` is disconnected.  Adding
the missing finite move makes that toy presentation complete, illustrating
the hypothesis rather than proving it in general.

Thus PIT is an exact shadow of scalar semantic equality.  It is only a
conditional shadow of unrestricted evaluation-fiber connectivity.

## 7. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp89-pycache \
  python -u experiments/exp89_sharing_ef_pit.py
```

The corrected gate passes 112 exact assertions.  It validates both cube projections
through `n=8`, replays Work 66's circuit counts and Work 67's finite quotient,
rejects cancellation in the Newton layer, rejects floating H-data and wrong
projection targets, verifies both the positive interval-sharing control and
the genuine three-dimensional projection failure, preserves both answers
under both PIT reductions, and fails forged lower-bound and
connectivity-completeness claims.  It also inventories constant, ADD, NEG,
and fanout circuit inputs before returning the typed absence of a geometric
codomain/move-family encoder.

## 8. Exact nonclaims

Work 74 does not prove:

- Newton recursion for circuits with zero coefficients or cancellation;
- an inequality bound in terms of reachable DAG operations for arbitrary
  fanout;
- that every nonpoint fanout requires copying or that unrolled occurrence
  count is a lower bound;
- equality between circuit size and extension complexity;
- the cube lower bound by a projected-facet argument;
- a small formulation when equations are counted as constraints;
- a deterministic polynomial-time algorithm for unrestricted PIT; or
- an unconditional reduction from scalar equality or PIT to geometric move
  connectivity.

## 9. Independent adversarial review

The first read-only review reconstructed the H-forms and found that the
original one-dimensional "unsafe sharing" witness was false at the
projection level: its literal six-inequality shared formulation still gives
`[0,4]`.  That claim and every `needs 16`/`unsafe` label were removed.  The
reviewer then supplied and independently checked the three-dimensional
replacement above, whose shared projection has three rather than seven
vertices.  It also found that Work 67's string-labelled finite presentation
was not itself a circuit-to-geometry encoding; the corrected implementation
now returns the missing codomain type and move family as the first bounded
search obstruction.

The final read-only replay passes all 112 checks.  It reconstructs both
literal shared H-forms, recovers the `7` versus `3` vertex comparison, and
confirms that the unrolled count is used only as the supplied construction's
upper bound.  It also replays the four smallest circuit input fixtures and
the typed missing-codomain obstruction.  The FKPT import boundary, PIT maps,
and four conditional connectivity hypotheses remain unchanged.  The reviewer
therefore signs off the corrected theorem language and negative results.

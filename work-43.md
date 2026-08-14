# Work log — exact rank-two spherical Fibonacci and branched `Z/2` DW data

Status: complete and independently convention-reviewed; all exact regressions
pass.

This stage executes audit-2 §§6.5, 6.6, and 6.12 at the smallest honest cut.
It constructs one real spherical `F -> Tet` projection, supplies all local
normalization identities for that datum, treats the two pointed cocycles as
branched oriented theories, and classifies those pointed theories by induced
closed-manifold values.  It does not promote the old work-36 tensor scheme to
a fusion-category moduli space and does not invent a boundary pairing with
`Phi`.

The implementation is:

- `apoly/spherical.py`: reusable exact spherical/DW data and enumerators;
- `experiments/exp58_spherical_dw.py`: 48 fail-fast exact regressions.

## 1. Convention-fixed Fibonacci spherical data

The two simples are `0=1` and `1=tau`.  The unit, duality, fusion,
dimensions, and pivotal normalization are explicit:

```text
0*=0, tau*=tau,
0*x=x*0=x, tau*tau=0+tau,
d_0=1, d_tau=phi=(1+sqrt(5))/2,
j_0=j_tau=+1,
D^2=sum_i d_i^2=1+phi^2=phi+2.
```

The canonical positive Fibonacci pivotal structure is supplied here as input,
rather than reconstructed from the pivotal axioms.  For that supplied
structure, left and right pivotal traces agree and are positive.  The selected
trivalent bases are unit-normalized, orthonormal and symmetric; the
off-diagonal entries below are positive.  This is the fixed gauge in which
literal tetrahedral symmetry is asserted.

The only non-unit raw associator blocks are

```text
F^{tau,tau,tau}_0 = (1),

F^{tau,tau,tau}_tau
  = [[phi^-1,   phi^-1/2],
     [phi^-1/2, -phi^-1 ]].
```

The second matrix is exactly orthogonal.  Every admissible `F` involving a
unit input is one.  Across the binary label set there are 15 admissible
channel entries, ten of them unit cases.

The project reads a tetrahedron in edge order

```text
(g01,g02,g03,g12,g13,g23)
```

and associator order

```text
(a,b,c,d,e,f)=(g01,g12,g23,g03,g02,g13).
```

For this convention the actual spherical projection is

```text
Tet(a,b,c,d,e,f) = F^{abc}_d[e,f] / sqrt(d_e d_f),
F^{abc}_d[e,f]   = Tet(a,b,c,d,e,f) sqrt(d_e d_f).
```

All dimensions are nonzero, so this coordinate relation is invertible on all
15 admissible channels.  Exp58 checks both directions exactly.  This is the
projection missing in work 38.

For reference, a multiplicity-free vertex-basis gauge `u_ab^e` acts by

```text
F'^{abc}_d[e,f]
 = (u_ab^e u_ec^d)/(u_bc^f u_af^d) F^{abc}_d[e,f].
```

The module exposes that factor but does not quotient arbitrary gauges.
Tetrahedral constancy belongs to the displayed symmetric spherical gauge, not
to an arbitrary raw `F` representative.  Indeed, 96 of the 1536 raw-`F`
geometric comparisons differ, while every normalized `Tet` comparison agrees.

## 2. Exact spherical local identities

The convention-correct six-j action from `apoly.sixj` is the same order-24
edge action as geometric vertex permutations.  Exp58 checks

```text
Tet(g) = Tet(p.g)
```

for all `64` binary edge labelings and all `24` transformations: `1536/1536`
exact identities.

### 2.1 Weighted `2<->3`

On every labeling of the nine boundary edges of the bipyramid, the two-
tetrahedron contraction equals

```text
sum_x d_x Tet(T0134) Tet(T1234) Tet(T0234).
```

Here `x` labels the new interior edge `34`.  All `2^9=512` equations hold
exactly in `Q(sqrt(5),sqrt(phi))`.  There are no numerical tolerances.

### 2.2 Bubble/unit

For every admissible external quadruple and channel pair, exp58 verifies

```text
sum_f d_f Tet(a,b,c,d,e,f) Tet(a,b,c,d,e',f)
  = delta(e,e')/d_e.
```

There are exactly 15 such channel cases, and all pass.  Together with the ten
explicit unit entries this supplies the unit/bubble normalization omitted by
work 36.

### 2.3 Vertex-normalized `1<->4`

This stage takes the explicit-finite-identity option in audit-2 §6.5 rather
than constructing a universal spherical equation scheme.  For every one of
the 64 boundary labelings it checks

```text
Tet(T0123)
 = D^-2 sum_(x04,x14,x24,x34)
     (d_x04 d_x14 d_x24 d_x34)
     Tet(T0124) Tet(T0134) Tet(T0234) Tet(T1234).
```

The equality is exact in all `64/64` cases.  Since a stellar subdivision adds
one vertex, this finite local identity is sufficient to fix the closed-state-
sum vertex normalizer to `D^-2`.  It is also a direct regression of the zero
boundary cases; no ratio collector silently discards them.

## 3. Branched oriented pointed theories

For `epsilon in {0,1}`, the pointed datum is

```text
omega_epsilon(a,b,c)=(-1)^(epsilon*a*b*c),  a,b,c in Z/2.
```

It is normalized whenever any argument is zero.  The cocycle equation is

```text
omega(b,c,d) omega(a,b+c,d) omega(a,b,c)
 = omega(a+b,c,d) omega(a,b,c+d).
```

Exp58 verifies all 16 group quadruples for each epsilon.  On the boundary of
the ordered 4-simplex, face `i` has orientation `(-1)^i`; negative faces call
the multiplicative inverse of the tetrahedron weight.  The product of all
five oriented face weights is one in all `2*16=32` cases, which is precisely
the oriented `2<->3` move.

For `1<->4`, put a new greatest vertex `4` inside `[0123]`.  The oriented
subtetrahedra occur with signs

```text
[0124] - [0134] + [0234] - [1234].
```

A fixed flat boundary coloring has two extensions, indexed by the group value
at vertex 4.  Each oriented product equals the original tetrahedron weight by
the cocycle equation, and division by `|Z/2|=2` removes this vertex-gauge
multiplicity.  Exp58 verifies all eight boundary cases for each cocycle,
`16/16` total.

This branching is essential.  The nontrivial representative splits 32 of
the finite ordered geometric comparisons.  Orientation reversal is always
implemented as an inverse even though `+/-1` happens to be self-inverse.
Nothing requires the nontrivial cocycle to be an unbranched geometric-`S4`
tensor.

## 4. Moduli and gauge classification actually established

For normalized pointed `Z/2` data, the sole coordinate is
`lambda=omega(1,1,1)`.  The cocycle equation gives

```text
lambda^2=1.
```

A normalized 2-cochain has one free value `u=beta(1,1)`, but

```text
delta beta(1,1,1)=u*1/(1*u)=1.
```

Hence gauge cannot change `lambda`, and the two roots are exactly the two
pointed `H^3(Z/2,U(1))` classes.

For the fixed fusion rule `tau^2=1+tau`, a spherical dimension obeys

```text
d^2=d+1.
```

The unique positive root `d=phi` is the unitary Fibonacci datum constructed
and checked here.  The corresponding gauge-invariant associator coordinate
is `a=d^-1=phi^-1`, a root of `a^2+a-1`.

The other algebraic root `d=-phi^-1` is the nonunitary Yang--Lee spherical
dimension, with `a=d^-1=-phi`.  Exp58 records this algebraic relation only.
It does not construct a Yang--Lee tetrahedral gauge or repeat the Pachner
checks for it.

These statements classify the two pointed cocycles for the pointed rule and
the selected positive spherical root for the Fibonacci rule.  They do not
exclude general rank-two based rings `X^2=1+nX` with `n>=2`, and therefore do
not claim a from-scratch classification of all rank-two fusion categories.

## 5. Classification by induced invariants

For a connected closed oriented 3-manifold, the pointed partition function
in this normalization is evaluated from the mod-two cup cube:

```text
Z_epsilon(M)
 = (1/2) sum_(alpha in H^1(M;F2))
     (-1)^(epsilon <alpha^3,[M]>).
```

The experiment enumerates every `H^1` vector from the following explicit ring
presentations; it does not read an oracle table.

- `S3` and the Poincare homology sphere have `H^1(-;F2)=0`.
- On `S2xS1`, the degree-one generator has square zero.
- `H*(RP3;F2)=F2[x]/(x^4)` and `<x^3,[RP3]>=1`.
- `H*(T3;F2)` is exterior on three integral degree-one lifts, so every
  degree-one class has square, hence cube, zero in characteristic two.

The exact induced profiles are:

| pointed class | `S3` | `S2xS1` | `RP3` | `T3` | Poincare sphere |
|---|---:|---:|---:|---:|---:|
| `epsilon=0` | `1/2` | `1` | `1` | `4` | `1/2` |
| `epsilon=1` | `1/2` | `1` | `0` | `4` | `1/2` |

Thus `RP3` is the cubic-class separator: its two flat sectors add for the
trivial theory and cancel for the nontrivial theory.  The two local cocycles
are classified here by distinct partition-function profiles, not by their
coordinate tuples.

Fibonacci values are kept in a separate table and use spherical TV/state-
space structure, not the DW cohomological sum:

| Fibonacci quantity | exact value | derivation |
|---|---:|---|
| `TV(S3)` | `D^-2 = 1/(phi+2)` | normalized spherical state sum |
| `TV(S2xS1)` | `1` | `dim Z(S2)=1` |
| `TV(T3)` | `4` | known modularity of Fibonacci and `Z(Fib)=Fib x Fib^rev`, hence `dim Z(T2)=4` |

No Fibonacci value for a nontrivial homology sphere is inferred from homology;
that would require an actual surgery or triangulation evaluation.

The torus entry imports the standard modularity/Drinfeld-center theorem for
Fibonacci.  This stage does not construct its braiding or center internally.

## 6. The precise work-36/work-37 relation

The corrected relation is now concrete:

1. Raw Fibonacci `F` is ordered and gauge-dependent; it is not tetrahedral.
2. The invertible fixed-gauge normalization `F <-> Tet` produces a genuine
   geometric-`S4`-constant tetrahedral tensor.
3. The pair `(Tet,d)` solves the dimension-weighted enlarged equations in all
   512 bipyramid cases.
4. If the dimension factor is forgotten, the same `Tet` violates 40 of the
   512 unweighted contractions.  One explicit nonzero residual is printed by
   exp58.

Therefore Fibonacci does not define a point of work-36's restricted
unweighted equation scheme.  Tetrahedral symmetry alone is insufficient;
the internal-edge dimension is load-bearing.  This replaces the invalid
work-38 idea that raw orbit splitting prevented a spherical projection.

The legitimate overlaps retained are modest:

- work 36 and this stage use the same geometric six-edge orbit carrier;
- the trivial pointed theory has `d_0=d_1=1`, is geometric-`S4` constant, and
  satisfies all 512 bare contractions;
- work 37's two roots of `a^2+a-1` reappear as reciprocals of the two
  spherical dimension roots for the one fixed Fibonacci fusion rule.

Nothing here classifies the other 19 reduced work-36 points as categorical or
spurious.  Conversely, their existence says nothing against Fibonacci,
because they solve a different unweighted problem.

## 7. Boundary-map audit

No map from the face/vertex labels of `Phi` to the TV boundary state space has
been constructed.  In particular, this stage has no observable `O_l`, no
state `Z_C(M) in Z_C(boundary M)`, and no verified pairing

```text
Phi(K)=<O_l,Z_C(M)>.
```

The spherical local identities do not create that bridge automatically.  A
future stage would need an explicit boundary condition or module-category
object, the `S2` cylinder projector, and a checked monomial-pyramid pairing.

## 8. Exact check inventory

Exp58 is fail-fast and has 48 checks:

```text
§A  data, pivotal/gauge scope, raw F and invertible projection       11
§B  order-24 symmetry, weighted 2<->3, bubble, normalized 1<->4      7
§C  normalized cocycles, gauge classes, oriented moves              11
§D  induced DW profiles and separate Fibonacci state-space panel     9
§E  algebraic roots and corrected work-36/work-37 comparison        10
                                                                  ----
                                                                    48
```

Load-bearing finite totals are:

| regression | exact cases | failures |
|---|---:|---:|
| Fibonacci tetrahedral symmetry | `64*24=1536` | `0` |
| Fibonacci weighted `2<->3` | `512` | `0` |
| Fibonacci bubble orthogonality | `15` | `0` |
| Fibonacci normalized `1<->4` | `64` | `0` |
| two `Z/2` cocycle panels | `2*16=32` | `0` |
| two oriented DW `2<->3` panels | `2*16=32` | `0` |
| two normalized DW `1<->4` panels | `2*8=16` | `0` |
| dimension-forgotten Fibonacci cut | `512` | `40` (expected witness) |

## 9. Reproduction

Use Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 python -m py_compile \
  apoly/spherical.py experiments/exp58_spherical_dw.py
PYTHONDONTWRITEBYTECODE=1 python experiments/exp58_spherical_dw.py
```

Observed result:

```text
exp58 summary: 48 PASS, 0 FAIL (48 checks, fail-fast)
All exact checks passed.
```

## 10. Theorem boundary and honest non-results

Established here:

- one explicit positive rank-two spherical Fibonacci datum in a stated gauge;
- an invertible raw-`F`/tetrahedral-tensor relation in the project convention;
- exhaustive exact tetrahedral, weighted `2<->3`, bubble and normalized
  `1<->4` identities for that datum;
- the two normalized pointed `Z/2` cocycles modulo normalized 2-cochain gauge;
- exhaustive branched/oriented local identities for both pointed theories;
- exact induced DW profiles on the displayed manifold panel;
- the weighted/unweighted obstruction separating Fibonacci from work 36.

Not established:

- classification of all rank-two based rings or all rank-two fusion
  categories;
- a gauge-quotient spherical moduli scheme or stabilizer stack;
- a checked Yang--Lee tetrahedral tensor;
- braiding, ribbon twists, modular data, or a surgery evaluation;
- a categorical interpretation of the other work-36 points;
- a Fibonacci invariant of the Poincare sphere;
- any `Phi` boundary observable, state-space vector, or pairing.

Those boundaries are part of the result: the stage supplies the actual
spherical projection needed to make later comparisons meaningful without
claiming a classification that its equations do not prove.

## 11. Independent convention review

The read-only review independently reconstructed the order-24 edge action,
all `1536` tetrahedral comparisons, all `512` weighted bipyramid identities,
the `15` bubble and `64` stellar identities, the `40` dimension-forgotten
failures, both pointed Pachner panels, and both closed-manifold profiles.  It
found no mathematical blocker.

Two regression-strength qualifications are retained.  First, the pivotal
signs and trace agreement are declared canonical Fibonacci input; exp58 tests
their numerical consequences but is not a derivation of the pivotal axioms.
Second, because the two `Z/2` cocycles take values in `{+1,-1}`, inversion is
numerically invisible.  The alternating orientation convention is therefore
certified by the explicit face-sign implementation and direct review, not by
the self-inverse C7 probe alone.

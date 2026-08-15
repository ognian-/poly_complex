# Work 76 — rank-two hypergeometric, quantum, and cluster rescue

Status: complete and independently reviewed.

This Work tests the three proposed rank-two bridges independently.  One
subtrack succeeds strongly: the Work-65 projective homology local system is
an exact integral Legendre Gauss--Manin/hypergeometric local system after one
explicit simultaneous basis change.  The categorical source screen also
recovers the fixed semion and Fibonacci data and the exact semilinear
Fibonacci/Yang--Lee Galois relation, but it rejects a linear gauge equivalence
and does not manufacture a KZ tensor functor.

The deformation subtrack locates the bounded Hochschild rank jumps by exact
Fitting ideals over the parameter base.  Its first-order `HH^2` class and
Gerstenhaber square cochain are nonzero, while the `HH^3` obstruction class is
zero.  The induced bracket is log-canonical and admits one explicit
rank-two-torus Poisson chart.  None of this identifies Work-65 `M_(0,4)` with
a surface character variety.

Artifacts:

- `apoly/rank2_bridge.py` — immutable Picard--Fuchs, monodromy, package,
  relative-Hochschild, obstruction, and Poisson certificates;
- `experiments/exp91_rank2_bridge.py` — 85 exact checks plus proportional
  predecessor regressions;
- this Work log.

## 1. Legendre period and Picard--Fuchs equation

For

```text
E_lambda: y^2=x(x-1)(x-lambda),
```

the holomorphic period at `lambda=0` has coefficients

```text
c_n = binomial(2n,n)^2 / 16^n = ((1/2)_n/n!)^2.
```

Specializing the exact hypergeometric operator with
`(a,b;c)=(1/2,1/2;1)` gives

```text
lambda(1-lambda) f'' + (1-2lambda) f' - (1/4)f = 0.
```

The implementation checks the stored coefficient panel and, separately, the
rational-function identity

```text
c_(n+1)/c_n = (2n+1)^2 / (4(n+1)^2)
```

obtained independently from both the binomial and Pochhammer formulas.  With
`c_0=1`, this proves the recurrence for every `n>=0`; the retained fourteen
coefficients are a replay, not a substitute for the symbolic identity.

## 2. Exact integral monodromy and the Work-65 intertwiner

Counterclockwise loops based at `lambda=2`, with the declared
upper-half-plane whiskers and product order
`gamma_0 gamma_1 gamma_infinity=1`, act in the selected Legendre basis by

```text
M_0        = [[ 1,  2],[ 0,  1]],
M_1        = [[ 1,  0],[-2,  1]],
M_infinity = [[ 1, -2],[ 2, -3]].
```

All are integral symplectic determinant-one matrices and their ordered
product is literally the identity.  The nonidentity unimodular matrix

```text
P = [[ 1,0],[-1,1]]
```

simultaneously satisfies

```text
P M_i P^-1 = rho_Work65(gamma_i)
```

for all three punctures, including the signed `SL_2(ZZ)` lifts rather than
only their projective classes.  This explicit intertwiner licenses the name
"Legendre Gauss--Manin/hypergeometric realization" for the rank-two Work-65
local system.  It does not turn that local system into rank one or identify
the two chosen integral bases.

## 3. Four fixed braided/ribbon packages

The comparison imports only the relevant rows of Rowell--Stong--Wang,
[*On Classification of Modular Tensor Categories*](https://arxiv.org/abs/0712.1377v4),
version 4: Theorem 3.1, Sections 5.3.1--5.3.2, and the introductory
Fibonacci/Yang--Lee Galois statement.  All project-side values are rebuilt
through the Work-56/57 APIs, including the full 512-case pentagon panel for
each associator and both hexagon chiralities.

The four exact exits are:

| fixed package | exact comparison |
|---|---|
| trivial pointed `Z/2` | rank-one degenerate `S` control, not a modular RSW row |
| cocycle pointed `Z/2` | exact semion row |
| Fibonacci | exact dimensions, twists, `F`, `R`, and `S-hat` in the pinned gauge |
| Yang--Lee | exact semilinear Galois image of all retained Fibonacci invariants |

The last row is not relabelled as the unitary Fibonacci theory.  Applying the
candidate linear gauge scale to the Fibonacci `F` block matches one upper
off-diagonal entry only: diagonal, lower, off-diagonal-product, and
gauge-invariant `R` data obstruct equivalence.  The actual checked map is the
pre-existing field automorphism, hence semilinear rather than a linear gauge
transformation.

No flat KZ connection, identified conformal-block space, or monodromy tensor
functor is present.  The proposed KZ / Etingof--Kazhdan /
Schechtman--Varchenko bridge therefore exits as `rejected`, independently of
the successful numerical source comparisons.

## 4. Relative `HH^2` and the exact jumping locus

The sole enlargement allowed by the detour is from the Work-64 box
`0<=m,n<=6` to `0<=m,n<=7`.  For all 64 bidegrees, the implementation retains
the cyclic relative `HH^2` presentation over

```text
R = QQ[q,q^-1]
```

and its zeroth Fitting generator before base change.  Exactly two pieces,
with targets `(0,0)` and `(1,1)`, are free; the other 62 are torsion.  The
distinct nonunit torsion generators are `q^k-1` for exactly `k=1,...,6`.
Summing the independently specialized cyclic pieces gives bounded dimensions

```text
generic q: 2,             q=1: 64,             q=-1: 17.
```

This is an exact finite support calculation for the displayed box.  It is not
an unbounded Hochschild-cohomology or flatness theorem.

## 5. First order, obstruction, and log-Poisson data

For `q=exp(h)`, the first-order multiplication cochain represents the nonzero
free `HH^2` class at target `(1,1)`.  With the retained convention,

```text
{left,right}=mu1(right,left)-mu1(left,right),
{x,y}=x*y.
```

The Gerstenhaber square is a visibly nonzero cochain, but the exact identity

```text
[mu1,mu1]/2 = delta(mu2)
```

makes its `HH^3` obstruction class zero.  Thus neither the nonzero first-order
class nor the nonzero square cochain may be reported as a nonzero obstruction
class.

On Laurent monomials the induced bracket is

```text
{x^a y^b, x^c y^d}=(ad-bc)x^(a+c)y^(b+d).
```

Antisymmetry, Leibniz, and Jacobi are verified as polynomial identities.  For
one declared abstract rank-two cluster `X` seed torus, the unimodular map

```text
U -> x,                 V -> x*y
```

has determinant `+1` and preserves the bracket.  Swapping the columns has
determinant `-1` and supplies an exact anti-Poisson adversarial control.

## 6. Why the moduli identification is rejected

The successful map in Section 5 is between two abstract two-dimensional
Laurent tori.  Work-65 instead has the one-dimensional base
`M_(0,4)=P^1-{0,1,infinity}` carrying a rank-two local system, while the
named four-punctured-surface cluster chart in this screen has rank six.
These are different types and dimensions.  No coordinate morphism from the
Work-65 base to that surface `X`-moduli space is constructed, so no equality
or equivalence is claimed.

## 7. Independent subtrack exits

The combined certificate stores seven separate dispositions:

```text
Legendre / hypergeometric realization       computed
four-package primary-source screen          computed
Fibonacci / Yang--Lee linear gauge          counterexample
KZ / EK / SV correspondence                 rejected
relative HH2 enlarged box                   finite evidence
log-Poisson cluster-torus map                computed
Work-65 / surface-X identification          rejected
```

Success in one row is not evidence for a rejected row.

## 8. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp91-pycache \
  python -u experiments/exp91_rank2_bridge.py
```

The gate passes `85 PASS, 0 FAIL`, followed by Work-56, Work-57, Work-64,
Work-65, and Detour-contract regressions (`104`, `110`, `95`, `82`, and `80`
checks respectively).  Independent routines reconstruct the period
coefficients, recurrence, pure-braid matrices, simultaneous conjugacy,
package invariants, all 64 Fitting pieces, base-change dimensions, Poisson
identities, and all selected Laurent-pair brackets.

Controls reject a wrong Picard--Lefschetz sign, rank-one local system,
nonzero `HH^3` promotion, reversed bracket orientation, anti-Poisson map
promoted to Poisson, non-unimodular chart, and forbidden general
correspondence.

## 9. Exact nonclaims

Work 76 does not prove:

- a rank-one replacement for `H1(E_lambda;ZZ)`;
- a linear gauge equivalence between Fibonacci and Yang--Lee;
- a KZ, Etingof--Kazhdan, or Schechtman--Varchenko tensor functor;
- a nonzero `HH^3` obstruction class;
- any statement outside the exact `0<=m,n<=7` Hochschild box;
- an identification of Work-65 `M_(0,4)` with surface `X`-moduli; or
- a general quantization or arbitrary-rank associator theorem.

## 10. Independent adversarial review

The independent reviewer returned a read-only sign-off after replaying
`85/85` checks and all five predecessor gates.  Without using the bridge
helpers, the reviewer verified 21 Picard--Fuchs coefficient residuals,
reconstructed

```text
M_infinity=((1,-2),(2,-3)),       P=((1,0),(-1,1)),
```

and checked the three signed simultaneous conjugacies and both ordered
products.  An independent `8x8` relative-Hochschild calculation recovered
free targets `(0,0),(1,1)`, 62 torsion pieces, generators `q^k-1` for
`k=1,...,6`, and dimensions `2/64/17` at generic `q`, `q=1`, and `q=-1`.

The reviewer also checked the version-4 Rowell--Stong--Wang locators directly:
Theorem 3.1 supports the two rank-two `S-hat` forms, Sections 5.3.1--5.3.2
support the semion/Fibonacci rows, and the Introduction names Yang--Lee as
the nonunitary Galois conjugate.  Direct wrong-sign, rank-one, and nonzero
`HH^3` substitutions all failed verification.  No KZ functor, linear gauge
equivalence, or surface-moduli identification was found or promoted.

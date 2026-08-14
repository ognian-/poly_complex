# Work 56 — fixed rank-two braided and ribbon gauge classes

Status: complete and independently convention/gauge reviewed; findings fixed
(2026-08-14).  Shared coverage and ledger files remain untouched for the root
integration pass.

This stage executes the fixed-rule cut of `audit-3.md`.  It starts from exactly
four supplied associators—the two normalized pointed `Z/2` cocycles,
Fibonacci, and Yang--Lee—and classifies their pivotal, spherical, braided, and
ribbon structures under one declared normalized multiplicity-free gauge
equivalence.  It does not range over arbitrary based rings
`X^2=1+nX`, and it leaves exact modular matrices, tube/center data,
Frobenius--Schur indicators, and surgery invariants to Work 57.

Artifacts:

- `apoly/rank2_braiding.py` — exact fields, fixed associators, spherical
  Yang--Lee normalization, gauge action/stabilizers, both hexagon families,
  pivotal/ribbon orbits, balancing, monodromy disposition, Galois and full
  reverse/mirror transformations, and the Work-42 comparison;
- `experiments/exp71_rank2_ribbon.py` — deterministic 104-check acceptance
  suite, including 20 separately printed support-point tests;
- this work record.

The trusted backend is SageMath `10.7`.  Algebraic values are elements of an
exact number field; `QQbar` is used only once to select named embedded roots
before generating that field.  No floating-point equality or tolerance enters
any result.

## 1. Exact fields and fixed spherical conventions

Put

```text
zeta = exp(2*pi*i/5),
a_F = zeta+zeta^-1 = phi^-1,
a_Y = zeta^2+zeta^-2 = -phi,
b_F^2=a_F,  b_F>0,
b_Y^2=a_Y,  Im(b_Y)>0.
```

Thus `b_F=1/sqrt(phi)` and `b_Y=i*sqrt(phi)`.  The exact common field is

```text
L = QQ(zeta,b_F,b_Y),       [L:QQ]=16.
```

It has 16 exact automorphisms in the selected Sage representation.  The
pointed branches individually need only `QQ` for `lambda=+1` and `QQ(i)` for
`lambda=-1`; they are embedded into `L` so that every transformation can be
checked in one exact field.  The identities

```text
b_F^4+b_F^2-1=0,
b_Y^4+b_Y^2-1=0,
i=b_F*b_Y
```

are all verified exactly.

For both nonpointed roots the fixed symmetric associator block is

```text
F^{XXX}_1 = (1),
F^{XXX}_X = [[a,b],[b,-a]],
a^2+a=1, b^2=a.
```

The spherical dimensions and their labelwise square roots are

| datum | `a` | `d_X=1/a` | fixed `q_X`, `q_X^2=d_X` |
|---|---|---|---|
| Fibonacci | `phi^-1` | `phi` | `1/b_F=sqrt(phi)` |
| Yang--Lee | `-phi` | `-phi^-1` | `1/b_Y=-i/sqrt(phi)` |

The tetrahedral normalization is explicitly

```text
Tet(a,b,c,d,e,f) = F^{abc}_d[e,f]/(q_e q_f).
```

For positive Fibonacci data this agrees with the Work-43 expression
`F/sqrt(d_e d_f)`.  For Yang--Lee the separate roots are essential: replacing
`q_e q_f` by an untracked principal square root of the product changes the
`e=f=X` sign and breaks tetrahedral symmetry.  With the displayed branch,
the exact Galois map sends all 64 Fibonacci `Tet` entries to Yang--Lee and the
Yang--Lee datum passes:

- all `64*24=1,536` geometric tetrahedral comparisons;
- all 512 dimension-weighted `2<->3` identities;
- all 15 bubble/channel identities; and
- all 64 vertex-normalized `1<->4` identities.

This supplies the convention-fixed spherical Yang--Lee construction that
Work 43 deliberately left open.

## 2. Pivotal choices and gauge quotient fixed before counting

For a monoidal natural automorphism of the identity, write its nontrivial
simple scalar as `p_X`.

- Pointed fusion has only `p_X^2=p_1=1`, hence `p_X=+1,-1`.  Both structures
  are spherical because `X=X*`, and their spherical dimensions are `+1,-1`.
- Nonpointed fusion has both `p_X^2=p_1=1` and `p_X^2=p_X`, hence `p_X=1`.
  Fibonacci and Yang--Lee therefore each have one pivotal/spherical structure.

There are six pivotal/spherical structures across the four associators.

Gauge equivalence is normalized multiplicity-free trivalent vertex-basis
gauge; the unit bases are fixed.

### Pointed rule

The only scalar is `u=u_11^0 in G_m`.  Both `lambda=F^{111}_1` and
`R^{11}_0` are invariant.  Hence the full `G_m` acts trivially and is the
stabilizer of every coordinate representative.  The effective gauge group is
trivial.

### Nonpointed rule

Write `u_0=u_11^0`, `u_1=u_11^1`.  The full gauge group is `G_m^2`, with
effective coordinate

```text
s=u_0/u_1^2,
(b,c) -> (s*b,s^-1*c).
```

The stabilizer is the ineffective kernel

```text
u_0=u_1^2,  isomorphic to G_m,
```

and the effective `G_m` action is free because `b,c` are nonzero.  Every
self-braiding `R^{11}_c` is gauge invariant.  The symmetric slice `b=c`
meets one full gauge orbit at `b` and `-b`, exchanged by `s=-1`; these are two
slice representatives, not two gauge classes.  Since the tensor unit must be
fixed, the rank-two label automorphism group is trivial.  No additional
unrecorded quotient is taken.

## 3. Both exact hexagon families and completeness

For each multiplicity-free admissible index tuple, exp71 evaluates the full
right-handed family

```text
R_e^{ac} F_d^{acb}[e,g] R_g^{bc}
 = sum_f F_d^{cab}[e,f] R_d^{fc} F_d^{abc}[f,g]
```

and the independent left-handed family obtained with the corresponding
inverse `R` symbols.  Unit cases are included.  Each pointed solution has
eight instances per handedness and each nonpointed solution has 15.  Across
the eight displayed braidings, each handedness therefore has 92 exact
instances; all `184/184` residuals vanish.

The two displayed scalar formulas agree with Eqs. (2.78) and (2.79) of
P. Bonderson, *Non-Abelian Anyons and Interferometry* (Caltech PhD thesis,
2007, [primary PDF](https://thesis.caltech.edu/2447/2/thesis.pdf)).  This is a
convention cross-check, not an appeal to numerical tables.

The solution set is also proved complete for these fixed associators, rather
than obtained from a root-of-unity candidate scan.

- Pointed hexagons reduce to `r^2=lambda`.  Each of `lambda=+1,-1` has exactly
  two distinct roots in the declared field.
- For `F=[[a,b],[b,-a]]`, the nontrivial positive block gives

  ```text
  r_X^2+a*r_X+1=0,
  r_1=a(1-r_X)/r_X,
  r_1^2=a+r_X.
  ```

  The quadratic has exactly the two displayed roots; the other two equations
  uniquely recover the vacuum-channel phase.  Both roots independently pass
  the entire negative family as well.

With `zeta=exp(2*pi*i/5)`, the exact solutions are:

| associator | chirality | `R^{XX}_1` | `R^{XX}_X` |
|---|---:|---|---|
| pointed `lambda=+1` | `+/-` | `+1/-1` | — |
| pointed `lambda=-1` | `+/-` | `+i/-i` | — |
| Fibonacci | `+` | `zeta^2` | `-zeta` |
| Fibonacci | `-` | `zeta^-2` | `-zeta^-1` |
| Yang--Lee | `+` | `zeta^4` | `-zeta^2` |
| Yang--Lee | `-` | `zeta^-4` | `-zeta^-2` |

The `+` Fibonacci row fixes the convention used throughout; the `-` row is
its inverse braiding.  The Yang--Lee rows are exact Galois images, not
independent numerical guesses.

## 4. Ribbon orbit classification and degeneracy

For pointed data the compatible twist is

```text
theta_X=p_X*r.
```

This gives both pivotal structures for each fixed braiding and satisfies all
balancing and duality conditions.  For a nonpointed braiding the unique twist
is

```text
theta_X=(R^{XX}_X)^-2.
```

The four nonpointed twists are respectively

```text
Fibonacci +/- : zeta^-2, zeta^2,
Yang--Lee +/-  : zeta^-4, zeta^4.
```

The quotient census is:

| fixed associator | pivotal/spherical | braided | ribbon | disposition |
|---|---:|---:|---:|---|
| pointed `lambda=+1` | 2 | 2 | 4 | degenerate |
| pointed `lambda=-1` | 2 | 2 | 4 | modular-candidate |
| Fibonacci | 1 | 2 | 2 | modular-candidate |
| Yang--Lee | 1 | 2 | 2 | modular-candidate |
| **total** | **6** | **8** | **12** | **4 degenerate, 8 candidates** |

All 52 admissible balancing residuals vanish.  The nontrivial object is
transparent exactly for `lambda=+1`: its pointed monodromy is `r^2=lambda`.
For `lambda=-1`, Fibonacci, and Yang--Lee, at least one exact monodromy
eigenvalue is not one.  The implementation consequently labels eight classes
`modular-candidate`, not `modular`; Work 57 must still calculate exact `S,T`
and apply its nondegeneracy/Verlinde gate.  Every row is a premodular ribbon
fusion datum, including the four degenerate rows.

## 5. Galois, reverse category, and complex mirror

The named exact automorphism is fixed on generators by

```text
sigma(zeta)=zeta^2,
sigma(b_F)=b_Y,
sigma(b_Y)=b_F.
```

It acts on `F`, spherical dimensions, the chosen `q` roots, `R`, and twists.
On the four nonpointed ribbon classes it gives one exact four-cycle:

```text
Fibonacci+ -> Yang--Lee+ -> Fibonacci- -> Yang--Lee- -> Fibonacci+.
```

The categorical reverse is not implemented as a bare phase inversion.  It
first reverses tensor order and computes

```text
alpha_rev(a,b,c)=alpha(c,b,a)^-1,
R_rev^{ab}_c=(R^{ba}_c)^-1,
theta_rev=theta^-1,
```

while retaining the spherical pivotal dimensions.  The complete reverse
associator formula is evaluated on all `4*64=256` coordinate tuples.  In the
selected symmetric/involutive gauges its numerical `F` table returns to the
same representative, but that equality is a checked consequence of the full
formula.  Reverse is an involution on all 12 quotient orbits.  Its fixed set
is exactly the four `lambda=+1` ribbon orbits.

Complex conjugation is separately applied to every convention coordinate.
It reaches the same reverse orbit in all 12 cases.  Fibonacci is literal in
the real spherical gauge.  For Yang--Lee,

```text
conj(b_Y,q_Y)=(-b_Y,-q_Y),
```

so restoring the selected convention requires both the effective vertex
gauge `s=-1` and the correlated dimension-root branch sign `-1`.  Negative
pointed dimensions similarly expose the root change `i -> -i`.  Recording
these transporters prevents the mirror check from collapsing to the
insufficient statement `R -> R^-1`.

## 6. Exact comparison with all 20 Work-42 support points

The comparison is intentionally the narrow literal raw-coordinate map
corrected in Work 38.  It forgets pivotal, braiding, and ribbon data and is
defined only when the fixed raw `F` reading is rational and constant on each
geometric-`S4` edge-colouring orbit.  It is not a map of categorical moduli
spaces.

The four fixed associators have exact dispositions:

| associator | raw-map result/obstruction |
|---|---|
| pointed `lambda=+1` | tuple `(1,0,0,0,0,1,0,0,1,0,0)` |
| pointed `lambda=-1` | splits geometric orbit 8 |
| Fibonacci | splits orbits 8,9; irrational values on 8,9,10 |
| Yang--Lee | splits orbits 8,9; irrational values on 8,9,10 |

Exp71 reads all 20 named exact rational support tuples from `apoly.ideal_tv`
and prints one check for each.  Exactly `F[1]` equals the defined raw tuple.
Its four preimages are the two braidings times two pivotal choices over the
trivial pointed associator, all forgotten by this map.  The other 19 points
are outside this explicitly declared finite image by exact coordinate
inequality.  That is not a proof that any of those 19 points lacks some other
categorical realization.

## 7. Validation, reproduction, and review record

The fail-fast suite also rejects unknown associators, Boolean label/chirality
aliases, malformed tetrahedra, zero `R` symbols, mismatched associator and
braiding certificates, zero or incomplete gauge coordinates, forged twists,
unknown hexagon handedness, and attempts to extend the named Galois map to the
pointed branch.  Deleting the nontrivial Fibonacci `R` phases produces a
literal nonzero hexagon residual.

Reproduce with:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work56-pycache \
  sage -python -m py_compile \
    apoly/rank2_braiding.py experiments/exp71_rank2_ribbon.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work56-pycache \
  sage -python experiments/exp71_rank2_ribbon.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work56-pycache \
  sage -python experiments/exp58_spherical_dw.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work56-pycache \
  sage -python experiments/exp53_spherical_6j_projection.py
git diff --check -- \
  apoly/rank2_braiding.py experiments/exp71_rank2_ribbon.py work-56.md
```

The implementation run is `104 PASS, 0 FAIL`.  The Work-43/exp58 predecessor
passes `48/48`, and the corrected Work-38/exp53 raw-coordinate comparison
passes `32/32`.

The mandatory independent Work-56 convention/gauge review is recorded in
§10.  Its disposition is pass after fixes; ledger integration remains a root
task rather than an action of this work-local review.

## 8. Proposed machine-ledger split

The existing `category.rank-two-ribbon-modular` record spans Works 56 and 57,
so it must remain `open` until the modular/tube/invariant package is complete.
At integration, Work 56 should instead add the following narrower
record (and add the three artifacts to the ledger artifact index):

```json
{
  "id": "category.rank-two-ribbon-fixed",
  "status": "computed",
  "object": "gauge-orbit classification of pivotal, spherical, braided, and ribbon data for four fixed rank-two associators",
  "hypotheses": [
    "the normalized pointed Z/2 associators lambda=+1,-1 and the fixed Fibonacci/Yang-Lee associators",
    "the exact embedded fields QQ, QQ(i), and L=QQ(zeta_5,b_F,b_Y)",
    "unit-normalized multiplicity-free vertex gauge with the stated pivotal and square-root conventions"
  ],
  "quantifiers": "all 8 braided and all 12 ribbon gauge orbits over the four fixed associators; both complete hexagon families; all 20 Work-42 support points under the declared partial raw-coordinate map",
  "scope": "classifies only the four fixed associators; eight nontransparent rows are modular-candidates pending Work 57, and the Work-42 map is literal raw-coordinate overlap rather than categorical realizability",
  "evidence": [
    "apoly/rank2_braiding.py",
    "experiments/exp71_rank2_ribbon.py",
    "work-56.md"
  ],
  "permitted_wording": "the four fixed associators have 8 braided and 12 ribbon gauge classes, split into 4 degenerate and 8 modular-candidate ribbon classes, with the stated stabilizers and exact Galois/reverse actions",
  "forbidden_wording": "all rank-two based rings are classified, every modular-candidate is already modular, or the other 19 Work-42 points are categorically unrealizable"
}
```

The umbrella Work-56/57 record may gain Work-56 evidence but should retain
`open` status and its modular-data boundary.

## 9. Exact nonclaims

This stage does not:

- classify fusion categories for `X^2=1+nX` with `n>=2`;
- derive the four associators from scratch or prove Ocneanu rigidity;
- identify gauge-slice representatives as distinct quotient orbits;
- prove the eight modular candidates modular without Work 57's exact modular
  data;
- compute tube/center, Frobenius--Schur, link, surgery, or manifold invariants;
- turn the literal Work-42 overlap into a categorical moduli map; or
- prove categorical nonrealizability of the other 19 Work-42 support points.

The completed result is the finite, exact, convention-fixed ribbon
classification requested by Work 56, with every broader quantifier left
explicitly open.

## 10. Independent convention/gauge review disposition

Disposition: **pass after fixes**.  The review rederived the fixed-rule
hexagon, pivotal/twist, gauge, Yang--Lee branch, and transformation claims.  It
did not edit shared coverage or ledger files and did not promote any
`modular-candidate`.

Two trust-boundary findings were fixed.

1. Exp71's former spherical check compared each stored dimension with itself.
   The claim is valid, but that assertion was tautological.  The replacement
   independently reconstructs the unique dual of each simple from the fusion
   table, verifies that both labels are self-dual, checks every dimension as a
   fusion-ring character, and checks every declared square root.  The fixed
   `PivotalDatum` now rejects wrong signs, dimensions, roots, floating values,
   and noncanonical Yang--Lee branches at construction.
2. The exact embedding and ribbon records relied on downstream comparisons
   rather than enforcing their own declared conventions.  Field construction
   now checks `b_F>0` and `Im(b_Y)>0` in the stored algebraic embedding.
   `RibbonOrbit` now validates chirality, pivotal availability, exact normalized
   twist, and monodromy disposition when constructed, so an altered twist or a
   forged `degenerate` label fails before it can become a certificate.

The review added four independent reconstruction controls.

- A fresh polynomial-ring implementation of the positive multiplicity-free
  hexagon enumerates all admissible indices without using `BraidingDatum` or
  `hexagon_solution_complete`.  Its ideals are exactly

  ```text
  <r_0^2-lambda>
  ```

  for each pointed associator and

  ```text
  <r_X^2+a*r_X+1, r_0*r_X-a*(1-r_X)>
  ```

  for Fibonacci and Yang--Lee.  Thus every solution of even the positive
  family is one of the two retained roots; both roots then pass all 92
  instances of the separately coded negative family.
- An independent univariate gcd of every balancing equation recovers exactly
  the two pointed twists for each braiding and the unique nonpointed twist.
  These sets equal the twists of all 12 retained pivotal/ribbon orbits.
- The effective gauge calculation was checked with kernel, sign, and generic
  nonzero samples:
  the kernel is exactly `u_0=u_1^2`, the two off-diagonal entries scale by
  reciprocal factors and retain product `a`, and `s=-1` exchanges the two
  symmetric-slice representatives.  The public docstring now states which
  off-diagonal receives `s`, avoiding an apparent inverse-convention mismatch.
- Every complex-mirror transporter was composed with its target transporter.
  The orbit, effective `F`-gauge, and dimension-root sign all return to the
  identity; each conjugated pointed table or nonpointed `F` block is
  independently rebuilt and equals the target convention in all 12 cases.

The selected Yang--Lee root remains load-bearing and correct: it is the exact
Galois image `q_Y=1/b_Y=-i/sqrt(phi)`, all 64 spherical tetrahedron entries are
the Galois images of Fibonacci, and the full tetrahedral, bubble, `2<->3`, and
`1<->4` panels remain zero.  The pointed relation `theta_X=p_X r` and the
nonpointed relation `theta_X=(R_X^{XX})^-2` are independently recovered by the
balancing solve.  The 8 braided/12 ribbon quotient count and its stabilizers
therefore survive review.

Post-fix verification is:

```text
sage -python experiments/exp71_rank2_ribbon.py       104 PASS, 0 FAIL
sage -python experiments/exp58_spherical_dw.py        48 PASS, 0 FAIL
sage -python experiments/exp53_spherical_6j_projection.py
                                                       32 PASS, 0 FAIL
sage -python -m py_compile apoly/rank2_braiding.py \
  experiments/exp71_rank2_ribbon.py                   pass
```

Work 56 is therefore independently reviewed and regression-clean at its
declared fixed-associator scope.  Work 57 still owns modular matrices,
nondegeneracy/Verlinde, tube/center data, Frobenius--Schur indicators, and
surgery invariants; the broader all-`n` rank-two classification remains open.

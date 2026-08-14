# Work log — exact Hochschild deformation of the quantum plane

Status: implementation and independent adversarial review complete
(2026-08-14).  Disposition: approve `computed` at the exact regular-bimodule,
three-fiber, and explicit formal-obstruction scope stated below.  The reviewer
did not edit the shared ledger or Audit-3 coverage record.

Work 64 turns Audit-2 §7.3 into one fixed associative-algebra problem.  The
isolated artifacts are:

- `apoly/deformation.py`: the Laurent family, PBW arithmetic, relation-oriented
  bimodule resolution, graded Hochschild complex, family torsion, named fibers,
  cup/bracket panel, formal obstruction, and literal Work-48 bridge;
- `experiments/exp79_hochschild.py`: 95 deterministic fail-fast controls;
- `work-64.md`: the exact theorem boundary and reproduction record.

No shared ledger, coverage file, aggregate experiment, or package re-export is
modified by this work.

## 1. The algebra, coefficient bimodule, grading, and parameter

The family is defined first over

```text
R   = QQ[q,q^-1],
A_R = R<x,y>/(yx-qxy).
```

The coefficient bimodule is the regular `A_R` bimodule.  The internal grading
is the `ZZ^2` grading

```text
deg(x)=(1,0),  deg(y)=(0,1),  deg(q)=(0,0).
```

All normal forms use the ordered monomials `x^a y^b`, with

```text
(x^a y^b)(x^c y^d) = q^(bc) x^(a+c)y^(b+d).              (64.1)
```

The rewrite `yx -> qxy` strictly lowers inversion number.  Its left side has
no nontrivial self-overlap: the proper suffix `x` is not the proper prefix `y`.
Thus every word has the unique normal form

```text
q^(number of y-before-x inversions) x^(#x)y^(#y).
```

This proves the PBW basis used here; it is not an inferred classification of
PBW deformations.  In particular, `A_R` is free, hence flat, as an `R`-module.
The homogeneous total-degree-`n` rank is `n+1`, and it remains `n+1` in both
named fibers.  Experiment 79 enumerates every rewrite path for all 511 binary
words through length eight and separately checks associativity on 4,096 PBW
exponent triples.  The independent review also checks

```text
bc+(b+d)e = de+b(c+e)
```

as a polynomial identity, so associativity is not inferred from that finite
panel.  Rewrite certificates now recompute their complete finite path trees;
an otherwise plausible record with a forged path count fails closed.

The generic fiber is formed only afterward:

```text
A_K = A_R tensor_R QQ(q).
```

The named special fibers are formed directly from the Laurent family:

```text
A_1  = QQ[x,y],
A_-1 = QQ<x,y>/(yx+xy).
```

`q=0` is rejected because it is not a point of `Spec(QQ[q,q^-1])`.  Floating
and boolean parameters are also rejected rather than coerced into exact
specializations.

## 2. Relation-oriented quantum Koszul resolution

Write `r=y tensor x-q x tensor y`, with internal degree `(1,1)`.  The candidate
`A_R^e`-free resolution is

```text
0 -> A|r|A -> A|e_x,e_y|A -> A|1|A -> A -> 0,           (64.2)
```

where

```text
d1(1|e_x|1) = x|1 - 1|x,
d1(1|e_y|1) = y|1 - 1|y,

d2(1|r|1) = y|e_x|1 + 1|e_y|x
             - q x|e_y|1 - q 1|e_x|y.                  (64.3)
```

Applying `d1` to (64.3) gives exactly

```text
(yx-qxy)|1 - 1|(yx-qxy) = 0.
```

The augmentation after `d1` also vanishes.  These identities are implemented
with the PBW multiplication factors on both tensor sides, rather than checked
only after substituting a numerical `q`.

The unbounded exactness input is Proposition 4.1 of Marc Wambst,
[*Complexes de Koszul
quantiques*](https://doi.org/10.5802/aif.1366), Ann. Inst. Fourier 43 (1993),
1089–1156.  Wambst's standing ground ring `k` is commutative, not necessarily
a field; the proposition assumes the relevant quantum integers are units.
Here the multiparameter symmetry is involutive (mark `1`), so these are the
positive integers, all units in the `QQ`-algebra `R`.  Its quantum exterior
pieces have the explicit free `R`-bases of ranks `1,2,1`, so the displayed
terms are genuinely `A_R^e`-free.  The theorem therefore applies over the
Laurent base itself, not only after passage to `QQ(q)`.  This is the
two-generator quantum-affine instance; no arbitrary quadratic algebra is
covered.

The implementation adds a finite independent exactness audit.  In internal
bidegree `(M,N)`, the four free-module ranks are

```text
K2 : MN,
K1 : M(N+1)+(M+1)N,
K0 : (M+1)(N+1),
A  : 1.
```

For every `0<=M,N<=6`, exact polynomial matrices over `QQ[q]` satisfy
`d1*d2=0` and `augmentation*d1=0`.  For each map, the verifier exhibits a
full-rank maximal minor which is a nonzero rational multiple of a power of
`q`.  It is therefore a unit after localization to `R`.  The images are
saturated, and the complementary ranks prove exactness without discarding
possible Laurent-base torsion.  A separate implementation rebuilds and ranks
75 complexes through `(4,4)` over `QQ` at `q=2,1,-1`.

The reviewer independently rebuilt the Laurent matrices and, without calling
the module's pivot selector, chose rows and columns `0,...,7` of `d1` in
bidegree `(2,2)`.  Their maximal minor is exactly `q^6`, whereas the tempting
polynomial `q-1` is correctly rejected as a nonunit.  At the same degree,
replacing the required right-`A^op` coefficient `-q^2` by `-q` makes
`d1*d2` nonzero.  These controls pin the tensor-side convention and the
saturation gate independently of generic rank.

Thus (64.2) is the reusable full resolution by the cited theorem, while the
machine exactness claim is explicitly the 49-piece box through `(6,6)`.  The
finite box corroborates the theorem; it is not advertised as the unbounded
exactness proof.

## 3. The graded Hochschild complex

Apply `Hom_(A_R^e)(-,A_R)` to (64.2).  A cochain is determined by

```text
C0 = A_R,
C1 = A_R e_x^* + A_R e_y^*,
C2 = A_R r^*,
C3 = 0.
```

For `a in A_R` and `(u,v) in C1`, the differentials are

```text
delta0(a)   = (x*a-a*x, y*a-a*y),
delta1(u,v) = y*u-q*u*y + v*x-q*x*v.                    (64.4)
```

On PBW monomials,

```text
delta0(x^i y^j)
  = ((1-q^j)x^(i+1)y^j, (q^i-1)x^i y^(j+1)),

delta1(x^m y^(n-1),0) = (q^m-q)x^m y^n     when n>=1,
delta1(0,x^(m-1)y^n) = (q^n-q)x^m y^n      when m>=1.   (64.5)
```

Let

```text
zeta_(m,n) : r |-> x^m y^n,
shift(zeta_(m,n)) = (m-1,n-1).
```

Every `zeta_(m,n)` is a cocycle because `C3=0`.  Its exact family-level
coboundary ideal is

```text
I_(m,n) = ( q^m-q if n>=1, q^n-q if m>=1 ) subset R,    (64.6)
HH2_(m-1,n-1) = R/I_(m,n).
```

Zero or unavailable generators in (64.6) are retained literally.  For
example,

```text
zeta_(0,0) : free,
zeta_(1,1) : free,
zeta_(0,2) : annihilator q-1,
zeta_(3,1) : annihilator q^2-1
```

up to Laurent units.  When a generic class is killed, the module returns an
explicit source cochain multiplied by the inverse of one displayed nonzero
boundary coefficient.  The review additionally checks a two-generator gcd
case, `I_(5,7)=(q^5-q,q^7-q)=(q^2-1)` up to Laurent units, and makes every
`HH2Piece` recompute its target, shift, boundary coefficients, annihilator,
and generic rank before it may be specialized.  Forged annihilator and rank
records now fail closed.

## 4. Generic and named special fibers

Put `E_x=x partial_x`, `E_y=y partial_y`, and
`Z=QQ[x^2,y^2]`.  Direct cohomology of the three cochain complexes gives:

| fiber | `HH^0` | `HH^1` | `HH^2` | `HH^3` |
|---|---|---|---|---|
| `QQ(q)` | `QQ(q)` | `QQ(q) E_x + QQ(q) E_y` | `QQ(q) zeta_(0,0) + QQ(q) zeta_(1,1)` | `0` |
| `q=1` | `QQ[x,y]` | `QQ[x,y] partial_x + QQ[x,y] partial_y` | `QQ[x,y] zeta_(0,0)` | `0` |
| `q=-1` | `Z` | `Z E_x + Z E_y` | `QQ zeta_(0,0) + Z zeta_(1,1)` | `0` |

Equivalently, at `q=-1`, the retained degree-two representatives are
`zeta_(0,0)` and all `zeta_(2a+1,2b+1)`.  Experiment 79 checks all 49 targets
`0<=m,n<=6`, as well as the full `HH^0..HH^3` rank pattern in the declared
shift box.  It independently reconstructs the cochain matrices at `q=2,1,-1`;
the stored cochain records must reproduce those matrices and ranks rather than
trusting prefilled dimension fields.

The algebra family is flat; its Hochschild cohomology is not constant in the
parameter.  This distinction is load-bearing.  For instance,
`zeta_(2,1)` is a generic coboundary only after dividing by `q^2-q`, whose
specialization at `q=1` vanishes.  Likewise `zeta_(3,1)` is killed generically
but survives at `q=-1`.  Reducing over `QQ(q)` first therefore cannot be used
as a substitute for taking either special fiber of (64.4).

The two generic `HH^2` classes agree with the fixed-convention computation in
Murray Gerstenhaber and Anthony Giaquinto, [*On the cohomology of the Weyl
algebra, the quantum plane, and the q-Weyl
algebra*](https://arxiv.org/abs/1208.0346).  Their paper also emphasizes root-
of-unity jumps.  The formulas (64.3)–(64.6), including the choice
`yx=qxy`, are rederived here so no reciprocal-parameter convention is imported
silently.

## 5. Cup and Gerstenhaber data at the commutative fiber

The formal deformation below starts from `A_1`, so the required cup and
Gerstenhaber data are recorded at that fiber.  With relation orientation
`r=y tensor x-x tensor y`, direct bar-cochain evaluation gives

```text
E_y cup E_x =  zeta_(1,1),
E_x cup E_y = -zeta_(1,1),
E_x cup E_x = E_y cup E_y = 0.                           (64.7)
```

The relation-oriented Schouten/Gerstenhaber weights are

```text
[E_x,E_y] = 0,
[E_x,zeta_(0,0)] = [E_y,zeta_(0,0)] = -zeta_(0,0),
[E_x,zeta_(1,1)] = [E_y,zeta_(1,1)] = 0.                (64.8)
```

Brackets of the displayed degree-two polyvectors land in `HH^3=0`.  The
experiment independently evaluates both signs in (64.7), rather than trusting
the stored table.  It also rederives (64.8) from the Schouten weights
`(m-1,n-1)` of `x^m y^n partial_y wedge partial_x`, which gives `(-1,-1)`
for `zeta_(0,0)` and `(0,0)` for `zeta_(1,1)`.

## 6. `q=exp(h)` is a separate formal deformation

This is not a specialization of an element `q` to a rational number.  On the
fixed `QQ[[h]]`-module with PBW basis `x^a y^b`, define

```text
(x^a y^b) *_h (x^c y^d)
  = exp(hbc) x^(a+c)y^(b+d).                             (64.9)
```

Writing `*_h=m+h mu1+h^2 mu2+...` gives

```text
mu1(x^a y^b,x^c y^d) = bc x^(a+c)y^(b+d),
mu2(x^a y^b,x^c y^d) = (bc)^2/2 x^(a+c)y^(b+d).         (64.10)
```

Thus `mu1=E_y cup E_x`, `delta(mu1)=0`, and

```text
mu1(y,x)-mu1(x,y) = xy.
```

This is exactly the first-order base change `q -> 1+h mod h^2`, and its class
is the nonzero `zeta_(1,1)` class in `HH^2(A_1)`.

For monomials with exponent triples
`(a,b),(c,d),(e,f)`, the Gerstenhaber square is generally nonzero as a
three-cochain:

```text
[mu1,mu1]/2 = b e (b c-d e) x^(a+c+e)y^(b+d+f).
```

However, direct substitution in (64.10) gives

```text
delta(mu2) = [mu1,mu1]/2.                               (64.11)
```

For the sample `(y,x,x)`, the square coefficient is `2` and the right side of
(64.11) is `1`.  Therefore the square cochain is not being declared zero; its
obstruction class is explicitly zero.  This also agrees with `HH^3(A_1)=0`.
The exponential exponent identity independently proves associativity of
(64.9), but no formality theorem or classification of other deformation
directions is inferred.

The implementation now verifies the cocycle identity, the exponential
associativity exponent, and (64.11) as polynomial identities in
`QQ[b,c,d,e]`, in addition to its exhaustive finite exponent panel.  The
sample `(y,x,x)` fixes the convention-sensitive sign:
`delta(mu2)=+1=[mu1,mu1]/2`; the sign-reversed identity is false.  Formal
obstruction records recompute both the polynomial identities and finite
samples, so changing a verdict bit cannot forge a passing certificate.

The adversarial 2-cochain

```text
phi(x^a y^b,x^c y^d) = b x^(a+c)y^(b+d)
```

has `delta(phi)(y,1,1)=-1`.  It is retained as a negative control against
treating every declared bilinear formula as a Hochschild cocycle.

## 7. Literal connection to Work 48

At `q=1`, `A_1` is the ordinary polynomial algebra over `QQ`.  The bridge
imports Work 48's actual `multiplication():2->1` and `one():0->1` cartesian
diagrams, base-changes their integer-polynomial semantics along `ZZ -> QQ`,
and checks their two associativity composites, both unit composites, and the
coordinate-swap composite.

The review corrected an overstatement here: the whole algebra `A_1` is not
identified with Work 48's object `1`.  Rather, `A_1` is a `QQ`-algebra model
of Work 48's unital commutative Lawvere syntax after base change.  A new
structural interpreter applies the literal Work-48 diagram nodes directly to
`A_1` PBW elements.  On the 16 monomials `x^a y^b`, `0<=a,b<=3`, it checks
the multiplication and swap on all pairs, both units, and both associativity
composites on all 4,096 triples.  The Work-48 polynomial-map equalities and
the all-exponent PBW law give the unbounded algebra laws; this finite action
panel catches a disconnected or incorrectly wired implementation.  A forged
bridge flag is rejected by full recomputation.

This is a literal algebra-model connection, not an analogy.  The generic
quantum plane is not inserted into Work 48's commutative cartesian syntax, and
no braid node is added to that syntax.

## 8. Reproduction and regression result

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work64-build-cache \
  sage -python -m py_compile \
    apoly/deformation.py experiments/exp79_hochschild.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work64-build-cache \
  sage -python -u experiments/exp79_hochschild.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work64-build-cache \
  python -u experiments/exp63_lawvere.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work64-build-cache \
  python -u experiments/exp27_braided.py
```

Observed result:

```text
Experiment 79 complete: 95 PASS, 0 FAIL (fail-fast).
Experiment 63 complete: 62 PASS, 0 FAIL (fail-fast).
Experiment 27 complete: 23/23 checks passed.
Extended independent sweep: 81 resolution pieces through (8,8), 169 HH2
targets through (12,12), formal exponent bound 4, and bridge bound 4 PASS.
```

The Work-48 regression protects the literal unital algebra-model bridge.  The
Work-12/Experiment-27 regression protects the historical `ba=q ab` convention
and its `q=1` collapse.

## 9. Independent ledger disposition

The independent rederivation of the resolution signs, theorem hypotheses,
saturation argument, special-fiber ranks, Work-48 bridge, and obstruction
convention is complete.  Disposition: approve replacing
`deformation.quantum-plane-hochschild` by a record of the following scope:

```json
{
  "id": "deformation.quantum-plane-hochschild",
  "status": "computed",
  "object": "regular-bimodule Hochschild deformation complex of the fixed two-generator quantum plane",
  "hypotheses": [
    "R=QQ[q,q^-1] and A_R=R<x,y>/(yx-qxy)",
    "regular A_R bimodule and internal ZZ^2 grading",
    "the relation-oriented two-generator quantum Koszul resolution",
    "generic fiber QQ(q), named fibers q=1 and q=-1, and the separate q=exp(h) formal deformation of QQ[x,y]"
  ],
  "quantifiers": "all PBW relation-cochain bidegrees for the displayed HH2 boundary formula; full Wambst-Proposition-4.1 two-generator resolution over the Laurent base with machine saturation through internal bidegree (6,6); unbounded polynomial exponent identities and the exhaustive finite adversarial panels stated in Work 64",
  "scope": "exact HH2 representatives and coboundaries, HH3 vanishing, generic and named special-fiber rank jumps, commutative-fiber cup/bracket data, and the explicit first obstruction for q=exp(h)",
  "evidence": [
    "apoly/deformation.py",
    "experiments/exp79_hochschild.py",
    "work-64.md"
  ],
  "permitted_wording": "for the fixed regular-bimodule quantum plane, the graded Hochschild classes, named specializations, and explicit q=exp(h) obstruction are computed exactly in the stated conventions",
  "forbidden_wording": "arbitrary bimodules, all roots of unity, all noncommutative deformations, PBW/formality classification, or a geometric realization"
}
```

The campaign owner, not this reviewer, applies the shared ledger and coverage
changes.

## 10. Independent review gate (2026-08-14)

Completed by a reviewer who did not implement the original Work-64 module.

1. **PBW, `A^e`, and the full resolution — accepted after tightening.**  The
   no-overlap argument proves PBW confluence, and the exponent identity proves
   associativity for all monomials.  Direct tensor-side rederivation gives
   (64.3) and (64.4).  Wambst Proposition 4.1 genuinely permits the Laurent
   ground ring under the hypotheses recorded in Section 2.  The fixed `q^6`
   minor and the corrupted right-action coefficient distinguish saturated
   exactness from fraction-field rank.  The unbounded resolution rests on the
   cited theorem; the 49 machine pieces remain finite corroboration.
2. **Bidegrees, cohomology, and specialization — accepted.**  Independent
   PBW multiplication gives both coefficients in (64.5), including the
   `(-1,-1)` relation-cochain shift.  Direct matrices at `q=2,1,-1` reproduce
   every declared `HH^0..HH^3` rank in the box.  The `q=-1` parity table was
   derived from the two scalar boundary coefficients before comparison with
   the stored rule.  Generic division has visible poles at both named fibers;
   no generic-first base-change claim remains.
3. **Cup, bracket, and obstruction signs — accepted.**  Bar evaluation gives
   both cup signs; Schouten weights give the four displayed Euler brackets;
   and the `(y,x,x)` sample plus the polynomial identity fixes the positive
   sign in (64.11).  The square is nonzero as a cochain and only its class is
   zero.  The deliberately noncocyclic cochain remains a strict negative
   control.
4. **Work-48 bridge — overstatement fixed.**  `A_1` is now described and
   implemented as a `QQ`-algebra model of the literal Work-48 diagrams, not as
   Work 48's object `1`.  The new structural interpreter evaluates those
   diagrams directly in the PBW algebra and retains the cartesian/braid
   separation.
5. **Malformed evidence — fixed.**  Rewrite, flatness, resolution, cochain,
   `HH2`, bridge, and formal-obstruction records now recompute their claims or
   fail closed.  Experiment 79 includes forged but superficially affirmative
   records for every evidence-bearing layer.

Disposition: the exit condition is met at the exact scope in Section 9.

## 11. Exact nonclaims

This work does not:

- compute Hochschild cohomology with arbitrary coefficient bimodules;
- classify all roots of unity (only `q=-1` is a named degenerate control);
- classify PBW or associative deformations of the quantum plane;
- infer formality from one integrated cocycle;
- identify the quantum plane with the genuine braid/groupoid semantics of
  Works 45–46;
- add a noncommutative multiplication node to Work 48; or
- construct a geometric/categorical realization of the formal deformation.

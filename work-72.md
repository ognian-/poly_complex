# Work 72 — bounded rewriting-modulo-equations class and ground repair

Status: complete and independently adversarially reviewed; one scope finding
fixed.

This Work restores the proof-path datum deliberately left open by Work 52.
The selected `x+0`/ADD-commutativity loop is no longer described merely as a
missing theorem input: in the smallest raw proof-path fixture it is a primitive
nonzero integral `H1` class and therefore a nontrivial element of the bounded
fundamental group.  Attaching the one omitted rewrite/equation confluence cell
kills that class exactly.

The result is bounded.  A separately declared three-term ground orientation is
terminating and coherent after this attachment, but it is not a schematic
orientation of AC.  The unrestricted four-rule convergence and finite
derivation-type records remain open.

Artifacts:

- `apoly/coherence_modulo.py` — typed proof vertices, rewrite/equation edges,
  confluence cells, integral cellular homology, a fundamental-group
  presentation, a separating cochain, and the finite ground repair;
- `experiments/exp87_coherence_modulo.py` — 51 deterministic exact,
  regression, and malformed-input checks;
- `env-lean/EnvLean/ACCompletion.lean` — the unchanged Work-52 schematic
  commutativity two-cycle and selected raw peak;
- this Work log.

## 1. Exact inherited inventory

The underlying presentation is unchanged:

```text
AZ: x+0       -> x
MO: x*1       -> x
MZ: x*0       -> 0
D:  x*(y+z)   -> x*y+x*z
```

Rewriting is modulo the four displayed ADD/MUL associativity and
commutativity equations.  Work 72 replays the full Work-52 symbolic
calculation before inspecting proof paths:

| strict datum | exact value |
|---|---:|
| ordered rule/occurrence/unifier origins | 814 |
| alpha/AC endpoint schemes | 190 |
| joined strict schemes and endpoint join certificates | 190 |
| raw proof-cell lifts/attaching boundaries constructed from them | 0 |
| constructed cells whose boundary contains an equation proof edge | 0 |

The serialized strict endpoint payload has SHA-256 digest
`2d1c60c9092e8f2ee8c65aa421cf4d6e467b576c1f05b62ed79a1f081386d2c0`.
Thus the new calculation starts from the reviewed occurrence-complete strict
inventory; it does not replace it by a smaller bounded term scan.

## 2. The smallest raw proof-path complex

Passing to AC classes identifies `x+0` and `0+x` as vertices.  The proof-path
question must keep them separate.  The selected raw fixture therefore has
three vertices

```text
v0 = x+0,        v1 = x,        v2 = 0+x
```

and three typed edges

```text
e0 : v0 -> v1     AZ,
e1 : v0 -> v2     one ADD-commutativity proof,
e2 : v2 -> v1     AZ after the declared AC representative change.
```

The fourth side of the usual double-category confluence square is an identity
and is collapsed in this CW model.  In the displayed vertex and edge orders,

```text
        [ -1  -1   0 ]
d1  =   [  1   0   1 ],          d2(current) : ZZ^0 -> ZZ^3,
        [  0   1  -1 ]

z = (1,-1,-1)^T,                 d1 z = 0.
```

The maximal-tree presentation contracts `e0,e1` and keeps `e2` as one
generator.  Before attachment it is

```text
pi1 = <g | > ~= ZZ.
```

The exact integral homology is

```text
H0 = ZZ,       H1 = ZZ<z>,       H2 = 0.
```

This resolves the Work-72 alternatives at the declared bounded scope: the
loop is not already null-homotopic, not merely an unclassified absent datum,
and not only detected by a nonconstructive rank count.  Its nonzero
abelianization proves that it is a genuine nontrivial bounded `pi1` element.

The 190 join certificates store AC-class reduction paths.  They do not store
raw attaching words, equation paths, or embeddings in one common proof
complex.  Work 72 therefore does not relabel them as 2-cells.

## 3. Integral separator in the selected fixture

Let `q` be the edge cochain that is one on the equation edge `e1` and zero on
rewrite edges.  Then

```text
q(z) = -1.
```

The selected fixture has no current 2-cells, so `z` cannot be a boundary and
the preceding direct homology and maximal-tree calculations establish its
nontriviality.  More generally, `q` annihilates any *constructed and checked*
boundary supported only on rewrite edges.  The API tests that conditional
statement by rejecting a forged "strict" cell whose boundary uses `e1`.

It has not been shown that the 190 AC-class join certificates admit compatible
raw lifts with such boundaries.  Until those attaching words are constructed,
`q` is not reported as a separator from a common 190-cell complex.

## 4. Effect of the missing cell

Adjoin one typed rewrite/equation generating confluence `Gamma_AZ,comm` with

```text
d2(Gamma_AZ,comm) = (1,-1,-1)^T.
```

This vector is primitive.  The repaired cellular data give

```text
H0 = ZZ,       H1 = 0,       H2 = 0,
pi1 = <g | g^(-1)> = 1.
```

Both conclusions use the literal attachment matrix.  A doubled fake filler
has boundary `2z` and correctly leaves `H1 = ZZ/2`; this adversarial control
prevents a rational rank calculation from being reported as an integral
filling.

## 5. One honest repair, and why it is only ground-level

On the three named ground terms, orient the one equation edge

```text
x+0 -> 0+x.
```

It strictly decreases the stored raw term-key order.  The finite equation
graph has one edge and is terminating; all three named terms normalize to
`x` when the primary rules are included.  The generating-confluence family is
exactly `{Gamma_AZ,comm}`.  Because the one-edge ground equation presentation
has no internal critical branching, its ground `S(E)` inventory is empty.
The attached complex is a disk and the preceding homology and `pi1`
calculations certify coherence for this fixture.

This repair is intentionally not schematic.  For variables `a,b`, the
displayed commutativity schema can still be instantiated as

```text
a+b -> b+a -> a+b.
```

`EnvLean.ACCompletion.eGen_not_wellFounded` proves that literal two-cycle.
Thus a successful finite ground orientation cannot be supplied as the
convergent oriented `E` required by the unrestricted Dupont--Malbos theorem.
Nor does one cell provide the other rewrite/equation confluences or a coherent
extension `S(E)`.

## 6. Adversarial and regression gate

Experiment 87 checks, among other things:

- the exact 814/190 strict inventory and its digest;
- the typed raw vertices and the literal `d1`, cycle, and missing `d2`;
- saturated primitivity, integral homology, and the maximal-tree `pi1`
  presentation;
- the equation-edge pairing in the selected fixture and its conditional
  rewrite-only boundary test;
- the primitive attachment and the `ZZ/2` doubled-filler control;
- simultaneous orientation reversal;
- rejection of wrong boundaries, false cycle bases, duplicate or unknown
  cells, invalid spanning trees, erased edge types, and a forged strict cell;
- unchanged passage of Work 52's 46-check gate; and
- recompilation of `EnvLean/ACCompletion.lean`.

Run:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp87-pycache \
  python -u experiments/exp87_coherence_modulo.py
```

The current gate is `51 PASS, 0 FAIL`.

## 7. Ledger disposition and exact nonclaims

After independent review, the Detour record
`rewrite.missing-square-coherence` advances from `open` to `computed`, with
the quantifier restricted to the selected three-vertex, zero-2-cell raw
fixture and its one explicit repair.
The 190 class-level joins are only replayed context, not cells in that
quantifier.  This does not change either historical open record
`rewrite.four-rule-ac-convergence` or `rewrite.four-rule-fdt`.

Work 72 does not prove:

- convergence or coherence of the unrestricted four-rule presentation modulo
  schematic ADD/MUL AC;
- a convergent oriented schematic `E` or coherent extension `S(E)`;
- that this is the only missing rewrite/equation class;
- compatible raw attaching-cell lifts of the 190 Work-52 endpoint joins;
- a finite unrestricted homotopy basis or finite derivation type;
- or an obstruction to every possible alternative coherent presentation of
  commutative semirings.

## 8. Independent adversarial review

The read-only review independently reconstructed the cellular boundary,
primitive kernel, integral homology, maximal-tree presentation, primitive and
doubled fillers, and the finite-ground/schematic distinction.  It found that
the initial write-up had incorrectly called Work 52's 190 endpoint join
certificates supplied raw cells; the implementation's separator was in fact
called on the empty cell tuple.  The record, API fields, experiment language,
and this document now say exactly that.  The reviewer reran the 51-check gate,
the Work-52 predecessor, and the focused Lean build, then signed off the
narrowed result with no remaining mathematical or scope blocker.

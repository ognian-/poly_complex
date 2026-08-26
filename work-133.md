# Work 133 — TV1-G face-word generator and collar screen

Status: complete. Third work of the typed virtual-complex kickstart.

Date: 2026-08-26

Artifacts:

- `apoly/face_word_generator_screen.py` — frozen generator universe, exact
  columns, HNF/SNF membership, minimum paths, local matcher, collared fixtures,
  and migration boundary;
- `env-lean/EnvLean/FaceWordGeneratorScreen.lean` — exact column/minimum and
  local semantic-shield proofs;
- `experiments/exp148_face_word_generator_screen.py` — independent column,
  lattice, path, collar, negative-control, mutation, and Lean replay;
- this log.

## 1. Frozen screen

The screen does not search indefinitely. It freezes:

- all 16 Work-99 binary tetrahedral `0->1` generators, already independently
  semantic- and carrier-certified by Work 100;
- the live Work-109 collared controls `Z13`, `Z31`, and `Z22`;
- the Work-130 face-word basis `[000],[001],[011]`;
- directed target `K0 -> G(empty)`, hence `-Delta`;
- integral HNF/SNF membership, followed by an exhaustive `l1<=2` minimum
  screen and exact coordinate lower bound;
- inverse orientation by negative coefficients;
- a stop condition after column, composability, and collar tests.

No Audit-4 or successor presentation is changed during the screen.

## 2. The sixteen columns collapse to two types

Writing coordinates in the ordered basis

\[
([000],[001],[011]),
\]

the four weight-`0->1` relabellings all have column

\[
A=(-3,3,0),
\]

and the twelve weight-`1->2` relabellings all have

\[
B=(-1,-1,2).
\]

The Work-109 controls replay directly in an arbitrary-context bipyramid:

\[
Z_{13}=(2,0,0),\qquad Z_{31}=(-2,0,0),\qquad Z_{22}=(0,0,0).
\]

Every one of these 19 live columns collects to zero. The control columns
cannot solve the target by themselves because their `[011]` coordinate is
zero, while the target has coordinate two.

## 3. Exact lattice result

For columns `(A,B,Z13,Z31,Z22)`, the matrix is

\[
M=
\begin{pmatrix}
-3&-1&2&-2&0\\
 3&-1&0& 0&0\\
 0& 2&0& 0&0
\end{pmatrix},
\qquad
t=(-4,2,2)^T.
\]

Independent exact arithmetic gives

\[
\operatorname{HNF}(M)=\operatorname{HNF}(M\mid t)
=\begin{pmatrix}2&1&0\\0&3&2\\0&0&2\end{pmatrix}
\]

and Smith diagonal `(1,2,6)`. Thus the target lies in the integral span.
The complete integer solution has the form

\[
(a,b,z_{13},z_{31},z_{22})=(1,1,t,t,s).
\]

The minimum is exactly `l1=2`: the `[011]` coordinate forces `b=1`, then the
`[001]` coordinate forces `a=1`. Exhaustion through norm two finds the unique
column-type witness

\[
A+B=(-4,2,2)=-\Delta.
\]

Lean proves the witness, the two forcing equations, and failure of the
zero-Pachner-only span.

## 4. Composability survives the algebraic screen

There are exactly two displayed minimum paths in the frozen ground graph:

```text
0000 -> 0001 -> 0011
0000 -> 0010 -> 0011
```

Every seam is a literal Work-99 generator and both column lists are `(A,B)`.
Therefore both sums reach `-Delta` and both paths end at exact `G(empty)`.

This also exposes information loss: `kappa` cannot distinguish which
intermediate bit was chosen. Face-word membership was a useful generator
filter, but it is not a proof-relevant path representation.

## 5. A promising local schema shape

The smallest algebraic survivor suggests one inverse-closed local matcher:

- select a literal-zero vertex of degree three;
- require its complete link to be one oriented triangle;
- expose that entire link cycle as the collar;
- require all three neighbor labels to be binary and at most one to be `ONE`;
- relabel the center `ZERO <-> ONE`, leaving the carrier and complement fixed.

The guard is equivalently that every incident triangle contains another zero.
If the link labels are `a,b,c`, then

\[
ab=bc=ca=0,
\]

so the three incident face products remain zero when the center changes from
zero to one. Lean proves this exact local semantic formula. An all-zero link
has column `A`; a link with exactly one one has column `B`.

## 6. Two full-collar arbitrary-context fixtures

A public Work-109 `Z13` step is applied to face `0` of a five-equator
bipyramid carrying an unrelated atom at vertex `4`. It creates a fresh
degree-three zero vertex `7` with:

- incident faces `(0,10,11)`;
- full oriented link `(0,2,3)`;
- collar edges `(0,2),(2,3),(3,0)`;
- nine literal complement faces.

Two independent source decorations are checked:

1. link bits `(0,0,0)`, realizing column `A`;
2. link bits `(1,0,0)`, realizing column `B`.

For both, exact replay establishes:

- source and target `Phi` are equal;
- `collect(d_kappa)=0`;
- every complement face and label word is identical;
- the canonical oriented tetrahedra and boundary chain are identical;
- exactly one semantic decoration code changes;
- the unrelated atom survives outside the patch;
- the identity carrier map works in both directions;
- relabelling back reproduces the source.

Negative controls reject a link with two ones and a degree-five vertex.

## 7. Why this is not promoted yet

The two fixtures are genuine collared carrier instances, and the executable
matcher checks the complete finite star on any supplied source. That is strong
evidence for a schema family. It is still not the same artifact as a formal or
construction-generic carrier theorem quantified over every matching exterior
context.

Accordingly this work freezes the status `schema-promotion-open` and records
three blockers:

1. a universal carrier theorem for every matching context;
2. an independent review of the matcher, inverse, and collar completeness;
3. only then, a new versioned presentation and dependency replay.

This boundary matters because Works 84--89, 94, and 97 remain correct in their
frozen Work-85 scope. Works 102--109 already place the ground `K0` path and
collared zero-Pachner moves in separate successor versions. Silently adding a
new schema to any of those versions would corrupt their provenance.

Thus no `v4` is frozen here, Work 97's frozen status does not change, and no
later normalization or coherence claim is transferred.

## 8. Verification and consequence

Experiment 148 independently rebuilds all 16 candidate columns and three
controls, HNF/SNF, the complete norm-two search, both ground paths, both
collared fixtures, the inverse, and the two guard failures. Seven resealed
attacks reject target drift, broken composability, invented path separation,
an incomplete collar, an invented universal theorem, silent presentation
promotion, and semantic unsoundness. The Lean module rebuilds in isolation
with warnings as errors.

TV1-G's frozen screen closes positively at three distinct levels:

- exact algebraic survivor: proved;
- composable ground carrier paths: proved;
- full-collar arbitrary-context instances for both column types: proved.

Schema-wide geometric promotion remains one deliberately narrow obligation.
The next coherent scope is therefore a Work-134 promotion gate, not a larger
generator search: prove the context-generic carrier identity theorem, obtain
an independent review, freeze a fresh presentation only if both pass, and
then rerun the declared dependency surface.

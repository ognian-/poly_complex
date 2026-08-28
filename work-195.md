# Work 195 — a nonconstant native triangle–square patch

Status: complete.

Date: 2026-08-28.

Third work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 195 supplies the native carrier that Work 194's displayed construction
could not invent.  It glues the Work-44 overlap triangle \(F_{23}\) to a
literal adjacent disjoint square \(F_{31}\) along their common rewrite edge
\(e_{45}\):

\[
F_{23}\cap F_{31}=e_{45}\cup\{v_{20},v_{10}\}.
\tag{195.1}
\]

The resulting integral patch is a disk with a five-edge outer boundary.  All
five vertices, six edges, and two faces are source tokens.  Every state is
decorated by the polynomial \(x\in\mathbb Z[x]\), which is constant along
semantic-preserving rewrites but genuinely nonconstant in the input variable.

This gives the campaign its first literal nonconstant semantic carrier over
interacting supplied non-Boolean and Boolean cells.

## 2. An incidence-led contrast neighbor

Eight regular polygonal source cells share exactly one full edge with cell
23:

```text
11, 12, 31, 32, 38, 39, 72, 73.
```

Work 195 chooses the least cell among the disjoint four-edge candidates,
namely cell 31.  This is a deliberate contrast probe:

| face | branching | route lengths | boundary shape |
|---|---|---:|---:|
| \(F_{23}\) | overlap | \((2,1)\) | triangle |
| \(F_{31}\) | disjoint | \((2,2)\) | square |

The square has a supplied independence witness: its `mul-one` and `mul-zero`
occurrences are disjoint.  The triangle does not.  Juxtaposing them lets later
work ask exactly where Boolean/Peiffer proof structure stops, without turning
the triangle into a square.  The other seven neighbors remain live options.

The shared directed edge is

\[
e_{45}:v_{20}\longrightarrow v_{10},
\tag{195.2}
\]

the literal `mul-zero@0[0]` occurrence in both supplied face boundaries.

## 3. Oriented integral incidence

In their source orientations,

\[
\begin{aligned}
\partial F_{23}&=e_{27}+e_{45}-e_{29},\\
\partial F_{31}&=e_{42}+e_{45}-e_{25}-e_{43}.
\end{aligned}
\tag{195.3}
\]

The shared edge has coefficient \(+1\) in both face bases.  Give the glued
patch the top chain

\[
S=F_{23}-F_{31}.
\tag{195.4}
\]

Then the common incidence cancels:

\[
\boxed{
\partial S=e_{25}+e_{27}-e_{29}-e_{42}+e_{43}.
}
\tag{195.5}
\]

The ordered chain ranks are

\[
(\operatorname{rank}C_0,\operatorname{rank}C_1,
\operatorname{rank}C_2)=(5,6,2).
\tag{195.6}
\]

The exact integer matrices have ranks \((4,2)\), satisfy
\(\partial_1\partial_2=0\), and their Smith certificate gives

\[
H_*(K_{23,31};\mathbb Z)\cong(\mathbb Z,0,0)
\tag{195.7}
\]

with no torsion.  The Euler characteristic is one.  This is an exact
integral disk assembled from two supplied faces, not a filler inferred from
an endpoint equality.

## 4. A nonconstant polynomial semantic carrier

The five native state terms are syntactically different:

```text
((0+(1*x))), ((0*0)+(1*x)), (((0+0)*0)+x),
((0*0)+x), (0+x)
```

up to the Work-44 pretty-printer's exact parenthesization.  Both the circuit
evaluator and an independent recursive evaluator send every one to

\[
p(x)=x\in\mathbb Z[x].
\tag{195.8}
\]

All six rewrite edges preserve (195.8), and both face boundaries compare
equal composites at (195.8).  Yet

\[
p(-2)=-2,\qquad p(0)=0,\qquad p(3)=3,
\tag{195.9}
\]

so the semantic object has degree one and is not a scalar constant.

The distinction is essential:

\[
\boxed{
\text{constant along the carrier's rewrite direction}
\;\not\Rightarrow\;
\text{constant as a function of input}.}
\tag{195.10}
\]

This closes Theory 10's immediate native-carrier gap in the bounded fixture.
Factor, valuation, and COPY observables are intentionally left to Work 198;
they are not inferred merely because the value happens to be \(x\).

## 5. Local Stokes across two cell types

For every integral 1-cochain \(\omega\),

\[
\boxed{
\langle\omega,\partial(F_{23}-F_{31})\rangle
=\langle\omega,e_{25}+e_{27}-e_{29}-e_{42}+e_{43}\rangle.
}
\tag{195.11}
\]

Six basis cochains and one signed adversarial cochain verify the identity
exactly.  The coefficient of \(e_{45}\) vanishes.  This is a small but real
interaction law: integral orientation composes an overlap triangle and an
independence square without forgetting which source face supplied either
boundary.

## 6. Admission boundaries

The patch contains exactly:

* five supplied native vertices;
* six supplied occurrence-typed rewrite edges; and
* two supplied native 2-cells.

It adds no inferred native token, 3-cell, proof cell, branch cell, metric, or
curvature.  The outer cycle is already the boundary of the displayed top
chain; it is not used to infer any further filler.  Equal polynomial values
do not merge the two face tokens.

The square's Boolean reading is earned by its supplied disjoint redexes.  It
does not Booleanize the adjacent triangle or the whole patch.  In particular,
no rank padding, repeated corner, or endpoint quotient is introduced to make
the triangle look cubical.

## 7. Consequence for the continuation

The chosen patch creates an unusually useful interface for the next probes:

```text
overlap triangle --shared e45-- disjoint square
       |                              |
non-Boolean native cell          Boolean/Peiffer candidate
       +--------- same p(x)=x --------+
```

Work 197 can now test whether the square has a literal ETP proof lift while
the triangle remains an exact obstruction.  Work 198 can decorate the same
nonconstant polynomial carrier with factor and COPY observables.  Those are
future tests, not conclusions smuggled into this work.

## 8. Verification

The release gate reconstructs the pinned Work-44 fiber, selects the neighbor
by literal shared incidence, derives both boundary matrices from source edge
orientations, checks the exact Smith certificate, verifies the outer cycle and
Stokes pairing, and evaluates every native state twice over \(\mathbb Z[x]\).
Eleven focused mutations are rejected.  No predecessor experiment is run.

The executable report has identifier

```text
Coh_poly/work195-nonconstant-native-patch/v1
```

and digest

```text
d173a835e52dd7f79d4195e36c007fd486e2f9a623f0430ba90eacaf06a07f29
```

Work 196 now switches sectors and tests whether branch transitions and first
jets really transport around EML/root routes.

# Theory 115 -- Formal-Local Categorical Excess and Lattice Index

Status: scoped theorem synthesis; independent capstone pending. Date:
2026-09-10. Works 2911--2958.

## 1. Governing result

Theory 114 found the same coefficient `t^2` in a syzygy, elimination
denominator, marked Fitting divisor, and normalized exterior generator.
Theory 115 determines what actually unifies those readings:

\[
 \boxed{\text{a marked lattice defect, its supported index object, and its
 exact attachment history.}}                         \tag{115.1}
\]

This is stronger than a numerical coincidence and weaker than an identity
of all categorical carriers. The attachment and variance guards are part of
the theorem.

## 2. Formal-local and lattice theorem

Inside `Q((t))`,

\[
 R=\mathbb Q[t]_{(t)}=\mathbb Q(t)\cap\mathbb Q[[t]],
\]

so the generic, completed, and punctured-completed corners form an honest
formal-local square. Finite free algebras and Koszul carriers base-change
coherently around it. A torsion module `R/(t^m)` has zero generic and
punctured terms but survives as `Rhat/(t^m)` on the completed branch; formal
completion retains thickness that reduced fibres erase.

For the Theory 114 family, the marked generic exterior generator is

\[
 \zeta=(-y/t^2,(x+ty)/t^2,1),\qquad s_2=t^2\zeta.
\]

Thus

\[
 L_{\rm int}=Rs_2=t^2R\zeta\subset R\zeta=L_{\rm norm},
 \qquad L_{\rm norm}/L_{\rm int}\cong R/(t^2).       \tag{115.2}
\]

The marked first Koszul homology is separately

\[
 H_1(K_3)|_R\cong R/(t^2)\{s_1\}\oplus R\{s_2\}.
\tag{115.3}
\]

The two cyclic modules in (115.2) and (115.3) are not attached at the same
place. Their exact rank-skipping bridge is

\[
 b_{12}=t^2s_1+(x-ty)s_2,
 \qquad s_2=t^2\zeta.                                \tag{115.4}
\]

This is Theorem 115.A: an attachment-sensitive span, not a scalar collapse.
Determinant order, Fitting divisor, tropical valuation, the `GL_1` affine-
Grassmannian coweight, extended-apartment displacement, normalized
nonarchimedean distance, and module length all read two. The reduced
`PGL_1` building is a deliberately blind control.

## 3. Categorical excess theorem

Hennion--Porta--Vezzosi formal gluing applies separately to the classical
finite family and the derived Koszul zero locus:

\[
 \operatorname{Perf}(B_R)\simeq
 \operatorname{Perf}(B_F)\times_{\operatorname{Perf}(B_{\widehat F})}
 \operatorname{Perf}(B_{\widehat R}),                \tag{115.5}
\]

and analogously for `K_3`. Augmentation gives a morphism between these
fracture diagrams.

Extension along `K_3 -> B` is conservative on perfect modules and its image
thickly generates the target, but it is not full. On the generic unit, its
mapping fibre contains `B_F zeta`. Its object kernel is zero, so it cannot be
a Verdier localization by a hidden excess category. Moreover, for
`E=B_F tensor Lambda(zeta)`,

\[
 \operatorname{Tor}^E_n(B_F,B_F)\cong B_F\quad(n\ge0). \tag{115.6}
\]

Restriction therefore fails to preserve the perfect denominator and
extension fails to preserve the bounded-coherent numerator. Neither naive
direction descends to the classical singular quotient.

The positive categorical construction comes from relative Tate theory. For
`C=Coh_Z(Spec R)`, the lattice flag in (115.2) is a relative Sato simplex,
and Braunling--Groechenig--Wolfson's index is the actual supported object

\[
 R\zeta/t^2R\zeta\cong R/(t^2),\qquad [R/(t^2)]=2[Q]. \tag{115.7}
\]

This is Theorem 115.B: categorical excess is distributed across a formal-
gluing morphism, a full-faithfulness defect, and a relative index. It is not
the augmentation kernel.

## 4. Observer and history theorem

For every `m>0`, the flag `t^mRzeta subset Rzeta` has index object
`Q_m=R/(t^m)` and supported K-class `m[Q]`. Its canonical t-adic filtration
is an object of `S_m(C)`. At `m=2`,

\[
 0\to tR/t^2R\to R/t^2R\to R/tR\to0.             \tag{115.8}
\]

This sequence is nonsplit. Dyckerhoff--Kapranov's unital 2-Segal theorem
therefore places the coefficient in an exact-history space that retains more
than `K_0`.

Other observers retain orthogonal losses. Generic Hochschild degree zero
sees the exterior direction but not its integral order. Keller's singular
Hochschild theorem applies objectwise to both four-dimensional Artin fibres
but supplies no generic-to-special variance. Khan's generic trivial excess
line has Euler class `1-[O]=0`, and the naive global wall square fails the
classical-Cartesian guard.

One historical route genuinely reopens. For the nodal normalization

\[
 Q[x,y]/(xy)\longrightarrow Q[x]\times Q[y],
\]

the conductor `(x,y)` maps isomorphically to `(x) x (y)`, as do all its
powers. Morrow's theorem gives pro-excision in K, derived Hochschild, and
derived cyclic homology. This is only a pro statement, not ordinary stage
excision. Higher-codimension matrix factorizations remain confined to the
generic complete-intersection chart and do not cross the non-CI special
wall. These statements form Theorem 115.C.

## 5. Guarded reflective adapter theorem

The lossless composite is

```text
MarkedLatticePair
  -> RelativeSatoSimplex
  -> SupportedIndexObject
  -> tAdicExactHistory.
```

Projection onward to supported `K_0` is useful but lossy. Comparison with
Koszul torsion is marking-dependent at the object level and canonical only
as the higher boundary (115.4).

An answer-blind search over 84 routes and all H1--H18 questions rediscovered
the three-step relative-Tate/index/history path. Native adjudication retained
all routes, two type blocks, and the attachment separator, then promoted the
single macro `LiftLatticeDefectToExactHistory`. Search never certified its
own candidate. This is Theorem 115.D.

## 6. Consequences for the unified lineages

- **Poly** now carries an exact formal-local syzygy boundary, not merely a
  polynomial coefficient.
- **Factorization** promotes `t^2` from a factor to a relative lattice
  position, divisor, length, and exact filtration.
- **Fold** separates classical truncation, generic normalization, supported
  quotient, exact history, and decategorified index as distinct resolutions.
- **ETP** gains a source-backed rank-skipping transfer between equation,
  syzygy, lattice, and homology ports.
- **Object-per-relative-dimension** gains the concrete ladder lattice pair
  -> supported object -> extension flag -> K-class.
- **Work2** gains a genuine Waldhausen history and a pro-excision reopening.
- **EML** remains an optional analytic scalar compiler; no categorical or
  pro-excision conclusion is attributed to it.

The campaign therefore advances the global theory by showing how a loss
becomes an object and then a history. Equal values, equal isomorphism
classes, equal K-classes, and equal attachments are four different ranks of
relation.

## 7. Retained frontier

The campaign does not prove formal gluing for singularity quotients, a
uniform matrix-factorization wall theorem, an unmarked canonical
index--Koszul isomorphism, a filtered Hochschild observer of valuation, or a
universal categorical-excess construction. Those are explicit residuals,
not silent gaps.

> **Freeze evidence, not ontology.**

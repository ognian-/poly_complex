# Work 197 — proof lifts and a relative ETP obstruction

Status: complete.

Date: 2026-08-28.

Fifth work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 197 maps the native triangle–square panel toward the Work-126 ETP layer
without equating semantic and proof cells.  It finds four strictly different
proof-lift ranks:

| boundary | semantic equality | exact ETP boundary | constructor | proof cell |
|---|:---:|:---:|:---:|:---:|
| Work-126 macro/expansion | yes | yes | yes | yes |
| Work-126 Peiffer pair | yes | yes | no | no |
| native disjoint square 31 | yes | no—shape adapter only | no | no |
| native overlap triangle 23 | yes | no | no | no |

Thus the sole literal positive filler remains the declared Work-126 macro
cell.  The three unfilled boundaries span a bounded relative proof-defect
module

\[
\boxed{\operatorname{coker}(\partial_{\mathrm{proof}})\cong\mathbb Z^3.}
\tag{197.1}
\]

The native patch class is nonzero in this cokernel.  This is a computable
obstruction, not a declaration that no future proof calculus could fill it.

## 2. The exact positive case

The pinned Work-126 inventory contains 22 named paths, two parallel families,
one declared comparison cell, and no endpoint-cell factory.  Its cell

```text
cell/macro-E4-assoc/definition-expansion
```

binds the digest of a named E4 associativity macro to the digest of its
literal two-step expansion.  The declaration, both boundaries, and the
comparison role verify.  This boundary therefore has:

\[
\text{literal paths}+
\text{signature identity}+
\text{exact adapter}+
\text{declared constructor}.
\tag{197.2}
\]

It is the campaign's positive proof-lift witness.

## 3. The Peiffer boundary isolates the missing constructor

The two E46 Peiffer paths have length four and address traces

```text
root, left,  right, root
root, right, left,  root.
```

They are literal ETP derivations with common source and target, distinct path
digests, and an exact identity adapter into the Work-126 proof language.  The
sole declared comparison cell binds neither digest.  Since there is no
endpoint factory, their missing datum is exactly one thing:

\[
\boxed{\text{a declared constructor binding both Peiffer paths}.}
\tag{197.3}
\]

This is stronger than the old “semantic square is not proof” warning: the
boundary is already fully proof-typed, so no representation mismatch can be
blamed for the absence.

## 4. The native square reaches the Peiffer skeleton

Cell 31 has native routes

\[
(e_{42},e_{45})=(\mathrm{mul\mbox{-}one},\mathrm{mul\mbox{-}zero})
\tag{197.4}
\]

and

\[
(e_{43},e_{25})=(\mathrm{mul\mbox{-}zero},\mathrm{mul\mbox{-}one}).
\tag{197.5}
\]

The middle cores of the two Peiffer paths have address orders

\[
(L,R)\qquad\text{and}\qquad(R,L).
\tag{197.6}
\]

The adapter

\[
\mathrm{mul\mbox{-}one}\mapsto L,qquad
\mathrm{mul\mbox{-}zero}\mapsto R
\tag{197.7}
\]

preserves route shape, occurrence order, and the fork/join incidence.  It is
a genuine independence-skeleton match.

But Work-195 edges are add/multiply rewrite occurrences, whereas Work-126
paths instantiate the one-magma E46 law.  Equation (197.7) does not preserve
the algebraic signature or replay either contextual derivation.  Therefore it
is not an exact proof-boundary adapter.  The square needs both:

1. a signature-preserving translation of its two paths; and
2. a declared constructor for the translated pair.

This precisely locates the opportunity: the combinatorics already match;
the missing bridge is typed algebra, not geometry.

## 5. The triangle has a stronger obstruction

Cell 23 compares a two-step overlap route with a one-step outer rewrite:

\[
(e_{27},e_{45})\quad\Longleftrightarrow\quad(e_{29}).
\tag{197.8}

There is no two-by-two independence skeleton, so even (197.7) has no analogue.
The triangle would require a non-Boolean proof constructor or a typed macro
interpretation that accepts unequal boundary lengths.  Work 197 supplies
neither and does not pad the boundary to a square.

## 6. Relative proof-defect module

Let the free boundary module have ordered basis

\[
B=(b_{\mathrm{macro}},b_{\mathrm{Peiffer}},
b_{31},b_{23}).
\tag{197.9}
\]

The declared filler module has one generator \(p_{\mathrm{macro}}\), with

\[
\partial_{\mathrm{proof}}p_{\mathrm{macro}}
=b_{\mathrm{macro}}.
\tag{197.10}
\]

Its matrix is

\[
\begin{pmatrix}1\\0\\0\\0\end{pmatrix},
\tag{197.11}
\]

whose Smith diagonal is \((1)\).  Hence (197.1) has no torsion, and the three
remaining basis classes distinguish:

```text
constructor missing;
signature adapter plus constructor missing;
non-Boolean adapter plus constructor missing.
```

The Work-195 top chain \(F_{23}-F_{31}\) maps to

\[
(0,0,-1,1)\in B,
\qquad
[F_{23}-F_{31}]=(0,-1,1)\ne0
\tag{197.12}
\]

in the relative module.  This does not infer a proof 3-cell or prove a
universal non-fillability theorem; it measures the current typed inventory.

## 7. Consequence for the unified direction

The patch now exposes a graded interface between geometry and proof:

```text
semantic equality
    -> occurrence-square shape
    -> signature-preserving proof paths
    -> declared comparison constructor.
```

Each arrow needs its own witness.  This hierarchy is more informative than a
binary “cell/no cell” rule and gives future ETP extensions precise reopening
data without requiring that they be adopted now.

## 8. Verification

The gate reconstructs only the narrow Work-126 catalogue and coherence
inventory, checks the native route-role adapter, classifies all four
boundaries, computes the exact one-column Smith form, and retains the outer
five-cycle and Peiffer pair as unfilled controls.  Eleven focused mutations
are rejected.  No predecessor experiment is replayed and no Work-126
constructor is modified.

The report identifier is

```text
Coh_poly/work197-native-etp-proof-lift/v1
```

with digest

```text
ba90a6bcfcde70fd88459c5ab10fa069d4e2aad18e2dd3650490b0169a531b4d
```

Work 198 decorates the nonconstant polynomial panel with valuations,
Newton/Minkowski data, and COPY defects, searching for useful factor signals
and explicit collisions.

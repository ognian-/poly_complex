# Work 732 — Higher-corank lineage synthesis

Status: complete. Date: 2026-09-02.

The higher-corank adjoint now has a typed route into ETP and EML without
identifying their semantics.  The executable release is
[apoly/higher_corank_lineage_synthesis.py](apoly/higher_corank_lineage_synthesis.py),
with frozen evidence
[evidence/higher-corank-lineage-synthesis-v1.json](evidence/higher-corank-lineage-synthesis-v1.json).

## The missing ETP constructor is now supplied

Work 293 froze, but did not invent, the signature of a polynomial-syzygy
proof cell.  This Work declares precisely that extension:

\[
\texttt{constraint-syzygy:2}
 =
 (R;(f_i);(a_i);\text{addresses};\text{declaration};\text{child traces}),
\qquad \sum_i a_i f_i=0.
\tag{732.1}
\]

For every polygon flip supported on four walls \(a<b<c<d\), its primitive
cell is the cofactor identity

\[
-\Delta_{bcd}h_a+\Delta_{acd}h_b
-\Delta_{abd}h_c+\Delta_{abc}h_d=0.
\tag{732.2}
\]

Multiplication by the product of all spectator walls is a contextual
whisker.  It turns (732.2) into the exact difference between the two global
adjoint presentations.  All 446 flips in the moment-polygon panel through
the octagon and the nonsymmetric pentagon produce validating cells, with
counts

\[
1,5,21,84,330,5.
\]

Every cell retains the coefficient ring, ordered boundary generators,
coefficient vector, occurrence addresses, declaration identifier, and four
child factor traces.  Addressless, undeclared, and wrong-child-sign mutations
are rejected.  Endpoint equality alone remains insufficient.

This is a **new declared ETP extension**.  It does not rewrite the frozen
`rewrite:2/3/4` inventories, and the associahedral square and pentagon shells
do not thereby become native ETP 3-cells.  Their higher declaration remains
open.

## A guarded, lazy EML interface

The five triangulation presentations of the nonsymmetric pentagon compile
through the Work-127 arithmetic macros.  Numerators use only total-real
`one`, variables, negation, addition, and multiplication.  Canonical
densities additionally use reciprocal and therefore carry the guard

\[
\prod_i h_i(x,y)\ne0,
\tag{732.3}
\]

with the positive chamber \(h_i>0\) as a certified safe region.  At the
rational interior point, all five presentations have the same exact value,
gradient, and Hessian for both numerator and density.  The equality proof is
the polynomial circuit proof *before* compilation; no EML tree is
materialized.

This guard matters.  Raw EML remains nonassociative:

\[
E(E(1,1),1)=e^e,
\qquad
E(1,E(1,1))=e-1.
\tag{732.4}
\]

Thus EML is a uniform representation target, not the source of the adjoint
coherence.

## Constraint systems unify factorization and folding

Two previously separate constructions are now literal instances of typed
constraint semantics:

\[
M\alpha=\operatorname{coeff}(\operatorname{Adj}),\quad \alpha\ge0,
\tag{732.5}
\]

and

\[
C(u)Z=Y,\quad \Delta_I(C(u))\ge0.
\tag{732.6}
\]

For the pentagon, (732.5) has ten variables, equation rank six, and a
four-dimensional positive solution polytope; its secondary image is
two-dimensional, leaving the two-dimensional fold residual metricized in
Work 731.  For \(\mathcal A_{6,3,2}\), (732.6) has three lift variables and
twenty Plücker inequalities.  Its full affine relation rank is sixteen while
the selected four physical walls have relation rank zero.  These ranks remain
separate.

The common interpretation is now precise:

\[
\boxed{
\text{factorization chooses positive solutions},\quad
\text{folding projects solution spaces},\quad
\text{proof cells retain equations between presentations}.}
\tag{732.7}
\]

## Object-per-dimension becomes a bigrading

One degree is insufficient.  The synthesis uses

\[
(\text{relative attachment degree},\ \text{internal algebraic degree}).
\tag{732.8}
\]

The degree-\(r\) adjoint is a relative 0-object; facet deletion and residues
are relative 1-arrows; a contextual circuit is a relative 2-cell whose
internal degree is \(1+(r-1)=r\); and square/pentagon coherence is relative
degree 3 with a simplex-chain, not polynomial, internal grade.  This prevents
the exterior degree \(r\) from being mistaken for absolute cell dimension
\(r\).

Eight typed adapter rows now connect the poly complex, factorization,
secondary fold, Work2 topology, amplituhedron source, ETP, EML, and metric
geometry.  Each row records what is preserved and what residual is lost.
That atlas is a unification by composable maps, not by collapsing the
lineages into one ontology.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import higher_corank_lineage_synthesis as m; print(m.self_check())'

Frozen report digest:

    ddc127fe9e33a3f95ce84e84fa7beeb4d7f0966641ee22be7f22ed69d1a2d0e9

> **Freeze evidence, not ontology.**

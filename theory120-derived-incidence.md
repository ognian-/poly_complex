# Theory 120 -- canonical derived noncoordinate incidence

Status: native scoped theorem with hostile controls.
Date: 2026-09-11.

## Definition 120.9 -- augmented incidence residual

For an indexed ideal arrangement `(I_i)` in `A`, form the quotient diagram

\[
S\longmapsto A/\sum_{i\in S}I_i
\]

over nonempty subsets, with standard alternating quotient maps. Its strict
augmentation is

\[
A/(\cap_i I_i)\longrightarrow \operatorname{Tot}_{\check C}(A/I_\bullet).
\]

The `DerivedIncidenceResidual` is the mapping cone of this strict
augmentation in the dg category of complexes. Every differential and all
compositions are materialized in the finite panels.

## Proposition 120.10 -- three distinct lines

Let `A=Q plus V`, `V^2=0`, `dim V=2`, and use the three distinct lines
`(x),(y),(x+y)`. The alternating augmented complex has dimensions

```text
3 -> 6 -> 3 -> 1,
```

ranks `(3,2,1)`, and homology `(0,1,0,0)`. The residual is
one-dimensional.

## Proposition 120.11 -- four distinct lines

Adding `(x+2y)` gives dimensions

```text
3 -> 8 -> 6 -> 4 -> 1
```

and homology `(0,2,0,0,0)`. Thus the four distinct line residual is
two-dimensional; it is not obtained by repeatedly inserting an arbitrary
representative of the old class.

## Theorem 120.B -- uniform rank-two formula

For `n>=2` pairwise distinct lines `L_i` in the square-zero radical `V`, the
constant part is the augmented simplex complex and is acyclic. Every sum of
two lines equals `V`, so the nilpotent part is only

\[
V\longrightarrow\bigoplus_{i=1}^n V/L_i.
\]

The map has rank two. Consequently the only homology is in augmented degree
one and is canonically

\[
R(L_1,\ldots,L_n)
=\operatorname{coker}\left(V\to\bigoplus_iV/L_i\right),
\qquad \dim R=n-2.
\]

The formula is functorial under linear isomorphisms of `V` and relabelings,
with the usual orientation sign on subset coordinates.

## Proposition 120.12 -- repeated-line hostile control

For the repeated line panel `(x),(y),(x)`, the two-term cokernel still has dimension one, but it is
not the derived residual. The repeated pair has quotient `V/(x)` in degree
two; its differential kills the apparent cokernel. The full augmented
complex is acyclic. Pairwise distinctness is therefore load-bearing, and the
higher face cannot be pruned from arbitrary incidence.

## Proposition 120.13 -- truncation stability

The earlier arrangements

\[
\mathbb Q[x,y]/(x,y)^N,\qquad N=2,3,4,
\]

all have the same one-dimensional first residual. Its nondistributivity
generator is the class of `x` modulo `x(x,y)`, and reduction to `N=2` is
nonzero, hence an isomorphism on the residual. The square-zero theorem
explains the stable leading layer; it does not erase the higher nilpotent
algebras.

## Proposition 120.14 -- canonical cofiber

The strict mapping-cone construction is functorial for commuting maps of
quotient-incidence diagrams. In a dg or stable enhancement its cofiber is
canonical. For the square-zero distinct-line panel, projection to
`coker(V -> direct_sum V/L_i)` in degree one is a canonical quasi-isomorphism.
A warning is essential: cones are not functorial in a bare unenhanced
triangulated category.

## Proposition 120.15 -- no natural complement

Consider `0 -> Q e1 -> Q^2 -> Q e2bar -> 0`. Every line
`span(e2+c e1)` is a complement, while shears `e2 -> e2+a e1` preserve the
subobject and quotient and move these complements transitively. Therefore
there is no natural complement. The cofiber is canonical; a residual chain
representative is not.

## Proposition 120.16 -- finite-flat curved receiver

Tensoring the canonical triangle with a finite-flat curved object `K`,
`delta_K^2=W`, preserves the triangle and gives curvature `W`. In the
distinct-line panel the residual receiver is `K tensor R[-1]`, hence `n-2`
shifted copies of `K`. This extends the signed finite-flat totalizer without
claiming arbitrary nonflat descent.

## Theorem 120.C -- canonical noncoordinate correction

The correct basis-free replacement for the chosen correction vector of
Theory 119 is the derived receiver `Cone(augmentation)`. For pairwise
distinct lines in a two-dimensional square-zero radical, it is the uniform
`n-2` cokernel above and remains compatible with finite-flat curved tensor.
Repeated lines prove that the formula is not arbitrary-arrangement descent;
the complete incidence diagram, rather than its singleton truncation, is
the universal object.

> **Freeze evidence, not ontology.**

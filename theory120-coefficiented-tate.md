# Theory 120 -- the dual-number coefficient Tate edge

Status: native finite theorem with a source-bounded spectral comparison.
Date: 2026-09-11.

Let `A=F_2[e]/(e^2)` and let `C_2` transpose the two factors of
`M=A tensor_F2 A`.

## Proposition 120.1 -- coefficient-word action

In the basis `(1|1,1|e,e|1,e|e)`, transposition fixes the two diagonal
words and exchanges the mixed pair. Hence `ker(1+tau)` is three-dimensional,
spanned by

```text
1|1, 1|e+e|1, e|e.
```

The only nontrivial orbit contribution is the mixed orbit.

## Proposition 120.2 -- the Tate quotient

The norm image is the one-dimensional norm line spanned by
`1|e+e|1`. Therefore

\[
\widehat H^0(C_2;A\otimes A)
 =\ker(1+\tau)/\operatorname{im}(1+\tau)
\]

is two-dimensional with classes `[1|1]` and `[e|e]`.

## Proposition 120.3 -- pure-square edge

The map

\[
q:A^{(1)}\longrightarrow\widehat H^0(C_2;A\otimes A),
\qquad a\longmapsto[a\otimes a]
\]

is an additive isomorphism. The mixed term in `(a+b)|(a+b)` is a norm,
which is exactly the finite Tate mechanism. Calling the source the Frobenius
twist records the scalar law beyond the prime field.

## Proposition 120.4 -- naturality and presentation

The square is natural for both unital endomorphisms of the selected algebra,
`e->0` and `e->e`. Under the presentation `u=1+e`,
`A=F_2[u]/((u+1)^2)`, the new Tate basis maps to

```text
[1|1], [1|1]+[e|e].
```

It remains full rank. Thus the map is presentation-independent even though
its displayed coordinate basis changes.

## Proposition 120.5 -- symmetric and Tate shadows

The pure-square maps to `Sym^2(A)` and to Tate degree zero are parallel
natural shadows with common source `A^(1)`. Their receivers are not
identified: `Sym^2(A)` has dimension three, while the norm quotient has
dimension two. This prevents a silent cast from a symmetric polynomial law
to Tate data.

## Proposition 120.6 -- multiplication/Frobenius square

Algebra multiplication annihilates every norm in characteristic two and so
descends to the Tate quotient. The Frobenius square

```text
A^(1)  --q-->       TateH0Edge(A)
 | Frobenius                 | multiplication
 v                           v
A       ------identity---->  A
```

commutes: `multiplication(q(a))=a^2`.

## Proposition 120.7 -- the first loss

The class `[e|e]` is nonzero in Tate degree zero, but multiplication sends it
to `e^2=0`. Thus the coefficient Tate edge faithfully retains the nilpotent
direction while the ordinary algebra Frobenius forgets it. This is the first
explicit loss in the square, not a failure of the Tate edge.

## Proposition 120.8 -- spectral boundary

Nikolaus--Scholze construct the spectral Tate diagonal and explain that a
cyclic refinement needs stronger functoriality. The calculation above is the
degree-zero coefficient-word shadow. The spectral boundary has four missing
coherences; it does not construct:

1. the spectral enhancement of coefficient multiplication;
2. higher homotopy groups, Tate differentials, or extensions;
3. the circle action and cyclic-bar compatibility; or
4. cyclotomic Frobenius coherence.

In particular, identifying `A tensor_F2 A` with the full homotopy of the
sphere-relative smash would be false without additional work.

## Theorem 120.A -- edge-faithful coefficient relift

For the dual-number control, changing from the symmetric receiver to
degree-zero Tate cohomology produces a canonical, natural, edge-faithful
receiver for the pure square. Composing with multiplication recovers
Frobenius and has precisely the nilpotent line as kernel. This closes the
smallest coefficiented square requested by Theory 119 while remaining not
cyclotomic and not a construction of the full coefficiented spectral
relift.

> **Freeze evidence, not ontology.**

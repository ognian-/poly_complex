# Work 277 — Simplicial Discrete Forms and Cup Product

Status: complete.

Date: 2026-08-28.

## 1. Calculus structure is now explicit

On the ordered tetrahedron, degree-`p` forms are integral simplicial
`p`-cochains.  The coboundary is the alternating face sum and the product is
the Alexander--Whitney cup product

\[
(\alpha\smile\beta)(v_0,\ldots,v_{p+q})
=\alpha(v_0,\ldots,v_p)\beta(v_p,\ldots,v_{p+q}).
\]

The resulting ranks are `4,6,4,1`, now read as discrete functions, edge
1-forms, face 2-forms, and volume 3-forms.

## 2. Exact laws

Exhaustive basis checks on the tetrahedron verify:

\[
\delta^2=0,
\qquad
\delta(\alpha\smile\beta)
=\delta\alpha\smile\beta+(-1)^{|\alpha|}\alpha\smile\delta\beta,
\]

as well as associativity and the constant-one unit.  A dense nonbasis fixture
independently exercises the Leibniz law.  This is the first genuinely defined
cellular DGA in the lineage; it is not inferred from the existence of a
cochain complex.

## 3. Negative boundary

The product is not strictly graded-commutative on cochains: edge forms
supported on `01` and `12` give different ordered products on triangle `012`.
No Hodge star, metric codifferential, smooth de Rham equivalence, or
antiderivative is claimed.

```text
report identifier  Coh_poly/work277-simplicial-discrete-forms/v1
report digest      c7b044bb48cbee337f535a279c397923249110b4b6498fab639708a2b476ec5d
source sha256      d9d43cb61c9151240f603010253dd63ddb46a78de85557d48071e0dc076a05b5
```

> **Freeze evidence, not ontology.**

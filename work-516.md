# Work 516 — staged/direct nested relative quotient

Status: complete. Date: 2026-08-31.

## Quotient comparison

The source path groupoid is collapsed in two independently constructed ways:

\[
K\xrightarrow{q_f}K/f\xrightarrow{q_g}(K/f)/g
\qquad\text{and}\qquad
K\xrightarrow{q_{fg}}K/\{f,g\}.
\]

The first route has object counts `3 -> 2 -> 1`; the direct route has
`3 -> 1`.  The final typed carriers agree exactly after excluding only their
provenance labels.  More strongly,

\[
q_g(q_f(w))=q_{fg}(w)
\]

before free reduction for every face word, every expanded literal shell, and
the expanded Peiffer boundary.

## Relations and sections

At the middle stage,

\[
R=ba^{-1},\qquad
S=gxg^{-1}b^{-1},\qquad
D=gxg^{-1}a^{-1}.
\]

At the root,

\[
R=ba^{-1},\qquad S=xb^{-1},\qquad D=xa^{-1}.
\]

At source, middle, and root, \(D\) is the freely reduced product of the
appropriately whiskered \(S\) followed by \(R\).  Thus the composite shell is
not a decorative extra: it records the interchange between adjacent relation
transport and direct relation transport.

The root section is

\[
\begin{aligned}
a&\mapsto g^{-1}f^{-1}afg,&
b&\mapsto g^{-1}bg,\\
t&\mapsto t,&x&\mapsto x,&z&\mapsto z.
\end{aligned}
\]

For all seven faces, sectioning the quotient relator gives exactly the source
relator conjugated from its recorded base to the root by the unique forest
path.

## Coherence transport

All nine stage/direct checks on the three literal shells agree before
reduction.  The Peiffer test is stricter: reconstructing its fourth token
requires the acted whisker

\[
(\partial R)f
\]

at source, \(\partial R\) at the middle, and \(\partial R\) at the root.
Pushing the four source tokens stagewise or directly gives exactly the tokens
reconstructed after quotient.  Hence forest collapse commutes not only with
the boundary word, but with the action that defines the Peiffer law.

This is a typed interchange result for the fixture.  The general theorem is
deferred until the algebraic and twisted consequences are attacked.

~~~text
archive  evidence/nested-relative-quotient-v1.json
sha256   7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04
report   Coh_poly/work516-nested-relative-quotient/v1
digest   d06c12aa2d7caf341d9e7f8a182605619a7697046fd6946d4afb8ecfe257351f
~~~

> **Freeze evidence, not ontology.**

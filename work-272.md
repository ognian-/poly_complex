# Work 272 — Guarded Constraint Composition

Status: complete.

Date: 2026-08-28.

## 1. Executable relation cells

An inverse cell `x*u-1=0 [x!=0]` is glued to an addition cell
`v-u-z=0` by existentially identifying `u`.  Over `F5`, the two local
relations contain 4 and 25 tuples.  Their boundary composite contains exactly
20 tuples and equals the direct guarded relation

\[
v=x^{-1}+z,\qquad x\ne0.
\]

Adding a negation cell gives the same 20 boundary tuples under either
parenthesization.  Relational composition is therefore associative in this
bounded panel.

## 2. Sharing is semantic

If the inverse output and addition input are left as independent occurrences,
the raw relation contains 100 tuples.  Explicit identification cuts this to
20.  A wire or COPY incidence is therefore an equation on assignments, not
decorative graph syntax.

## 3. Domain-loss control

Eliminating `y` from `x*y-1=0` gives the zero elimination ideal in `Q[x]`.
Its algebraic closure is the whole line, although the actual projection is
`x!=0`; over `F5` it is `{1,2,3,4}`.  Constraint-complex semantics must retain
the constructible boundary relation or its localization guard.  An ideal of
the closure alone is insufficient.

```text
report identifier  Coh_poly/work272-guarded-constraint-composition/v1
report digest      ca91ab72299252121620c8ff664af7fdde7eed77190218cd8759ad50f0d78f81
source sha256      6d6bccb90fb1a07f7eaff9d40a593783ac2302b1b8c3460719ae2df1909aaf14
```

This is a bounded exact relation theorem, not a generic scheme-composition or
quantifier-elimination theorem.

> **Freeze evidence, not ontology.**

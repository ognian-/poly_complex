# Work 265 — Lazy Tetrahedral Coherence Family

Status: complete.

Date: 2026-08-28.

## 1. `K` remains virtual

Four stored schemas describe, for every symbolic index `i`,

```text
4 presentation vertices
6 correction edges
4 H faces
1 K volume.
```

At `N=10^12`, they denote

```text
15N = 15,000,000,000,000
```

virtual cells without materializing or iterating an ambient index.  One
universally quantified certificate retains every face equation, the
tetrahedral volume boundary, `H=-f`, and `K=-t`.

## 2. Closed observations

Finite unions of half-open intervals remain the observation language.  For
windows `[100,140)` and `[120,170)`, endpoint arithmetic gives:

```text
intersection = [120,140), size 20
union        = [100,170), size 70.
```

Nested restriction, compatible union, and coefficient-change/restriction
interchange are exact.  Every result retains:

- all six `Q` and four `H` formulas;
- the `K` formula and volume orientation;
- coefficient matrix;
- cellular/Stokes admission;
- Work-258/260 provenance.

Overlapping observations with conflicting volume orientation, coefficients,
or semantic admission are all rejected.  An explicit adapter could reopen a
conflict, but it cannot be silently glued as identical data.

## 3. Consequence

One dimension of additional coherence does not force expansion.  Higher cells
can remain schema-level interfaces and therefore remain available to later
schedule and extraction decisions.

```text
report identifier  Coh_poly/work265-lazy-tetrahedral-coherence-family/v1
report digest      2853f33d42a7097e12548d99f6a2c95a96ee664352247a4a8a97ee9fc7da964c
source sha256      a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236
```

> **Freeze evidence, not ontology.**

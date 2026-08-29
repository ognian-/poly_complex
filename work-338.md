# Work 338 — Symbolic Finite-Curve Families

Status: complete. Date: 2026-08-29.

Four families, each indexed by `i in [0,10^12)`, now carry affine genus,
branch, ramification, surface-presentation, and source-genus formulas. They are
hyperelliptic, double covers over growing genus, trigonal four-branch covers,
and unramified doubles. Finite monodromy templates witness connectedness; no
trillion-member instance set is created.

Every surface generator is then subdivided `10^12` times symbolically. The
ordinary edge/vertex pairs cancel in rank formulas, leaving exactly the
unsubdivided surface-Fox homology. The strongest new common equation is

```text
chi(X)
 = d*chi(Y)-deg(R)                         [Riemann--Hurwitz]
 = d*chi(Y minus B)+(d-1)*deg(B)           [constructible pushforward]
 = smooth conical mass + cone correction  [metric adapter].
```

Occurrence folds supply `deg(R)=deg(B)` in the simple tame schemas. Reverse
reindexing and three finite restrictions commute with all formula adapters.
Six residue-stratified families `t^12=s^(12i+r)` independently retain the
normalized `gcd`, component, residual-degree, monodromy-power, and defect laws.
All schemas stay constant-size; formula observations are not materialized
curve complexes.

```text
report  Coh_poly/work338-symbolic-finite-curve-families/v1
digest  796f7a49fef45eef5fb153a2daacae7cfa58c9b7187fa4467f75e0a57b8d91f1
source  ba1cdd3d94abb388bc82213206ab7080ed6f8cfa6f668082b1956e4cfeaaeed1
```

**Freeze evidence, not ontology.**

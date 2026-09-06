# Prospective marked-grove regularity census

Status: completed on the 48 recipes frozen in Work 1523. Date: 2026-09-06.

The deterministic constructor realizes every sealed graph family, seed,
edge budget, boundary size, and partition schema before applying any
matroid or regularity observer.  The result is deliberately mixed:

- 24 supports are matroid basis sets; and
- 24 supports have an explicit basis-exchange obstruction.

Every one of the 24 matroids is binary and contains neither \(F_7\) nor
\(F_7^*\) as a minor.  Hence all 24 are regular by the Work 1538 frontier.
This includes 20 train and four holdout matroids, of ranks three and four.
The Fano sieve was applied only after matroidality and binary
representability were established.

The negative outcomes matter.  A homogeneous fixed-partition grove
polynomial need not have matroidal support, so regularity is not even the
first observer on every object.  Each failure retains its first ordered
triple \((A,B,a)\) for which no exchange \(A-a+b\) with \(b\in B-A\)
survives.

Thus the prospective result strengthens, but does not close, the universal
frontier:

\[
 \boxed{24/24\text{ frozen matroidal supports are regular};\qquad
 F_7,F_7^*\text{ remain universally unresolved}.}
\]

> **Freeze evidence, not ontology.**

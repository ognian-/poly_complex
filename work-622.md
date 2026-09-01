# Work 622 — Reflective metric/lift r6

Status: complete. Date: 2026-09-01.

Reflective r6 can now express the metric campaign's proved routes:

\[
\text{Laurent chain}\to\text{finite cyclic chain}
\to\text{metric chain}\to\text{Hodge observer},
\]

\[
\text{finite chain}\to\text{determinantal minors}
\xrightarrow{\text{Cauchy--Binet}}\text{Hodge coefficients},
\]

and

\[
\text{three-skeleton}\to\Gamma(M_A)^d\text{-lift torsor}
\to\text{the same cellular chain}\to\text{the same Hodge observer}.
\]

Eleven constructors are externally discharged. They include cyclic base
change, unit metric declaration, Hodge realization, orthogonal deck reversal,
transported Gram metrics, determinantal extraction, Cauchy–Binet, support
forgetting, the CRT metric-gauge witness, Whitehead's lift fibre, and chain
blindness.

One constructor is deliberately different:

\[
\Gamma(M_A)^d\text{-lift torsor}
\dashrightarrow
\text{cup/Whitehead/Postnikov shadow}.
\]

It is `candidate-only`, has one open obligation, no certificate, and occurs
in no promotion. To discharge it externally one must construct a genuinely
lift-sensitive topological operation, prove invariance under compatible
self-equivalences, and exhibit a nonconstant \(X_A\) control.

The search space is a declared finite lift panel plus typed candidate
shadows. Search can make candidates visible. The homological sieve may reject
dimensionally impossible or chain-inconsistent proposals, but it is recorded
as constant on the lift torsor and therefore cannot certify lift sensitivity.

Twenty-seven hostile mutations are rejected. In particular r6 cannot:

- certify itself;
- call unit spectra module invariants;
- claim a chain observer sees spherical lifts;
- promote a raw torsor coordinate as a complete homotopy classifier;
- turn a bounded collision census into global completeness;
- identify all metric types.

The reflective mechanism is useful precisely because it can state the new
question without pretending to have answered it.

> **Freeze evidence, not ontology.**

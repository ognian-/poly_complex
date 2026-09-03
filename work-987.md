# Work 987 — the split ComparisonNerve is additive before it is condensed or solid

Status: complete. Date: 2026-09-03.

The category-independent matrix calculation is
[apoly/additive_solid_comparison_nerve.py](apoly/additive_solid_comparison_nerve.py),
with frozen evidence in
[evidence/additive-solid-ComparisonNerve-v1.json](evidence/additive-solid-ComparisonNerve-v1.json).

## Result

Let \(I\) be a finite nonempty label set and \(A\) an object of any additive
category. The split augmented ComparisonNerve

\[
C_n=A^{I^{n+1}}\longrightarrow A
\]

has an extra-degeneracy contraction obtained by prepending one fixed label.
All maps are finite biproduct matrices with entries \(0,\pm1\), so the proof
does not depend on elements of \(A\). Every endomorphism \(L:A\to A\) acts on
the coefficient factor and commutes with faces and contraction, which act on
the label factor.

This realizes the same split ComparisonNerve in abelian groups, condensed
abelian groups, solid groups, and their derived chain complexes. It also
applies conditionally in a completed-solid perfectoid coefficient category
once the actual object and morphism are supplied. Nine generic matrix panels
check the contraction and two naturality squares through degree four.

The result identifies the safe transport principle for the harmonic line: a
folded Green or Dirichlet operator can act throughout the ComparisonNerve
exactly when it is an admitted coefficient morphism. Denominator primes from
Work 986 are therefore a real integral/Witt gate. Nothing here turns split
labels into nonsplit Cech descent or hyperdescent; those are tested next.

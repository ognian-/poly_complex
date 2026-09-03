# Work 929 — EML comparison topology is observer-relative

Status: complete. Date: 2026-09-03.

The branch realization is
[apoly/eml_branch_comparison_realization.py](apoly/eml_branch_comparison_realization.py),
with evidence in
[evidence/eml-branch-comparison-realization-v1.json](evidence/eml-branch-comparison-realization-v1.json).

## Analytic identity

For the logarithm branch `Log_k(y)=Log_0(y)+2*pi*i*k`,

\[
\operatorname{EML}_k(x,y)
=\operatorname{EML}_0(x,y)-2\pi i k,
\qquad
e^{\operatorname{EML}_k(x,y)}=\frac{e^{e^x}}{y},
\]

on `y != 0`.  Forty-two valid complex panels verify both formulas and
the branch-independent Jacobian; fourteen zero-domain panels are rejected.

## Five comparison charts

The same underlying winding data produces different actual nerves.

- As branches of a covering/local system, deck translations connect every
  sampled branch.
- Under branch-sensitive scalar equality, five branch values remain five
  disconnected objects.
- After exponential readout, all branch values agree, but retaining winding
  histories leaves loop topology.
- A proof-irrelevant exponential quotient forgets those loops.
- Square-root monodromy retains the even-winding stabilizer; its finite
  `C4` probe has mod-two degree-one and degree-two homology.

Thus an observer can kill a numerical residual without killing the topology
of the comparison paths that explained it.  This is a direct EML instance
of the semantic residual distinction.

The EML source paper uses principal-branch complex evaluation.  The deck
groupoid is an additional covering-space semantics, and the `C4` model is a
finite quotient probe rather than the full integer deck group.

> **Freeze evidence, not ontology.**

# Positive singular boundary theorem

Status: proved for finite nonnegative networks and positive-semidefinite
symmetric forms over ordered fields. Date: 2026-09-05.

For the symmetric boundary/interior block

\[
L=\begin{pmatrix}D&B^T\\B&A\end{pmatrix},
\]

suppose \(L\) is positive semidefinite. If \(h\in\ker A\), then
\((0,h)^TL(0,h)=0\). A zero-norm vector of a positive-semidefinite form lies
in its kernel, hence

\[
B^Th=0.
\tag{1}
\]

Therefore

\[
M=B^T\ker A=0,
\qquad H=\ker A,
\tag{2}
\]

and the Lagrangian boundary behavior is the graph of a total symmetric
quotient response. Positivity forbids a boundary-visible singular mode; it
does not remove the invisible family of harmonic lifts.

For a finite graph with nonnegative conductances, \(\ker A\) consists exactly
of constants on connected components containing no boundary vertex. Thus

\[
\dim H=\#\{\text{floating connected components}\}.
\tag{3}
\]

Deleting those components leaves the same boundary relation. If \(c_B\) is
the number of connected components meeting the boundary, then the quotient
response has

\[
\operatorname{corank}\Lambda_B=c_B.
\tag{4}
\]

This theorem cleanly separates three phenomena:

- **positive floating gauge:** \(M=0,H>0\), total graph response;
- **signed coupled singularity:** \(M>0\), proper-domain multivalued relation;
- **chart/schedule singularity:** a chosen scalar pivot vanishes although the
  full block and final relation are regular.

Response-rank loss is a fourth, independent stratum: it may occur while the
interior block is invertible and \(M=H=0\).

The result does not attach probability or stability semantics to a signed
relation. It also does not choose a preferred generalized-inverse matrix; the
quotient response is the graph represented by the relation itself.

> **Freeze evidence, not ontology.**

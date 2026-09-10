# AdjUX to historical Work2: the realization obstruction

Status: exact relative theorem. Date: 2026-09-10.

## The two relative complexes

The comparison is made on the same fourteen frozen addresses
`UX-47,...,UX-568`.  Write their relative two-shells as
\(B=\bigoplus_i\mathbb Z\beta_i\cong\mathbb Z^{14}\).

The **AdjUX source** contains fourteen triangle fillers, one \(u_i\) over
each shell.
On the relative truncation,

\[
 C_3^{Adj}=\mathbb Z^{14}\xrightarrow{d_3^{Adj}=I_{14}}
 C_2^{Adj}=B.
\]

The **Frozen historical Work2 target** has the same independent shells, but
its admitted native registry supplies no corresponding rank-three cells:

\[
 C_3^W=0\xrightarrow{d_3^W=0}C_2^W=B,
 \qquad H_2(W,\partial W)\cong\mathbb Z^{14}.
\]

The already certified private-chord functionals \(q_i\) satisfy
\(q_i(\beta_j)=\delta_{ij}\); hence this is an integral, unimodular dual
basis, not a rank count over a field.

## Chain-map no-go

Suppose a boundary-preserving cellular realization retained every addressed
shell, so its degree-two component were \(f_2=I_B\).  The chain-map equation
would be

\[
 f_2d_3^{Adj}=d_3^Wf_3.
\]

Its left side is \(I_{14}\), while its right side is zero.  It would require
\(I_{14}=0\).  The defect has rank fourteen.  Therefore no such map exists.
This is stronger than failure to find a constructor: the demanded map is
incompatible with the frozen relative boundary operators.

## Relative Kan obstruction

Trying to extend the degree-two boundary assignment across the fourteen
AdjUX fillers produces a first Relative Kan obstruction

\[
 o(f_2)=f_2d_3^{Adj}\in
 \operatorname{Hom}(\mathbb Z^{14},H_2(W,\partial W;\mathbb Z)).
\]

In the addressed bases, \(o(f_2)=I_{14}\).  Every coordinate is detected by
its private chord \(q_i\), so none can be removed by a hidden integral
combination.  This statement is confined to the certified relative
truncation; it neither rules out a genuinely enlarged target nor asserts a
global obstruction in an unspecified tricategory.

> **Freeze evidence, not ontology.**

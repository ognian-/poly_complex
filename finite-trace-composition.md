# Finite-free trace composition has a strict value and a path comparison

Status: exact biquadratic tower theorem. Date: 2026-09-07.

Let

\[
 A\subset B=A[s]/(s^2-d)
 \subset C=B[t]/(t^2-e).
\]

In the basis `(1,s,t,st)`, an element is

\[
 x=a_0+a_1s+b_0t+b_1st.
\]

Direct matrix trace and iterated finite-free trace agree:

\[
 \operatorname{Tr}_{C/A}(x)
 =\operatorname{Tr}_{B/A}(\operatorname{Tr}_{C/B}(x))
 =4a_0.                                                   \tag{1835.1}
\]

Likewise, the unit followed by the composite trace is multiplication by
`4=2*2`.  This gives a native comparison cell between the direct degree-four
fold and two nested degree-two folds.

Value equality does not erase the two derivations.  The direct multiplication
matrix and the nested pair of trace maps are distinct proof paths with a
shared source.  Ordinary finite-free algebra supplies a canonical equality
between them.  By contrast, the paper's filtered transfer construction is
stated to compose only up to possibly noncanonical homotopy; this finite
strictification must not be exported without its presentation hypotheses.


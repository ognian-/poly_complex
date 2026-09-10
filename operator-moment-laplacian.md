# Operator Moment-Laplacian Theorem

Status: proved in finite dimensions. Date: 2026-09-10.

For an arrow (A:H_s\to H_t), differentiate the convention-fixed positive
gauge at zero. The target and source components of the old moment response are

\[
\begin{aligned}
L_A(h)_t&=\tfrac12\{h_t,AA^*\}-Ah_sA^*,\\
L_A(h)_s&=\tfrac12\{h_s,A^*A\}-A^*h_tA.             \tag{ML.1}
\end{aligned}
\]

With the trace inner product, cyclicity gives the exact energy identity: the
pairing is the sum of squared intertwining defects.

\[
 \sum_i\operatorname{tr}(h_iL_A(h)_i)
   =\lVert h_tA-Ah_s\rVert_{HS}^2.                  \tag{ML.2}
\]

After summing over arrows, (L\) is positive semidefinite. Zero energy in this
sum of squares means every arrow defect vanishes, and

\[
 \ker L=\{h=h^*:h_tA=Ah_s\text{ for every arrow }A\}. \tag{ML.3}
\]

Thus the kernel is exactly the self-adjoint infinitesimal stabilizer, not an
untyped numerical degeneracy. On a stable representation it consists of
central scalars; the trace-zero slice has a positive spectral gap.

For a word (p:H_s\to H_t), its shortcut residual

\[
 \delta_p=(-p^*p\text{ at }s,+pp^*\text{ at }t)
\]

is orthogonal to this kernel. Indeed (h_tp=ph_s) implies, by trace
cyclicity,

\[
 \operatorname{tr}(h_tpp^*)-
 \operatorname{tr}(h_sp^*p)=0.                     \tag{ML.4}
\]

Consequently (Lh_1=-\delta_p) always has a solution modulo stabilizers in
finite dimensions. The Moore--Penrose solution on the orthogonal slice is the
canonical first response. This is the precise linear reason operator flow is
not obstructed merely by noncommutation.

> **Freeze evidence, not ontology.**

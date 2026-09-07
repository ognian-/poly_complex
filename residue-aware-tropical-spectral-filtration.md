# Tropical spectrum must retain gap and projector residues

Status: exact valued (2\times2) comparison. Date: 2026-09-07.

Consider the formal family

\[
 S=\begin{pmatrix}1&ut^k\\vt^k&1\end{pmatrix},\qquad uv=1.                 \tag{RTS.1}
\]

Its characteristic polynomial is

\[
 \chi_S(\lambda)=(\lambda-1)^2-uvt^{2k}.                  \tag{RTS.2}
\]

For all displayed charts, both eigenvalues have valuation zero and the
leading trace and determinant residues are (2) and (1).  Those data do
not determine how close the eigenvalues are: the spectral gap has valuation
(k), equivalently the discriminant has valuation (2k).

Even gap order and characteristic polynomial do not determine a framed
projector.  The two Hermitian residue choices

\[
 (u,v)=(1,1),\qquad (u,v)=(i,-i)                           \tag{RTS.3}
\]

have the same (uv), eigenvalues, and gap, but their off-diagonal projector
residues are (1/2) and (i/2).  This is precisely the phase information
identified by Theory 89 and the numerator/denominator separation of Work
1752.

The correct filtration is therefore strict:

\[
 \text{support}
 <\text{coefficient residue}
 <\text{gap valuation/residue}
 <\text{framed projector residue}
 <\text{response jet}.                                    \tag{RTS.4}
\]

At collision, one stores the full leading spectral block rather than an
individual projector.  Away from collision, Work 1752's projector response
contains the squared gap in its denominator, so the gap valuation directly
controls response order.

Three exact symbolic charts verify that ordinary tropical eigenvalue data
identifies all cases, gap order separates the deeper collision, and
projector residue separates phase.  This is a residue-aware tropical
spectral filtration, not a piecewise-linear replacement for the analytic
flow.

> **Freeze evidence, not ontology.**

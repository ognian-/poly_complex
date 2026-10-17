# Theory430: an executed DGR section basis and a correction to the printed list

This is a candidate source-to-execution result. The frozen author PDF is
Semmel–van Straten, *An abelian surface with (1,6)-polarization*, Sections6–7,
printed pages2982 and2984. Both pages were also inspected visually to exclude
a text-extraction error. Use the printed undeformed Hamiltonians H,G and
six functions phi0,...,phi5 exactly as transcribed in
`dgr_sections_probe_v2.py`; phi0=1 and phi1=Q. Their Poisson bracket is zero.

The source proposes the 21 products phi_i phi_j (i<=j), together with q,P
and S=pP+3Q^3/2+3qQ^2/2-3q^2 Q, as a basis of the24-dimensional space
P(2D). Literal polynomial expansion gives the exact identity

    G*(Q-2q) -(2H/3)*Q*phi3 -phi2*phi5 +phi3*phi4/6 = 0.

On a fibre H=h,G=g with g!=0 this expresses q in the quadratic-product
span. In particular the displayed list is dependent. This is not an
approximate rank detection or a statement inferred from the paper's text.
The initial v1 implementation expected rank24 and failed its assertion.
The exploratory `dgr-sections-probe-failed-v1.json` retained forecast fields
from that failed driver and has no mathematical authority; its actual
measured ranks are superseded by the strictly asserted v2 output.

A replacement is

    W04 = -{H,phi4} = -Q^3*p/2 -q*Q^2*P/2 -P^3/27.

The source proves phi4 has Laurent pole order at most1 along the Hamiltonian
time parameter. Differentiation along that parameter raises pole order by
at most1, so W04 belongs to P(2D). This membership argument does not require
assuming in advance that the flow extends to a projective compactification.
The three replacements P,S,W04, together with the21 products, have exact
rank24 in the quotient Q[q,Q,p,P]/(H-h,G-g) for
(h,g)=(1,1),(1,2),(2,3),(0,1). The source discriminant g*(3h^2+2g) is
nonzero in each case. The printed list has rank23, and the21 products have
rank21, in every one of these four checks. Independence at one parameter
also supplies independence on a nonempty Zariski-open parameter locus;
the exact exceptional locus for this replacement has not been classified.

The first Hamiltonian Wronskian is W01=-P/3. Adding it to the21 products
raises the rank to22 on all four fibres. Thus the failure of the degree-one
product language is executed on actual fibres, and the enlarged section
carrier repairs that specific missing direction. This is directly useful
to the geometric compiler: it must retain additional sections rather than
mistake a multiplication-image deficit for nonexistence of a geometric
extension.

The abstract polarized identification with the chosen original CM3 carrier
uses the source's embedded surface theorem and the independently proved
Hermitian classification. This correction concerns the printed explicit
section list, not a claim to refute that abstract theorem. A literal DGR
coordinate/period/marking map to the original carrier, complete ideal
transcription, the full-parameter basis theorem, and any correspondence
with RDIC or the history machine remain separate pending questions.

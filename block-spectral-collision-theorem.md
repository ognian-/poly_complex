# At collision, the block survives and the eigenline does not

Consider the Hermitian family

\[
 H(x,y)=\begin{pmatrix}x&y\\y&-x\end{pmatrix},
 \qquad
 \chi_H(\lambda)=\lambda^2-(x^2+y^2).
\]

Away from the origin, put `r=sqrt(x^2+y^2)`.  The positive spectral
projector is

\[
 P_+(x,y)=\frac12\left(I+\frac{H(x,y)}r\right).
\]

It is constant along each radial ray, but different rays give different
limits at the origin.  The four coordinate directions already give four
distinct rank-one projectors.  Hence neither the repeated characteristic
root nor its multiplicity chooses a limiting eigenline.

At `(0,0)`, the intrinsic eigenspace is the entire two-dimensional collision
block and its spectral projector is canonically `I`.  This yields the exact
replacement rule

\[
 \text{simple eigenline projector}
 \rightsquigarrow
 \text{full block projector at collision},
\]

while retaining the approach direction as an optional framed residual.  The
formula also exhibits why response jets become singular: differentiating
`H/r` costs the inverse spectral gap.

Evidence: [exact directional certificate](evidence/block-spectral-collision-theorem-v1.json).

> **Freeze evidence, not ontology.**

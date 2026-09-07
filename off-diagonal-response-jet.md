# Off-diagonal response is the missing spectral derivative

Status: exact first-jet theorem away from eigenvalue collision. Date:
2026-09-07.

Put (S=P+Q), (D=P-Q), and work in an eigenbasis
(S=\operatorname{diag}(s_1,s_2)).  Since
(Theta=\arg(zI-S)=\operatorname{diag}(\tau_1,\tau_2)), Work 1747 gives for
(i\ne j)

\[
 \dot S_{ij}=(\theta_1-\theta_3)P_{ij},                    \tag{ORJ.1}
\]

\[
 \dot D_{ij}=(\theta_1+\theta_3-\tau_i-\tau_j)P_{ij}.      \tag{ORJ.2}
\]

The first eigenvalue derivatives see only the diagonal of (dot S), so
(ORJ.1) is invisible to a value-only spectral fold.  The spectral projectors
do see it.  For a simple eigenvalue,

\[
 (\dot\Pi_i)_{ij}=\frac{\dot S_{ij}}{s_i-s_j}
 =-\frac{(\theta_1-\theta_3)[P,Q]_{ij}}{(s_i-s_j)^2}.       \tag{ORJ.3}
\]

Here ([P,Q]=[P,S]).  Thus the Gram commutator that was unnecessary for mass
monotonicity becomes exactly the numerator of the off-diagonal projector
response.  This is a clean division of labour between invariants.

An exact rational laboratory decomposes

\[
 \operatorname{diag}(5,5/4)=
 \begin{pmatrix}1&1\\1&1\end{pmatrix}+
 \begin{pmatrix}4&-1\\-1&1/4\end{pmatrix}                 \tag{ORJ.4}
\]

into two rank-one positive matrices and verifies (ORJ.1--3) directly.

At (s_i=s_j), formula (ORJ.3) is not an infinite physical response; the
individual projector is no longer intrinsic.  The full collided spectral
block must be retained.  Therefore the response packet is stratified by
spectral multiplicity:

\[
 (\text{spectrum},\text{block projector},\dot S,
   \text{gap guard},\text{commutator residue}).             \tag{ORJ.5}
\]

This gives response jets, factorization, and object-per-dimension a shared
non-scalar calculation and identifies the datum that tropical spectral
support will later lose.

> **Freeze evidence, not ontology.**

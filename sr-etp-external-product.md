# Stable factorization lifts to SR joins and ETP coherence

Status: general disjoint-variable identities with a finite exact audit at Work
2058.

The stable Stanley product has a proof-relevant external-product carrier.  If
`Delta` and `Gamma` use disjoint addressed variables, then

\[
k[\Delta*\Gamma]\cong k[\Delta]\otimes_k k[\Gamma],\qquad
I_{\Delta*\Gamma}=I_\Delta+I_\Gamma.
\]

Consequently the minimal nonfaces are exactly the two factor lists and the
face enumerator multiplies.  A generator from each block produces the
oriented cross S-pair

\[
m_j e_i-m_i e_j,
\]

which is a native monomial ETP/Koszul 2-cell.  Every mixed triple supplies the
signed degree-three Koszul coherence between these cells.  Thus the stable
factorization is not only a scalar identity: it has incidence, proof, and
higher-coherence readings, with Koszul degree serving as a relative
object-per-dimension coordinate.

The audit forms 64 joins from eight bounded subword SR carriers and checks
their faces, minimal nonfaces, all cross 2-boundaries, and all mixed
3-boundaries directly.  It does **not** claim that these external joins are
the subword complexes of direct-sum permutations, nor does it transfer ring
multiplication from Hochster Betti data.

Evidence: [external-product certificate](evidence/SR-ETP-external-product-v1.json).

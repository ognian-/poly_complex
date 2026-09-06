# Moment metrics and admissibility in the Kähler comparison nerve

Status: developing. Date: 2026-09-06.

## 1. Rank-skipping frame changes carry a convex metric fibre

Let \(a=(a_1,\ldots,a_n)^T\) be parallel arrows and let \(b=Ta\), where
\(T:\mathbb C^n\hookrightarrow\mathbb C^m\) has full column rank. For a
Hermitian arrow metric \(W\), write

\[
 \mu_W(b)=\sum_{r,q}W_{rq}[b_r,b_q^*].
\tag{KMA.1}
\]

Direct expansion gives

\[
 \mu_W(Ta)=\mu_{T^*WT}(a).
\tag{KMA.2}
\]

Hence the complete metric-repair fibre over \(T\) is

\[
 \mathcal W_T=\{W=W^*>0:T^*WT=I_n\}.
\tag{KMA.3}
\]

### Theorem 5 (rank-skipping metric-repair theorem)

The fibre \(\mathcal W_T\) is nonempty exactly when \(T\) is injective. If
\(T^+=(T^*T)^{-1}T^*\) and \(P=TT^+\), then

\[
 W_0=(T^+)^*T^+,
 \qquad
 W_\lambda=W_0+\lambda(I-P),\quad\lambda>0,
\tag{KMA.4}
\]

satisfy \(T^*W_\lambda T=I\), and \(W_\lambda\) is positive definite.
Moreover \(\mathcal W_T\) is convex and therefore contractible. If \(m=n\),
it consists of the single metric \(T^{-*}T^{-1}\); for \(m>n\), transverse
metric choices remain as genuine fibre data.

*Proof.* Equation (KMA.2) is bilinearity. If \(Tx=0\), then
\(\langle T^*WT x,x\rangle=0\), so (KMA.3) implies injectivity. Conversely,
\(T^+T=I\), which proves the equality for (KMA.4). Its first summand is
positive on \(\operatorname{im}T\), its second on the orthogonal complement.
Convex combinations preserve positivity and the affine constraint. For
square \(T\), multiply the constraint by \(T^{-*}\) and \(T^{-1}\). \(\square\)

This strictly strengthens the finite Gram receipt of Work 902: it identifies
the entire repair moduli and explains the rank-skip. It also fixes the
boundary with the source conjecture. The paper's canonical construction uses
the identity arrow metric. Moving to \(W\in\mathcal W_T\) gives a
metric-decorated extension, not automatically the same unweighted source
presentation.

> **Freeze evidence, not ontology.**

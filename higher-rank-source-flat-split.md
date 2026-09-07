# The source/flat Peirce split survives first higher rank

Status: exact theorem on the simple ((1,2,1)) source fork. Date: 2026-09-07.

For rows (a,b:\mathbb C^2\to\mathbb C), embed the two arrows separately
in the total four-dimensional space and set

\[
 K_{\rm src}=\sum_{e=a,b}[R_e^*,R_e],\qquad
 K_{\rm flat}=[(R_a+R_b)^*,R_a+R_b].                       \tag{HRS.1}
\]

Direct block multiplication gives

\[
 K_{\rm src}=
 \operatorname{diag}\bigl(\|a\|^2,-(a^*a+b^*b),\|b\|^2\bigr),             \tag{HRS.2}
\]

and (K_{\rm flat}-K_{\rm src}) is supported only between the two endpoint
blocks, with entries

\[
 \langle a,b\rangle,\qquad\langle b,a\rangle.              \tag{HRS.3}
\]

Let (P_V(X)=\sum_ve_vXe_v) be pinching by the three vertex idempotents of
ranks (1,2,1).  Then for all (a,b),

\[
 \boxed{P_V(K_{\rm flat})=K_{\rm src},\qquad
 (1-P_V)K_{\rm flat}=R_{\rm cross}.}                       \tag{HRS.4}
\]

Thus Theory 89's lossless Peirce split genuinely extends beyond scalar
vertices on this simple-arrow carrier.

The paired laboratories expose a new distinction.  Gram commutativity
([a^*a,b^*b]=0) governs simultaneous eigenchannels.  Flat cross-residual
vanishing is governed by row orthogonality (langle a,b\rangle=0).  Parallel
rows commute as Grams but have a nonzero rank-two flat residual.  Hence these
two plausible notions of “no interaction” are not interchangeable.

The executable proof checks all (4\times4) entries on orthogonal, overlap,
and parallel charts, including pinching, traces, and ranks.  Equation (HRS.4)
is algebraic in arbitrary row coordinates; the panels guard its three
qualitatively different strata.

> **Freeze evidence, not ontology.**

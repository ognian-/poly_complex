# Cross-ratio and nodal branching

Status: active notebook. Date: 2026-09-07.

## 1. The three boundary charts form a tropical tripod

For the ordered cross-ratio convention fixed in Work 1614, set

\[
 q_0=\chi,\qquad q_1=1-\chi,\qquad q_\infty=\chi^{-1}.
\tag{CRN.1}
\]

These vanish at the three boundary points \(0,1,\infty\) of
\(\overline M_{0,4}\cong\mathbb P^1\). On pairwise overlaps,

\[
 q_1=1-q_0,
 \qquad q_\infty=q_0^{-1},
 \qquad q_\infty=(1-q_1)^{-1}.
\tag{CRN.2}
\]

### Proposition 1 (ordered chart and tropical skeleton)

The permutation action on an ordered quadruple generates exactly the six
rational transforms

\[
 \chi,\quad1-\chi,\quad\chi^{-1},\quad(1-\chi)^{-1},
 \quad\frac{\chi}{\chi-1},\quad\frac{\chi-1}{\chi}.
\tag{CRN.3}
\]

Over a non-Archimedean field, near boundary \(i\) the length
\(\ell_i=v(q_i)>0\), while the other boundary parameters are units or have
the reciprocal pole dictated by (CRN.2). Gluing the three half-rays at their
common length-zero point gives the tropical \(M_{0,4}\) tripod. Its ray label
retains which ordered two-two partition degenerates; forgetting the ordering
quotients those labels.

Proof. The transpositions act by \(s(\chi)=1-\chi\) and
\(t(\chi)=1/\chi\). Closing under \(s,t\) gives (CRN.3). The
non-Archimedean ultrametric rule applied to (CRN.2) gives exactly one positive
boundary length in each punctured formal neighborhood. \(\square\)

This refines the earlier projective invariant from a six-value residual to a
three-chart stratified carrier. It still supplies no normal-to-Ext
identification.

> **Freeze evidence, not ontology.**

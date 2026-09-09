# Occurrence Relift Second-Jet Decomposition Theorem

Status: proved for finite real occurrence folds and arbitrary smooth label
maps on their domains. Date: 2026-09-10.

Let \(q:\mathbb R^n\to\mathbb R^b\) sum coordinates over blocks of sizes
\(m_1,\ldots,m_b\). Put

\[
 H=\operatorname{diag}(m_1^{-1},\ldots,m_b^{-1}),\qquad
 s=q^TH,\qquad P=sq,\qquad K=I-P.
\tag{ORJ.1}
\]

Then \(qs=I\), \(P\) is the orthogonal projector onto the fibre-constant
subspace, and \(K\) is the projector onto \(\ker q\). The map \(s\) is
simultaneously the unique within-block permutation-equivariant relift and the
metric adjoint of \(q\).

For a smooth label map \(f:\mathbb R^b\to\mathbb R^b\), define its occurrence
realization

\[
 \widehat f=s\circ f\circ q.
\tag{ORJ.2}
\]

At a point, write \(A=Df\), \(F_w=D(Df)[w]\), and use \(H\) on label space
and the Euclidean metric on occurrence space. The first and second jets are

\[
 D\widehat f=sAq,\qquad
 D^2\widehat f[u,v]=sD^2f[qu,qv].
\tag{ORJ.3}
\]

Define

\[
 R_f=A^THA-H,\qquad
 S_f[w]=F_w^THA+A^THF_w.
\tag{ORJ.4}
\]

### Theorem

\[
 \boxed{R_{\widehat f}=q^TR_fq-K,}
\tag{ORJ.5}
\]

\[
 \boxed{S_{\widehat f}[u]=q^TS_f[qu]q.}
\tag{ORJ.6}
\]

*Proof.* Since \(s^Ts=H\),

\[
 (sAq)^T(sAq)-I
 =q^TA^THAq-I
 =q^T(A^THA-H)q+(q^THq-I),
\]

and \(q^THq=P\), proving (ORJ.5). Differentiating the constant term
\(-K\), or expanding with \(D(D\widehat f)[u]=sF_{qu}q\), gives (ORJ.6).
The chain rule gives (ORJ.3). \(\square\)

The formula separates two losses which were previously easy to conflate:

- \(-K\) is static metric debt caused by the occurrence quotient itself;
- \(q^TR_fq\) is the nonlinear label-map debt pulled back to occurrences.

Moreover,

\[
 \operatorname{rank}K=n-b.
\tag{ORJ.7}
\]

This is exactly the degree-zero coefficient of the graded occurrence-loss
polynomial from Work 2545 and the lost Fitting valuation at thickness one.
Thus the algebraic multiplicity residual, ETP occurrence kernel, relift
choice, and fixed metric loss are four observers of one fibre.

The EML macro \(E(t,E(t,1))=e^t-t\) supplies a sharp control. At \(t=0\),
\(A=0\) but \(D^2f=1\). Equation (ORJ.5) gives the full static occurrence
debt \(-I\), while (ORJ.3) retains the nonzero Hessian on the quotient.
Stationary first order therefore does not erase second-order computation.

All 127 ordered partitions through \(n=7\) pass exact rational projector,
metric, response, and rank checks. The proof is uniform; enumeration is the
hostile audit. Block sizes must be invertible in the coefficient theory, and
an EML specialization retains its ordinary domain and branch guards.

> **Freeze evidence, not ontology.**

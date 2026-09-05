# Pivot-free Lagrangian behavior theorem

Status: proved over fields. Date: 2026-09-05.

Let \(U\) be an \(n\)-dimensional boundary space, \(X\) an
\(m\)-dimensional interior space, and let

\[
L=\begin{pmatrix}D&B^T\\B&A\end{pmatrix}
\]

be symmetric. Define

\[
\mathcal R(L)=
\{(u,j)\in U\oplus U^*:\exists x\in X,
Ax+Bu=0,\ j=Du+B^Tx\}.
\tag{1}
\]

The ambient space has symplectic form

\[
\omega((u,j),(v,k))=u^Tk-j^Tv.
\]

## Theorem

For every field and every symmetric \(L\), \(\mathcal R(L)\) is
Lagrangian. Put

\[
K=\ker A,\qquad M=B^TK,\qquad
H=K\cap\ker B^T.
\tag{2}
\]

Then

\[
\begin{aligned}
\operatorname{Dom}\mathcal R&=M^\perp,\\
\mathcal R(0)&=M,\\
\ker(\text{witness}\to\mathcal R)&=H,\\
\operatorname{corank}A&=\dim M+\dim H.
\end{aligned}
\tag{3}
\]

Consequently the relation is the graph of a total symmetric map precisely
when

\[
M=0
\iff \ker A\subseteq\ker B^T
\iff \operatorname{im}B\subseteq\operatorname{im}A.
\tag{4}
\]

On the invertible \(A\)-chart that map is

\[
D-B^TA^{-1}B.
\tag{5}
\]

## Proof

If \((u,j)\) and \((v,k)\) have witnesses \(x,y\), symmetry gives

\[
\begin{aligned}
u^Tk-j^Tv
&=u^TB^Ty+x^TBv\\
&=(Bu)^Ty+x^TBv\\
&=-(Ax)^Ty-x^TAy=0.
\end{aligned}
\]

Thus \(\mathcal R\) is isotropic. The witness space is the kernel of
\([B\ A]:U\oplus X\to X^*\). Since the transpose kernel of this constraint
is exactly \(H\),

\[
\operatorname{rank}[B\ A]=m-\dim H
\]

and the witness space has dimension \(n+\dim H\). A witness maps to the zero
boundary pair exactly when \(u=0\), \(Ax=0\), and \(B^Tx=0\), hence exactly
when \(x\in H\). Therefore \(\dim\mathcal R=n\), so the isotropic relation is
Lagrangian.

A potential \(u\) is admitted precisely when \(-Bu\in\operatorname{im}A\).
Because \(A\) is symmetric,

\[
\operatorname{im}A=(\ker A)^\perp,
\]

which makes this condition \(u\perp B^TK=M\). At \(u=0\), varying a
solution in \(K\) varies current by exactly \(M\). Rank--nullity for
\(B^T|_K\) proves the last equation of (3). Equation (4) follows from the
same orthogonal-complement identity. Equation (5) is ordinary substitution.

## Partial quadratic form

The relation equivalently carries a symmetric bilinear form only on its
potential domain. For \(u,v\in M^\perp\), choose any witness \(x_u\) with
\(Ax_u=-Bu\) and set

\[
\beta(u,v)=v^T(Du+B^Tx_u).
\tag{6}
\]

Changing \(x_u\) adds an element of \(M\) to the current, which annihilates
\(v\); hence \(\beta\) is well-defined. The isotropy calculation makes it
symmetric. Finally

\[
\mathcal R={(u,j):u\in M^\perp, j|_{M^\perp}=\beta(u,-)\}.
\tag{7}
\]

Thus a singular response is a partial quadratic form with a covector
extension fibre—not a deficient matrix.

## Pseudoinverse boundary

For the signed two-star,

\[
A=0,\quad B=(-1,1),\quad D=\operatorname{diag}(1,-1),
\]

the actual relation is

\[
u_0=u_1,\qquad j_0+j_1=0,
\]

with arbitrary current magnitude. Substituting the Moore--Penrose inverse
\(A^+=0\) instead returns the total graph \(j=Du\), which is a different
subspace. A generalized inverse represents the relation only on the guarded
face \(M=0\).

Over a general commutative ring, dimension and orthogonal-complement
arguments must be replaced by projectivity, constant-rank, and unimodularity
conditions. No unguarded ring-level Lagrangian theorem is asserted here.

> **Freeze evidence, not ontology.**

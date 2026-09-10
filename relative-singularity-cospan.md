# The relative-singularity cospan of the flat wall

Status: source-guarded theorem on the frozen affine family. Date: 2026-09-10.

Put

\[
 A=\mathbb Q[t,x,y],\quad
 (f_1,f_2,f_3)=(x^2,xy-t y^2,y^3),\quad B=A/(f_1,f_2,f_3).
\]

## 1. A total-space resolution

The two columns of

\[
 H=\begin{pmatrix}
 0&-y\\
 y^2&x+t y\\
 t y-x&t^2
 \end{pmatrix}
\]

have cross product \((f_1,f_2,f_3)\).  Since
\(\sqrt I=(x,y)\) has height two, Hilbert--Burch gives the exact complex

\[
 0\longrightarrow A^2\xrightarrow{H}A^3
 \xrightarrow{(f_1\ f_2\ f_3)}A\longrightarrow B\longrightarrow0. \tag{114.1}
\]

Thus \(B\) is perfect of projective dimension two over the regular ring
\(A\).  Independently, the monic basis \((1,x,y,y^2)\) makes \(B\) free
over \(\mathbb Q[t]\).  In particular, multiplication by \(t\) on \(B\)
is injective.

Specializing (114.1) at \(t=0\) is exact because
\(\operatorname{Tor}^{\mathbb Q[t]}_1(B,\mathbb Q)=0\); localizing it at
the generic point is exact by flatness.  Hence \(B_0\) and \(B_\eta\) are
also perfect over their regular ambient polynomial rings.

## 2. Two legal pullbacks, not one specialization arrow

Let

\[
 A_0=\mathbb Q[x,y],\quad B_0=B/(t),\qquad
 A_\eta=\mathbb Q(t)[x,y],\quad B_\eta=B\otimes_{\mathbb Q[t]}\mathbb Q(t).
\]

The special square is derived Cartesian because the two-term resolution of
\(A_0=A/(t)\) tensors with \(B\) to the injective map
\(B\xrightarrow tB\).  The generic square is derived Cartesian because
localization is flat.  Efimov--Positselski pullback therefore gives

\[
 \mathcal D_{sg}(B/A)\longrightarrow\mathcal D_{sg}(B_0/A_0),
 \qquad
 \mathcal D_{sg}(B/A)\longrightarrow\mathcal D_{sg}(B_\eta/A_\eta). \tag{114.2}
\]

All three ambient rings are regular, so these relative categories agree
with the corresponding absolute singularity categories.  Equation (114.2)
is consequently the cospan

\[
 \boxed{\mathcal D_{sg}(B_0)\ \longleftarrow\mathcal D_{sg}(B)
 \longrightarrow\mathcal D_{sg}(B_\eta).} \tag{114.3}
\]

Both arrows are derived pullback on coherent objects.  There is no ring map
\(\mathbb Q(t)\to\mathbb Q\) extending \(t\mapsto0\), since the equation
\(tt^{-1}=1\) would specialize to zero.  Hence this construction supplies
no generic-to-special functor.

## 3. One global marked object

Take

\[
 M=B/(x,y)\cong\mathbb Q[t].
\]

The regularity of \(t\) on \(M\) gives

\[
 M\otimes_B^{\mathbf L}B_0\simeq\mathbb Q,qquad
 M\otimes_B^{\mathbf L}B_\eta\simeq\mathbb Q(t).       \tag{114.4}
\]

These are not separately chosen residue objects: they are the two images of
one coherent module.  Their minimal Betti rows are

\[
 \beta_n(B_\eta)=n+1,\qquad \beta_n(B_0)=2^n.          \tag{114.5}
\]

Both are infinite, so the two fibre objects and therefore \(M\) itself are
nonperfect.  They survive nontrivially in (114.3).  No equivalence or
conservativity claim follows: the cospan is a comparison interface carrying
one marked object's two responses.

## Theorem 114.A

The flat wall admits a source-native relative-singularity cospan with a
single global marked object.  Its legs are legal derived pullbacks and its
linear-versus-exponential Tor responses distinguish the two endpoints.  The
apex, two legs, and absence of a generic-to-special map are all essential
parts of the theorem.

> **Freeze evidence, not ontology.**

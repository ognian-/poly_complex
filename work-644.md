# Work 644 — Integral ETP, Bocksteins, and the UCT bridge

ETP proof fillers now have an integral coefficient theory.  For a free
integer proof complex

\[
C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1,
\qquad d_2d_3=0,
\]

and coefficients \(\mathbb Z/N\), the complete bounded panel verifies

\[
0\longrightarrow
H_2(C;\mathbb Z)\otimes\mathbb Z/N
\longrightarrow
H_2(C;\mathbb Z/N)
\xrightarrow{\beta_N}
H_1(C;\mathbb Z)[N]
\longrightarrow0.
\]

The connecting map is constructed on chains:

\[
\boxed{
\beta_N([z])=left[\frac{d\widetilde z}{N}\right].}
\]

Every lift-independence, boundary-independence, image, and kernel equality is
checked directly.  This is the first integral object-per-dimension bridge in
the ETP line: a finite-coefficient filler may come either from an integral
\(H_2\) class or from torsion one dimension lower, and the Bockstein tells
which.

The smallest clean separator is

\[
d_2=(2\;0),\qquad d_3=(0\;1)^{\mathsf T}.
\]

Here

\[
H_2(C;\mathbb Z)=0,qquad
H_1(C;\mathbb Z)=\mathbb Z/2,qquad
H_2(C;\mathbb F_2)=\mathbb F_2,
\]

and \(\beta_2\) is an isomorphism.  The mod-two proof filler is therefore a
genuinely torsion-born class, invisible to integral \(H_2\).

The complementary control

\[
d_2=0,\qquad d_3=(2\;0)^{\mathsf T}
\]

has a four-element mod-two \(H_2\) entirely in the tensor image and zero
Bockstein.  Equal finite-coefficient ambiguity therefore does not determine
its derived source.

For cyclic groups the panel also checks

\[
|\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z/g,\mathbb Z/N)|
=\gcd(g,N)
=|\operatorname{Tor}^{\mathbb Z}_1(\mathbb Z/g,\mathbb Z/N)|.
\]

This is a real Ext-adjacent connection to the \(X_A\) line, but not an
identification: \(Q_A^{\mathrm{pinch}}\) is an Ext group over a group ring,
with different variance and source module.

The Bockstein construction follows the connecting-map mechanism recorded by
the [Stacks Project](https://stacks.math.columbia.edu/tag/0F7N); the archive
computes the present finite free-chain case independently.

The executable certificate is
[`apoly/integral_ETP_bockstein.py`](apoly/integral_ETP_bockstein.py), with
evidence in
[`evidence/integral-ETP-bockstein-v1.json`](evidence/integral-ETP-bockstein-v1.json).

> **Freeze evidence, not ontology.**

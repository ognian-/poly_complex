# Work 639 — The secondary-fibre and descent theorem

The campaign now supports one scoped theorem with twenty parts.  Its central
form is:

\[
\boxed{
\text{fine object}
\xrightarrow{F}
\text{coarse object},qquad
\text{secondary data}
=
\frac{\text{computed fibre of }F}{\text{certified symmetry}}.}
\tag{SFD}
\]

This is a typed construction.  A kernel torsor, an (H_2)-torsor, an
(\operatorname{Ext}^1)-torsor, a logarithm cover, and an orthogonal
homogeneous space instantiate the same reasoning pattern without becoming the
same object.

## General fibre calculus

For a surjective homomorphism (f:E\to B), every nonempty fibre is a
(\ker f)-torsor.  An observer (O:E\to S) is constant on all fibres if and
only if it factors uniquely through (B).

If a group (G) acts equivariantly, the coarse fibre over ([b]) is

\[
 f^{-1}(b)/G_b,
\]

and the action groupoid retains the stabilizer that the ordinary orbit set
forgets.  Composable surjections (E\to B\to C) give

\[
0\longrightarrow\ker f
\longrightarrow\ker(gf)
\longrightarrow\ker g
\longrightarrow0.
\]

For an affine action on an abelian (K)-torsor, the translation part defines

\[
[c]\in H^1(G;K),
\]

whose vanishing is exactly the existence of a (G)-fixed origin.

On a finite abelian torsor, character coefficients are origin-covariant
lines.  All nontrivial sectors vanish exactly when the supplied weight is
constant, and (H)-invariance is Fourier support in (H^\perp).  Fibrewise
pushforward satisfies

\[
q_!q^*=|K|,qquad(rq)_!=r_!q_!,
\]

while cyclic convolution diagonalizes in those same sectors.

## The realized (X_A) secondary quotient

With fixed Hurewicz data, attaching splittings form

\[
\operatorname{Hom}_R(H_3,\Gamma(M_A))
\]

torsors.  Compatible basis and module symmetries act affinely, with linear
part

\[
\lambda\longmapsto\Gamma(P)\lambda V^{-1}.
\]

The two signs are genuinely different:

\[
\Gamma(-\operatorname{id}_{M_A})=\operatorname{id},
\qquad
V=-I\;\Longrightarrow\;\lambda\mapsto-\lambda.
\]

Certified chain-identity pinches of the (3)-cells absorb
\(operatorname{im}S_A^*\), leaving

\[
\boxed{
Q_A^{\mathrm{pinch}}
=\operatorname{coker}S_A^*
\cong\operatorname{Ext}^1_R(B_2,\Gamma(M_A)).}
\]

In rank one,

\[
Q_{N,a}^{\mathrm{pinch}}
\cong\mathbb Z/(N\gcd(N,a)),
\]

with trivial deck action; for unit (a), it is (\mathbb Z/N).  Vanishing of
a relative class constructs an equivalence by pinches.  Nonvanishing is not
yet an absolute homotopy distinction because other self-equivalences may
remain.

The two Hopf laboratories give the sharp incidence control.  On (S^2), no
(3)-cell can absorb (\eta), and the cup square changes.  On
(S^2\vee S^3), pinching the (S^3)-cell absorbs every (k\eta).  The Ext
quotient measures exactly this extendability through the available cells.

## ETP, EML, and object-per-dimension

For ETP, fillers of a fixed proof boundary form a (\ker d_2)-torsor and,
after higher proof cells,

\[
\ker d_2/\operatorname{im}d_3=H_2.
\]

Together with (X_A) and EML jets, this produces the exact derived triad:

\[
\begin{array}{c|c}
X_A & H^1[\operatorname{Hom}(C_3,K)\to\operatorname{Hom}(H_3,K)]\\
ETP & H_2[C_3\to C_2\to C_1]\\
EML\text{ jets} & H_1[P_{\le4}\to J^r].
\end{array}
\]

Object-per-dimension is doing real work here: placement and variance decide
whether the residual is a kernel, quotient, homology, or Ext obstruction.

For EML itself, logarithm branches form a (\mathbb Z)-torsor translated by
winding.  The value changes with the branch, while

\[
dE=e^x,dx-\frac{dy}{y}
\]

and its Jacobian Gram do not.  Finite polynomial jet fibres have order
(p^{4-r}) in the frozen degree-four panels and form an exact truncation
tower.  These two fibres are independent.  The nested tree gives a genuine
descent:

\[
E(E(x,y;k),1)=\frac{\exp(e^x)}{y},\qquad y\ne0,
\]

so the outer exponential kills the entire internal branch torsor.

## Metric geometry, factorization, and inertia

For real matrices,

\[
DD^{\mathsf T}=EE^{\mathsf T}
\quad\Longleftrightarrow\quad
E=DQ\quad(Q\in O(n)).
\]

Thus Gram data are complete for row lengths, angles, and Euclidean volumes.
Integral points split under

\[
O(n,\mathbb Z)=\{\text{signed permutations}\}.
\]

Determinantal divisors can distinguish those arithmetic components, but an
explicit same-Gram, same-divisor pair proves that Fitting data do not classify
them.  The frozen norm-nine pair also has stabilizer orders (8) and (2).
This links arithmetic Gram strata to CRT branch strata: in both cases the
change in fibre degree is an inertia jump in an action groupoid.

## What the theorem does and does not unify

The exact commonality is now substantial:

\[
\boxed{
\text{loss map}
+\text{ fibre calculus}
+\text{ symmetry groupoid}
+\text{ descended observer}.}
\]

It connects (X_A)/poly-topology, ETP, EML, metric/factorization, and
CRT/fold.  It does not assert a universal secondary group, a full (X_A)
classification, a natural nonconstant path-integral weight, or an algebraic
ramification divisor.  Twenty forbidden extensions retain exact triggers for
reopening those questions.

The machine-readable theorem and boundary are in
[`apoly/secondary_fibre_descent_theorem.py`](apoly/secondary_fibre_descent_theorem.py)
and
[`evidence/secondary-fibre-descent-theorem-v1.json`](evidence/secondary-fibre-descent-theorem-v1.json).

> **Freeze evidence, not ontology.**


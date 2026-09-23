# Cyclotomic period frame and Chow Gram: an exact comparison target

Retain Theory 242's local germ
\(f=x^2+y_1^8+y_2^8+y_3^8+y_4^8=t\), its selected
\(49\) monomials \(p_{ab}=y_1^a y_2^{6-a}y_3^b y_4^{6-b}\), and the
\(64\) addressed difference-ray cycles \(\delta_{mn}\). Set
\(k=a+1,\ell=b+1\in\{1,\ldots,7\}\),
\(\zeta=e^{2\pi i/8}\). The finite-fibre Gelfand–Leray period at
\(t=1\), with the same orientation convention as Theory 242, is
\[
J_{mn}(p_{ab};1)=
\frac{\Gamma(1/2)}{8^4\Gamma(5/2)}
\prod_{r\in\{k,\ell\}}
 (1-\zeta^r)(1-\zeta^{-r})
 \Gamma(r/8)\Gamma(1-r/8)
 \zeta^{mk+n\ell}.
\]
Euler's reflection formula and
\((1-\zeta^r)(1-\zeta^{-r})=4\sin^2(\pi r/8)\) reduce *each*
paired factor to \(4\pi\sin(\pi r/8)\). As
\(\Gamma(1/2)/\Gamma(5/2)=4/3\), the exact result is
\[
\boxed{J_{mn}(p_{ab};t)=
 \frac{\pi^2}{192}\sin\frac{\pi k}{8}
 \sin\frac{\pi\ell}{8}\,\zeta^{mk+n\ell}t^{3/2}.}\tag{1}
\]
Thus all selected local periods, after one common \(\pi^2\) scale,
are in \(\mathbb Q(\zeta_{16})\). Dividing by the conventional
\((2\pi i)^2=-4\pi^2\) Tate factor gives algebraic cyclotomic
coordinates \(-\sin(\pi k/8)\sin(\pi\ell/8)\zeta^{mk+n\ell}/768\).
The branch of \(t^{3/2}\), orientation of every ray, and this common
scale must be retained. Cyclotomic coordinates are **not** a rational
cycle-class comparison by themselves.

Let \(F_{(m,n),(k,\ell)}=\zeta^{mk+n\ell}\) on nontrivial
\(k,\ell\in\{1,\ldots,7\}\), and let
\(A_{k\ell}=(\pi^2/192)\sin(\pi k/8)\sin(\pi\ell/8)\).
The period matrix is \(J=F\operatorname{diag}(A)\). All \(A_{k\ell}\)
are nonzero, so the amplitude-normalized response \(F=J A^{-1}\)
has the exact row Gram
\[
FF^*=64(P\otimes P),\qquad
P=I_8-\tfrac18\mathbf1\mathbf1^T.
\]
Theory 240's exceptional differences \(D_{mn}\) have intersection
Gram \(G_D=128(P\otimes P)\). Consequently
\[
\boxed{G_D=2FF^*.}\tag{2}
\]
This equality is exact as a **Hermitian frame identity** over the selected
complex character coordinates:
it reproduces the raw intersections \(98,-14,2\), the \(15\)
relations, rank \(49\), and frame eigenvalue \(128\). It explains why
the same \(64\)-address pattern can encode a rank-zero phase average,
a rank-49 analytic response, and a rank-49 Chow Casimir. The sign fold
negates \(J\) but leaves its quadratic row Gram invariant.

There is a more geometric interpretation of the *un-normalized* period
metric. Let \(L_{C_8}\) be the cycle-graph Laplacian on the eight phase
labels, with eigenvalues
\(\lambda_k=2-\zeta^k-\zeta^{-k}=4\sin^2(\pi k/8)\).
Equation (1) says
\(J=(\pi^2/768)F\operatorname{diag}(\sqrt{\lambda_k\lambda_\ell})\)
at \(t=1\). Fourier diagonalization therefore gives
\[
\boxed{JJ^*=\frac{\pi^4}{9216}
 (L_{C_8}\otimes L_{C_8}).}\tag{3}
\]
The Chow Gram is the *support projection* of this tensor Laplacian,
scaled by \(128\); the raw period Gram retains its unequal positive
eigenvalues. The Moore–Penrose Green operator \(L_{C_8}^{+}\), which is
a rational matrix, satisfies \(L_{C_8}L_{C_8}^{+}=P\). Thus its
positive square root whitens the raw period Gram to the Chow frame
shape. This connects the fold, spectral, metric and algebraic sides
without claiming that the geometric cycle-class map is the whitening
operator. The Green matrix is rational, but its positive square root need
not be rational. The missing native comparison can now be tested against
a specific Laplacian correction rather than a mere rank match.

There are decisive hostile distinctions. The period Grams (FF^*,JJ^*)
conjugate one factor; the Chow intersection Gram is a rational **bilinear**
form. Without conjugation (FF^T) has a reversal permutation on the
49-dimensional character space, of signature ((25,24)), not the positive
Chow Gram. Thus (2) is not a polarization isometry. Also the geometric
root labels in the exceptional surfaces satisfy (u^8+v^8=0) and use
(e^{\pi i/8}\zeta^m), while the ray phases use (zeta^m). A
half-step phase calibration would change columns by unit phases and leave
both Hermitian Grams unchanged; Gram matching cannot test that calibration.
Reversing a ray or the Gelfand--Leray wedge convention likewise changes
signs that a quadratic Gram can hide.

Equation (2) is a **frame identity**, not a geometric identification of
\(\delta_{mn}\) with \(D_{mn}\). The local thimbles are real
middle-dimensional cycles in a Milnor fibre; the exceptional differences
are algebraic surfaces on the central semistable component. A native
comparison must pass through the same-family Gauss–Manin/nearby and
cycle-class functors, with rational/integral structure, Tate twist,
orientation, proper pushforward and 2-primary saturation controlled.
No choice of Gamma calibration or Gram matching alone supplies that map.

The exact integer/cyclotomic character and independent numerical Gamma
checks are in `theory243-period-frame.json` and
`apoly/theory243_period_frame.py`. The period formula is a derived local
analytic statement; the correspondence problem remains an explicit
typed residual.

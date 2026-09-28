# Theory311 — post-blind source audit and Prym reconstruction

Authority: advisory source verification plus an independent receiver-local
reconstruction. Main-agent adjudication is required; `automatic_promotions=0`.
The explicit source gate opened after the blind packet had been written and
hashed. The blind files are unchanged. No corpus file was written or managed.

## Exact source inputs

The companion JSON carries complete hashes, anchors, hypotheses and mismatch
conditions.

- Guletskii–Pedrini, **math/0303170v1**, mirrored `paper.tex`, SHA256
  `921f3c35bf23385cbd8bc8f2c9c45d4da8a3dfd5f3a15f9cfb6394ac70d1d267`.
  Lines486–491, theorem label `th2`, gives nilpotence of a homologically trivial
  endomorphism of a finite-dimensional rational Chow motive. Lines560–567,
  label `prop4`, supplies finite-dimensional smooth projective curve motives;
  lines529–536 supplies finite direct sums and summands. Characteristic zero
  and rational coefficients are stated at lines42–47. The source attributes
  the nilpotence proof to Kimura7.2.
- **2609.31604v1**, mirrored `main.tex`, SHA256
  `24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
  Lines1040–1080 fix relative correspondence degree, composition and shifted
  realization. Definition `def: G and p` at1331–1346 gives the two Fourier
  degrees; theorem `thm: main sec 2` at1351–1364 assumes a good compactified
  Prym fibration. Its initially complex-valued cycles are not automatically
  rational; the existing receiver-local rational descent remains an inherited
  premise.
- Milne, *Abelian Varieties*, v2.00 (March2008): III Corollary6.3, printed104
  (PDF110), gives the pointed-curve divisor/Jacobian correspondence; III
  Theorem1.7 gives its universal construction. I Theorem10.15, printed49
  (PDF55), gives injectivity after tensoring Hom with \(\mathbf Z_\ell\).
  SHA256 `c090d3dbde13d069d8c5f8cfb0bb85612fd56bca2f98d74ed8ced230e9a8cd8b`.
  [Official primary text](https://www.jmilne.org/math/CourseNotes/AVc.pdf).
- Milne, *Introduction to Shimura Varieties*, revised2017-09-16: the proof of
  Proposition10.3, printed100, addresses algebraically closed field extension;
  the paragraph before Proposition10.5, printed101, states good-reduction
  endomorphism injection compatible with prime-to-\(p\) Tate modules.
  SHA256 `f637e61735ff9cf9730c43d978d8f05185685a37d5e1920fc3347061c83d7c7e`.
  [Official primary text](https://www.jmilne.org/math/xnotes/svi.pdf).

The two official PDFs were inspected online and hashed as streams, not installed
in the corpus. The mirrored Lazda–Pál 1701.05017v1, `CCC.tex`, was also
screened after an exact-phrase search. Its Section6 concerns a characteristic-\(p\),
\(\mathbf Q_p\) variational-Tate counterexample. It is **not** a substitute for
the required complex rational-Chow \(h^1\) faithfulness statement; this mismatch
is retained in the JSON.

## 1. Bi-invariance really computes the pivot

Let \(R=16^{-1}\sum_{g\in\Gamma}g_*\) on the actual curve \(D\).
The stack atlas identities give \(Q_i=RQ_iR\), not merely conjugation
invariance. In \(H^0\) and \(H^2\), translations preserve the natural normalized
component generators and a nontrivial group element exchanges the components.
Thus \(R=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\).

An idempotent \(Q\) with \(Q=RQR\) and the same rank as \(R\) must be the
identity on \(\operatorname{im}R\), and zero on \(\ker R\). This proves
\(H(Q_i)=R\) in its relevant even degree. Hence every actual scalar
\(p_bQ_ij_a\) is \(1/2\) in \(\operatorname{End}(T)=\mathbf Q\):
realization is injective on that scalar ring. The factor2 is derived, not
guessed from a matrix resemblance.

The normalization \(u=Qj_a,\ v=2p_bQ\) gives \(vu=1\). As in Theory310,
\(P=uv\) is nested under \(Q\); \(N=Q-P\) is both idempotent and
homologically trivial. Curve-motive nilpotence forces \(N=0\).
Rank alone or only one-sided invariance would not determine this matrix.

## 2. The correct elliptic quotient

Write the normalization coordinate as \(w=y/z\). Then
\[
Y:\quad w^2=z^8+5\zeta z^6+10\zeta^2z^4+10\zeta^3z^2+5\zeta^4.
\]
The involutions are
\[
\sigma(z,w)=(-z,-w),\qquad \iota(z,w)=(z,-w),\qquad
\tau=\sigma\iota=(-z,w).
\]
Here \(\sigma\) is the étale cover involution, while \(\iota\) is
hyperelliptic. Confusing \(\sigma\) with \(\tau\) would produce the wrong
quotient. The degree-two map \(r(z,w)=(z^2,w)\) gives
\[
E_\zeta:\quad w^2=u^4+5\zeta u^3+10\zeta^2u^2+10\zeta^3u+5\zeta^4.
\]

Its quartic is squarefree with nonzero constant. Consequently \(Y\) is a
smooth genus-three curve and \(E_\zeta\) has genus one; equivalently \(\tau\)
has two fixed points over \(z=0\) and two at infinity.
Since \(\iota^*=-1\) on \(H^1(Y)\), the \(\tau\)-invariants are exactly
the \(\sigma\)-anti-invariants. The image of the actual map
\(r^*:J(E_\zeta)\to J(Y)\) lies in the connected norm kernel and is
one-dimensional, hence isogenous onto it. Its rational inverse on that
image is \(\frac12r_*\), by push-pull. This is an actual Jacobian map,
not an inference from equal ranks.

Choose points on the two complex elliptic torsors \(D_a\), and use the same
isogeny and rational inverse to identify their \(h^1\) factors with
\(T=h^1(E_\zeta)\). These choices are not canonical origins or polarization
identifications. They are retained as input data.

## 3. The precise faithful block and the odd projector

For pointed curves, subtracting the normalized divisor correspondence attached
to the induced Jacobian homomorphism leaves factor pullbacks. Sandwiching by
the two \(\pi_1\)'s kills those pullbacks. This realizes the appropriate
\(\operatorname{Hom}(J_1,J_2)\otimes\mathbf Q\) block; transpose/push-pull
variance must be declared, not hidden by saying “its graph.”

Independently, a complex elliptic homomorphism lifts to a complex-linear map
between universal covers that preserves period lattices. If its action on
rational \(H^1\) is zero, it kills the full lattice and is zero. Thus realization
is faithful on the \(\pi_1\)-sandwiched block. It is not faithful on arbitrary
curve correspondences or arbitrary Chow motives.

On \(H^1(D)\), the invariant diagonal has dimension2. The inherited rank2
idempotent \(Q_2=RQ_2R\) therefore realizes
\[
R=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\otimes1_{H^1(E_\zeta)}.
\]
Restricted faithfulness gives the **actual** equality
\(p_bQ_2j_a=\frac12\,1_T\). Hence
\[
u=Q_2j_a,\qquad v=2p_bQ_2,\qquad vu=1_T.
\]
As above, \(N=Q_2-uv\) is idempotent and homologically trivial.
The absolute motive \(h(D)\) is finite-dimensional, so \(N=0\).

The absolute qualification matters: \(D\to B\) factors through the single
point \(\zeta\), so \(D\times_BD=D\times D\), with ordinary curve composition.
No finite-dimensionality claim about an arbitrary relative motive of \(M\)
is needed.

After composing with the inherited retract,
\[
(M,D_2)\simeq h^1(E_\zeta)(-1)
\]
as the named point-supported relative summand. This does **not** say that
\(Q_2\) equals a preferred point-based Chow–Künneth projector; the constructed
isomorphism may retain off-block Chow information.

| Corner | Source degree | Twist \(1-i\) | Target degree | Realization |
| --- | ---: | ---: | ---: | --- |
| \(D_1\) | 2 | 0 | 2 | \(\mathbf Q(-1)\) |
| \(D_2\) | 1 | −1 | 3 | \(H^1(E_\zeta)(-1)\) |
| \(D_3\) | 0 | −2 | 4 | \(\mathbf Q(-2)\) |

The transfer16, rational coefficients, point support and distinct shifts are
load-bearing. The odd corner is not an extra even Hodge-cycle direction.

## 4. Independent arithmetic and a scoped non-isogeny separator

Scaling \(u=\zeta t,\ w=\zeta^2v\) identifies all five boundary curves with
\[
E:\quad v^2=t^4+5t^3+10t^2+10t+5.
\]
Independent symbolic arithmetic gives \(I=10,\ J=25\), polynomial
discriminant125, and \(j=6912I^3/(4I^3-J^2)=2048\).
Direct pair enumeration, not the campaign point-count helper, gives:

| Prime | Affine points | Infinity points | Total | Trace | Frobenius discriminant |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7 | 8 | 2 | 10 | −2 | −24 |
| 11 | 14 | 2 | 16 | −4 | −28 |

Both reductions are smooth and ordinary. Here is a self-contained field
argument using the sourced Tate-module injectivity. Since \(p\nmid t_p\),
the roots \(\alpha,\beta\) of \(X^2-t_pX+p\) have \(p\)-adic valuations
0 and1. Thus \(\alpha/\beta\) is not a root of unity and every Frobenius
power has distinct eigenvalues. A finite rational basis of geometric
endomorphisms is defined over one finite field extension. Its action,
after tensoring with \(\mathbf Q_\ell\), lies in the two-dimensional
centralizer of that Frobenius power. The tensor-injectivity is essential:
plain injection of a \(\mathbf Q\)-algebra into \(\mathbf Q_\ell\)-matrices
would not by itself bound its rational dimension. Since
\(\mathbf Q[\mathrm{Frob}]\) already has dimension2, it is the full geometric
endomorphism algebra.

The two fields are consequently \(\mathbf Q(\sqrt{-6})\) and
\(\mathbf Q(\sqrt{-7})\). If \(E_\mathbf C\) had CM, its quadratic
endomorphism field, after descent to a number field and good specialization,
would embed into both. That is impossible. Therefore
\(\operatorname{End}^0_\mathbf C(E)=\mathbf Q\).

The fixed \(j=8000\) factor's CM is not inferred from its label:
Theory296-relative §4 explicitly constructs a degree-two
\(\phi_0\) with \(\phi_0^2=[-2]\); its differential is
\(\sqrt{-2}\). The \(j=1728\) model has the order-four automorphism.
Isogenies preserve rational endomorphism algebras. Thus neither fixed CM
factor is isogenous to this odd Prym elliptic curve. For weight-one rational
Hodge structures of elliptic curves, a nonzero Hodge map would, after clearing
a lattice denominator, give a nonzero elliptic homomorphism and hence an
isogeny. This rules out that specific shortcut.

Different \(j\)-invariants alone would not prove this. Nor does this argument
exclude maps involving varying octic factors or other cohomological degrees.

## Disposition and residual debt

Recommendation: accept the scoped half-pivots, odd elliptic factor and fixed-CM
separator after main review. The companion review records the inspected
manuscript version and the small variance/tensor-injectivity wording refinements.

The orthogonal historical lane ran through the NFM marked-Hessian hostile in
`theory311-contact-agent.md`; it supplies no forced K7/Prym bridge.
Expanded Fourier-cycle equations, integral normalization, varying-factor
comparisons, canonical projector identifications and all fifteen broad
benchmark hard obligations remain outside this result.

No atlas or grammar was changed by this agent; no commit was created.

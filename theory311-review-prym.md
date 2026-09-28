# Theory311 Prym independent review

Disposition: **accepted-scoped**, advisory to the main integrator.
No atlas/grammar mutation or automatic promotion is authorized by this review.

Reviewed manuscript:
`theory311-prym.md`, SHA256
`e5dd0bf9f03a0a2ac13374608721dcd0ee62eb2f8ce49642574fcbc167c31f26`.
Reviewed arithmetic code:
`apoly/theory311_prym.py`, SHA256
`0a2a6e481ebbfd5db2131e8c9d31ef55606782f461e651a3f6e1c0b0e8fb3b9b`.
Reviewed arithmetic packet:
`theory311-prym.json`, SHA256
`4175745b9798907ad3dadd556cf00219a8447befa42ca9d879f280a7ddec31fa`.

The review independently checked the construction against Theory306/309/310,
the exact mirrored source passages, and official Milne primary texts; it did
not treat agreement with the main proposal as mathematical evidence.

## Checks

1. **Even pivot.** Both-sided group invariance gives \(Q=RQR\). On either
   relevant even degree, \(R\) has rank1 and is the component average. The
   inherited rank1 idempotent must equal it in realization. Since
   \(\operatorname{End}(T)=\mathbf Q\), the actual scalar pivots are exactly
   \(1/2\). The normalization coefficient2 and transfer16 serve different
   operations and are both retained.

2. **Odd source.** On the normalized genus-three curve,
   \(\sigma(z,w)=(-z,-w)\), not \((-z,w)\). The elliptic quotient is by
   \(\tau=\sigma\iota=(-z,w)\). Its degree-two map
   \((z,w)\mapsto(z^2,w)\) induces the required rational Jacobian isogeny
   onto the connected Prym; \(\frac12r_*\) is its inverse on the image.
   Torsor points and common isogeny coordinates are chosen, not canonical.

3. **Faithfulness and nilpotence are different steps.** Milne III
   Corollary6.3 supplies normalized divisor/Jacobian correspondences.
   Sandwiching by \(\pi_1\) kills factor pullbacks; the complex torus
   representation proves faithfulness on this block. It then pays the
   exact half-identity pivot. Only after \(vu=1\) is established does
   \(N=Q_2-uv\) become an idempotent. Guletskii–Pedrini `th2` makes this
   homologically trivial endomorphism nilpotent on finite-dimensional
   absolute \(h(D)\), hence zero. Merely subtracting two arbitrary
   equal-realization projectors would not justify that argument.

4. **Grading.** The source twists are \(0,-1,-2\) for source degrees
   \(2,1,0\). Their target degrees are \(2,3,4\). The odd conclusion is
   the point-supported \(h^1(E_\zeta)(-1)\), not a Tate summand or an
   additional even Hodge class. No claim \(Q_2=\pi_1\) in a preferred
   Chow–Künneth splitting is required or accepted.

5. **Non-CM separator.** Direct independent enumeration produced affine
   fibre counts
   \([0,0,2,0,2,2,2]\) at7 and
   \([2,2,1,1,1,2,0,0,1,2,2]\) at11. With the two infinity points these
   give10 and16, traces−2 and−4, and Frobenius discriminants−24 and−28.
   I independently obtained \(I=10,J=25,\operatorname{disc}=125,j=2048\).
   The common-power Frobenius-centralizer proof now correctly uses
   **tensor-injectivity** of End into Tate-module endomorphisms, not
   mere rational faithfulness. Good-reduction specialization yields
   incompatible possible CM fields, proving \(\operatorname{End}^0(E)=\mathbf Q\).
   Theory296-relative §4 supplies an actual \(\phi_0^2=[-2]\) for the
   fixed \(j=8000\) curve; differing \(j\)-values alone were not used.

## Precision changes incorporated during review

The main author replaced “subtract its graph” by the normalized divisor
correspondence with declared transpose/push-pull convention. The final
Frobenius-centralizer argument explicitly takes a finite rational basis,
one common field of definition, and Milne's tensor-injectivity theorem.
Those changes are present in the reviewed manuscript hash above.

Exact source anchors, digests, authority boundaries and full independent
derivations are in `theory311-corpus-agent.md/json`.
In particular the external primary anchors are
[Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/AVc.pdf)
III Corollary6.3 and I Theorem10.15, and
[Milne, Introduction to Shimura Varieties](https://www.jmilne.org/math/xnotes/svi.pdf)
the paragraph preceding Proposition10.5.

## Non-claims and residuals

Accepted only for the inherited named rational Chow receiver with its good
fibration and rational-descent premises. No independent re-proof of the entire
source Fourier theorem is claimed. The arithmetic code checks numerical and
matrix data, not the Chow theorem.

No general nilpotence or all-motives faithfulness, canonical torsor origin,
integral factorization, preferred-projector equality, varying-octic comparison,
or broad Hodge/benchmark discharge follows. The non-isogeny obstruction applies
to the stated fixed CM factors, not arbitrary octic factors or all cycle degrees.

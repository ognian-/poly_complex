# Theory282 — bounded perturbation-choice stability

Separate supplement; the author proof and original census are unchanged.
`automatic_promotions=0`. The arithmetic uses integer multiples of pi/128
and no floating-point operations.

The original phase pair (1,2) and the requested alternatives (1,3), (2,3),
(1,4) were tested at nine generic b-push arguments, all four q translates
and all four k branches: 576 cases. Every cone determinant and target
edge test was nonzero. All base totals remain (-1,-1,1,1), with A1
contributions (-3,3,-1,1) and full-T contributions (2,-4,2,0).
Branch covariance and orientation reversal pass.

For each phase pair the exact geometric angle guards remain valid:
0<eps_b,eps_d<pi/16 gives positive sin(8eps) and sin(16eps), while
eps_b+eps_d+2max(eps_b,eps_d)<pi/4 preserves the odd-phase gap.
This is bounded arithmetic stability, not execution of an ambient isotopy
or a replacement for the author's full-stratum exclusion and local-degree
proof. The alternative push arguments avoid all b-ray opposition cases;
the positive-real push remains the explicitly written geometric witness.
The complete individual cases are retained in the JSON companion.

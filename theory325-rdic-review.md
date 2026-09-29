# Theory325 RDIC independent geometry-lane review

Reviewer `/root/t325_blind_geometry`, after freezing its own Hodge/source
work. Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`.
This is independent reconstruction/advice, not automatic promotion.
No reviewed file was edited. `automatic_promotions=0`.

## Exact reviewed inputs

| File | SHA256 |
|---|---|
| `theory325-rdic.md` | `399aa3ca969de15ba462dbbbbfcfb1b94a6619c862dfa4840c0362577d6126c0` |
| `apoly/theory325_rdic.py` | `01137b8c254b3845d7b3a21e4e9a13287d0ec5e2eccdab760cb2fc9d396a0730` |
| `apoly/test_theory325_rdic.py` | `61765ac8a5178ac17a9ab2eb370e031bb123002a1f0292dd5e26a5efdf832365` |
| `apoly/theory324_rdic.py` | `7ffc64f14edc2d4529e1cb6fae04e72dd8561ace0dc259c575c7b3fbeb024599` |
| `theory325-rdic.json` | `ec8a444791c5d22e06f51c3fa5ed858e66a944ee06e9da7c8c7ab0bb43daf59c` |

The inherited source was inspected only as a necessary dependency for
actual polynomial trials, outward elementary functions and response
receipts. No old suite was rerun as a trust ritual. No corpus source or
learned search was used in this review.

## Reconstruction and findings

1. **Outer versus internal gap.** Differentiating the spectral projection
   gives only cluster/exterior matrix entries. Every denominator is at
   least `gamma=g-U`; equality/crossing among the r enclosed eigenvalues
   does not enter it. For a bottom cluster the exterior denominators have
   one sign, producing `S''<=0`. The text explicitly excludes the false
   corresponding concavity claim for arbitrary interior clusters.

2. **Constants and norm type.** The positive-contraction estimate
   `||(1-P)X phi_i||^2<=p_i-p_i^2<=1/4` gives
   `|S''|<=r/(2 gamma)` and
   `||P'||_HS^2<=r/(2 gamma^2)`, because both off-diagonal blocks occur in
   the Hilbert-Schmidt norm. For r=2 the code correctly returns
   `S''>=-1/gamma`, Taylor coefficient `1/(2 gamma)`, and HS norm
   `||P'||<=1/gamma`. It does not silently substitute an operator norm
   for the computed sum of two trial residual squares.

3. **Residual receiver.** In `A_out K-KT=(1-P)R`, the integral solution
   has the stated positive sign and decay `exp(-(g-u)t)`. Its HS bound,
   followed by the equal-rank principal-angle trace-norm bound, gives the
   exact trace-response error `2 sqrt(r epsilon)`. For r=2 this is the
   code's `2*sqrt_up(2*leakage)`. The target is the exact spectral trace,
   not a derivative of selected Ritz values. The selected witness means
   and convex variance endpoint maxima give conservative uniform bounds.

4. **Actual domain and crossing.** The singular polynomial witnesses have
   both the origin order and the factor-domain endpoint conditions; they
   are not merely formal Robin trial vectors. Bounded potential and
   opposite scalar shifts leave the common domains unchanged. The code
   imposes `M+B<36-B` and `B<9`, so exactly one ground state from each
   summand lies in the positive bottom-two cluster. The crossing formula
   is exact for this uncoupled block model. No native off-diagonal mixing
   or generic avoided-crossing conclusion is claimed.

5. **Scaling and multiplicity.** Physical sums divide by `ell^2` and
   kappa-response multiplies unit a-response by `ell^2`, since
   `a=kappa*ell^4`. Cluster/rank-before-fibre bounds are labeled separately
   from tensor multiplicity. The ordinary complex dimension of
   `p M_N(C)` is `rank(p)*N`, not its normalized coefficient trace. The
   block heat trace uses that dimension. Only b=0 reconstructs the old
   Dirac square trace by `m+2m*Tr(block heat)`; no shifted first-order
   extension is invented.

6. **Infinite heat remainder.** For integer k>=0,
   `(N+1+k)^2-(N+1)^2-(2N+3)k=k(k-1)>=0`, validating the geometric tail
   exponent. The shift affects only its numerator. Outward exponential
   intervals and the strictly positive rounded denominator are checked.
   The derivative tail has factor `h/ell^2`; the first-state derivative
   refinement and the remaining-state `[0,1]` bounds have the correct
   sign in the negative heat derivative. No finite prefix is called the
   full heat trace.

## Checks and disposition

`PYTHONPATH=apoly python3 apoly/test_theory325_rdic.py -v` passed all eight
tests. An additional minus-branch fixture with shift-radius1 accepted,
reported positive outer gap
`4803837952166910042902423/239635820987059845595136`, and correctly
reported that the crossing enclosure was not inside its requested shift
window. Its ranks were 2 before and 4 after coefficient multiplicity2,
and its zero-shift Dirac trace identity checked exactly.

No mathematical correction was identified within this scope. The review
supports the bounded common-domain bottom-cluster construction and its
honest internal-crossing, trace and residual guards. It does not upgrade
finite companions to a kernel-checked spectral theorem, replay all
inherited domain theory, or discharge any Lie/perfectoid benchmark gate.

# K3 final package review after revision

**Verdict: PASS for the stated mathematics and readiness for specialist
feedback.** This applies to `manuscript-v2.md`, its current claim crosswalk,
reproduction instructions and pinned source comparison. It is not a claim of
submission readiness, priority certification, external peer review or user
acceptance of the detour deliverable.

The whole-paper review in `whole-paper-review-v1.md` remains the detailed
argument audit. Both normalization findings are now repaired: the two quotient
involutions are explicit, and the exterior-square calculation shows exactly why
`q*/3` selects the required integral cohomology extension. Appendix B now contains
the actual local resolution charts rather than delegating them to an absent
supplement. The reproduction guide correctly reports SageMath 10.9.

The new §6 source comparison has also been reviewed. For the actual cyclic
kernel, the factor divisors pull back to three translates, have intersection
three, and yield an ample divisor of square six. Its type is `(1,3)`; this does
not require the generic Néron–Severi formula at CM. With the nonisogeny guard,
`NS(A)=U(3)` excludes the square-two genus-two class and intersection-one elliptic
configurations in the exceptional cases listed in HNS1 §3. HNS2 Theorem1.4(ii)
also states the applicable smooth-quartic criterion directly. The resulting
smooth Heisenberg quartic is consequently a known source construction on the
actual receiver, not a new Kummer model-class theorem.

I independently reconstructed the period normalization. The real block is
`[[1/3,0],[1/3,1]]`; the complex block is `[[t,-t],[0,s]]`. Multiplying by
`2 diag(1,3) R^-1` gives the manuscript's coordinate matrix and the HNS block
`(2 tau,2 diag(1,3))`. Its imaginary determinant is positive. The source's
rescaled theta matrix is also correct. This is an exact symbolic identity on
marked period symbols, not a numerical determination of those periods or an
elimination to algebraic quartic coefficients.

The finite theta program matches HNS2 Proposition1.2, Remark1.3(ii), and the
four odd combinations preceding Theorem1.4. Its authority is limited to the
finite representation and rational lattice calculations. The historical helper
accepts some broadly typed Python arguments; the proposed public JSON wrapper
rejects noninteger cyclic orders and boolean kernel entries before calling it.
Independent public invocations with a changed valid parameter `a=5/2` and those
two hostile inputs confirm that boundary. There is no remaining public-service
type issue from the preliminary observation.

HNS1 Theorem2.2 and its ensuing remarks distinguish the polarization class,
symmetric line-bundle choices and two different covers. The manuscript correctly
uses that corrected formulation. Its priority matrix states only that the
specific joint formulas were not identified in the inspected sources; it does
not turn this bounded observation into novelty. `CLAIMS.md` accurately separates
the current theorem claims from the historical donor marking and specific CM
calculation, which are not additional claims of this focused paper.

No further mathematical campaign is necessary merely to send this bounded
package for specialist feedback. The exact-object priority question, an explicit
birational map over a sufficient field, the full divisor descent action and
integral Chow refinements remain explicit research obligations.

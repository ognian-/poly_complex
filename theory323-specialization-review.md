# Theory323 specialization — independent skeptical review

Role: independent receiver-local mathematical review after completion of the
RDIC work, not coauthoring of this specialization lane. No target proof, code,
tests, receipt, atlas or grammar was edited. Automatic promotions = 0.

Reviewed snapshots:

| File | SHA256 |
|---|---|
| theory323-specialization.md | 69dc371cb7cf7f6662408da9841ebfb49cbd9429487b63e099b02d5f332808b0 |
| apoly/theory323_specialization.py | 0d4965bb34eb7479b567887671c8baf9f73802b9c3a1453beeda52c83a1b7a51 |
| tests/test_theory323_specialization.py | 6f50598eb7350792c911c4424604707d22acccd8b36b78e27a178c5c226c99da |
| theory323-specialization.json | ec686434d2e223c54c4e98bc1786b520c83944bc73622642ee2d73baf59b93a0 |

The inherited local closure was checked in `theory321-joint.md`. All nine
specialization tests pass under `PYTHONPATH=apoly python -m unittest discover
-s tests -p test_theory323_specialization.py -v`. No corpus was read.

## 1. Precision issues to fix before promotion

1. **Name the traced operator and the trace in Sections 2--3.** The displayed
   reduced logarithmic determinant is `log det'(d*d)`, not `log det'(d)`.
   Indeed its integrand is the log of the product of the two nonzero squared
   singular values. A determinant of d itself requires one half of this
   logarithmic expression. Likewise the heat expression uses the supplied
   von Neumann trace `alpha Tr` of `exp(-h*d*d)`, not the ordinary complex
   Hilbert trace of left multiplication on `M3(C)` (which repeats each matrix
   eigenvalue three times and is not normalized by alpha). The current formulas
   are correct with the Laplacian/von Neumann trace convention; this convention
   should be stated explicitly. This is a scope ambiguity, not a refutation.
2. **Formal versus polynomial parameter fibres.** A ring `C[[tau]]` has no
   evaluation homomorphism sending tau to a nonzero complex scalar. The finite
   completed family has a generic fibre over `C((tau))`; the separately supplied
   polynomial model has the nonzero real/complex fibres and diffuse interval
   realization. Explicitly assign the nonzero scalar calculations to that
   polynomial model. The written argument already supplies this model and does
   not need a new theorem or an invented analytic continuation.

Minor metadata consideration: at tau=0, `positive_quadratic_coefficients`
describes the two selected branches, one of which is zero. The kernel counts
are correct, but naming it the selected-branch quadratic would avoid implying
that both branches stay positive at the collision. This does not invalidate
any displayed calculation. The local receipt currently pins proof, code and
inherited geometry but not the tests; the final evidence manifest should pin
the reviewed tests as well.

## 2. Geometric and algebraic reconstruction

At the proposed point the differential of `(w,a,b,y4)` with respect to the
unramified coordinates `(x1,x2,y3,y4)` is diagonal with entries
`(4,-4,5,1)`. For y3=3, a critical x-value of the cubic map would have
`x=+/-1/sqrt(3)` and cannot solve `x^3-x=9`; for y4=0 the roots x=-1,0,1
all have nonzero derivative `3*x^2-1`. Thus the stated etale chart is valid.

Substitute `w=2*tau-a-b` into the three inherited closure generators:

    (w-tau)*a = tau*a-a^2-ab,
    w*b = 2*tau*b-ab-b^2,
    ab = ab.

They generate exactly `(a^2-tau*a,b^2-2*tau*b,ab)`. Reductions of the
critical monomials a^2 b and a b^2 give zero by either path; the relatively
prime leading terms a^2 and b^2 give the remaining standard criterion.
Hence the three basis monomials are genuinely free over the parameter ring,
not merely a dimension count at finitely many parameters.

At the central point, `(a,b)^2=0` and `dim (a,b)=2`. Any single element
`c+v`, v in this ideal, generates an algebra of dimension at most two, so the
length-three algebra is not monogenic. This is stronger than merely observing
that its Hilbert function differs from that of `C[u]/u^3`. The two faithful
regular-representation matrices retain independent first columns. Their sum
has square zero and rank one centrally, so its Jordan partition is `(2,1)`.
No selected one-operator spectrum recovers both generator products.

The omitted-ab hostile is also valid: at tau=0 both remaining equations are
multiples of a+b, and the map b=-a onto `C[a]` exhibits the unwanted line.

## 3. Independent spectral and measure reconstruction

For the displayed L=C*C, trace(L)=`2+5*t^2`. The sum of its three principal
2-by-2 minors is `t^2+4*t^2+4*t^4`, and det(L)=0 since C has zero first row.
Thus its nonzero-branch polynomial is

    z^2-(2+5*t^2)*z+t^2*(5+4*t^2),

with discriminant `4+9*t^4`. For t!=0 the last two rows of C are independent;
at t=0 they agree. The asserted kernel traces alpha and 2*alpha therefore
follow in the stated trace convention. The evaluation determinant is `2*t^2`,
so `det(V*V/3)=4*t^4/27`, and direct row multiplication verifies the evaluation
intertwiner. This does not supply a nondegenerate limiting evaluation metric.

The elementary inequality `2<=sqrt(4+9*t^4)<=2+3*t^2` proves all four
spectral bounds in (7). Applying the decreasing exponential and averaging
gives exactly the two heat envelopes, with the persistent alpha zero mass
removed and no falsely dense whole image. The small branch has expansion
`(5/2)*t^2+O(t^4)` and is strictly increasing for t>0 because its derivative
is `5*t-9*t^3/sqrt(4+9*t^4)>2*t`. This independently justifies inversion in
the near-zero distribution asymptotic. On the measurable small spectral
subspace, unit vectors supported in successively smaller parameter intervals
prove nonclosed range on the kernel complement. Orthogonal-complement density
and equal source/target kernel trace give the stated reduced cohomology.

For the logarithmic formula, use the antiderivative

    integral log(5+4*t^2) dt
      =t*log(5+4*t^2)-2*t+sqrt(5)*atan(2*t/sqrt(5)).

Together with the integral of 2 log t this gives equation (9), in the
Laplacian convention. Its asymptotic is
`alpha*(2*log(epsilon)+log(5)-2+o(1))`, hence minus infinity. The limiting
positive branch instead contributes `alpha*log(2)`. The full determinant
is zero throughout because the persistent kernel has positive trace.
The moment recurrence follows from the quadratic identity and counts two
branches at order zero; the separate zero branch correctly makes total mass
3*alpha. I found no arithmetic defect in the code or receipt examples.

## 4. Continuity theorem and hostile controls

For the common-gap statement, the closed support `{0} union [delta,M]`
passes to the weak limit. Continuous functions agreeing with the zero-atom
indicator or reduced logarithm on this support prove the two convergence
claims directly. A common gap is sufficient and not asserted necessary.

In the more general claim, subtracting convergent zero atoms really does give
weak convergence of the positive parts. Truncate log away from zero and use
the compact spectral upper bound M. Continuous minorants of the nonnegative
small-lambda logarithmic tail pass the uniform estimate to the limit; cutoff
then bounds both error terms. This proves reduced-log convergence. No uniform
integrability conclusion is inferred from the finite matrix samples.

The two proposed hostile/success families are correct. For exp(-n), the
positive log integral is -1 while zero mass remains zero. For exp(-sqrt(n)),
the absolute tail contribution below eta is at most `1/log(1/eta)` for
0<eta<1 (only n with sqrt(n)>log(1/eta) contribute). This tends to zero,
certifying uniform logarithmic tails without a common positive gap. Step
multipliers on one diffuse probability algebra realize these measures; if
one wants them literally as Laplacians, take the pointwise positive square
root as the differential.

## 5. Bounded verdict

No substantive counterexample or false formula was found. Subject to the two
scope clarifications in Section 1, this is a valid scoped native slice plus
separately supplied analytic model, with exact algebra and useful continuity
guards. It does not identify every same-length collision algebra, choose a
canonical metric/trace, or produce a global finite elliptic family. This
review is advisory; the main integrator retains the promotion boundary.

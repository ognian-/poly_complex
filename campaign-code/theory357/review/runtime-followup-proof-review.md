# Bounded independent review of the new coercive and diffuse Mellin arguments

I find both named receiver-local arguments in
`theory357-discovery-followups.md` coherent. This review reads the written proof
and the exact companion's code; it does not execute an unactivated service,
promote a theorem or re-audit the corpus. The proof version is pinned separately
in `runtime-followup-proof-review.json`.

For the coercive moment, the actual Thorin density is bounded by
`c lambda^(-1/2)`. After `lambda=a v`, integration by parts gives
`integral v^(-1/2) log(1+1/v) dv=2pi`, with both boundary terms zero.
Thus `Psi(a)<=2pi c sqrt(a)` for all positive a. The nonnegative
fractional-power identity, valid for0<p<1, permits Tonelli even before the
moment is known finite. Splitting the resulting integral at1 proves the
displayed bound for0<p<1/2. It also applies at u0, although the bound there is
not sharp. A **uniform** p-moment bound for the candidate probabilities gives
the Markov tail bound and tightness. Together with the previously established
bounded-kernel characterization, this does yield weak convergence. The uniform
moment hypothesis must remain visible: finite moments individually, or small
bounded discrepancy alone, do not provide it. The new proof retains the
delta_n hostile and imposes the coercive constraint explicitly.

For the diffuse operator, use the actual L2 decomposition into E_A and its
orthogonal complement Q. On Q, `h=x^4+a^2>=a^2>0`. The channel is a fibrewise
convex combination of identity and the normal conditional expectation, so it
is normal CP, unital and trace preserving at every finite amplification.
These properties use the retained fibre trace, rather than a determinant or
unnormalized trace substitution. Its zero sector stays E_A; the family is not
the additive-time Gamma semigroup.

The jth time derivative is `t^(-j) P_j(h/t) exp(-h/t)` for a finite
polynomial P_j. Since `sup_z>=0 |P_j(z)|exp(-z/2)` is finite, its uniform norm
is at most `C_j t^(-j) exp(-a^2/(2t))`. All these bounds vanish faster than
every positive power as t tends to0. This proves the claimed operator-norm
smooth flat extension with value E_A, including the unbounded spectral tail.

For `sigma=Re(s)<0`, the operator-valued integrand's norm is bounded by
`t^(sigma-1) exp(-a^2/t)` near zero and `t^(sigma-1)` near infinity. Both
are integrable, so the Mellin integral is a genuine norm Bochner integral.
Substitution `r=h/t` gives the scalar identity
`integral t^(s-1) exp(-h/t)dt=Gamma(-s)h^s`.
The spectral calculus uses the positive real logarithm; `H_Q^s` is bounded by
`(a^2)^sigma`. Norm-integrable interchange therefore proves the displayed
operator identity on the full named receiver, without a finite-mode truncation.

At a0 the essential spectrum of h=x^4 reaches zero, so the Q-channel norm is
exactly1 for each positive t. Uniform norm flatness and that norm-integrable
Mellin argument fail. Almost-everywhere positive h and dominated convergence
still give strong convergence to E_A. The proof distinguishes these claims
correctly. No positive-heat Fox-H representation, optimal entropy constant or
full source-forcing adapter follows from this Mellin construction.

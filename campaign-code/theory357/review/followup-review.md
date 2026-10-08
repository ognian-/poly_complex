# Independent review of Theory357 discovery follow-ups

Advisory mathematical review of `theory357-discovery-followups.md` and the actual `apoly/theory357_cutoff_spectral.py`, with the twelve registered questions and root post-registration probes inspected. No material mathematical rejection was found in the new fractional-moment or diffuse-cutoff arguments. The positive-gap, fixed-sector, trace, coefficient and convergence guards are essential. `automatic_promotions = 0`; this review does not close broad questions or edit producers.

## Fractional moment and tightness

The retained Thorin density is exactly `rho(lambda)=c lambda^(-1/2)exp(-sqrt(3lambda)/2)`, c=sqrt(3)/8. Dropping the exponential gives the stated upper bound on Psi. For a>0, integration by parts gives

`I(a)=integral log(1+a/lambda) lambda^(-1/2)d lambda`

`=2a integral lambda^(-1/2)/(lambda+a)d lambda`

`=4sqrt(a) integral_0^infinity (1+z^2)^(-1)dz=2pi sqrt(a)`.

The boundary term `2sqrt(lambda)log(1+a/lambda)` tends to0 at both endpoints: at infinity it is O(lambda^-1/2), and at0 it is O(sqrt(lambda)|log(lambda)|). Therefore C_u=2pi c u really satisfies `Psi(a)<=2pi c sqrt(a)` and `1-L_u(a)<=min(1,C_u sqrt(a))` for u>=0.

For0<p<1, integration by parts shows `integral(1-exp(-y))y^(-p-1)dy=Gamma(1-p)/p`. Scaling y=ax and Tonelli then give the fractional-power identity even before moment finiteness is known. Split its a-integral at1. The part below1 is at most `C_u/(1/2-p)`; above1 it is at most1/p. Multiplication by p/Gamma(1-p) produces exactly the displayed finite bound for0<p<1/2. No first moment is used. The numerical companion independently checks the elementary logarithmic integral at60 decimals; it is not the proof of this identity.

For probability laws on the **closed half-line[0,infinity)**, `sup E X^p<=M` gives `Q([R,infinity))<=M/R^p`. Choosing R large makes the compact interval[0,R] carry uniformly most mass. Thus these laws are tight. Bounded continuous kernel features pass through weak convergence, and their uniform bound on the fixed compact a-interval permits dominated convergence in a. Every subsequential limit has zero discrepancy and hence is the actual law by the retained Laplace characterization. Tightness and uniqueness then imply convergence of the full sequence. The moment constraint is extra data: delta_n still defeats an unconstrained bounded-kernel observer. On the open carrier(0,infinity), an additional lower-end condition would be needed; that is not the carrier claimed here. The root numerical tail example is exactly2/10000^(1/4)=1/5.

## The infinite diffuse cutoff

On the declared L2 space with probability trace `tau(B)=integral exp(-x)Tr_2(B(x))/2 dx`, the actual A_a is selfadjoint affiliated. Its maximal-domain commutator is selfadjoint; the orthogonal measurable decomposition gives H=ad(A_a)^2, E_A=projection onto the commutant and Q=I-E_A. On Q, H is multiplication by h=x^4+a^2. Thus H_Q is **unbounded above**, with essential spectrum[a^2,infinity), and is bounded away from0 when a>0. The new proof does not need the bounded-upper-spectrum assumption of the earlier tentative operator bridge.

For t>0, put f_t(x)=exp(-h/t). Since0<f_t<1, `F_t(B)=f_t B+(1-f_t)E_A(B)` is a fibrewise CP mixture with a central measurable coefficient. Hence it is normal, unital and tau-preserving; each finite amplification has the same property. Its fixed algebra is exactly the commutant because1-f_t is positive almost everywhere. It is not time additive: on Q, `F_t F_r` has multiplier exp(-h(1/t+1/r)), rather than exp(-h/(t+r)).

Keeping `F_0=E_A` is necessary. The full exp(-H/t) is1 on ker(H) for every t>0; assigning it0 at t=0 would produce a jump on that sector. `F_t-E_A=exp(-H_Q/t)Q` avoids this error.

The exact L2 operator norm is exp(-a^2/t), since h approaches a^2 on positive-measure neighborhoods of0. To check **all time derivatives** without applying H to arbitrary vectors, write

`d^j/dt^j exp(-h/t)=t^(-j)R_j(h/t)exp(-h/t)`,

with R_0=1 and `R_(j+1)(z)=(z-j)R_j(z)-zR'_j(z)`.

For `R_j=sum r_m z^m`, the elementary inequality `z^m exp(-z/2)<=2^m m!` yields

`||d^j(F_t-E_A)/dt^j|| <= t^(-j)(sum|r_m|2^m m!)exp(-a^2/(2t))`.

This tends to0 faster than every power of t. Uniform Taylor remainders on each compact positive-t interval justify differentiation in operator norm; these estimates then prove the flat C-infinity extension at0. The derivative operators are bounded functions of H_Q, so no D(H^j) restriction on their inputs is being silently introduced.

## Mellin identity and endpoint hostiles

For sigma=Re(s)<0, the operator integrand has norm at most `t^(sigma-1)exp(-a^2/t)` near0 and t^(sigma-1) at infinity. Both are integrable. Thus the Bochner integral in bounded L2 operators exists, and spectral Fubini is justified by this norm bound. The scalar substitution y=h/t gives

`integral_0^infinity t^(s-1)exp(-h/t)dt = h^s Gamma(-s)`.

The positive real log defines h^s; negative sigma makes this bounded on[a^2,infinity), with norm `(a^2)^sigma`. Consequently the claimed full-receiver identity is

`integral t^(s-1)(F_t-E_A)dt=Gamma(-s)H_Q^s Q`.

The Q is indispensable. Negative powers of H on its zero sector are undefined, and subtracting E_A removes that sector before integration. Original tau preservation describes F_t, not its Mellin contrast: the contrast kills I and is not a unital Markov map. No trace-class operator on the infinite L2 space, geometric heat trace or positive-heat Fox-H formula is imported.

For s=-n, n>=1, the integral is `(n-1)!/h^n`. The module's four values at a=1,x=2,h=17 are exactly1/17,1/289,2/4913,6/83521. Fresh exact tests reconstruct all matrix-unit expectation actions and H=hQ for four distinct actual fibres, and verify sixteen negative-integer values. Six hostile native parameters reject, including a=0, x=0, negative parameters and a noncanonical rational string. A60-decimal scalar integration companion agrees with the four h=17 values to below1e-50.

At a=0, the essential supremum of exp(-x^4/t) is1 for every t>0. Thus norm convergence and norm flatness fail; the operator Mellin integral on Re(s)<0 is not absolutely norm integrable near0. Scalar fibres at each x>0 still have their own integrals, and dominated convergence gives strong convergence of F_t to E_A. A gapless Mellin operator would require its own unbounded-domain/form analysis. The new native certificate rejects a=0 and does not infer such an operator from finite fibres.

## Audit of the other registered follow-ups

All twelve question IDs are represented in the review JSON. The Gamma torus and normalized Ricci arguments are the independently reconstructed earlier proofs; this follow-up does not recast their normalized traces as geometric heat trace. The primitive CM question has the separately frozen actual-surface/divisor proof and a retained divisor-product alternative; no exotic-cycle conclusion is asserted. For a proper map between complex dimensions d_S and d_T, Gysin push shifts cohomological degree by2(d_T-d_S). Therefore Gale tensor coordinates cannot supply a map to the larger cubic receiver; the missing-map guard is correct.

The cubic probe exhausts exactly twenty coordinate projective planes. An independent parser of the actual integral cubic reconstructs every monomial restriction and all twenty nonzero-term counts; none is contained. This establishes no statement about all Grassmannian planes. The affine/native metric and rational-SNC/integral-lattice comparisons remain explicitly absent, so no native adapter is approved from a scale or rank count.

The second supplied recorder/alphabet is a bounded instance of the previously reviewed generic construction, with full state and tail retention. It does not smooth floor seams globally. For a singular k-simplex, the ordered prism has k+1 simplices with alternating signs. Internal vertical faces cancel in pairs; the remaining vertical faces are the negative prism of the boundary, and the horizontal faces are top minus bottom. This proves `dP_H+P_H d=H_1#-H_0#`. Fresh exact orientation checks in dimensions0–8 independently reproduce the identity. This supplies a singular-chain comparison under the declared continuous homotopy, while original truncated C4, forcing and observer producers remain missing. The integer-linear generator invariant remains a valid exclusion rather than a generating-pair classification.

The source-to-target distinction remains sound: the actual native port is an exact rational **fibre certificate** within the named Theory357 receiver; its infinite-receiver flatness and Mellin claims are the written analysis reconstructed above. No automatic promotion, full benchmark discharge, first-origin claim or broad-parent closure is authorized by this advisory review. No new mathematical blocker was found for publishing this guarded construction.

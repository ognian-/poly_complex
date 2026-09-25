# Theory272 — an angular Abel boundary and a three-sheet transfer square

Work in the exact Theory271 family
Theta(s)=Gamma(s)^3 Gamma(a-s), 1<Re(a)<2, with normalized upward contours
H_c(L)=(2 pi i)^(-1) integral_(Re s=c) Theta(s) exp(-s L) ds and c=+/-1/2.
Write H_+,H_- for these choices and

    P_a(L)=Gamma(a)/2*((L+C_a)^2+psi1(a)+pi^2/2),
    C_a=3 EulerGamma+psi(a).

On |Im L|<2pi the actual contour identity is H_+(L)-H_-(L)=P_a(L).
At |Im L|=2pi, H_- still converges absolutely but the ordinary H_+ integral
does not converge. Those inherited results and their exact branch and parameter
guards are necessary inputs, not replayed empirical assertions.

## 1. A new receiver, defined by an actual limit

For sigma=+1 or-1, x real, and epsilon>0 sufficiently small, set

    L_(sigma,epsilon)=x+i sigma(2pi-epsilon),
    A_sigma H_+(x)=lim_(epsilon down to0) H_+(L_(sigma,epsilon)).

**Theorem.** This angular Abel limit exists and equals

    A_sigma H_+(x)=H_-(x+i sigma2pi)+P_a(x+i sigma2pi).     (1)

The convergence is locally uniform in x and in a on compact subsets of
1<Re(a)<2. It remains valid after any finite number of a derivatives.

**Proof.** The exact transfer identity holds for every epsilon. On the left
contour, the bad-tail exponent is Re(a)-3<-1 at the limiting boundary.
For a compact parameter set its maximum is at most -1-delta for delta>0.
On the previously bad tail the angular approach only introduces additional
decay exp(-epsilon|y|). On the other tail choose epsilon<=pi; the remaining
exponential is bounded by exp(-3pi|y|). Bounded x contributes a harmless
factor exp(x/2). Stirling estimates on the compact a set therefore give
one integrable dominating function, with arbitrary logarithmic powers for
a derivatives. Dominated convergence applies to H_-, and P_a is continuous
and holomorphic in a on this strip. Passing to the limit proves (1).

This uses the complex-sector Gamma expansion
[DLMF5.11](https://dlmf.nist.gov/5.11) in precisely the inherited vertical
strips. It is not a license to differentiate arbitrarily in L under a
boundary integral: such derivatives add powers of y rather than log y.

The regularization path is part of the packet. On the upper boundary, its
factor relative to the boundary integrand is exp(-epsilon y) times a phase;
on the lower boundary it is exp(+epsilon y) times a phase. This is an
ANGULAR approach from the allowed strip, not an unspecified damping rule,
a principal-value limit, or a proof that every regularization agrees.

## 2. Three sheets retain a degree-two residue response

All three logarithms L_0=x and L_+=x+2pi i,L_-=x-2pi i exponentiate to the
same positive number z=exp x. Define their TRANSFER values by

    R_0=H_+(x)-H_-(x),
    R_sigma=A_sigma H_+(x)-H_-(x+i sigma2pi).

Equation(1) makes these actual new-receiver values, with R_j=P_a(L_j).
Their exact first and second differences are

    R_+-R_- =4pi i Gamma(a)(x+C_a),
    R_+-2R_0+R_- =-4pi^2 Gamma(a).                       (2)

The second response is nonzero throughout the strip, since Gamma has no
zeros or poles there. These differences belong to the contour-TRANSFER
packet. They are not the monodromy of H_+ or H_- individually: the
sheet-dependent H_- terms do not vanish or identify themselves.

The proof is substitution into the same quadratic polynomial, so it works
uniformly in a, rather than matching three numerical evaluations. The
triple pole is responsible for this second logarithmic response. Dropping
sheet labels because all exp(L_j) coincide loses (2). Dropping the receiver
distinction replaces two regularized right values with divergent ordinary
integrals. Both are explicit hostile projections.

## 3. Authority and next input

The analytic statement is the dominated-limit argument above. Exact symbolic
checks verify the finite-difference identity with independent formal constants;
they do not evaluate or prove convergence of an improper integral.
The same family, contours, normalization and coefficients are retained.
This gives a native Abel boundary construction and a sheet-aware transfer
comparison. Analytic continuation beyond the closed strip, other damping
prescriptions, and full monodromy still need their own receivers and proofs.

First origin is the manual successor construction from the inherited left
boundary and exact contour-transfer law; the independently frozen question
later supplies a retrospective applicability check, not a search-discovery
credit. Independent mathematical review precedes atlas admission.

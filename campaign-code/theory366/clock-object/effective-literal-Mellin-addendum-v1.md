# Effective complex moments on the entire actual literal strips

This is a consequence of the new compact C1 density evaluator, preserving
the literal strips rather than interpreting continuation values as moments.
The positive-real logarithm fixes complex powers. It does not solve
effective continuation or single finite FoxH realization.

For alpha=u/2, the inherited exact inverse-mean coefficient is

    C_u=E M^(-alpha)=exp(-u EulerGamma)(4/3)^alpha.

The actual Gamma-mixture density therefore obeys the pointwise GLOBAL
upper bound f(z)<=K_u z^(alpha-1), K_u=C_u/Gamma(alpha), because
exp(-z/M)<=1. For any computable complex w with Re w> -alpha,

    absolute integral_0^d z^w f(z)dz
       <= K_u d^(alpha+Re w)/(alpha+Re w).

For the selected law, w_a(z)<=z^a/Gamma(a+1), so the corresponding
bound is

    absolute integral_0^d z^w f_sel(z)dz
       <= K_u d^(alpha+a+Re w)
              /[A Gamma(a+1)(alpha+a+Re w)]

whenever Re w>-(alpha+a). A certified positive lower A makes this
operational. No inverse-weight integrability assumption is added to the
measure-level compact score characterization.

For any p in (max(0,Re w),1/2), with the known C_p>=E Z^p,

    absolute integral_R^infinity z^w f(z)dz<=C_p R^(Re w-p).

The selected tail is bounded by the same expression divided by A,
since its weight is at most1. Such a rational p exists whenever
Re w<1/2. Its strict inequality is recorded; it is not silently checked
by a rounded decimal. The compact middle integral uses the effective
actual density, outward exp(w log z), and exhaustive interval cubature.
Multiplication by a bounded compact complex power and integration have
explicit finite error budgets. Increasing R, decreasing d and refining
the density/cubature therefore terminates at every requested positive
tolerance.

Hence the complete original strip -alpha<Re w<1/2 and selected strip
-(alpha+a)<Re w<1/2 admit a terminating certified complex-moment
algorithm. At the actual divergent endpoints and outside these strips
the algorithm rejects its literal-moment receiver. It does not substitute
a meromorphic continuation, numeric cancellation, an asymptotic sample,
or a finite-Gamma law. Compact subsets of either strip can share uniform
tail budgets by replacing Re w with their two extreme real parts.

The logarithmic pole-multiplicity obstruction remains a distinct theorem
about continuation. An effective continuation evaluator still needs
rigorous local logarithmic remainder bounds. The present result supplies
usable actual moments for the Gamma/FoxH/object receiver and a concrete
starting domain for that future continuation problem. High-dimensional
GEM cubature remains the current practical complexity bottleneck.

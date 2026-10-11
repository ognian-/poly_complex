# Same-carrier all-order domains under positive exponential selection

Let L be the same nonnegative selfadjoint generator on the same Hilbert space,
and let Psi be the original nonnegative Bernstein exponent with Psi(0)=0.
For c>0 write Psi_c(lambda)=Psi(c+lambda)-Psi(c). Monotonicity and the
positive Levy representation give, for lambda>=0,

    0 <= Psi(lambda)-Psi_c(lambda) <= Psi(c).

Indeed the difference is the integral of
(1-exp(-lambda s))(1-exp(-c s)) against the original Levy measure (the
linear Bernstein drift, if present, cancels); this is bounded by Psi(c).
For the original strictly positive Levy density, the difference is positive
when lambda>0. Hence for every real m>=0,

    (1+Psi_c(lambda))^m <= (1+Psi(lambda))^m
      <= (1+Psi(c))^m (1+Psi_c(lambda))^m.

Integrating the squared weights against the spectral measure of each vector
proves equality of the domains of (1+Psi_c(L))^m and (1+Psi(L))^m, with
these explicit graph-norm comparison constants. The same argument includes
noninteger orders. A bounded difference of scalar symbols is used on the
same spectral resolution; it does not supply a map between distinct carriers.

The selected shared-clock guard can also be evaluated exactly. For
lambda,mu>0,

    Psi_c(lambda)+Psi_c(mu)-Psi_c(lambda+mu)
      = integral exp(-cs)(1-exp(-lambda s))(1-exp(-mu s)) nu(ds) > 0.

A shared selected clock therefore differs from two independent selected
clocks on this actual joint eigenmode. Equality of Hilbert graph domains
neither identifies the two generators nor turns a shared clock into an
independent product. It supplies no Linfinity derivative bound, global cb
calculus, complex-sector estimate, strict integral filtration map, original
EML operation or RDIC receiver transport.

The fresh analytic reviewer discovered this comparison while repairing actual
guard coverage; root independently reconstructed the inequalities above.
The old arbitrary norm/core/metric questions remain pending with this new
same-carrier Hilbert result as an input.

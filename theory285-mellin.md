# Theory285 — occurrence-preserving Gamma divisor normalization

For F(s)=product_i Gamma(d_i*s+a_i)^e_i, d_i,e_i in{+1,-1}, a_i rational,
write a_i=f_i+n_i with0<=f_i<1 and n_i integer. Gamma recurrence gives

    Gamma(z+n)/Gamma(z)=product_(k=0..n-1)(z+k), n>=0,
    Gamma(z+n)/Gamma(z)=product_(k=n..-1)(z+k)^-1, n<0.

These are meromorphic identities, including at apparent simultaneous poles;
not pointwise division of infinities. With z=d_i*s+f_i, retain each linear
factor d_i*(s-r), r=-(f_i+k)/d_i, raised to its signed exponent. Collecting
like factors gives

    F(s)=epsilon * product_(d,f) Gamma(d*s+f)^E(d,f)
                        * product_r (s-r)^P(r),             (1)

where epsilon=+/-1. Every input occurrence is retained separately in the
certificate, including factors that cancel from the collected expression.
Choosing fractional parts fixes this normal form for the stated recurrence
system. It is NOT a normal form modulo reflection/multiplication identities.

## Complete finite divisor formula

Gamma has simple poles at nonpositive integers and no zeros. Therefore at
every finite point p the signed pole order (positive=pole, negative=zero) is

    nu_p(F)=sum_(d,f) E(d,f) 1_(d*p+f in Z_<=0) - P(p).     (2)

This equals sum_i e_i 1_(d_i*p+a_i in Z_<=0) in the original presentation.
The equality follows factorwise from recurrence; addition handles collisions.
All finite poles/zeros are real rational for these parameters. Formula(2)
is a symbolic infinite-divisor description, not merely a sampled grid.
Requested point queries are a bounded executable observation of that law.

For the inherited F=Gamma(s)Gamma(s+1/2)Gamma(-s)/Gamma(s-1), the output is
(s-1)Gamma(s+1/2)Gamma(-s). The apparent pole at1 disappears, whereas0 and2
remain poles. Erasing the residual polynomial changes the divisor. A negative
slope cannot lose its leading sign: Gamma(1-s)/Gamma(-s)=-s, not s.
For Gamma(s)/Gamma(s-1/3), the compiler retains two DIFFERENT canonical bases
and an explicit rational factor. It no longer has to reject the whole packet,
but does not claim the two bases cancel. Thus earlier integer-shift refusal
is refined, not converted into an unjustified identity.

## Fold, contour and analytic guards

The collected output is a fold of addressed factor occurrences; the expansion
ledger retains multiplicities, direction and numerator/denominator roles.
Equal net divisor is not used to equate arbitrary meromorphic functions.
Equation(1), including its scalar, is what proves equality here. Polynomial
zeros, reciprocal Gamma zeros and Gamma poles are different signed entries.

The new supplied receiver has literal bounded rational inputs and outputs the
normal form plus local signed orders. It does not provide a separating contour,
vertical-tail bounds, Mellin inversion, branch continuation or residues. It
can feed a later contour analysis only through a separately reviewed binding.
The existing numerator-only pole diagnostic retains its original scope.

Primary source: [DLMF5.5.1](https://dlmf.nist.gov/5.5.E1), Gamma recurrence;
[DLMF5.2](https://dlmf.nist.gov/5.2), Gamma poles and absence of zeros. The
new content is the guarded complete occurrence/divisor adapter, not a new
Gamma identity. Exact finite reconstruction tests support the implementation;
the factorwise argument proves (1),(2) for all admitted rational parameters.

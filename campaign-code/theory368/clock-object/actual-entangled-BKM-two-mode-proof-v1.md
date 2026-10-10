# Noncommuting BKM modes on the literal entangled native block

Advisory construction, automatic_promotions=0. This uses the actual unital M3
in the original crossed algebra, its original nonscalar expectation, and a
literal M3 ancilla from the full-metric state proof. It does not replace the
diffuse receiver by a compression or apply the source primitive MLSI theorem.

Use its faithful density rho=I9/2+9B/2, where B=|psi><psi| and
psi=(|00>+|11>+|22>)/sqrt3 in the original U-Fourier basis. The normalized
trace is tr/9. The eigenvalue on psi is5 and on its orthogonal complement1/2.
Take chi=(|00>-|11>)/sqrt2 and T=|psi><chi|. Set

    X=T+T*,     Y=-iT+iT*.

Both are Hermitian, tracezero actual operators in that same M3 tensor M3,
with X^2=Y^2=B+|chi><chi| and [X,Y]=2i(B-|chi><chi|)!=0. They are genuine
noncommuting modes, not labels for commutative scalar Fourier observations.

Define the state-specific BKM inner product on these density tangent modes by

    <K,L>_rho= integral_0^infinity tau(K* (rho+tI)^-1 L (rho+tI)^-1)dt.

The rho lower1/2 makes this integral absolutely convergent. In its spectral
basis the off-diagonal divided difference between5 and1/2 is

    integral_0^infinity 1/[(5+t)(1/2+t)]dt=(2/9)log10.

Each mode has two matching off-diagonal matrix entries, so the actual real
Gram matrix is

    Gram_rho(X,Y)=(4log10/81) I2.

The mixed entry iszero because the two imaginary summands cancel. This gives
an explicit positive two-mode state metric and retains the ordered commutator.
As a separate quantitative guard, the eigenvalue interval[1/2,5] implies

    (1/5)tau(K*K) <= <K,K>_rho <= 2tau(K*K)

for every matrix tangent K in this block. This follows by bounding each
resolvent weight and integrating (m+t)^-2. It is a state-specific finite
inner-product comparison with exact native operands.

The original complete pinching order3 bound still applies to rho and its
original E tensor id, and the partial-transpose negative eigenvalue-1 is
retained. Neither the BKM Gram nor that order inequality computes the full
angular generator on X,Y, identifies a global BKM surface, or proves the
optimal relative entropy-production constant. A supplied actual domain/
generator action and full-state variational comparison remain mandatory.
The source finite endpoint-entropy mechanism now has an actual positive Gram
operand, while its finite primitive receiver guards still fail globally.

This advances the old noncommuting-two-mode operand request on a declared
native block. It does not close that broader facet or any full parent.

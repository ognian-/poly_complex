# The new integral projector acts on the actual special divisor basis

This is a post-construction comparison for tests32 and44, using the actual
cycles in `cm11-new-cycles-proof-v1.md`. It resolves that proof's named
mixed CM/Frobenius comparison without choosing a full integral crystalline
matrix. The global field-of-definition and H1 boundaries remain unchanged.

Choose l≠3,11 and a splitting field for K=Q(ζ11). The Tate module of the
good reduction is rank one over K⊗Q_l, with its ten CM embedding lines.
The actual relation πζ=ζ³π makes π permute these lines by multiplication
by3 modulo11, with nonzero scalar entries. For j=1,2,3,4 that permutation
has no fixed line. Multiplication by an arbitrary CM element is diagonal,
so

    Tr_TlA(πʲ c)=Tr_TlA(Vʲ c)=0       for every c∈K.      (1)

This is an exact trace consequence of the actual semilinear representation;
it neither substitutes a chosen rational companion for an integral lattice
nor determines the individual nonzero scalar entries. Reversing the dual
conjugation convention reverses the permutation and leaves (1) unchanged.

For the divisor Dj with Rosati element uj=πʲ+Vʲ and f_k=1+ζᵏ, the
Abel-curve pairing and cyclicity of trace give

    Dj·(f_k)_*j(C)
       = (1/2) Tr_TlA(f_k† uj f_k)
       = (1/2) Tr_TlA(uj (2+ζᵏ+ζ⁻ᵏ)) = 0.             (2)

Also Dj·j(C)=0 for these j. Thus every signed curve Z_(k,a,b) of
theta-degree one gives the exact actual composition table

                  Θ   D1  D2  D3  D4
    ∫_Z           1    0   0   0   0 .                 (3)

The resulting projector fixes Θ and kills all four new F3 directions.
There is a useful integral conclusion beyond the earlier Z3-basis statement.
Any Frobenius-fixed integral divisor class D is, over Q, a combination
b0Θ+sum bjDj. Equation(3) says b0=D·Z, an integer. Hence the rational
polarization projection restricted to the entire Frobenius-fixed integral
NS lattice is integral. This is the same restriction as the old N/5,
since its curve functional is (5,0,0,0,0). The old N/5 remains nonintegral
on the full H2 lattice; its restriction to this smaller receiver is better.
No assertion that the five displayed divisors form an integral basis at
every prime follows from this argument.

Although all P_Z have the same restriction (3), they have distinct kernels
on full H2. Their actual cycles are still supplied over F243, not descended
as individual integral correspondences to F3. Equality of actions on this
submodule does not provide a descent of Chow cycles. Higher CM11 products
may consume the integral polarization retraction on a factor, but it cannot
create an exceptional Hodge direction or an excluded elliptic H1 arrow.

The checker `cm11_mixed_trace_v1.py` verifies all ten embedding addresses,
all four powers and both conjugation conventions. Power five is a hostile
control: every embedding is then fixed, so the zero-trace argument fails.

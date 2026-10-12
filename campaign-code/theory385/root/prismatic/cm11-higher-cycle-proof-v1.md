# CM11 higher tensors separate arithmetic cycles from characteristic-zero supply

Candidate for independent reconstruction. Use A=Jac(C), C:y²=x¹¹−1,
E:y²=x³−x, the actual p=3 good reductions and the accepted Theory384
H1 characteristic polynomial P(X)=X¹⁰+24X⁵+243. The calculation below uses
rational semisimple Frobenius; its companion matrix is not an asserted
integral geometric marking.

Write the ten roots as alpha*zeta5^i and beta*zeta5^j, where alpha*beta=3,
i,j=0,...,4. Such a pairing can be chosen because alpha^5,beta^5 are roots
of T²+24T+243. The two H1 Newton slopes are1/5 and4/5. In Λ²H1, the
within-orbit pairs have slopes2/5 and8/5, ten each. The25 mixed pairs have
slope1 and eigenvalues3*zeta5^(i+j). Thus

    char_(Λ²F)(X)=(X⁵−243)^5 (X¹⁰−90X⁵+59049)^2.             (1)

The script constructs all45 exterior-square matrix entries and verifies(1)
exactly over Q. It checks varied extension degrees, but the preceding root
formula proves for every positive n that

    dim ker((Λ²F)^n−3^n)=25 if5 divides n, and5 otherwise.    (2)

The other eigenvalues cannot contribute after any extension, by their slopes.
Tate's divisor theorem for abelian varieties over finite fields identifies
these dimensions with the rational divisor-class ranks over F_(3^n).
In particular geometric NS has rank25, and its full rational span is already
defined over F243. This source theorem supplies algebraicity; the linear
algebra alone does not construct equations for those divisors. Coefficients
are Q_l with l!=3 for this Tate interpretation, and rational crystalline
cohomology for the slope assertion. No integral Tate saturation follows.

The original characteristic-zero A has absolute End0=Q(zeta11), with Rosati
conjugation, so its NS_Q has dimension5; the actual five divisors from381
already realize that rank. Smooth-proper specialization injects their classes.
Consequently the special-fibre rational NS quotient by this fixed liftable
span has dimension20. Any nonzero class in that quotient cannot be the
specialization of a divisor on this fixed characteristic-zero A. This is
not an obstruction to changing the lift or to higher cycles. In particular
the ordinary-prime23/67 all-power Tate result must not be transplanted to3:
finite extension creates new Tate weights here. The slope1 count25 itself
also does not make all25 classes Frobenius-fixed over F3.

## An actual higher-degree bridge with sharp retained denominator

The excluded H1 maps do not exclude the following explicit correspondences.
Use the point infinity on C to define its actual Abel–Jacobi image j(C) in A,
the Jacobian theta divisor Theta, and the origin e on E. Define actual integral
algebraic cycles

    Gamma = j(C) × {e} in CH^5(A×E),
    Delta = E × Theta in CH^1(E×A).

Their codimensions give degree-preserving H2 correspondences in both
directions. For eta=[e] in H2(E), the projection formula gives

    Gamma_*(v)=(integral_(j(C)) v)*eta,
    Delta_*(eta)=theta.

The Abel–Jacobi identification of H1(C) with H1(A), with its principal
polarization, implies integral_j(C)(theta)=g=5. One can see the full
functional directly: in a symplectic integral basis x_i,y_i, theta=sum x_i∧y_i,
and j^* identifies these with the dual curve basis, whose pairings are
integral_C x_i∧y_j=delta_ij. Equivalently the usual cohomological Poincare
formula is [j(C)]=theta^4/4!, but we use the actual curve cycle, not division
by24 in a Chow group. Milne's Jacobian theory §6 gives the canonical
polarization and the intersection formula for W^r and translated W^(g−r−1).
The cup-pairing argument also transports by smooth-proper comparison to the
actual good reduction.

Therefore Gamma_*Delta_*=5 Id on H2(E), and N=Delta_*Gamma_* satisfies N²=5N.
The code reconstructs the45-coordinate primitive curve functional and theta
column, checks this identity, and computes the exact denominator of P=N/5
as5. Over Z3, P is an integral rank-one projector represented by a Z3-linear
combination of these actual correspondences. More generally it is integral
at every coefficient prime except5. At5 the specified projector has a literal
1/5 entry, so the denominator is necessary for this retained pair of maps.
This does not exclude different integral splittings from other correspondences.

For comparison the coarser product theta^4×{e} has composition120; using the
actual curve removes the artificial factorial24. The new bridge captures
only the polarization Tate line in H2. It creates no H1 map, no primitive
CM15 switch or transcendental Hodge cycle, and no general producer-span
completion. Nor does it supply the new20 special-fibre divisor equations.
The arithmetic extension and the geometric projector together tell the
compiler precisely which new arrow is legitimate and which purported
characteristic-zero supply is blocked.

# Actual finite ancillary identity compression and the original Gamma clock

The original question was frozen before constructing this port. It uses the
literal receiver `M81(C) tensor Mn(C)`, `N=81n`, normalized trace `Tr/N` and
address `n*vertex+ancilla`. Vertices have the original lexicographic order in
`G=(Z/3)^4`; translations are coordinatewise modulo3, never modulo81. The
native port accepts positive finite n within a256bit integer ingress and
bounded-support rational-real Gram factors. Its mathematical identities hold
for every positive finite n. The implementation stores one identity scalar
and sparse entries, so its work depends on supplied support and81 group
translations, rather than on n identity entries. This is a finite algebra,
not a solid tensor or infinite-ancilla construction.

Write `A=epsilon I+B`, `B=sum_j v_j v_j*`, with epsilon>0. The actual native
rational-real factors are a subset of the complex matrix carrier. For two
sparse-plus-identity matrices,

`(aI+B)(bI+C)=abI+aC+bB+BC`.

All four terms are executed exactly with native addresses; no identity array
is allocated. Adjoint/positivity are retained through the actual Gram input,
and `tau(A)=epsilon+Tr(B)/(81n)>0`. Thus `rho=A/tau(A)` is a faithful density.
The finite matrix proof extends to complex factors, but this literal port
does not add arbitrary complex coefficients or rank-deficient support logs.
Those remain explicit facets of the broader question.

For `U_g` the actual vertex permutation, acting trivially on ancillary
coordinates, define

`E_n(A)=81^(-1) sum_g (U_g tensor I_n) A (U_g tensor I_n)*`.

It fixes the symbolic identity scalar. Each sparse entry is translated to
its exact pair of native addresses. Reindexing the finite group proves
`E_n^2=E_n`; each summand is unital, trace preserving and completely positive,
so the same holds for E_n at every finite n. Its range is the actual fixed
algebra; under vertex Fourier transform it is81 copies of Mn(C), of dimension
`81 n^2`. No scalar probability trace is substituted for this algebra.
The literal constructors check idempotence, unitality, normalized trace,
entry evaluations and matrix products for n7,257 and10^12. Stored rho support
has4 entries and its expected density has324 entries in all three cases.
Generic n1 is a separate valid port; the entangled witness below requires n>=2.

The scalar refresh `Phi_q=q Id+(1-q)E_n`, `0<=q<=1`, is a separate completely
positive witness. It is **not the original Gamma clock**. For u>0 the original
Fourier multipliers `e_s=exp(-u Psi(3s))`, s1..4, are distinct because Psi is
strictly increasing, whereas scalar refresh has one common nonzero multiplier.
Their only possible finite-time identity coincidence is u0 with q1.

## Exact original clock coefficients and actual matrices

The necessary pinned Theory353/354 input is the actual normalized Bernstein
exponent

`Psi(a)=(1/2) integral_0^infinity exp(-x) log(1+3a/(4x^2)) dx`,
`Psi(0)=0`, together with its positive probability law mu_u satisfying
`integral exp(-a t) mu_u(dt)=exp(-u Psi(a))`.

The native clock is the original channel
`T_u(A)=sum_g p_u(g) Ad(U_g tensor I_n)(A)`, where p_u is the positive
subordinated ordinary C3^4 heat law. Positivity and convolution here retain
that necessary source/input theorem; no transcendental numerical receipt
proves them. Native physical source digests are verified on every call.

For a vertex g of Hamming weight h, the exact coefficient of e_s in p_u(g) is

`K_s(h)/81 = [z^s](1+2z)^(4-h)(1-z)^h /81`.

Indeed a nonzero character component sums to2 at a zero vertex component and
−1 at a nonzero one; multiplying the four one-coordinate character sums
proves the polynomial formula. The e0 coefficient is1/81. Summing the kernels
across81 vertices gives1 for s0 and0 otherwise; at u0 their sum is the literal
delta distribution at the identity. Each coefficient block is an actual
sparse-plus-identity matrix on M81 tensor Mn, not just a spectral multiplicity.
The port constructs all five blocks of T_u(rho) and all fifteen quadratic
monomial blocks of its exact square. Coefficientwise it verifies
`E_n T_u(rho)=E_n(rho)` and `tau(T_u(rho))=1`, without allocating nI.

## A native entangled Gram orbit and exact entropy

For n>=2 take the actual vector `v=e_(vertex0,ancilla0)+e_(vertex1,ancilla1)`
and `P=v v*`. Its81 translated vectors have mutually disjoint two-entry
supports and squared norm2. Thus `P_g=2 Pi_g` for81 pairwise orthogonal
rank-one projections and

`E_n(P)=(2/81)Pi`, `Pi=sum_g Pi_g`, `rank Pi=81`.

The native exact products check `P^2=2P`, `(E_nP)^2=(2/81)E_nP` and
`P E_nP=E_nP P=(2/81)P`. The original clock produces
`T_u(P)=sum_g p_u(g)P_g`, so its eigenvalues on the actual orbit are2p_u(g),
and it is zero on the complement. With
`Z=epsilon+2/(81n)`, the density eigenvalues are
`(epsilon+2p_u(g))/Z`, one per g, and `epsilon/Z` repeated `81n-81` times.
The expected density has `(epsilon+2/81)/Z` repeated81 times and the same
complement. These matrices commute. Consequently the exact relative entropy is

`D_tau(T_u(rho)||E_n(rho))
 = [sum_g f(epsilon+2p_u(g))-81 f(epsilon+2/81)]/(81n epsilon+2)`,
`f(x)=x log x`.

The Hamming shell multiplicities are1,8,24,32,16. This is a closed native
formula for the actual original clock, retaining the full probability orbit
and zero/complement sectors. It is not a formula for an accidentally substituted
scalar refresh. At fixed epsilon the numerator is independent of n: scaling
by `81n epsilon+2` makes this witness's entropy profiles equal across finite
n. Thus these companion n receipts are one mathematical family, not independent
training examples or evidence that bigger n improves the optimal complete rate.

A100decimal numerical check compares the four matched principal Gamma/E1 rate
formulas with their defining positive integrals to less than10^-90, and checks
actual probability normalization/positivity and the displayed entropy at
u1/2 and3/2 for all three new n values. These are highprecision numerical
checks, not outward-rounded interval certificates or formal proofs. The exact
blocks and written spectral/entropy derivation carry their stated separate
authority. No global optimal entropy constant, arbitrary complex native Gram
port, rank-deficient log adapter, infinite amplification, diffuse trace bridge
or standing benchmark discharge follows.

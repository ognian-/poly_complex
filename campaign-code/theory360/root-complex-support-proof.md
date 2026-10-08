# Actual complex entanglement, support logarithms and the initial entropy wall

This is the root's receiver-local construction, following the frozen question
in `root-prospective.json`. The algebra is the actual finite deck carrier
M_(81n)(C), n>=2, with trace Tr/(81n), group G=(Z/3)^4 acting by translation
on its first factor, and the inherited original five-block Gamma semigroup.
No identity regularization, arbitrary-density theorem, optimal complete
constant or infinite algebra is substituted. All logarithms below use the
positive support; coefficients are in Q(i), computed inside Q(zeta12).

Fix a nonzero g in G and positive rational alpha,beta,gamma. Put
v=alpha|0,0>+i beta|g,0>+gamma|0,1>, M=||v||^2 and N=81n. Then
rho=(N/M)vv* is an actual normalized density of rank one. Its two nonzero
ancillary columns are independent because beta*gamma>0, so its Schmidt rank
is two. Set sigma=E(rho)=81^-1 sum_h U_h rho U_h*. The term h=0 proves
rho<=81 sigma, hence supp(rho)<=supp(sigma). This support statement does
not require faithfulness on the ambient algebra.

Use the normalized Fourier matrix with entries chi(k)/9 and the fixed
embedding omega=exp(2pi i/3), i=exp(pi i/2). In the character k block the
unnormalized vector is w_k=(alpha+i beta omega^(-k.g),gamma). The density
sigma has block (n/M)w_k w_k*, with zero on the other n-2 ancillary rows.
Its support projector is w_k w_k*/||w_k||^2. Since k.g takes each residue
27 times, its positive eigenvalues, each of multiplicity 27, are

    n, n(1+sqrt(3) alpha beta/M), n(1-sqrt(3) alpha beta/M).

They are strictly positive, with the rational lower bound
n*((alpha-beta)^2+gamma^2)/M, because sqrt(3)<2. Thus sigma has rank81 and
ambient kernel dimension N-81. The implementation checks the actual sparse
physical matrices, normalized traces, nonzero commutator [rho,sigma], all81
projector identities, every Fourier block and all6561 coherence addresses.
Its finite ancillary integer budget is explicit, and it allocates no dense
identity. The formula D(rho||sigma)=log(N)-sum_lambda(lambda/(3n))log(lambda)
follows because the pure normalized state weights each block by its squared
Fourier norm divided by M. The three displayed weights sum to one.

The actual Gamma rule on coherence (k,l) is multiplication by
exp(-u Psi(3 Hamming(k,l))), where Psi is the original clock in the Mellin
proof. The 9 phase-pair templates and the 81 addressed vectors determine
every full complex matrix entry. The five block counts are
81*(1,8,24,32,16). These data retain the original generator, rather than
replacing it by scalar refresh. Complete positivity follows from the actual
finite-group heat mixture, not from matrix-entry agreement alone.

For any t>0 the finite-group heat walk has positive mass at every h: each
coordinate has positive probability of every residue, and the four
coordinates are independent. The original clock has S_u>0 almost surely
for u>0, since its Laplace transform tends to zero at infinity. Therefore
the mixture also assigns positive mass p_u(h) to every h. The translated
vectors U_h v span the rank81 support of sigma, as also follows from the
nonzero Fourier vector in every character block. Hence Gamma_u(rho) has
rank81 and exactly the support of sigma for every u>0. On this fixed finite
support both logarithms and their generator pairing are finite.

There is nevertheless an actual initial entropy-domain obstruction. The
original Levy density, independently derived from the positive logarithmic
integral, is

    nu(t)=(1/(2t)) integral_0^infinity exp(-x-4x^2 t/3) dx, t>0.

For h!=0 the generator's jump coefficient is
kappa_h=integral_0^infinity heat_t(h) nu(t) dt. It is strictly positive and
finite. Near zero heat_t(h)=O(t) for a nonidentity displacement, while
nu(t)<=1/(2t). For t>=1 the substitution x=y/sqrt(t) gives nu(t)<=C t^-3/2.
Thus the generator on this finite carrier is the finite sum of positive
nonidentity conjugation jumps. Let P project onto v, Q=supp(sigma)-P, and
rho'_0=sum_(h!=0) kappa_h(U_h rho U_h*-rho). Then

    A=Q rho'_0 Q=sum_(h!=0) kappa_h Q U_h rho U_h* Q

is strictly positive on Q: otherwise a nonzero vector in Q orthogonal to
all translated vectors would contradict their support span. In particular
K=Tr(A)/N>0. Each nonzero h also gives a genuinely new vector, because its
ancillary-one component moves from vertex0 to h.

Finite-dimensional analytic perturbation gives the N-1 zero eigenvalues of
rho the expansions u*a_j+O(u^2), where the positive a_j are the eigenvalues
of A on Q; the other ambient zero modes stay zero. The lone positive
eigenvalue stays positive. Consequently

    D(Gamma_u(rho)||sigma)=D(rho||sigma)+K*u*log(u)+O(u).

The sigma term is analytic on its fixed support. The initial right entropy
production is therefore +infinity. A finite initial support-log generator
pairing is unavailable for this actual complex entangled rank-deficient
family, although relative entropy itself is finite and positive-time
production is finite. A faithful epsilon regularization would alter this
domain question and must be a separate producer. This does not determine
the best complete entropy constant; general complex densities and diffuse
domains remain explicit parent obligations.

Hostiles retain epsilon=0, nonzero g, positive beta and gamma, the normalized
trace, n>=2, exact original clock, canonical coefficients and literal input
sort. Source cards, zero displacement, collapsed Schmidt rank, ambient
faithful-log assertions and arbitrary complex-density casts are rejected.
The exact receiver data and these written analytic conclusions have separate
authority. Independent reconstruction is required before root promotion.

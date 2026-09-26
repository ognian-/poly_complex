# Theory279 — character-kernel spectra and controlled logarithmic covers

Main mathematical construction, pending independent review. Positive real
weights are spectral decorations; only positive integer weights give the
specified integral group-ring boundary. No nonabelian approximation is claimed.

## 1. Three kernel subgroups replace a diagonal coordinate choice

Let G=(Z/N)^2, N>=2. For an integral matrix A with nonzero determinant,
let u and v be its two row characters on G, and put chi=(u,v,uv).
Write K_i=ker chi_i, k_i=|K_i|, K_0=ker u intersect ker v, k_0=|K_0|,
n_i=N²/k_i and h_i=k_i/k_0. The matrix need not be invertible modulo N.
Every pairwise K_i intersection and the triple intersection equal K_0.
For weights w_i>0 the finite Laplacian eigenvalues are

    lambda(g)=product_i |1-chi_i(g)|^(2w_i).

Retain zero eigenvalues separately and define pdet as the product over
T=G minus union_i K_i, with empty product1. Inclusion-exclusion gives

    rank = N²-k_1-k_2-k_3+2k_0.                         (1)

On K_j the restriction of chi_i, i!=j, has kernel K_0 and image order h_j.
The roots-of-unity identity product_(zeta^n=1,zeta!=1)|1-zeta|²=n²
therefore gives the exact factor contributions

    P_i=product_(g in T)|1-chi_i(g)|²
       = n_i^(2k_i)/(h_j h_k)^(2k_0),                 (2)
    pdet(lambda)=product_i P_i^w_i.                  (3)

Indeed start with G minus K_i, then remove K_j minus K_i and K_k minus K_i.
These removed sets are disjoint because K_j intersect K_k is contained in K_i.
The argument includes trivial characters and T empty. No division by a zero
eigenvalue occurs. This extends the diagonal formula without selecting a
Smith basis that would forget the distinguished u,v,uv directions.

For integer weights this equals the pseudodeterminant of the actual integral
Gram matrix. For real weights (3) is a positive-real spectral formula, not
an assertion of an integer chain boundary.

## 2. A logarithmic approximation theorem with a quantitative guard

Each P_i is a positive integer. To see the point missing from a generic weak
convergence argument, its factors are algebraic integers in Q(zeta_N), and
every Galois automorphism permutes T by g->ag for a unit a modulo N. Thus
P_i is a rational algebraic integer; positivity excludes zero. Also h_j>=1,
so (2) gives P_i<=n_i^(2k_i). Consequently

    0 <= log(pdet(lambda))/N²
      <= 2 sum_i w_i log(n_i)/n_i,                   (4)
    nullity/N² <= sum_i 1/n_i.                      (5)

For a sequence A_N with fixed positive weights and all three character
orders n_i(N)->infinity, the normalized pseudodeterminants tend to1 and
the normalized nullities tend to0. These conclusions do not require A_N
fixed or invertible modulo N. For a fixed nonsingular A, each nonzero row
ell satisfies n=N/gcd(N,ell_1,ell_2), hence n grows linearly in N and (4)
has error O_A,w(log N/N).

The infinite Haar multiplier for every nonsingular A has logarithmic integral
zero, by the single-character circle integral, so this controlled limit
equals its positive Fuglede–Kadison determinant1. The proof is the explicit
bound (4), not an interchange of weak convergence with the singular log.
The ordinary finite determinant remains zero and must not replace pdet.

## 3. Three escaping characters do not give full spectral convergence

For the entire finite image measure to approach Haar, the right condition is
escape of *every* fixed nonzero Fourier mode: for all h in Z² minus0,
A_N^T h is not0 modulo N eventually. Indeed the Fourier coefficient of the
image probability is exactly the indicator of A_N^T h=0 mod N. Necessity
and sufficiency follow from characters and uniform approximation by
trigonometric polynomials. For a fixed nonsingular A this condition holds.
Since the base multiplier is continuous, it implies convergence of every
bounded continuous spectral observer, including heat at fixed time.

This condition is strictly stronger than the three-order guard in (4).
Take A_N=((1,0),(2,N)), along N coprime to6 tending to infinity. Then
u=z, v=z², uv=z³ on the finite quotient, and all three orders equal N.
Every infinite A_N map is surjective, but finite images lie on the fixed
one-dimensional subtorus v=u². Their limiting spectral law is the circle
product |1-z|^(2a)|1-z²|^(2b)|1-z³|^(2c), not in general the A2 Haar law.
Here K_i=K_0 has size N, rank=N²-N and pdet=N^(2N(a+b+c)). Thus normalized
logarithmic determinant convergence survives even when full spectral-law
convergence fails. Exact moment companions below distinguish the two laws.
For weights(1,2,1), their first moments are18 on the circle and16 on T²,
as the constant coefficients of the respective Laurent Gram polynomials.

Conversely A_N=diag(1,N) gives the zero finite boundary for every N, although
every infinite law is still the same A2 law. This violates the guard because
the second character has order1. Infinite degree/trace preservation alone
therefore supplies neither the finite logarithmic nor the finite weak limit.

## 4. Meaning for fold, RDIC and search

The resolved divisor/measure packet determines the infinite asymptotic law;
the addressed character-kernel packet determines these exact finite ranks
and logarithmic products. They are complementary observers, not a collapse
of finite incidence to a determinant. All Fourier annihilators are needed for
full distributional convergence, whereas three growing orders suffice for
this product's logarithmic determinant. The operator is still a two-term
ordinary-degree complex. No AC move graph is inferred from a torus spectrum.

Finite tests reconstruct actual integer Gram matrices and characteristic
polynomials independently of (1)-(3), retain multiplicities, and include
same-determinant/different-kernel and dynamic-aliasing controls. Main admission
requires independent proof review, not just those tests.

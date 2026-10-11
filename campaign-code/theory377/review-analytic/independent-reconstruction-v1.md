# Independent analytic reconstruction, Theory377

This is skeptical advisory review, not root admission. The input seal and all
25 primary-source spans were byte-checked. No old computation was replayed:
the earlier base reset, spectrum, cusp realization and original damped identity
are necessary inputs to the new arguments. `automatic_promotions=0`.

## Contact asymptotics and moving state

Write a=u/2. After factoring h from each eigenvalue, the exact midpoint mesh
is h^-2. Integrating (pi²n²+4pi n v)^(-a) gives
(pi²n²)^(1-a)/(4pi n(a-1)). Multiplying by 2n and summing produces precisely
c_u pi^(1-u) zeta(u-2)/(u-2). The absolute midpoint error, divided by h^(2-a),
is at most 2c_u pi^-u h^-2 zeta(u-1). Thus the author's relative error e is
correct. The exact multiplier differs from its power law by a relative amount
at most d=4u/(3pi²h), uniformly over every label and 3<u<=4.

For the toral sum use mesh h^-1/2 and the common q_3 envelope. The exterior
annulus estimate can be made explicit: in scaled annulus [R2^j,R2^(j+1)]
there are O_ell(hR²4^j+1) lattice points, and each summand is
O((R2^j)^-3). After division by h and summation the tail is O_ell(R^-1)
for h>=1. Compact uniform continuity in (u,x,y) finishes the Riemann argument.
The determinant-one ell scaling gives radial integral (4pi)^-1 int q_u(s)ds.
This is uniform in u in [3,4] and fixes ell>0.

With delta=u-3 tending to zero, delta*zeta(1+delta)->1 and hence
Zc/Zt ~ K h^(-1/2-delta/2)/delta. Finite delta*sqrt(h)->kappa implies
delta log(h)->0; kappa=0, finite positive kappa and kappa=infinity give
central masses 1, K/(K+kappa), 0. At u=3 itself the trace diverges. These
statements do not exchange the trace limit with its divergent endpoint.

The TV normalization estimate is also sound. If A and B are finite positive
measures, then TV(A/A(1),B/B(1))<=||A-B||_1/B(1); applying this to midpoint
and binned integral measures gives the stated e+d(1+e). Sampling inside each
bin with B's conditional distribution preserves TV exactly because the bins
are disjoint and the reverse binning is a deterministic left inverse.

The zeta-tail integral sandwich proves delta log n => Exp(1). For fixed N,
P(n<=N)<=delta*sum_(n<=N)1/n times a bounded factor, hence tends to zero.
Conditionally on n, the copy/n CDF differs from the uniform CDF by at most
1/n, giving joint weak convergence and asymptotic independence of the copy
coordinate. It cannot give TV convergence: each discrete copy/n law gives
mass one to a countable set, while Lebesgue measure gives that set mass zero.
The moving diagonal receiver and full multiplicities are essential.

## Selection, fractional inversion, and influx

Substituting e^-cx f(x) into the original damped identity and dividing by its
normalizer gives the selected kernel e^-cy k(y) and exponent
u[Psi(c+b)-Psi(c)]. A rate b is shifted to b+c. The first moment is finite
because Psi'(c)<=1/(2c). This checks the missing first-moment hypothesis in
2609.24681v1/main.tex:1007--1111 on the selected receiver; that source proof
still cannot be transferred to the unselected infinite-mean law.

For 0<r<1, x^(1-r)e^-bx is bounded uniformly for b>=1, and the integral
term is bounded by u Gamma(1-r)/2. At x=0 its integrable y^-r singularity is
part of the actual feature, not a discarded endpoint. The identity follows
by truncating the nonnegative test and then taking the monotone limit of
each side. Inverse weighting after taking the operator would give a different
feature and is not used.

For a finite signed measure mu, F(b)=int phi_(c,b,0)dmu obeys F=O(b^-1),
F'=O(b^-2). The fractional representation uses
I_-^r F(b)=Gamma(r)^-1 int_0^infinity t^(r-1)F(b+t)dt.
Differentiating first makes the iterated integral absolutely convergent:
I_-^(1-r)(I_-^r F)'=I_-^1 F'=-F. This is the relevant inversion; simply
writing I_-^(1-r)I_-^r F would require an integral of F that need not exist.
Analyticity for Re b>0 follows from local dominated differentiation. Zeros
on a dense subset of [1,2] force G identically zero, hence F zero. Finally
H'=-u Psi'(c+b)H and H(0)=mu([0,infinity))=0 imply H=0. Thus the bounded
infinite feature kernel is characteristic on all probability measures,
including measures with an atom at zero. Finite truncations are not covered.

For a positive continuous p and 0<a<b, renewal gives
xp(x)=u int_0^x k(x-z)p(z)dz. On the compact interval the input points z<a
contribute J_a(x)>0. Fubini over a<=z<=x<=b gives the corrected drift
d_a(x)=u p(x)^-1 int_a^x k(x-z)p(z)dz. Replacing d_a by x leaves exactly
Z_ab^-1 int_a^b J_a(x)f(x)dx, strictly positive for f>0. For p=e^-x and
k=e^-y this becomes d_a=x-a and residual a E f. Both legs in the outer
product must use this entire corrected feature; an independent copy is
needed when randomizing its integral representation. This establishes an
identity and PSD feature family, not hard-selection characteristicness or
a uniform a-down-to-zero resolvent theorem.

## Finite bits, CDF termination, and the changed-law coupling

A finite-string output has countable support, including under almost surely
finite random running time. Its TV distance from either continuous law is
one. The correct finite table compares Q_*P with the implemented categorical
distribution. Running maxima preserve a uniform eta error from a monotone
CDF. Downward dyadic rounding adds at most 2^-b at each of m internal
boundaries. Mass differences telescope, so their l1 norm is bounded by
2m(eta+2^-b). The author's TV and bounded-Lipschitz bounds follow.

The q<1/2 moment estimate is independently recovered from Campbell's formula
for the finite jump Poisson measure and subadditivity. In low t coordinates,
int b^-q U(db)=(c²)^q epsilon^(1-2q)/(2(1-2q)); its divergence at q=1/2
is genuine. This is a marginal tail bound and has a different range from
the coupling below.

For the interval CDF recursion the monotone integrand F_n contributes at
most H0*d by telescoping its cell oscillations, and the h oscillation
contributes at most H1*x*d. A previously bounded uniform F_n error is
multiplied by int_0^x h<=1. Finite K and a sufficiently fine mesh therefore
terminate, after allocating the independent Poisson, gamma-CDF and h
evaluation errors. Positive computable parameters and actual enclosing
gamma/h evaluations are required. The proof supplies such an algorithm in
principle. Neither this review nor the author packet implements a practical
outward sampler or supplies its measured bit complexity.

For the gamma random measure use Levy intensity
u mu(dt) exp(-z) dz/z and mark value z v(t). Each marginal is finite almost
surely because int log(1+v(t))mu(dt)<infinity. The identical low contribution
is literally the same finite random variable, hence cancels. Campbell's
formula and |sum z_i|^p<=sum |z_i|^p give the coefficient u Gamma(p) in (4).
The low unmatched residual has integrand (1-e^-t)t^-2p=O(t^(1-2p)), which
is integrable precisely throughout the asserted 0<p<1 range. No marginal
p-moment or subtraction of infinite random values is used.

The author's unqualified observer sentence needed correction. For
f(x)=x^p, 1/2<=p<1, both marginal expectations are infinite, although the
coupled increment is integrable. The root's append-only
analytic-proof-qualification-v1.md correctly restricts ordinary expectation
differences to bounded or both-marginal-integrable p-Hölder observers. This
qualification is necessary for admission of the observer corollary.

The Thorin total-mass separator is exact for epsilon=2^-20,T=16:
epsilon+e^-epsilon-1<epsilon²/2<e^-16. Consequently theta<1/2. Since
Psi(lambda)/log(lambda) tends to the Thorin mass, the literal laws differ.
This does not imply any positive quantitative TV lower bound or classify
their possible Fox-H representations.

## CP reset and original fixed-space obstruction

The inherited base CP floor b(s) is on the marked flat joint receiver.
For s<=1, b(s)<=C s^-2 e^-c/s; for s>=1, b(s)<=1 and k(s)=O(s^-1/2).
Thus alpha_R=int b(s)k(s)ds/s is finite and positive. On each compact Levy
cutoff, (1-b)(Id-R_s) is a nonnegative selfadjoint Markov generator and its
semigroup is UCP and trace preserving. Its spectral limit is
Psi(lambda)-alpha_R on the centered basis and zero on constants; nonnegativity
comes from the CP decomposition on each cutoff, not from an unsupported
Bernstein subtraction. Spectral convergence gives strong L2 convergence;
positivity at every matrix level and trace preservation pass to the limit.
On a finite tracial algebra the positive trace-preserving limit is normal.

The commuting reset factor mixes the processed state with its own unchanged
ancillary marginal tensor 1. Convexity followed by data processing gives
the claimed e^-u alpha_R relative-entropy decay. A different fixed ancillary
reference or fixed-B expectation cannot be substituted. For the actual
free-generator H, Q_u H=e^-u Psi(1) H and tau(H²)=1/2. The expansion of
(1+epsilon H)log(1+epsilon H) has second coefficient tau(H²)/2, so the
production/entropy ratio tends to 2Psi(1). The displayed interval is sound;
optimality and the optional derivative of the sharp CP floor remain open.

The original unamplified receiver's fixed range really has dimension 81
(theory354-independent-review.md:206--210 and the original construction).
Heat intertwining maps each of 82 independent fixed projections into that
range. Linear injectivity is therefore impossible. This argument applies
neither after an undeclared ancillary enlargement nor to a noninjective map
or a restricted finite subsystem. It is a bounded route obstruction.

## Full marked reference coupling and its direction

Frullani gives the extra intensity u theta log(B2/B1); the extra Y density
is the mixture of Exp(R) for log-uniform R in [B1,B2]. Defining
G1=G2+sum(extra Y) gives the Gamma(A,B1) marginal and the same physical X.
The old jumps remain independent of this G1, so both scalar chart laws are
correct. Coarsening is deterministic only on the refined space retaining
the old/extra information.

There is a useful marking clarification. To reproduce the *full* B2 chart's
original Thorin mark law, also draw b~U/theta independently for each extra
jump, retain whether b came from the low part or an atom, and preserve R.
The marked intensity is u U(db) 1_[b,B2](R) dR/R times Exp(R). Splitting
at B1 yields exactly the old and extra independent intensities. Conditional
on the total count, the standard untagged B2 list uses the exchangeable
interleaving of those two lists. Alternatively retain both tagged lists;
this is a declared enlargement of the B2 marked chart. An old-first list
with tags erased is not the iid ordered B2 chart. Since R is retained,
R<=B1 versus R>B1 recovers the split almost surely.

For k extra jumps, coarsening on positive coordinates is
C(g2,y,z)=(g2+sum z,y). Its derivative kills each vector e_zj-e_g2.
The refined graph metric is positive definite, while the pullback of any
old positive definite metric through C vanishes on these k directions.
Therefore a positive-probability event k>=1 obstructs full-metric isometry
or an invertible smooth flow across reference change. The claimed equality
of physical sums and determinant-one *within-stratum coordinate replacement*
does not avoid this kernel. A regular conditional forward kernel exists on
these standard Borel spaces, but no effective conditional sampler from an
already supplied G1 has been constructed.

## Additional actual guard probes used in the coverage supplement

For any nonnegative selfadjoint L and c>0 put Psi_c(lambda)=Psi(c+lambda)-Psi(c).
Monotonicity and concavity give
0<=Psi(lambda)-Psi_c(lambda)<=Psi(c). Thus
1+Psi_c <=1+Psi <=(1+Psi(c))(1+Psi_c). For every m>=0, functional calculus
gives equality of the L2 graph domains of Psi(L)^m and Psi_c(L)^m, with
graph-norm comparison factor at most (1+Psi(c))^m. On any positive spectral
value, however, Psi_c(lambda)<Psi(lambda), since the original Levy measure
is strictly positive. Equal domains therefore do not intertwine the two
generators. This is an actual narrow answer to a selected graph-domain
probe. The source's weak-star bounded analytic estimate is in operator norm
on the von Neumann algebra (2609.22898v1:340--433), so this L2 proof does not
supply its missing sector/resolvent bound.

If smooth positive gap branches lambda_1(h),lambda_2(h) cross at h0 with
unequal first derivatives, then substituting any differentiable clock u(h)>0
in exp(-u(h)Psi(lambda_i(h))) preserves a derivative difference
-u(h0) exp(-u(h0)Psi(lambda(h0))) Psi'(lambda(h0))
  [lambda_1'(h0)-lambda_2'(h0)].
The u' terms cancel because the branch values agree. The same conclusion
holds for the subordinated-generator gap u(h)Psi(lambda_i(h)). Consequently
the critical time change does not smooth an existing transverse minimum-gap
crossing; the source's interval/derivative guards remain necessary.

Finally, ordinary scalar positive coordinates and a normalized measure do
not determine integral cycles, branes, primitive operation laws or forcing.
The tests in the coverage supplement state the exact output interface and
the absent registered producer for each such attempted composition. They
are blocked compositions of these particular new analytic producers, not
unrestricted impossibility results, source imports, independent solutions
of 953 questions, or authority to close any broader parent.

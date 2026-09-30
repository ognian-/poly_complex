# Theory339 — all finite actual-current heat orders and forcing Mellin continuation

Baseline `0bf3b5e4c062cf6dea2a504aee0be67dadee5f11`; prospective questions
commit `96fd22705`; frozen blind packet SHA256
`c3dd0334815551377e8fb933102b352ec9266a6cf1f8f3cdb57cea1842b86744`.
Necessary input pins are:

| Input | SHA256 |
| --- | --- |
| `theory336-pole.md` | `db862ce1f25a47f994c3297b08f5952d5e9e3250ecd192e417cce358a047ba9a` |
| `apoly/theory336_pole.py` | `06b06980af6d06c853a75d41805922c8e975f078fee34b03210a04df55bb814d` |
| `theory337-pole.md` | `f6338fdd8096e75694b8df3ad7e714b8ed3adf011d1676c6169b051099de4efe` |
| `apoly/theory337_pole.py` | `ee5e47535ce01f675294f1dcb3177969690c2d55477bdd6a0cd0edc80abb1785` |
| `theory338-pole.md` | `60de0c2dbe7cf12c92f6a1c1829174233d87916c048fe5365326efee68ccfb2b` |
| `apoly/theory338_pole.py` | `33da986050d01d098778dc628da85598088d415ee0633f21f5281f45dafd118b` |

This fresh native reconstruction is advisory pending root-local adjudication;
`automatic_promotions=0`. Its later corpus role is not independent evidence.
Scope: the same actual normalized Abel chart of `S_a`, positive orientation,
inherited sheet and circular PV, marked coordinate star, supplied noneffective
cube and compact interior force. Fix either relative or absolute boundary
family in every degree. The mass is exactly1. Every metric, density, form
minor, nonlinear test-chain term, cutoff derivative and lower normal jet is
retained. No trace zeta theorem, determinant, numerical cutoff integral,
effective or degeneration-uniform radius, global Kummer metric, old A1
identification, cycle/regulator or spectral endpoint admission is claimed.

## 1. Exact finite normal-jet reduction, with no principal-symbol replacement

Use the actual coordinates `Y=(x,u)=(Re zeta,Im zeta,Re tau,Im tau)` of336,
`Omega=(-L,L)^4`, and `A_B,q=1+Delta_B,q` of338, for fixed `B=relative`
or `absolute`. The entire selected force is still

`F_Y(w)=F_z(Abel^*w)`,                                  (1)

where `F_z` acts using `star_flat,z(conjugate v)` and the original circular-PV
contacts. Equivalently, the actual degree-dependent metric density is
`M_q=det_R(J)*exterior_q(G^-1)`, `G=J^T J`, and the natural transported
coefficient force is `T_q(M_q^-1 rho C_q)`. The marked star has not become
the metric star, and no coefficient matrix commutes through a derivative.

The finite distribution chain rule and compact tangent integration by parts
give the exact representation

`F_Y=sum_(|alpha|<=J) partial_x^alpha delta_0(x) tensor a_alpha(u)`,
`a_alpha in C_c^infinity(R2;C^binom(4,q))`.               (2)

Here J is0,2,3 for the actual ordinary divisor, R_Q and H respectively.
All coefficients in (2) are defined by (1), not sampled at nu0. The support
lies strictly inside Omega; extension of its tangent coefficients by zero is
smooth and compact. The representation is unique, by testing independent
normal Taylor monomials times arbitrary tangent tests. Thus the coefficient
recipe below does not depend on how temporary tangent test derivatives were
eliminated. We also retain exactly338's complete order2 correction

`F_H-dF_R=T_2[rho*M_2^-1*dR-d(rho*M_1^-1*R)]`.            (3)

Applying the theorem to this correction is legitimate with J2; it is not
permission to replace the selected H force by dF_R.

## 2. Every coefficient from normal moments and the shifted tangent generator

The Fourier convention is `hat f(k)=int exp(-ik.Y) f(Y)dY`, inverse factor
`(2pi)^-4`. With Hermitian pairing linear in the first argument put

`g_alpha_beta=pi^-1 int_R2 exp(-|v|^2)
                      (iv)^alpha conjugate((iv)^beta)dv`,
`d_alpha_beta=(|alpha|+|beta|)/2`, `D=Delta_tan-1`.         (4)

Coordinate parity gives `g_alpha_beta=0` if either alpha_j+beta_j is odd.
Every surviving d is an integer from0 toJ. In particular there are no
half-integer powers, including those tempting top/lower odd-order crosses.
The exact Gaussian factors are

`g_alpha_beta=i^|alpha|*(-i)^|beta|
 product_(j=1)^2 [(alpha_j+beta_j)! /
  (4^((alpha_j+beta_j)/2)*((alpha_j+beta_j)/2)!)]`          (5)

when both coordinate sums are even. All surviving g are real; they need not
be positive individually. Their matrix is a Gaussian Gram matrix, and the
finite square energy remains positive. A top symbol alone does not determine
lower coefficients.

Expanding the finite normal Fourier square, rescaling `xi=t^-1/2 v`, and
using tangent Parseval gives, for all t>0, the exact whole-space identity

`E_0(t)=(4pi)^-1 sum_(alpha,beta) g_alpha_beta
               t^(-1-d_alpha_beta) <a_alpha, exp(tD)a_beta>`. (6)

Terms with g0 are omitted, not actual lower force coefficients. The scalar
mass factor e^-t is included in D: `(Delta-1)^n=sum_l binom(n,l)
(-1)^(n-l) Delta^l`. This mass changes subleading coefficients and cannot
be dropped as though it only regulated large time.

For every finite n>=0 define

`C_k=(4pi)^-1 sum_(alpha,beta; n=k-J+d_alpha_beta>=0)
           (g_alpha_beta/n!)*<a_alpha,D^n a_beta>`.       (7)

This defines **all** k>=0, retaining every pair of the entire finite jet and
every tangent derivative and mass contribution needed at that order. Reality
follows by conjugating and interchanging alpha,beta. C0 is the Gaussian norm
of the orderJ principal polynomial; the subsequent C_k need not be positive.
Their symbolic compact tangent integrals are not numerically supplied.

## 3. Arbitrary finite remainders on the actual mixed-boundary receiver

Fix any integer N>=0. For a surviving pair let d=d_alpha_beta. If
`K=N-J+d>=0`, Taylor-expand its tangent pairing through K. The Fourier
multiplier of D is `-(1+|eta|^2)`, and the scalar integral Taylor remainder
for y>=0 is bounded by `y^(K+1)/(K+1)!`. Therefore

`|<a_alpha,[exp(tD)-sum_(n=0)^K t^n D^n/n!]a_beta>|
 <= t^(K+1)/(K+1)! * (2pi)^-2 int (1+|eta|^2)^(K+1)
                 |hat a_alpha(eta)| |hat a_beta(eta)|deta`. (8)

The last integral is finite because all tangent coefficients are Schwartz
in Fourier space. Multiplying by t^-1-d gives `O(t^(N-J))`. If K<0, no
term belongs in the expansion. The entire unexpanded pairing is bounded,
and `d<=J-N-1`, so its `O(t^-1-d)` is also `O(t^(N-J))` for0<t<=1.
There are finitely many pairs. Grouping their Taylor terms by k proves

`E_0(t)=sum_(k=0)^N C_k t^(k-J-1)+O(t^(N-J))`            (9)

for **every finite N**, not only N<=J. Constants depend on N, parameter,
full force and compact support. This is an asymptotic expansion, not a
convergent Taylor series or a degeneration-uniform estimate.

For the actual B receiver, each real increasing wedge uses the correct
products of Dirichlet/Neumann image kernels from338. On compact support K
at positive distance from the faces, every image other than the direct
Gaussian has a nonzero uniformly separated displacement. Differentiating
both sides at most J times in the normal variables gives the same inherited
bound

`E_B(t)-E_0(t)=O(t^(-2-J)exp(-c_K/t)), c_K>0`.            (10)

This fixed derivative order suffices for every N: arbitrarily many tangent
heat Taylor terms do not differentiate the image error to arbitrarily high
normal order. The right side is smaller than every fixed power. Equations
(9)–(10) prove on the actual supplied operator

`E_B(t)=sum_(k=0)^N C_k t^(k-J-1)+O(t^(N-J))`             (11)

for every finite N. The coefficients agree for relative, absolute and337's
all-component Dirichlet receiver on this **same interior force**. This does
not identify domains, eigenbases, spectra or global geometry.

For t>=1 the actual spectral basis of338 and `lambda_n>=1` give

`E_B(t)=sum exp(-t lambda_n)|F_Y(e_nI)|^2
       <=exp(-(t-1))*E_B(1)<infinity`.                  (12)

Finite-order force coefficients grow at most polynomially, so E_B(1) is
finite. This controls all complex infinity Mellin integrals, with logarithmic
derivatives uniformly on compact s sets. Relative/absolute harmonic modes
remain mass-shifted; no zero-mode inverse has been silently taken.

## 4. Forcing Mellin continuation, poles and reciprocal-Gamma values

Initially, for `Re(s)>J+1`, the absolutely convergent spectral series equals

`Z_B(s)=Gamma(s)^-1 int_0^infinity t^(s-1)E_B(t)dt
       =sum lambda_n^-s |F_Y(e_nI)|^2`.                 (13)

For every N the exact subtraction is

`Z_B(s)=Gamma(s)^-1 [sum_(k=0)^N C_k/(s+k-J-1)
 +int_0^1 t^(s-1)(E_B(t)-sum_(k=0)^N C_k t^(k-J-1))dt
 +int_1^infinity t^(s-1)E_B(t)dt]`.                    (14)

The first remainder integral is holomorphic for `Re(s)>J-N`, by (11),
including arbitrary logarithmic derivatives on compact subsets. The last
integral is entire by (12). Two finite subtractions agree on their overlap:
integrating each newly subtracted monomial restores exactly its rational
term. Hence arbitrary finite N patches (14) into a meromorphic continuation
on the **entire complex plane**. This argument derives the continuation
from actual forcing energy; no heat-trace or determinant theorem enters.

Before Gamma normalization the only possible poles are simple at
`s=J+1-k`, with residue C_k, k>=0. Reciprocal Gamma is entire, with a
simple zero at each `s=-m`, m>=0, satisfying

`1/Gamma(s)=(-1)^m m! (s+m)+O((s+m)^2)`.                 (15)

For completeness this is obtained from `Gamma(s+m+1)=s(s+1)...(s+m)
Gamma(s)` and `Gamma(1)=1`: at s=-m the product has its unique zero and
the other m factors multiply to `(-1)^m m!`. Thus every nonpositive pole
cancels, regardless of whether its C_k is zero. The only possible poles of
Z_B are the finite set

`p=1,...,J+1`, `Res_(s=p)Z_B=C_(J+1-p)/(p-1)!`.          (16)

A positive pole occurs iff its displayed coefficient is nonzero. The
leading `p=J+1` is guaranteed by the nonzero actual top symbol. The lower
ones are possible, not promised. At every nonpositive integer the exact
continued value is

`Z_B(-m)=(-1)^m m! C_(J+1+m)`.                          (17)

The entire remainder in (14) is multiplied by a reciprocal-Gamma zero;
it contributes zero at -m. No value in (17) is a positive current norm.
For real s<=J+1 the original positive Mellin integral still diverges,
and its leading endpoint divergence remains `(C0/J!)*log(1/epsilon)`.

Equations (10) and (12) also show the Mellin transform of
`E_relative-E_absolute` is entire before normalization. Thus
`Z_relative-Z_absolute` is entire and vanishes at every nonpositive
integer. The same comparison holds with337 Dirichlet. This is a precise
local-boundary-independence receipt, not an equality of whole Mellin
functions or spectra.

## 5. Same actual specialization and an adapter-sensitive subleading hostile

The leading coefficients are exactly337/338, without altered density or
wedge factors:

| Actual force | J | C0 | First residue |
| --- | ---: | --- | --- |
| ordinary divisor | 0 | `W/(4pi)` | `W/(4pi)` |
| R_Q | 2 | `pi*|a4|^2*T/576` | `pi*|a4|^2*T/1152` |
| H | 3 | `pi*|a4|^2*T/384` | `pi*|a4|^2*T/2304` |

Here `a4=A[-4]/r=-3ia/[2(a-1)(a+1)^2]`, `r=t'(nu)=R0(nu)`,
`T=int|rho|^2dnu`, `W=int|rho|^2/|r|^2dnu`; they remain symbolic. This
proves the extension is about the actual current and not an arbitrary
finite normal distribution substituted for it.

One actual subleading coefficient exposes why retaining only C0/top jets
is insufficient. For R put `c(nu)=-pi*A[-4](nu)/6` and
`beta=X_sigma_sigma(0)=2(a^2-1)/a^2`. Its full Abel coefficient has order2
normal vector

`B2(u)=c(nu)*rho(nu)/|r(nu)|^2*(dY0-i*dY1)`              (18)

and the entire normal-order1 term is

`B1(u)*partial_zeta delta`,
`B1(u)=-2*beta*c(nu)*rho(nu)*r(nu)/|r(nu)|^2
                                  *(dY2-i*dY3)`.        (19)

Derive (19) directly from (1): applying the full q1 pullback to the vector
`dbar_sigma` gives normal coefficient alpha2 and tangent coefficient
`alpha1*b`, `b=X_sigma`. On D, `alpha2=1+O(sigma^2)`,
`alpha1=r+O(sigma^2)`, `b=beta*sigma+O(sigma^3)` and
`tau=t(nu)+(r*beta/2)*sigma^2+O(sigma^4)`.
The tangent adapter's linear normal coefficient alone consumes one of the
two normal test derivatives; `B*partial_sigma^2 delta` retains its Leibniz
term `-2*(partial_sigma B)|D*partial_sigma delta`. The nonlinear tau
test-chain term consumes both derivatives and is tangent order1, normal
order0; compact tangent integration by parts keeps it in a0. The original
R lower contact is also order0. There are no other normal-order1 terms:
the normal adapter has no first normal derivative, and normal chi is1.
Finally the tangent measure conversion is `du=|r|^2dnu`. This yields (19)
along the **whole divisor**, not only at the center.

The top/zero normal Gaussian cross is zero: the holomorphic quadratic
symbol has nontrivial angular degree, so `int e^-|v|^2 m(v)^2dv=0`,
`m(v)=(iv0+v1)/2`. Every top/order1 cross is odd. Consequently (7) gives
exactly

`C1_top-only=-1/(32pi)*int(|B2|^2+|grad_tan B2|^2)du`,
`C1_full-C1_top-only=1/(16pi)*int|B1|^2du
                 =pi*|beta|^2*|a4|^2/72*U>0`,
`U=int |r(nu)|^2|rho(nu)|^2dnu`.                         (20)

The real wedge norms of both displayed complex vectors are2. In the last
identity `|c|^2=pi^2|a4|^2|r|^2/36`, including the actual root/density
factors. Positivity follows from nonzero beta,a4,r and nonzero compact rho.
Thus the top-only force has the same C0 and first residue but a strictly
different second residue at s2. The full C1 itself can have cancellation
between the two terms; we do not guarantee that this possible second pole
is present. Neither T nor U has been numerically evaluated.

Exact central pure-normal order1 tangent rows of336 reconstruct (19) at
nu0 for three rational-complex parameter probes; their row digest remains
recoverable. Those companions verify algebra, not the all-divisor proof.

## 6. Receiver, authority and strongest next frontier

`apoly/theory339_pole.py` exposes `fixture`, `receive_packet`, `analyze`,
`execute`, `certificate`; sort boundary
`AbelAllOrdersMellinInput -> NativeAbelAllOrdersMellin`, executor intent
`all-orders-Abel-Mellin`. Three literal modes are all-orders,
mellin-continuation and top-only-hostile. Parameter/current/boundary and any
literal finite nonnegative expansion order are accepted only under all
unchanged branch, carrier, PV, mass, pairing, full-jet, cutoff and authority
guards. Full formula arrays are reconstructible by `coefficient_family(J,N)`
and canonical JSON SHA256 receipts, not copied into each packet. Full336
PV transport and338 defect have their own reconstruction digests.

The native written proof and finite exact recipes remain separate authority
classes. No finite mode census, learned proposal, literature resemblance or
Lean shadow proves (8)–(17). Root alone integrates and promotes.

Debt narrowed: arbitrary finite heat orders, all full-jet coefficients,
entire-plane forcing Mellin continuation with a finite guarded pole set,
explicit nonpositive values, boundary-independent local coefficients, and an
actual adapter-sensitive next-residue separator. Unchanged: strict negative
spectral admission, global realization, geometric order-zero source and all
standing hard benchmark gates.

The strongest next local frontier is a **variable-full-force differential
response calculus**: polarize (6) for two actual currents, retain the338
degree-dependent defect, and construct coefficient-level de Rham Ward
identities/obstructions for the full mixed-energy matrix under cutoff and
metric variation. Equation (20) supplies a concrete nonzero adapter term
that any such identity must carry. Explicit invariant subleading formulas
for H and the order2 correction, or a genuinely degeneration-uniform
family with effective geometric control, remain open successors. A generic
Fox H representation or trace determinant does not discharge these native
obligations.

## 7. Post-freeze exact-source challenge

Only after the native proof/code/tests above were frozen, actual mirrored
primary passages of `2512.16681v2` were read, with source/archive/passages
pinned in `theory339-corpus-pole.md/json`. The source's all-orders twisted
trace shape, finite subtraction and explicit Gamma ratios challenge the
observable, remainder, shift and normalization boundaries. They do not
supply any actual polar-force coefficient, mixed-boundary image derivative,
all-negative-integer formula or adapter-sensitive residue. The native
Fourier/Taylor proof, mass1 infinity bound and Gamma recurrence survive
without a trace-to-current cast. This subsequent source role is the same
evidence family, not independent reconstruction; automatic_promotions=0.

# Theory304 — exact sampled response reconstruction, with nonuniform probe certificates

Baseline: commit `1e4646c5e`; the native incidence and rational positivity
guards are those of Theory301. This record adds an exact sample-to-pole
producer, not a noisy-sample version of Theory302's conditional enclosure.
Authority is written all-size mathematics plus exact rational companions;
`automatic_promotions = 0`. No corpus source is used in this derivation.

## The sample-to-native theorem

Fix the known two-port incidence with m addressed triangle apices, positive
rational heights, rational horizontal positions, distinct known positive
rational codes c_i, and a positive rational intervention e. Put

    a_i = 1/(2h_i),  mu_i = 1+e c_i,  lambda_i = a_i/mu_i,
    w_i = (1-p_i,p_i)^T,  S_i = a_i lambda_i w_i w_i^T,
    D = sum_i a_i w_i w_i^T + (sum_i h_i)L/2,
    L = [[1,-1],[-1,1]],
    R(z) = zI-D-sum_i S_i/(z-lambda_i).

At a separated probe, **2m arbitrary distinct strictly negative rational
matrix samples determine and reconstruct the complete response and every
addressed apex exactly.** Neither poles nor residues are supplied. A native
response with collisions is still determined as a rational matrix response,
but the separated inverse refuses to assign the colliding addressed apices.
No minimality of the 2m sample count is asserted.

The crucial scalar is not an arbitrary response entry. With 1=(1,1)^T,
normalization 1^T w_i=1 and L1=0 give

    H(z) = [1^T R(z)1-2z]/z
         = [-sum_i a_i-sum_i a_i lambda_i/(z-lambda_i)]/z
         = -sum_i a_i/(z-lambda_i).

Thus H is strictly proper. At each distinct pole its residue is minus the
sum of the positive stiffnesses in that group, so no native pole cancels in
H. If there are k distinct poles, H=P/Q with Q monic of degree k,
degree(P)<=k-1 and gcd(P,Q)=1. All negative sampling points avoid Q's roots.

### Exact interpolation and uniqueness

For each k=1,...,m, solve the rational linear equations

    P(z_j) - H(z_j) sum_(r=0)^(k-1) q_r z_j^r = H(z_j) z_j^k,
    P(z) = sum_(r=0)^(k-1) p_r z^r,
    Q(z) = z^k + sum_(r=0)^(k-1) q_r z^r.

Keep the first unique solution with gcd(P,Q)=1 and Q nonzero at the samples.
For native data this is exactly the true k. Indeed two strictly proper
rational functions of denominator degrees at most m that agree at 2m
regular points have cross-multiplied difference of degree at most 2m-1,
with 2m distinct zeros. The difference vanishes identically. At the minimal
degree, coprimality and the monic convention then make the coefficient
solution unique. This also proves that a lower degree cannot falsely absorb
a positive-residue native pole.

Now reconstruct the four entries of the matrix polynomial

    N(z) = Q(z)(R(z)-zI),  degree(N_ab)<=k.

Interpolate each entry at k+1 of the samples, then check it at every remaining
sample. Since 2m>=k+1, these coefficients are determined. Factor Q exactly;
the rational-native implementation requires k distinct positive rational
roots. Extract

    D = - coefficient_(z^k) N,
    S_lambda = -N(lambda)/Q'(lambda).

The full rational expression is checked against all supplied samples. The
constant block has not been discarded. If k=m, apply Theory301's exact native
inverse: symmetry, positive total residue, rank-one normalization, positive
height, bijective prescribed-code matching, and **rebuilt D equality** are
all required. The produced geometry reproduces the whole rational matrix
expression, not only its scalar contraction or sampled entries.

The scalar uniqueness argument applies also when comparing two native
responses with different collision patterns but the same bound m. After
their scalar functions agree, their reduced denominator Q agrees because
every native pole is visible. Multiplying their matrix difference by Q gives
a degree-at-most-k polynomial matrix vanishing at 2m>=k+1 points. Hence the
entire responses agree. A separated m-pole response cannot be matched by an
m-apex collision response. Its geometry is then unique by the native inverse.

### Active schedule corollary

Theory301 proves that any binomial(m,2)+1 distinct positive interventions
include a separated probe for any fixed positive stiffnesses and distinct
codes. At each intervention acquire 2m distinct negative-frequency samples.
The reconstruction detects the visible pole count without pre-extracted
spectral data. Consequently at most

    2m [binomial(m,2)+1]

exact matrix samples suffice to recover the fixed rational native geometry,
assuming access to the prescribed interventions. This is a worst-case
sufficiency bound, not an adaptive minimax or sample-optimal theorem.

## What the producer certifies, and the alias control

The output certifies the existence and uniqueness of a native rational model
matching the exact samples. If the external apparatus is known to implement
that model, this is its complete response. Samples cannot authenticate an
unrestricted external response. For any sample nodes z_j and positive b away
from the recovered poles,

    R_alias(z) = R(z) + [prod_j(z-z_j)/(z-b)^(2m+1)] L

agrees at every sample and even has the same scalar H, but differs away from
the sample set. This rational, symmetric alias retains the leading zI-D
asymptotic but lies outside the native simple-pole degree bound. It is an
explicit falsifier for an unguarded black-box identification claim, not a
counterexample inside the stated native class.

A second control adds a nonzero constant multiple of L to all matrix samples.
The scalar pole reconstruction is unchanged, but native constant-energy
verification rejects it. A third changes one matrix sample by L; the scalar
again remains unchanged while the common-denominator check rejects it. Thus
the scalar reduction is a pole producer, never the full native certificate.

The fixture with stiffnesses (2,3), codes (1,2), has a collision at e=1 and
separates at e=2. It tests sample-derived degree reduction and the changed
probe, not an assumed pole packet. Additional rational examples use unequal
heights, nonconsecutive codes, signed horizontal positions and nonuniform
negative-frequency nodes. The literal `construct(request)` accepts only
epsilon, codes, samples, has m<=8 and 512-bit rational input caps, and returns
no numerical stability or unrestricted apparatus-provenance assertion.

## Unequal-stiffness compact-domain design certificate

For arbitrary prescribed positive rational stiffnesses and distinct positive
rational codes, let

    delta(e) = min_(i<j) |a_i/(1+c_i e)-a_j/(1+c_j e)|.

Unlike Theory303's equal-stiffness law, poles may cross in the design domain.
On any prescribed rational interval [l,u] with 0<l<u, put

    M_i = a_i c_i/(1+c_i l)^2,
    K = max_(i<j)(M_i+M_j).

The derivative of each pole has absolute value at most M_i. Each pair gap
is therefore (M_i+M_j)-Lipschitz, including at a crossing, by the reverse
triangle inequality. The minimum of finitely many K-Lipschitz functions is
K-Lipschitz: pick an active pair at one point for one inequality and interchange
the two points for the reverse inequality.

For the uniform n-subinterval grid of mesh h=(u-l)/n, evaluate every gap by
exact rational arithmetic and let G be the largest grid value. Every point
lies within h/2 of a grid node, including near the endpoints. Therefore

    G <= max_(e in [l,u]) delta(e) <= G+K h/2.

This is a rigorous bounded interval certificate for the global optimum on
the stated compact domain. It needs neither a fixed pole order nor a guessed
active pair. It supplies a concrete rational probe and arbitrarily narrow
certificates as n increases; the callable implementation caps n at4096.
The control a=(2,3), c=(1,2), [l,u]=[1/10,4] includes the interior collision.
The equal-stiffness optimum from Theory303 is independently enclosed as a
compatibility check, not used to prove the general bound. No exact optimizer,
optimal noise criterion, or global optimum over every positive intervention
is claimed. Stiffnesses here are supplied design inputs; learning them before
experimental access remains a separate problem.

## Residuals and reopening conditions

Exact sample-to-pole extraction is now available within the rational native
class; Theory302's **noisy** sample-to-certified-pole step remains open.
Closely separated poles can still make interpolation badly conditioned.
Rounded floats, positive or duplicate frequency nodes, insufficient samples,
irrational roots, repeated roots, wrong addresses, non-rank-one residues and
false constant blocks do not pass the bounded receiver. An unsupported root
class is a receiver limitation, not a global geometric nonexistence result.
Unknown incidence, missing physical mass access, arbitrary analytic responses,
model provenance, sample optimality and unrestricted probe optimality remain
debts. Reopen noisy extraction only with certified rational error intervals,
quantified separation and an actual sample-to-root enclosure argument.

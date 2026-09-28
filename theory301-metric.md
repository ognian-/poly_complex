# Theory301 — finite active observations recover folded triangle geometry

Authority: written exact theorem in a named native incidence model; rational
implementation and hostile reconstruction companions. No automatic promotion.

## Native model and changed observer

Keep Theory300's addressed unit base and m independent positive-height triangle
apices (p_i,h_i), a_i=1/(2h_i), w_i=(1-p_i,p_i)^t. More than two triangles on
the base is an abstract complex, not an embedded planar surface. Its stiffness
blocks are A=diag(a_i), B_i=-a_i w_i^t and
D=sum a_i w_i w_i^t +(sum h_i)/2 [[1,-1],[-1,1]].
We do not change that geometry or stiffness. We change hidden mass to
m_i(epsilon)=1+epsilon c_i with distinct known positive addressed codes c_i.
Boundary mass is identity. Schur elimination gives the full two-port response

R_epsilon(z)=zI-D-sum_i S_i/(z-lambda_i),
lambda_i=a_i/m_i, S_i=a_i^2/m_i w_i w_i^t.

This is a new native measurement, not extra sampling of the old response.
All unsigned residues have positive 1^t S_i 1, so a pole cannot cancel.

## Exact inverse theorem

If the m poles are distinct, set r_i=1^t S_i 1. Then uniquely

m_i=r_i/lambda_i^2, a_i=r_i/lambda_i,
h_i=lambda_i/(2r_i), w_i=S_i 1/r_i,
p_i=(w_i)_2, c_i=(m_i-1)/epsilon.

These identities follow directly from 1^t w_i=1. The distinct prescribed codes
recover addresses, not merely an unordered list. Thus a complete rational
response determines all native metric parameters within this known model.
Conversely the inverse checks positivity, distinct poles, symmetric rank-one
normalized residues, bijective prescribed code matching, and the rebuilt D.
These checks reconstruct the entire rational response, including its constant
block. Matching poles and residues with an arbitrary D is insufficient.

## Deterministic finite-probe theorem

For a pair i!=j, collision is
a_i-a_j+epsilon(a_i c_j-a_j c_i)=0.
This affine polynomial is not identically zero: simultaneous vanishing would
force a_i=a_j>0 and c_i=c_j. Each pair excludes at most one epsilon.
Consequently any binomial(m,2)+1 distinct positive probes include a response
with m distinct poles. This is an all-size proof, not a sampled genericity
claim. The rational implementation enumerates probes1,...,binomial(m,2)+1,
stops when the full response has m poles, then uses response-only inversion.

Theory300's passive-isoresponse triples (-1,0,1) and (-5/7,-3/7,8/7), all at
height1/2, separate under codes(1,2,3) and epsilon1. A hostile collision control
uses a=(2,3), codes(1,2): epsilon1 collides, epsilon2 recovers both apices.

Independent review supplies sharpness for arbitrary ordered probe lists.
Take distinct prime codes c_i and a_i=c_i/(c_i+1), hence
h_i=(c_i+1)/(2c_i). The pair(i,j) collides exactly at
epsilon=1/(c_i*c_j). Unique prime factorization makes these
binomial(m,2) positive parameters distinct. List all of them before
epsilon1, which is not a collision. The first successful complete
separation then requires exactly binomial(m,2)+1 probes. This proves
sharpness of the arbitrary-list guarantee, NOT an adaptive minimax
lower bound or optimality of a particular measurement strategy.

## Fold, rank and residual meaning

The passive fold forgot moments beyond order two in equal-height groups.
Addressed mass intervention separates the hidden eigenspaces and recovers
each rank-one residue. Thus additional native structure can remove an exact
fold residual without pretending it was already zero. Incidence/chain degree,
metric length and spectral pole remain different typed coordinates. This
finite exact receiver does not prove a discrete-Lie extension or global
inverse problem. Unknown incidence, noisy pole estimation, uniform numerical
conditioning, and physically unavailable interior mass access remain debts.
The next natural question is stable recovery under quantified separation,
not another passive-response uniqueness claim.

# Theory302 independent metric review

Advisory receiver-local review at baseline
`94f9a7e84d457e9683410ca150048c79d39b0bdc`;
`automatic_promotions=0`. The Theory302 corpus packet was completed first.
No source theorem is used to prove the metric statements reviewed here.

Verdict: accept the submitted conditional enclosure theorem and the
small-probe conditioning obstruction. No mandatory repair was found.
The authority is deliberately conditional: no pole-extraction algorithm,
existence of a native geometry in compatible intervals, or stronger
pole-residue instability is proved.

## 1. Interval/error transfer is correct on the declared receiver

Let the actual 2x2 residue S differ entrywise from its centre S~ by at most
delta. The total r=1^t S1 uses four entries, so its error is at most4delta.
The second row sum t uses two entries, so its error is at most2delta.
No rank-one or symmetry assumption about the approximate centre is required;
the actual native residue is part of the external premise.

For positive lambda and r, independently reconstructing Theory301's
identity S=a²/mu*w*w^t, 1^t w=1 and lambda=a/mu gives

    mu=r/lambda², a=r/lambda, h=lambda/(2r), p=t/r.

The code's positive pole interval squared by endpoint multiplication is
exactly [lambda_min²,lambda_max²]. Division by a positive interval uses
its reversed reciprocal endpoints. Four endpoint products correctly handle
a numerator interval that is negative or crosses zero. Hence every
reported box contains every actual parameter satisfying the input premise.
Correlations between r,t,lambda are forgotten only in the conservative
direction; no independence assumption is needed for these outer bounds.

The code interval is obtained by the affine known map (mu-1)/epsilon.
If every row contains just one prescribed code and the resulting codes
are distinct, every native realization in the boxes has that assignment.
This is a sufficient uniqueness test, not a complete bipartite-matching
algorithm: unresolved can include cases where a stronger joint test would
decide the labels. Overlap or positivity rejection likewise rejects this
certificate, not all possible geometry.

The local Lipschitz statement follows directly from the rational formulas
on the guarded region. For example their partial derivatives in(lambda,r,t)
are

    d mu=(-2r/lambda³, 1/lambda², 0),
    d a =(-r/lambda², 1/lambda, 0),
    d h =(1/(2r), -lambda/(2r²), 0),
    d p =(0, -t/r², 1/r).

Positive lower bounds for lambda,r,epsilon and finite upper bounds for
the coordinates bound these derivatives and the code derivative. The
discrete label decision additionally needs a code margin. The proof does
not hide an unguarded inverse condition number.

## 2. Conditional success must not become existence

The non-rank-one residue [[1,0],[0,1]] at pole1 with code1 has total2 and
therefore passes the singleton-code box check. It cannot be the native
single-apex residue, since its rank is2. The module returns only
`native_realization_certified=false`, exactly as required.

The conditional procedure does not receive a constant energy block at all.
Therefore it cannot check the native D reconstruction. This is intentional,
not a hidden omission in a claimed realization theorem. The separate
Theory301 exact inverse does perform rank-one, symmetry and full-D checks.
An approximate row may be nonsymmetric because of entry errors, while the
true residue can still be symmetric. Enforcing exact centre symmetry here
would wrongly reject some legitimate uncertainty data.

I independently tested an empty code candidate set and two rows with the
same singleton candidate. Both stay unresolved and make no realization
claim. Interval compatibility alone is never advertised as an existence
proof. The input premise must not be erased when this service is exposed
through a construction interface.

## 3. Independent perturbation checks

A separate harness reconstructed the native formula directly, without
calling the submitted or inherited `forward` implementations. For each
batch b=0,...,11 it used

    epsilon=(b+1)/7, codes=(2,5,11,17),
    p_j=(-1)^(j+b)*(b+2j+1)/(j+2), h_j=(j+2)/3,
    j=0,1,2,3.

It shifted each pole centre by alternating plus/minus10^-8 and perturbed
the four residue entries by alternating signed10^-8, retaining those
same certified radii. All48 reconstructed native rows have the correct
unique address, and every p,h,a,mu lies in its reported box. This tests
actual off-centre data, not only centred exact observations. The independent
cross-zero signed-division control gives

    [-2,3]/[2,5]=[-1,3/2].

These finite checks accompany the unbounded interval argument; they do not
prove extraction stability from samples or completeness of a matching rule.

## 4. Small-probe obstruction and a guarded stronger bound

I independently formed both native stiffness constant blocks and Schur
responses for the two triples. Their D blocks agree, and their matrices
A_i=w(p_i)w(p_i)^t-w(q_i)w(q_i)^t sum to zero. Since every height is1/2,
a_i=1, and at z=-1 the unsigned resolvent contribution is
w_iw_i^t/(2+epsilon*c_i). This verifies the submitted sign and exact gap.
The coefficient is

    (1/4) sum_i c_i ||A_i||_max=199/196,

whereas the addressed max-coordinate distance is3/7. Therefore a uniform
inverse Lipschitz estimate in this one-sample metric is impossible as
epsilon tends to zero. This is a comparison between actual native inputs,
not between fake residue arrays.

The same reconstruction yields a small optional strengthening. At z=-t,
t>=0, the exact difference is

    -epsilon*t sum_i c_i A_i /
       [(1+t)(1+t*(1+epsilon*c_i))].                  (1)

For each positive code the denominator is at least(1+t)², and
4t<=(1+t)². Thus the same199epsilon/196 bound holds uniformly on the
ENTIRE negative real frequency axis, including zero. The submitted
compact-negative-set statement is a valid weaker consequence. This
review-level strengthening still concerns response values on that real
axis; it is not an estimate in the stronger full pole-residue metric,
complex-near-pole topology, or a noisy pole-extraction algorithm.

There is consequently no conflict with Theory301's exact full-response
identifiability for each fixed positive epsilon. The full residues can
retain order-one distinctions while their combined weak response values
nearly cancel. Observer strength and geometry recovery must keep their
specified data metric.

## 5. Validation and unchanged obligations

The submitted ten tests passed in0.083s in the audited absolute runtime.
The independent48-row perturbation checks, empty/repeated-code controls,
signed interval control, direct constant-block/Schur reconstruction and
the exact bound calculation passed. A first independent harness compared
expanded and factored SymPy expressions structurally; changing that final
assertion to an exact expanded-difference identity completed the check.
This was a harness representation issue, not a mathematical counterexample.

Reviewed input and implementation hashes are in the JSON. No atlas/config,
source mirror or submitted code was changed. Remaining debt includes native
existence from uncertain data, stable extraction of poles/residues from
boundary samples, unknown incidence, analytic/geometric flow, and every
broader benchmark comparison. Future interfaces should preserve the
external-native-response premise and the exact observer metric explicitly.

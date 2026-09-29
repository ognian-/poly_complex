# Theory319 — independent metric/rank/Smith review

Advisory skeptical review at baseline
`1d72a693f0d4f70f5b0ef6819bb10860c16190ac`; automatic_promotions=0.
Reviewed `theory319-metric.md`, `apoly/theory319_metric.py`, its six tests,
the narrow Lean kernel, and only the inherited ruler/elimination inputs
necessary for the new proof. No implementation was changed. This reviewer
previously owned the disjoint Hodge/source lane; this is not an independent
discovery of the metric construction.

## Verdict

No mathematical blocker found in the stated weighted SOS, local bound,
rank-change, small coefficient-repair or integer singular-stratum claims.
Their mathematical scopes are separated correctly. The finite service is
narrower than the written results: it accepts rational epsilon in [0,8],
rational points in a prescribed local box, and a compatible approximate
Gram. It does not expose a general Smith-form or integer minimization
solver. Keep that distinction in operational publication.

## 1. Weighted jet: reconstructed from the native constraints

I substituted X=1+a t^2, Y=t+b t^2, s=1+t into all three literal
Theory318 constraints, independently obtaining their t^2 coefficients

    f1=-a+b+1, f2=-a-3b-1, f3=2a+1.

The exact identity 3f1+f2+2f3=4 and the displayed weighted SOS hold as
polynomial identities in a,b,mu. Symbolic differentiation gives the
transverse Hessian

    H=[[2mu+4,2mu],[2mu,10mu]], det H=8mu(2mu+5).

For mu>0, its first leading minor and determinant are positive. Solving
the two stationary equations gives exactly the manuscript's a,b, and
substitution yields 4mu/(5+2mu). This proves the stated unique minimum;
the matrix is not just an observed numerical Gram. At mu=0 the energy
is (2a+1)^2/2 and b is genuinely unconstrained. The claimed rank drop
and the nonunique equality stratum are correct.

The weighted native Jacobian has rank two for epsilon>0 and rank one at
zero. The unweighted dependence is witnessed by (3,1,2), as claimed.
No claim that these three constraint rows are independent is needed.

## 2. Universal local modulus and equality reconstruction

I reconstructed the all-variable elimination identity with the literal
constraints and the stated x0,y0,c1,c2; the symbolic residual is zero.
For epsilon>0, apply ordinary Cauchy–Schwarz to the two vectors

    (-c1/epsilon,-c2/epsilon,1),
    (epsilon F1,epsilon F2,F3).

Their pairing is g(s). This gives the denominator
1+(c1^2+c2^2)/epsilon^2, not the unweighted denominator. The inherited
bounds C1(d),C2(d) are valid on the entire real box with 0<d<=1/4:
s stays positive, all inverse powers are bounded, and |2s-1| has the
stated upper bound. The lower estimate on g/(s-1)^2 is also valid because
(1+1/s)^2/2 decreases for s>0.

Thus equation(4) is an all-real-points theorem, independent of any optimizer
or grid. Its d-to-zero limit simplifies exactly to 4mu/(5+2mu).
The supplied second-order polynomial path has that limiting quotient and
lies in every sufficiently small box; the limiting sharpness claim follows.
The constant for a fixed positive box radius is not proved optimal, and
the manuscript does not require that stronger conclusion.

For epsilon>0, zero weighted energy forces all three native constraints
to vanish. Elimination then gives s=1 in this box and F1=F2=0 gives
X=1,Y=0, recovering the inherited marked stop. At epsilon=0, X^2+Y^2=1
with arbitrary s gives zero energy, including the stated nearby non-stop.
There is no division by zero or false equality reconstruction in that
stratum. Uniformity for epsilon>=epsilon_min>0 follows either from the
displayed monotone coefficient or directly by comparison of energies.

## 3. Dependent-row coefficient repair

On symmetric Gram coordinates (G11,G12,G22), the coefficient map is

    [[epsilon^2,0,0],[0,2epsilon,0],[0,0,1],
     [epsilon^2,0,1]].

The fourth row is exactly the first plus the third. Its rank is three
away from zero and one at zero, with two-dimensional zero-stratum kernel.
For compatible coefficient errors, the displayed inverse for epsilon>0
is correct. Taking error (1,0,0,1) already forces G11 correction
epsilon^(-2), proving the lack of any uniformly bounded inverse near
zero. The implementation instead computes the residual from its supplied
Gram and fixed target, so compatibility is automatic and checked.

At zero it changes only G22; the unobserved entries are retained. For a
symmetric correction C, its maximum absolute row sum delta bounds
|x^t C x| by delta times ||x||^2. The exact Sylvester tests in the code
prove G-mI positive definite. Therefore the repaired Gram has floor at
least m-delta>0. Congruence by diag(epsilon,1) gives the physical floor
(m-delta)min(epsilon^2,1). At zero only this physical floor disappears;
there is no confusion with latent positivity.

This coefficient-map experiment is not the weighted ruler Hessian itself.
The manuscript explicitly keeps those receivers separate, correctly.

## 4. Integer Smith factors and singular minimization

For a positive integer n, det D_n=704n^2. The gcd of its entries is

    4 gcd(12n^2,4n,5)=4 gcd(n,5).

The equality follows by considering divisibility by five; no other prime
can divide the inner gcd. Hence the invariant factors are
4gcd(n,5) and 176n^2/gcd(n,5), with the required divisibility between
them. This is a complete two-by-two Smith argument, not extrapolation
from the ten generated examples. At n=0, D0=diag(0,20) has cokernel
Z plus Z/20. The finite-order formula must not be evaluated as a limiting
cardinality, and the manuscript correctly avoids that.

At zero the integer energy is

    20u2^2+2b1u1+2b2u2+b1^2+b2^2.

If b1 is nonzero, a signed integer ray in u1 makes it unbounded below.
For b1=0, completing the square in u2 gives nearest integers to -b2/20;
all u1 remain free. For integer b2, ties occur exactly when b2 is
10 modulo20. These claims require no identification with the geometric
ruler energy and no positive-definite Schur inverse at zero.

## 5. Executed validation and authority limits

The six existing unit tests passed. An independent temporary diagnostic
(sent to the interpreter on standard input, no source file changed) used
SymPy for the full symbolic SOS, stationary equations, native path
coefficients, Jacobian dependence, elimination identity, local coefficient
limit and coefficient-map ranks. All passed.

Additional exact rational corroboration:

- 2,250 native box points: epsilon in {0,1/7,1/2,1,2,8}, radius in
  {1/16,1/8,1/4}, all125 combinations of coordinate offsets
  {-d,-d/2,0,d/2,d}; every local slack was nonnegative.
- 200 positive integer matrices: independent SymPy Smith forms matched
  both invariant factors, plus the separate zero matrix stratum.
- 201 zero-stratum integer boundaries b2=-100,...,100: nearest-integer
  minimizers matched exhaustive bounded checks; all10 tie cases retained.
- Return/input copy-isolation check passed.

The finite grid and integer ranges corroborate the algebra; they do not
replace the all-variable proofs above. No general floating-point behavior,
condition-number optimality, rank-changing analytic family of metrics, or
global ruler bound was claimed or tested.

`./lean-env.sh lake env lean EnvLean/Theory319Metric.lean` exited zero.
The four displayed results have only propext, Classical.choice and
Quot.sound as reported axioms, with no sorryAx. They formalize the
denominator-free weighted SOS/bound, zero-stratum jet identity, and the
separate Chern-root twist identity. They do not formalize the local-box
analysis, uniqueness/reconstruction, repair estimate or Smith theorem.

## Reviewed byte pins

```text
f5af4be8030a35e94115e1b91336867bf13ab003a1e6a9d2239cb7400f2b817f  theory319-metric.md
fc37450c247988ee0a8f789fbac8a523de5d0d9c1025782ea9094d55e1774a86  apoly/theory319_metric.py
eb10c679f5055f74175c5e5e9589e3ab925be6c32bd247cf20bdc22e63dda420  tests/test_theory319_metric.py
57421d6b49f623fede33e978767e17bf55b7dbac7a8fab5d9fa9a26e3d1e7fb0  env-lean/EnvLean/Theory319Metric.lean
7d309a02cdd90bdc298e24f5dc4578b9ec156b4db9fb2606c8e37ba10ac7c4ea  apoly/theory318_ruler.py
e2d0f1e3f3fbcc180e88b47e6157a7f004778db242ae799026107c60dd1cdea8  theory318-ruler.md
bcac02ee0c5e395da4a764aeea8994ad9caaf41b87336336d845fcb51de54406  apoly/theory318_metric.py
```

Recommendation: admit the stated written/finite/formal scopes separately
after main adjudication. No implementation correction is requested by
this review.

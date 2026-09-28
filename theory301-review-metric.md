# Theory301 metric — independent skeptical review

Verdict: **accept the named exact finite-model theorem after one executable
boundary correction**. The final target hashes are in the JSON. No automatic
promotion, numerical-stability claim, unknown-incidence inverse, or adaptive
minimax lower bound is accepted.

## Independent mathematical reconstruction

For the triangle with marked base `(0,0),(1,0)` and apex `(p,h)`, h>0, the
gradients of its barycentric functions, in base/base/apex order, are

    (-1,(p-1)/h), (1,-p/h), (0,1/h).

Multiplying their Gram matrix by the area h/2 gives the native Dirichlet
stiffness. With `a=1/(2h)`, `w=(1-p,p)^t`, its hidden block is a, the
base-to-hidden coupling is `-a*w`, and its boundary block is
`a*w*w^t+(h/2)*[[1,-1],[-1,1]]`. This derivation independently checks the
geometric realization, not just a repeated matrix assertion. Summing
independent triangles gives the stated blocks.

For hidden mass `mu=1+epsilon*c`, the Schur complement of `z*M-K` is

    zI-D - sum_i (a_i^2/mu_i)*w_i*w_i^t / (z-a_i/mu_i).

I verified the one-triangle identity symbolically from the gradient energy.
Each residue has positive `1^t*S*1`, including when p lies outside the unit
interval, so no pole cancels. At a separated pole lambda, r=`1^t*S*1`
satisfies `r=a^2/mu`, `lambda=a/mu`, hence

    mu=r/lambda^2, a=r/lambda, h=lambda/(2r), w=S*1/r.

Distinct known codes identify addresses via `(mu-1)/epsilon`. The converse
also needs symmetry, rank one, normalization, the exact code bijection and
the rebuilt constant D; the code checks all of these. Its input format
already fixes the leading term to zI. It is not a parser for an arbitrary
rational response with unknown polynomial part.

The collision equation is affine in epsilon and not identically zero under
positive a and distinct codes. The union of its pairwise roots has at most
`binomial(m,2)` elements. Thus the stated finite-list guarantee is proved
for all m, independently of finite tests. Positive probes keep every mass
positive; a zero or negative probe is not silently used.

## Additional sharpness control supplied by this review

Choose distinct prime codes c_i, `a_i=c_i/(c_i+1)` and
`h_i=(c_i+1)/(2c_i)`. The pairwise collision polynomial is

    (c_i-c_j)*(1-epsilon*c_i*c_j)/((c_i+1)*(c_j+1)).

Unique prime factorization makes all pair roots `1/(c_i*c_j)` distinct and
positive. Put these probes before epsilon1. Exactly `binomial(m,2)+1`
observations are then needed to encounter complete separation. This proves
sharpness for arbitrary ordered lists, not adaptive minimax optimality.
Exact implementations were checked for m=1,...,6; used counts were
`1,2,4,7,11,16`. The main agent incorporated the proof and an m=3 regression
before these final review pins were taken.

## Executable defect, correction and verification

The first implementation normalized each residue locally but compared the
rebuilt SymPy matrix with the original nested list at the final check. Thus
a genuine response serialized as literal matrices was rejected. Minimal
reproduction: forward one apex `(0,1)` with code1 and epsilon1, convert D
and residue matrices using `.tolist()`, then invoke inverse. It failed with
`full response reconstruction failed`. The literal service was affected
because its matrix adapter returns lists.

The main agent fixed this by retaining normalized `(pole,Matrix)` pairs
for the final check. I independently reran both the direct nested-list
example and the positive literal native-service fixture; both pass.
The final metric suite passes **13 tests**, including the new regression
and the arbitrary-list sharpness control. The earlier full interface run
also encountered the then-unwritten `theory301-hodge.md`; that was an
in-progress dependency, not mathematical evidence or a final search verdict.

Additional independent controls: 135 exact single-apex roundtrips spanning
negative/outside-base positions and positive rational heights/codes/probes;
pole-order permutation; seven rejections for negative poles, repeated poles,
negative residues, antisymmetric residues, full-rank residues, missing poles
and extra poles. All succeeded. Existing tests separately reject an incorrect
constant block, incorrect code assignment and collisions.

## Authority and residuals

The all-size statements are justified by the displayed arguments. The
finite arithmetic is computational corroboration; no Lean proof is claimed.
The callable finite-probe service simulates supplied geometry, whereas the
inverse consumes response-only data. Physical hidden-mass addressability,
known incidence, exact rational pole/residue extraction and the complete
constant block remain assumptions. Noise, uniform conditioning, unknown
incidence, an unaddressed hidden basis and general geometric reconstruction
remain open. Whole search publication will receive a separate review after
the parent declares its final pins ready.

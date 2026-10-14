# Independent analytic review of the sealed Theory406 packet

The current positive revision is the authored analytic seal dated
2026-10-14T10:34:31.859998+00:00, with primary proof digest
`0f1e122398ab8221034c93ca214585e7e2bae7a948a1dca6fe891f070e807d23` and
proposed-record digest
`4a5dae6e64d82907fa48448203da387609f63ea553ddb37204074d8e71db807a`.
All sealed file digests and all 17 source-pin entries matched at review opening.
This is a qualified positive mathematical review, with a public API correction
and a source-convention qualification. It is not a promotion or parent closure.

The review reconstructs the high-risk kernels across eleven shared families.
The 25 ordinal records reuse those families; neither their 940 literal bindings
nor the 691 discovery and 92 source consumer bindings are 940 or 92 independent
proofs. This review does not certify every historical source theorem or every
literal parent's completion predicate. It preserves all authored residuals.

## Actual AF repair and its public interface

The input Bratteli matrix and diagonal parent ranks were read independently.
For all three stored transitions the row triples agree, the child ranks rotate
cyclically, and the normalized old-block trace weight is exactly one. These
facts give 13,104 exact cyclic rank identities. A separate small actual
matrix-algebra model reconstructs twelve full matrix partial traces, including
all diagonal and off-diagonal entries.

For the general proof, label each occurrence of an old coordinate by old block,
copy and coordinate, and group positions by parent. The partition into three
segments is identical in all three target blocks; the cyclic relabeling makes
each fixed position hit each child exactly once. The normalized coefficient of
the diagonal matrix unit is therefore
`d*m/(3*d*M) * sum_q mult[3*q,i] = 1/3`.
An off-diagonal old matrix unit stays off diagonal under a permutation, and its
trace pairing with each diagonal child vanishes. This proves the full
conditional expectation rather than only a central average. The permutation
preserves each parent color sum, so it implements an embedding of the same
old algebra with the same multiplicities and scalar refinement.

The infinite extension remains conditional on the displayed profiles at every
later stage. The historical canonical embedding's failure is not erased.
The repaired semigroup comparison uses the same supplied rates; it supplies no
original physical clock or free/minimal/amenable action. The exact source
2610.01460, Theorem `Thm:ameAF` and its proof (lines 211–224), uses an actual
free H-minimal and F2-amenable Cantor action, with H countable and locally
finite. A repaired conditional expectation does not construct that action.

The authored AF CLI is mathematically useful but not a strict public service:
unknown keys, omitted rotation, duplicate keys, nonfinite values in an ignored
field and oversized ignored content were accepted; mathematical rejection
still exited zero. The separate `af_strict_service_v1.py` checks the exact
three-field request, pins both code and data, and separates checked-instance,
rejected and dependency-error exit codes. Seventeen CLI cases pass. Its direct
CLI qualification is for those tested cases; the runtime bridge additionally
catches parser recursion and overflow. The independently tested public
`review-runtime/candidate_cli_v1.py --family af --input ...` adds the exact
schema and correctly rejects deep nesting. Seven bridge cases pass. Neither
wrapper changes or promotes the mathematical result.

## Entropy and noncommuting weighted expectations

The identities
`p_n=2/[n(n+1)]-2/[(n+1)(n+2)]` and
`n*p_n=4/(n+1)-4/(n+2)` independently telescope the tail mass and first moment.
Hence `sum_(n>N) p_n(n-N)=2/(N+1)`. The geometric comparator has excess index
`2q_N`. The difference of their masses is zero, allowing the common logarithmic
constant to be subtracted. Bounding each of the three log ratios by
`(n-N)/N` gives the authored O(N^-2) error and proves
`N J_N -> 2 log 2`. Positive-term comparison gives the exact initial-production
criterion for finite nonnegative nondecreasing supplied rates. The state has
finite entropy, since `sum n p_n` and `sum p_n |log p_n|` are finite, while its
Lp norm diverges for every p>1 by exponential growth. The right derivative
statement additionally uses the inherited integrated entropy identity,
monotonicity and lower semicontinuity; these dependencies were inspected as
stated, not recertified as new infinite-dimensional theorems.

The actual two-state killed-chain eigenvector was independently solved over
Q(sqrt1609), then lifted with the 40/41 weights. The resulting 81-state
conditional projections were reconstructed entry by entry. Both authored
modulus-2 and modulus-3 cases are reversible, state preserving, irreducible and
noncommuting with EA. A changed modulus-5 case with rate 7/4 independently
passes the same guards. The original L81 still fails stationarity. Conditional
orthogonality, not commutation, cancels the `log EA f` term in the finite
entropy derivative. Outward edges from a rank-one support force infinite
initial production and forbid initial-support compression. These conclusions
are classical finite source-state results, not a full noncommutative PF
construction or a replacement original clock.

## Conditioned CIR and Thorin law

The harmonic hitting function was derived as
`h=(1/z-1/B)/(1/a-1/B)`. Its h-transform has drift `-2/(B-z)`.
With Y=B-Z the generator is the radial three-dimensional Brownian generator
`dyy+2/y dy`; diffusion variance is 2. The same path defines both stopping
duration and the integral clock. Direct independent differentiation verifies
both Poisson equations, zero values at a and zero entrance derivatives at B.
With 0<a<z<B, the integrand is bounded and the stopped radial process has finite
mean exit time, making Dynkin identification legitimate. This remains an
external probabilistic realization and does not compile the original recorder.

The Thorin measure is the pushforward of alpha times Gamma(k,1) under
`t=y^r/b`. Its mass is alpha. The full Laplace law gives the finite Stieltjes
transform of this measure. Writing the Stieltjes kernel as an exponential
integral and invoking uniqueness of Laplace transforms twice gives independent
scalar uniqueness. Symbolic differentiation in log t verifies the three
invariants recovering r,b,k. The positive family has all needed logarithmic
integrability. No finite-observer stability is inferred.

A source qualification is necessary. Source 2609.24681v1 lines 195–218 declares
scale-coordinate integrability `integral_(s<=1)|log s| dnu < infinity` and
`integral_(s>1) 1/s dnu < infinity`, then uses `log(1-ist)`. Those conditions do
not ensure the stated scale exponent exists: `nu=sum_(n>=2) delta_n/n`
satisfies them but `sum log|1-int|/n` diverges for each nonzero t. This is a
convention/domain problem in the general source definition. The actual
family satisfies stronger scale logarithmic integrability, and the independent
finite-measure Stieltjes argument above establishes the needed uniqueness
without adopting the overbroad definition. The source's first-moment-dependent
Stein theorem (lines 1007–1017) remains ineligible for the original k=1,r=2 law.

For that original law, dominated convergence gives `F(x)~pi sqrt(x)` at zero.
At infinity, `F(x)=log x-2 E log Y+E log(1+Y^2/x)` and the final expectation is
between zero and 2/x. These yield `L(c)~const*c^-alpha` and
`1-L(c)~alpha*pi*sqrt(b*c)`. Positive Fubini gives both moment integrals and
logarithmic endpoint divergence. Thus the absolute Mellin strip is precisely
`1-alpha < Re(s) < 3/2`. A finite Gamma product or Fox-H expression is not
provided.

## Fixed Fejer encoding and actual NPT improvements

For `w_i(u)=[sin(81*pi*(u-i/81))/(81*sin(pi*(u-i/81)))]^2`, the quadratic
coefficient at j/81 is `pi^2/sin^2(pi*(j-i)/81)` for i!=j. Thus every off-center
weight has zero value and first derivative, but positive second derivative.
At an attained smooth interior T1 level, the second-order chain rule leaves
only `Gamma(T1,T1)*w_i''`. Actual rows j=1,40,80 each have both zero and
positive outward rates. The zero forces the coefficient to vanish while the
positive rate forces it to be positive. These are interior levels, so no
boundary extension is needed. The conclusion concerns this fixed smooth
encoding and local second-order diffusions; other encodings and jump processes
remain possible.

The 54-state NPT center was independently reassembled from historical frozen
coefficients and continuation directions; no authored Theory406 checker was
imported. For each of twelve rotations, the full 27x27 matrix in each corner
was constructed, every block characteristic polynomial was preserved, and the
literal M9 tensor M3 partial transpose was formed using index pairs. Its
[0,10,20] principal determinant is negative in both corners, supplying exact
NPT witnesses. Full pinching/reset production and relative entropy were then
computed with independent 2x2 logarithms. All reported ratio enclosures overlap
and exactly six improvements have strictly negative interval differences.
The independent analytic formula `2 lambda c1 (x_rotated^2-x^2)` matches the
complete production change. Entropy and reset production are invariant under
the common conjugation; the original constant spatial field has zero L81 cost.
This establishes genuine finite witnesses, not global optimality.

## Witt, moving spinors and endpoint periods

An independent universal length-three ghost-coordinate computation over the
integers, reduced modulo 3 afterward, gives
`3(a0,a1,a2)=(0,a0^3,a1^3)`. More importantly the full Witt identity
`3[x]=V([x^3])` proves the nonzero torsion witness `[e0^4]` in W(A), because
e0^12=0 while e0^4 remains nonzero under the injective root maps. Frobenius
surjectivity gives `3W(A)=VW(A)`, so ordinary reduction is A and the actual
derived reduction retains H1=W(A)[3]. The perfect inverse limit comparison
uses its full Frobenius tower, not an arbitrary inverse-limit exactness claim.

At level h>=1, the hypersurface relation is X_h^(10*3^h); its differential is
zero in characteristic 3. The next root substitution sends the relation to
the next relation with coefficient one, but sends dX_h to zero. Filtered
colimit therefore gives L_A/F3=A[1]. This is a substantive positive
quasiregular-semiperfect producer. Source 2604.16066, Remark at line 404,
indeed states the derived-de-Rham/Rees description for that named hypothesis.
No PD envelope, Nygaard comparison, solid tensor map or original K_n complex
is constructed here.

For the explicit smooth metric family a=1+t,c=1+2t, independent symbolic
calculation verifies the half logarithmic volume derivative and invariance of
c/a^2 under the fixed dilation. On a compact quotient and compact time range
where a,c stay positive, smooth elliptic coefficients give a common H1 Dirac
domain; smooth spinors are a core. With the pulled-back spin structure and
fixed trivializations, normalized pullback and fiber transfer commute with
both the Dirac family and the scalar time correction. This is a written
compact elliptic-family argument, not a new formal PDE proof. The cited
Heisenberg source has a timelike central direction, so its pseudo-Riemannian
coercivity is not transported into this positive metric family.

For the original endpoint integrals, independent symbolic calculation proves
`x'=3u^2(1-u)^2/S^2` and `x(1-x)=u^3(1-u)^3/S^2`, yielding exactly the authored
regularization. A separate explicit product/logarithmic derivative evaluator,
not the authored Jet implementation, encloses all 16 integrals at a changed
96-cell budget. Every enclosure overlaps both authored budgets. Midpoint and
second-derivative calls are counted separately. The independently verified
Vandermonde determinant is strictly positive on the product of four ordered
open intervals, so rank four follows analytically, without relying on the
interval determinant. The local phases 1 and exp(-i*pi/3) are independent
intervalwise branches. They do not identify the global horizontal Pham
marking, the original C matrix or its divisor kernel. Rank-two derivative
formulas and all eight narrower-width/cost records received algebra and code
review; those eight runs were not needlessly replayed.

All 25 ordinal qualifications are listed in `per-ordinal-review-v1.json`.
Every full parent, original source predicate, native realization and Lean
claim remains open/false unless independently supplied elsewhere by root.

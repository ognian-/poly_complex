# Cantor–Haar discussion audit after Theory388

This is a read-only mathematical audit and successor-planning supplement at
`4d1a4bbe2108426b23055cf24c7a8738b9b5c549`. It opens no campaign, admits no new
atlas theorem or executable, and leaves Theory388's evidence and closure
immutable. The associated JSON supplement is a persistent obligation for the
next opening, alongside every existing question.

## What the proposal establishes and what already existed

The three files named by the user support the binary quarter-Cantor carrier,
the interval-cylinder boundary and eigenvalues `16^k` with multiplicity
`2^(k-1)`. Fix the metric by common-prefix length, so a length-n cylinder has
diameter `4^-n`; the phrase first disagreement level otherwise needs an indexing
convention. Binary branching and metric contraction are separate inputs.

Haar vectors were already constructed in
[the original heat code](../../apoly/theory179_offdiagonal_heat.py) and
[the independent closure reconstruction](../../apoly/theory179_closure.py).
The exact zeta function and a log-periodic heat claim were also already recorded
in [the spectrum](../../theory179-hierarchical-spectrum.json). The old numerical
samples all use `t=16^-j`, hence one logarithmic phase. They do not numerically
establish a phase-independent leading constant or demonstrate nonconstant
modulation across phases. The opportunity is to connect this existing mathematics
to exact typed chain, conditioning and retained-response adapters.

For the fair measure, `E_n` is the conditional expectation onto the first n bits,
`E_0` is constant averaging and `D_k=E_k-E_(k-1)`. The normalized two-child Haar
matrix acts on coefficients in orthonormal child-indicator bases. Literal
function values average as `(a+b)/2`. If `R` replicates a parent to its two
children, its adjoint for cylinder-weighted inner products is `R*=R^t/2`.
Child summation
`R^t` is a different map.

The actual boundary is `B=[-I;I]`. Averaging the cylinder coordinate in each
degree therefore satisfies `B E_n^(1)=E_n^(0) B`. This really splits the
product chain complex by scale. It does not identify the separately supplied
hierarchical operator with the incidence Laplacian: in the counting metric,
`B^t B=2I`, whereas the prescribed hierarchy has many eigenvalues.

The proposed Mellin formula is correct on `Re(s)>1/4`: summing the recorded
multiplicities gives `zeta_L(s)=16^-s/(1-2*16^-s)`, and absolute convergence
justifies termwise integration against `t^(s-1) exp(-t lambda)`. The constant
eigenfunction accounts for the subtracted one. The positive self-adjoint
spectral realization has domain
`sum_k 16^(2k)||D_k f||_2^2 < infinity`; its quadratic-form domain instead uses
`16^k`. These domains should be explicit in a future executable contract.
The heat trace is a Hilbert-space trace. Although `E_n` is a trace-preserving
map on `L^infinity(K,mu)`, its projection on `L^2` is not generally a
multiplication element of that algebra. The two notions of trace cannot be
interchanged.

## Connections that should be developed together

**Retained detail, homology and integral choices.**
[Theory182](../../theory182-RDIC-Cantor-limit.json) records `H_0=Z^(2^N)` and
`H_1=0` at depth N. Dropping detail loses actual homology; averaging is not the
acyclic-kernel cancellation used on the current object cube. Retaining both
coarse and detail parts is a reversible linear decomposition. The elementary
sum/difference matrix has determinant -2 and inverse with denominator two.
This does not prohibit all integral splittings: `(a,b) -> (a,b-a)`, with inverse
`(u,v) -> (u,u+v)`, gives a unimodular alternative retaining a chosen child and
losing swap symmetry. Compare symmetric,
metric-orthogonal and integral choices explicitly, including the swap action.
This supplies a controlled comparison for Theory388's section-composition
obstruction and group-averaging denominators, not a new CM11 cycle or H1 map.

**Markov and von Neumann receivers.** At depth `N>=1`, the spectral formula
rearranges exactly to

\[
e^{-tL_N}=(1-e^{-16t})E_0+
\sum_{k=1}^{N-1}(e^{-16^kt}-e^{-16^{k+1}t})E_k+
e^{-16^Nt}E_N.
\]

For `t>=0` these are nonnegative weights summing to one. This is a concrete
route from sampled kernel positivity to an exact conditional-expectation
constructor, with matrix amplification and infinite-domain work separately
typed. The actual [M81 expectation](../../theory355-entropy.md) is translation
commutant averaging, not binary cylinder averaging. An intertwiner preserving
trace, generator and fixed algebra remains necessary. A stronger prospective
comparison uses the nested algebras `M_(2^n)` with normalized partial traces:
the full matrix detail dimensions would be `3*4^(k-1)`, rather than the diagonal
Cantor dimensions `2^(k-1)`. Verify this changed spectral trace before proposing
any diffuse lift; matching diagonal spectra cannot establish the off-diagonal
theory.

**Walsh, nonlinear response and compiler structure.**
[Theory234](../../theory234-markov.json) already retains the complement of a
conditional projection, its variance and Dirichlet energy, and a nonlinear
entropy residual. At finite depth, a Walsh character on a nonempty coordinate
set A lies in `D_k` exactly when `max(A)=k`. Thus this hierarchy and Boolean
noise have a common eigenbasis but different symbols: `16^max(A)` versus a
normalization-dependent multiple of `|A|`. Coordinate order is retained data.
Localized Haar and global Walsh matrices are not the same transform.
A Haar detail squared returns to a lower-scale cylinder indicator: detail
spaces are not algebras. Cup products, entropy, logarithms and nonlinear
compiler responses can couple scales even when the boundary commutes with
every averaging projection. Compute those coupling tensors, not only spectra.

**Gamma/Fox–H and discrete scale.** The already recorded zeta function has poles
`s_m=1/4+2*pi*i*m/log(16)` with residue `1/(2*log(16))`. Multiplication by Gamma
gives the candidate heat Fourier coefficients `Gamma(s_m)/(2*log(16))` for
the modes `exp(2*pi*i*m*x)`, with `x=log_16(1/t)`.
Certify the Mellin inversion and remainder, and sample several logarithmic
phases. Test any proposed finite Fox–H representation against its actual
parameter/contour class and this pole pattern. Neither a common exponent nor
the occurrence of Gamma supplies a Gamma probability-law adapter.

**Nonproduct attachments and physical laws.** The general test is graded:
`d_j E_n^(j)-E_n^(j-1) d_j`. A zero result needs a separate metric-adjoint test
before claiming a scale-compatible Hodge decomposition. Compare the existing Theory348
noncommuting attachment detector and the Theory180 gasket, with actual
averaging maps supplied, rather than making another isolated product example.
The current recorder law is Bernoulli `4/9`, with its stated event mass
`20/81`; the correlated geometric source also has a nonconstant density tilt.
Use the actual weighted expectations, then conditional expectations for the
coupled density. Fair independent Cantor bits are a useful explicit source
model, not a construction of independent bits from the original physical
receiver. Full histories and the original force/domain obligations remain.

**Limits, groups and literature.** Theory182's direct system of integer cylinder
functions, inverse child-sum system of integer measures, and chosen Hilbert or
analytic completions are distinct. [Theory132](../../theory132-Haar-integrality-separator.md)
already separates normalized Haar probability from integral Iwasawa data.
Coordinatewise binary addition gives an exponent-two compact group, not the
additive group of 2-adic integers with carries. These distinctions matter for
Work2/group and condensed-perfectoid comparisons.

[Lang's 1998 paper](https://www.math.uh.edu/~hjm/pdf24%283%29/13LANG.pdf)
constructs multiresolution wavelets on a locally compact Cantor dyadic group;
its compact open subgroup supplies the relevant comparison with the compact
binary model. [Pearson–Bellissard](https://arxiv.org/abs/0802.1336v2) construct
Dirichlet forms and compute wavelet spectra on their triadic example. Their
operator parameters and metric must be matched; that theorem does not itself
assert our exact `16^k` spectrum. A further source lead is
[wavelets and spectral triples for higher-rank graphs](https://arxiv.org/abs/1701.05321v1):
test the required factorization/path-space hypotheses on an actual poly/Work2
receiver before importing its wavelet relation. A higher chain complex alone
does not supply a higher-rank graph.

All these questions are retained in the accompanying eight-test supplement.
Theory389 must merge it with the complete 59-test base portfolio before
execution. Original questions, source actions and completion predicates remain
mandatory. Search data and runtime are unchanged by this planning review;
eventual admitted adapters require public search recipes and hostile tests.

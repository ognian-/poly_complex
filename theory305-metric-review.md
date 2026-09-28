# Theory305 independent native, noisy-metric and refinement review

Advisory review dated 2026-09-28. The supplied campaign baseline was
`8feaa4480de8d777be641dea8927a838a231c082`; the checkout at this review was
`d06dbed85fcc9667b8f393b184ca024e501006c0`, with the uncommitted Theory305
drafts identified below. No mirror, external literature or corpus was read.
No atlas/grammar authority was edited. `automatic_promotions = 0`.

The bounded mathematical claims survive independent reconstruction. Two
implementation guard gaps were found and repaired during review. Neither
was a counterexample to the written conditional noisy-enclosure theorem.
The all-univariate native extension is reviewed written mathematics, not an
implemented general rational-word parser or a Lean-verified theorem.

## 1. Native localization and the all-univariate extension

I read Theory304's actual Ore presentation and Theory301's prefix
localization/injection proof, including its independent native shift
receivers. The new inverse is legitimately constructed in the actual
completion: any lift D of b^-1 has both 1-CD and 1-DC in I, so the two
geometric-series constructions give respectively a right and a left
inverse. Their equality is the elementary left/right inverse identity;
neither a coefficient section nor an inverse in A is assumed.

The Laurent normal-word presentation is faithful. A least-e-count relation
has its leading class in the actual injected prefix module. Multiplication
by one common Laurent monomial clears the finite negative powers. The
change s -> S_n is triangular and invertible, so independent ordinary
monomials remain independent. This proves strictness, not merely finite
matrix agreement. Strict quotient injections also justify the stated
closed inverse-limit embedding. No equality between completed algebraic
ideal powers and closed filtration ideals is needed.

The extension to every nonzero q(C), q in E[T], is valid for the same
reason: q(b) is nonzero by transcendence, hence is a unit of H and lifts to
a unit of the actual completion. At e-count n the coefficient module is
the localization of the polynomial domain E[X_0,...,X_n] at the separate
univariate denominators. This establishes its embedding in the common
independent-variable rational field before one uses the tensor notation.
Coefficient conjugation preserves the allowed denominator family. The
inverse derivative rule is forced by differentiating q q^-1=1, and the
same rule also preserves q^-1 q=1. It does not lower e-count. Clearing the
finitely many prefix denominators now gives the same native faithfulness
argument. This is not a claim that an arbitrary tensor product of fields
is a domain, or that arbitrary mixed denominators are permitted.

The moved-E-lift obstruction also survives this enlargement. The explicit
nilpotent inner gauge fixes u; parity then kills first-order corrections.
Every allowed degree-two denominator has nonzero image q(b) under
Y_1=Y_2=b. Hence diagonal evaluation remains defined on the whole new
correction module and sends the commutator residual to -u^-1, not zero.
This proves the stated no-section theorem for W_rat/(e)^3 and its
completion. It says nothing about arbitrary complementary conormal
directions in the whole A, mixed inverse differences, or a full H section.

The ten native tests passed, including both inverse orders, derivative
compatibility, associativity, truncation compatibility, inherited
polynomial words and independently reconstructed finite native matrices.
Those tests accompany the all-degree argument; they do not replace it.

## 2. Noisy sample producer: inclusion is not existence

I independently checked the scalar normalization and residue signs:
H=-sum_i a_i/(z-lambda_i), while the matrix response residue is
-a_i lambda_i w_i w_i^t. Consequently the code formulas
a=-P(lambda)/Q'(lambda), S=-N(lambda)/Q'(lambda) and
p=(S_01+S_11)/sum(S) have the declared signs and normalization.

For the interpolation family, |A_0^-1| E has row norm below one, so its
Neumann inverse is entrywise nonnegative. Applying it to the perturbation
inequality proves the displayed coefficient radii for every compatible
sample vector. No actual pole locations enter this calculation. The
central roots are only seeds: strict opposite endpoint interval signs
give a root of every enclosed monic degree-m polynomial in each of m
disjoint positive brackets. Degree counting makes all these roots simple
and exhaustive. The derivative interval guard is separately required for
division. Lost correlations only widen the resulting coefficient,
residue, address and geometric boxes.

One development acceptance was exposed. In the exact two-apex fixture,
adding L=[[1,-1],[-1,1]] only to the fourth sample preserves all scalar H
values and the first m+1 matrix values. Initially it was accepted because
N was interpolated only from those first m+1 nodes. The exact scalar data
force Q, and the first three matrix values force N; hence the altered
fourth value excludes any compatible native response. This initial
acceptance did not invalidate a universal-conditional inclusion statement,
which may be vacuous, but it was an avoidable missing necessary check.

At the main agent's request I added the entrywise remaining-node residual

    N(z_j)-Q(z_j)(R_j-z_j I).

Every residual box must contain zero; the boxes are also exported. This
uses no interval division and retains inclusion for all compatible native
models. The exact fourth-only corruption now rejects, while exact and
noisy valid fixtures pass. The corresponding hostile regression test is
in `apoly/test_theory305_metric.py`. All ten metric tests pass, including
all four supported arities, signed positions, collisions, excessive
uncertainty, constant-energy corruption and noncentral measurements.

The remaining zero-containing rank-one, energy and sample residuals are
still necessary conditions, not simultaneous existence witnesses. Neither
the output flag `native_existence_certified=False` nor the model-provenance
guard should be weakened. Interpolation, bracket-budget, derivative or
address failure is a refusal by this sufficient certificate, not a global
nonexistence/no-path result. Measurement error validity, native incidence,
known addresses and actual intervention access remain external premises.

## 3. Metric-complete refinement and an artificial-pole control

The reduced energy identity is correct with all three metrics retained:
substitute AE=FA' and B=EB' into E^t K E. Harmonicity is exactly Av=0 and
B^t Gv=0, and every cycle belongs to im E. This identifies the full and
reduced harmonic spaces isometrically, including their named homology
metrics. It does not identify their nonzero spectra.

The G-orthogonal complement T meets ker A trivially, so K_TT is positive
definite; D(z)=K_TT+zG_T is invertible for z>=0. Congruence by [E,T]
explains the determinant factor det([E,T])^2. Block solution formulas use
dual-coordinate forcing, as the implementation does. At z=0 the effective
matrix can be singular; the code does not assert its inverse there. Empty
retained and empty discarded spaces were independently exercised and have
the correct zero-dimensional matrix behavior.

The public helper initially accepted a Boolean or a binary float through
SymPy's general Rational conversion. I reported it; the main agent changed
the helper to the exact-literal q guard. I independently confirmed rejection
of True and 0.1. The scoped nonnegative-parameter restriction remains.

An independently chosen coupled rational chain supplies a useful hostile
control, now retained as a regression test:

    A=[[1,1,0],[0,1,1]], B=[1,-1,1]^t,
    G=[[2,1,0],[1,3,0],[0,0,4]], L=diag(2,3), H=[5],
    core=[0], lower_core=[0].

The computed eliminated pencil is D(z)=52z/5+539/25. At its root
z=-539/260 the original determinant is exactly 3920/2197, which is NONZERO.
Thus a pole of the Schur representation need not be an eigenvalue of the
original operator. I checked the determinant identity symbolically after
clearing denominators, and reconstructed the full forced solutions at
z=1/7 and 5/3. This validates the draft's negative-parameter cancellation
warning and supplies a concrete falsifier against reading every discarded
pencil root as an original spectral mode.

The nine refinement tests pass, including the actual addressed 120x20
K7 boundary and 20x1 filler, orientation rejection, harmonic metric20,
filled retained eigenvalue20, weighted value210 and a genuinely coupled
facet core. The unweighted empty-core case is orthogonally decoupled, so
its nineteen eliminated modes really can be represented by D alone; that
special case must not erase the coupled-case warning above.

## 4. Reproducibility, pins and successor

Audited run, all29 tests passing in3.268 seconds in this review:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest apoly.test_theory305_native apoly.test_theory305_metric apoly.test_theory305_refinement -v

Reviewed final artifacts (SHA256; subsequent edits require a new receipt):

    theory305-native.md 678218557dec6d85efd96bff354516fa37c97a31d065ed4d04f88061ef5ac8e4
    theory305-metric.md 3a9842079a7e336d992e54a9e2f52377c84973e7e506d3c9461906b3f12c5989
    theory305-refinement.md b62b4ff4337b16e7bd497ba1ab4f3967f6d11cec0fa701a54642d119631fd66a
    apoly/theory305_native.py 54a490d467b2350fba87820a5baf0afafe0aa3b56b43aee43e398e82ddf24186
    apoly/theory305_metric.py dac55e6174e739d2fdc5c08600f42670235bc314d0488aa335a3afbd259fa62b
    apoly/theory305_refinement.py 61c0a0ccbf6e5cb332d802defbde7a4ada2c1e04c1ea5b4dd25f46fecb105ab1
    apoly/test_theory305_native.py 4ecd3ef3076469d3d9aa7d6ec2b84b839d22e644f8898f81f7e51fd1b9efa8f8
    apoly/test_theory305_metric.py 625967483a6a15e9f52aaf8865147cb675b3e67ea6d84974cdaba9ab3aae9e51
    apoly/test_theory305_refinement.py 4f8e879fe69a7daefd14636d6420afb1ab476dca7d47c2d2d85fd3d86372f6d3
    theory173-k7-incidence-carrier.json 3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011

The strongest metric successor is a separate feasible-model certificate:
retain the present universal enclosure, then prove or refute simultaneous
native realization inside it using shared coefficient/root/residue
constraints. Interval feasibility requires correlated reasoning, not
independent zero-containing residuals. A separate spectral successor is
to certify cancellation-aware minimal observed realizations, with actual
chain provenance retained; counting discarded-block poles is insufficient.
No search retraining, source promotion, all-A presentation, integral
comparison, global noise-optimal design or benchmark discharge follows
from this review.

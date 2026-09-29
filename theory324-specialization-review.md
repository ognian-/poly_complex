# Theory324 independent review — star collision and metric transport

Reviewer: `/root/t324_blind_geometry`, independent of the root constructor.
Scope: current `theory324-specialization.md`, its native module and tests;
no unrelated historical replay. Authority: advisory mathematical/code
review, not formal verification or atlas admission. Automatic promotions=0.

Reviewed SHA256 pins:

- `theory324-specialization.md`:
  `1b59b628033488ff161824eb0fccc91114eead77a491ff5f7c41e6c65bedf689`.
- `apoly/theory324_specialization.py`:
  `cace7da8de5734d34d6ed27b5d249354cc4034b666dc0f7ef52b4551c74d67db`.
- `tests/test_theory324_specialization.py`:
  `5b38b25e40d17610884f74658448c7ecaba7086f032a394811ca74be8387aa8f`.

## Mathematical checks

The presented free module with its multiplication table constructs a
representation of the quotient and proves linear independence of the
normal forms. This is a valid all-rank finite-flat proof. The special
square-zero algebra and its nonmonogenic status for d>1 are distinguished
correctly from the d=1 dual-number case.

The positive block is `11^*+t^2 diag(c_i^2)`. Rank-one min-max interlacing
gives the stated d-1 small-mode interval and the separate large-mode
interval. The matrix determinant lemma gives
`t^(2d-2) product(c_i^2) (t^2+sum(c_i^-2))`. Its value at zero must not
be substituted for the reduced determinant when d>1; the proof retains
the correct reduced value d. The d=1 control works: rank does not jump,
the positive eigenvalue is `1+t^2 c_1^2`, and the integrated logarithm
tends to zero.

The evaluation intertwiner, Gram determinant and degenerating evaluation
metric are correct. This is a concrete obstruction to treating an algebra
isomorphism as a unitary identification. The direct-integral module trace
uses alpha times matrix trace, so its kernel dimensions and limiting
spectral mass are not confused with ordinary matrix-Hilbert dimensions.

The normalized integral of log(t^2+sigma) is
`log(epsilon^2+sigma)-2+2 sqrt(sigma)/epsilon atan(epsilon/sqrt(sigma))`.
Together with the integral of log t this verifies the written diffuse
determinant formula and its d>1 collapse. Heat inequalities have the right
direction and retain the kernel mass.

The two-sided metric singular-value bound follows by pre/postmultiplying
with bounded invertible square roots; ranks agree and the product of the
r positive singular values gives the stated reduced-log bounds. If
`c lambda_j<=mu_j<=C lambda_j`, then for sufficiently small delta,

    sum_{0<mu_j<delta}|log mu_j|
      <=sum_{0<lambda_j<delta/c}(|log lambda_j|+K),

where K bounds |log c| and |log C|. The additional mass term tends to
zero under the original logarithmic uniform-integrability condition
(divide its tail bound by |log(delta/c)|). This proves the claimed
near-zero transfer in fixed dimension and measure; inverse comparison
gives the converse. It does not imply equality of spectral limits.

## Finding and resolution

The initial general convergence sentence listed weak convergence,
zero-atom convergence and near-zero logarithmic tails but did not state
upper-tail control. I supplied the hostile scalar Laplacian exp(n) on a
set of measure 1/n, and 1 elsewhere: weak limit delta1 and no lower tail,
but constant log moment1. Root added the explicit uniform upper spectral
bound or separate infinity-tail UI hypothesis and this counterexample.
The current pinned document contains that correction. The concrete star
receiver already has a uniform upper spectral bound, so its conclusions
were unaffected. The phrase “positive logarithms near zero” was also
clarified to absolute logarithmic tails of the positive spectrum.

## Executable checks and remaining limits

`PYTHONPATH=apoly python -m unittest discover -s tests -p
'test_theory324_specialization.py' -v` passed all 9 tests, including ranks
1 through12, equal/unequal slopes, zero/nonzero parameter and authority
guards. An initial invocation without PYTHONPATH failed import resolution;
the documented invocation above resolves it without changing code.

The service deliberately accepts only positive bounded rational slopes,
although the written formula allows arbitrary nonzero real slopes. This
is a narrower executable domain, not evidence against the theorem. Metric
bounds are labeled conditional inputs, not purportedly verified metrics.
No numerical sampling establishes infinite-family logarithmic UI. No claim
extends to arbitrary unbounded affiliated operators or a global elliptic
family.

Conclusion: after the explicit upper-tail correction, no mathematical or
receiver-boundary defect was found in this bounded review. Main-agent
adjudication remains required.

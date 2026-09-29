# Theory318 — independent RDIC cohomology and chart review

Reviewer: Hodge/supported-geometry lane, after freezing its own construction.
Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
Advisory review only; automatic_promotions=0. No RDIC source file was edited.

## Verdict

No blocking mathematical or implementation defect found in the inspected
packet. Recommend the stated **named weighted marked-ruler right-module
complex** and its written analytic conclusions for root adjudication, with
the authority boundaries below unchanged. This is not a generic RDIC/II1
cohomology compiler, a nonlinear matrix-valued ruler lift, or a nontrivial
bundle classification.

## Independent reconstruction

Read `theory318-rdic.md`, its companion JSON, the complete native module and
all16 tests, plus the actual Theory306 deformation/module statements.
The supplied J is the Jacobian of the native redundant system at the stated
stop, and S=(-1,0,0,1) is the differentiated native polynomial relation;
they are not unrelated synthetic matrices.

Reconstructed the matrix algebra separately in Sage from literal J,S,h,v,
without calling the lane's matrix routines. Exact outputs were

    S J=0,
    charpoly(J^T J)=x³−29x²+152x,
    charpoly(J J^T+S^T S)=x⁴−31x³+210x²−304x,
    K J=diag(1,0,0)+[[0,0,0],[0,1/2,-1/2],[0,-1/2,1/2]],
    K(J e1)=e1,
    ||P1 r||²=32/19,
    J J^T S^T=0.

The degree-one nonzero spectrum is consequently {2,lambda_−,lambda_+},
with lambda_−lambda_+=152 and lambda_−+lambda_+=29. The log determinant
constant304 is correct. The positive kernel contributes exactly one copy
of E to H1, rather than being accidentally included in the reduced
determinant. The trace normalization is k/n times interval measure t;
neither ordinary matrix-entry dimension nor overlap multiplicity belongs
in that normalization.

## Reduced cohomology versus actual filling

The cutoff primitive `1_{w>=1/N}Ky/w` has a bounded multiplier for each N,
so it lies in L2 and its image converges to y for every y in range J.
This proves the precise L2 closure assertion; it does not establish
operator-norm closure in the bounded-section module. The distinction in
the proof and output is necessary and correct.

For the constant exact-coordinate cycle z tensor p, any primitive splits
orthogonally into the forced piece `e1 tensor p/(c u^a)` and the kernel
piece. Thus the integral near zero is exactly integral u^(−2a) du:
L2 filling holds iff a<1/2 and bounded filling iff a=0. At a=1/4 the
test cycle fills in L2, but the separate cycle `u^(a−1/2)z tensor p`
still does not. This independently confirms that the service correctly
distinguishes “this cycle has a primitive” from “every reduced-zero cycle
has one.” The borderline a=1/2 is logarithmically divergent, not finite.

The low-support unit vectors give squared images
`7 c² epsilon^(2a)/(2a+1)`; the coefficient7 is ||J e1||². Hence a>0
forbids a uniform lower bound on the kernel complement. The explicit
missing primitive also proves nonclosed image without relying solely on
a suggestive spectral plot. For a=0 the stated optimal bound is the
inverse smallest singular value, `1/(c sqrt(lambda_−))`.

Integration of the two weighted Laplacian branches gives four copies of
integral log w, so the reported reduced logarithmic determinant

    (k/n)[t log304+4t log c+4a(t log t−t)]

is finite for every permitted finite a>=0, despite the absent gap when
a>0. Thus determinant class and closed range are not conflated.

## Module, gauge and domain checks

The right module pA is preserved by every scalar coordinate matrix. The
central weight makes wJ right A-linear even when p is noncentral. The
finite parser additionally verifies an actual rational symmetric
idempotent, rather than accepting rank metadata. Its real-rational
projection scope is narrower than the written complex-projection theorem
and is honestly declared.

Writing T_ji=B_j B_i^T proves both the triple cocycle and the chain
intertwiner by direct cancellation. The chart functions and the supplied
fibre matrix are different objects: the global field is reconstructed
from the rational gauge parameters; the supplied matrix is checked only
at its declared fibre. The proof does not infer the global identity from
the81 finite checks alone.

For A_i=−B_i'B_i^T, differentiating T_ji gives

    A_j=T_ji A_i T_ji^T−T_ji' T_ji^T.

The minus sign is correct. The connection differentiates only smooth
sections and satisfies a coefficient Leibniz rule, so it is not a bounded
right-A-linear cochain arrow on all measurable sections. Moreover
`nabla_Hom(d0_i)=w' B_i^1 J (B_i^0)^T` is generally nonzero. The explicit
refusal to manufacture a total spatial/cochain bicomplex is justified.
The three-chart bundle is a nonconstant gauge presentation of a trivial
bundle; that non-claim should stay visible in atlas publication.

## Executed verification and retained boundaries

Ran all16 `tests/test_theory318_rdic.py` tests: passed in0.258s. Rebuilt
`certificate()` and compared it to `theory318-rdic.json`: exact equality.
The independent Sage reconstruction above also passed. The hostile tests
cover nonzero square, wrong native square-zero complex, equal-rank failed
intertwiners, wrong handedness, false projections, coefficient/domain
changes, canonical rational guards and mutable output isolation.

No analytic convergence theorem is relabelled as kernel verification.
The density, threshold, range and determinant statements have written
operator/integration proofs; the executable service checks finite data
and applies those proved classifications inside the named power-weight
family. Negative powers, noncentral weights, vanishing weights on a
positive-measure set, changed closures or spatial domains require new
receiver analysis. None is silently covered by the current labels.

## Reviewed snapshot pins (raw-file SHA-256)

```text
c99d8c696b4d0f74f9d75636ac4bedbcae977fbcbf4cf5d7eaf075106c901825  theory318-rdic.md
768c78731035a1f74d4f6890c7e09e5b3b9dd27a0df1e3261a7823ea16bb45cf  theory318-rdic.json
61deb2a9668308459c85db33d686cf1f90cf6942570da98d989ef0005456d28e  apoly/theory318_rdic.py
ae9b669d163de20303da184906942bc1befa2757328828370883be912b755fec  tests/test_theory318_rdic.py
```

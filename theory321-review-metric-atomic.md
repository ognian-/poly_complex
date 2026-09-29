# Theory321 — independent review of metric transport and atomic trace

Reviewer `/root/t321_blind_rdic`, after freezing the strict blind halo and
completing the separate RDIC proof lane. Baseline
`fcf101acfacfe528f40b330af5794ca3fd3308a5`; automatic promotions = 0.
The proof/code review and fresh exact reconstructions below are advisory;
root retains integration authority. No reviewed proof or receiver was edited.

## Verdict and inspected versions

Accept both written results in their named scopes. The metric claim concerns
a regular resolved configuration curve and its transported singular parameter
metric. The atomic claim is an additional measure-bearing receiver with a
specified operator, not recovery of an atom from diffuse data. Neither supplies
a standing benchmark discharge or formal verification of analytic claims.

| Inspected path | SHA256 |
| --- | --- |
| `theory321-metric.md` | `9af70ec7daa9f13742f5344da3b654418507297662bd13666820392ec6ad62b7` |
| `theory321-atomic.md` | `491fd4bd5fc6d69931e26693d94c8d16529aca4fee6c379ea61336226499aaea` |
| `apoly/theory321_metric.py` | `05167600a420c9282f37916cb2110a523f0a72ccac0502cb361f75318f21efd2` |
| `apoly/theory321_atomic.py` (before explicit profile tag) | `5e17e9f194dc3c51e92ea49432da9fd7415a3d8256d13cd7e6b36d489fdf8fa1` |
| `tests/test_theory321_root.py` | `aa9056787d8d9d667f15fa567b30ddb4c599c3b83f557acdd58df16b94f02d87` |
| `theory320-metric.md` | `1b414105b6534a4fe9ec7abbddcdacefc7f300bdf92ec1c014601fcf8d92b337` |

The inherited strict rational parser and literal ruler constraints were also
inspected at their call sites. Atomic JSON was intentionally not pinned:
root is publishing an append-only v2 clarification that labels the kernel
profile's base generator without rewriting the earlier receipt.

## Metric reconstruction and a second exact proof of the limit

From `X=(s+s^-1)/2`, `Y=(s-s^-1)/2`, direct differentiation gives
`v=((1-s^-2)/2,(1+s^-2)/2,1)` and `delta'=s-s^-3`.
The first two literal ruler equations vanish and the third equals delta.
Positive energy weights epsilon do not change this solution set; the
configuration metric H is a different input from those equation weights.

For every real SPD H, `g_s=v^T H v>=lambda_min(H)>0`, since the last
coordinate of v is one. Thus the curve is regular even at s=1. Away from
s=1 there is the exact rational cancellation

    delta/(delta')^2
      = [(s^2-1)^2/(2s^2)] / [(s^4-1)^2/s^6]
      = s^4/[2(s^2+1)^2].

Consequently

    delta*g_delta = g_s*s^4/[2(s^2+1)^2] -> h0/8,
    h0=(0,1,1)^T H(0,1,1)>0.

This independently proves the stated limiting constant without numerical
sequence extrapolation. Near the endpoint `g_delta` is bounded above and
below by positive multiples of `1/delta`. Therefore integrating `g_delta`
against ddelta diverges logarithmically, whereas integrating its square root
has finite length. A regular coordinate does not remove the divergence when
the original metric and parameter measure are transported together.

For H=I, another exact hostile separator is

    g_s(s)=(3+s^-4)/2,
    g_s(1/s)/s^4=(1+3s^-4)/2,
    their difference = 1-s^-4.

Thus reciprocal branch exchange is not an isometry away from s=1. This
agrees with the hyperbolic-coordinate calculation. The positive root in the
q-coordinate is a named guarded expression, not an unrestricted construction
algorithm. The code checks symmetry and all three Sylvester leading minors;
its rational `3/4<=s<=5/4` service bound is narrower than the written
positive-s geometric identity, and reports whether the reciprocal lies inside
that bound. No illegitimate uniform inverse is returned at the collision.

## Atomic operator, trace normalization and diffuse join

The unnormalized atomic trace is essential. For right regular module M_r
over itself, the kernel projection of left multiplication by `J_r^k` has
matrix rank k and trace alpha*k; the full module dimension is alpha*r,
not its ordinary complex vector-space dimension r squared. Both the source
and target Laplacians are projections of rank r-k: in the displayed shift
orientation their diagonals are respectively r-k initial ones and r-k final
ones. Thus both tracial measures are
`alpha*k delta_0+alpha*(r-k) delta_1`.

For the distinct Jacobian operation, `r J^(r-1)` has one singular value r,
so the nonzero Laplacian mass is alpha at r squared, with zero mass
alpha*(r-1). The code's operation guard and power guard correctly keep this
separate from multiplication by u. The proof also correctly keeps the
polynomial nilpotent algebra non-star-closed inside M_r; adjoining its
adjoint generates the matrix algebra, not a nilpotent von Neumann algebra.

For the diffuse multiplier `f(t)=r*t^beta`, beta=(r-1)/r, its kernel is zero
and its range is dense: cutoff target sections supported away from zero have
a bounded inverse multiplier and exhaust L2. Its range is not closed, since
normalized sections supported on `(0,eta)` have images bounded by
`r*eta^beta`, tending to zero. The constant target has no L2 inverse because
`2 beta>=1`. Meanwhile `beta<1` gives the L1 branch velocity, and
`integral_0^epsilon log(f(t))dt` is finite because `t log t ->0`.
These are explicit analytic arguments, not finite-matrix inferences.

Reduced cohomology of the orthogonal direct sum adds the diffuse zero and
the atomic alpha*(r-1) terms. Alpha is positive external data. Nothing in
this construction asserts that a zero-measure diffuse fibre gains an atom,
or that its tracial dimensions are topological cell dimensions. The full
kernel filtration and nonzero spectral mass retain different information;
the equal Betti dimensions in the reduced-point comparison do not identify
the chain-module ranks or spectra.

One runtime metadata clarification was requested and accepted by root:
`nilpotent_kernel_profile` is the profile of the **base generator J**, not
the iterates of the currently selected `J^k` or `r J^(r-1)`. For instance
the latter selected operator's second power is already zero when r>=2,
while the base-generator profile grows through all k<=r. An explicit
operator tag in the append-only v2 output resolves that ambiguity; it does
not alter any proved formula in the original packet.

## Checks and remaining scope

Ran `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory321_root.py`: 8 tests passed. Separately reconstructed the
metric cancellation at six rational points on both branches, verified the
H=I exchange defect exactly, and reconstructed both atomic Laplacians and
total spectral mass for every r=2,...,12 and every k=1,...,r. All passed.
These checks supplement the all-parameter written proofs; the finite ranges
do not themselves establish universal analytic statements.

No metric or atomic mathematical correction is required. Preserve the
configuration/energy-weight distinction, the atom's unnormalized trace,
the selected-operation versus base-generator distinction, and the explicit
measure/receiver change. General torsion, subfactor reconstruction,
perfectoid transport and lattice globalization remain outside these claims.

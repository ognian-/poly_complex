# Theory298 independent operator review

Verdict: **accepted within the stated receiver scope**, after two precision
corrections to the circulation proof. This is advisory mathematical review,
not automatic atlas promotion. Exact final-byte pins, complete executed
commands and outputs, all counterexamples and the review-harness failure are
retained in `theory298-review-operator.json`. `automatic_promotions=0`.

Reviewed `theory298-rdic.md`, its implementation/tests, and
`theory298-circulation.md`, its implementation/tests. The main test suites
passed10 and5 tests respectively. Independent derivations and controls below
were also run. No reviewed proof or implementation was edited by this reader.

## Projection and chain composition

The loss decomposition follows from `Q=W*RW<=P=W*W`. The second loss
`W*(1-R)W` is a projection orthogonal to `1-P`; `W*` identifies `ker(V)`
isometrically with that loss. Thus the kernel decomposition is an actual
module isomorphism, not an inference from dimensions.

Inserting `R=1-(1-R)` in the two-stage boundary product gives the stated
curvature law and, after substitution, the direct `U=VW` residual. Two
independent controls strengthen the written warning:

- A genuine intermediate chain `d1=[1,0]`, `d2=[0,1]^T`, with identity
  first stage and second middle fold `[3/5,4/5]`, acquires final curvature
  `12/25`.
- For `d1=[1,1,0]`, `d2=[1,-1,0]^T`, first middle fold selecting coordinates
  `1,3` and second middle fold selecting its second coordinate, the pushed
  first curvature is1, the new defect is−1, and the final curvature is0.
  This is genuine cancellation, without erasure by outer maps.

The main masked-homology example is correct. Its deleted kernel has dimensions
`(1,2,0)`; kernel `d1` maps source `e2` to `e1` and kills `e3`. Hence
`H1(kernel)=span(e3)`, explaining the loss of one Betti class despite an
actual surjective final chain map. Analytic closed-range/reduced-homology
issues remain explicitly outside the finite calculation.

## Hamilton and moment guards

All three quaternion squares, both cyclic product orientations, and all nine
left/right commutators were independently checked. Right multiplication is
the opposite representation. The noncentral coefficient frame preserves
left Hamilton symmetry and both mass identities. Its rank4/3 is module trace
dimension; its ordinary target complex dimension is12. It is not an algebra
homomorphism, fractional basis or new division algebra.

The full fixed-algebra proof correctly requires **both**
`sum c_i*c_i=1` and `sum c_i c_i*=1`. Expanding the commutator norm uses
one identity in each diagonal term. Faithfulness then turns zero energy into
commutation, and applying it to `x*` gives commutation with the adjoints.
An independent complex-star example verifies the formula with energy554/25.

The necessity of the unital guard is not cosmetic. For
`c1=E11`, `c2=E12`, one has `K=1` but `Phi(1)=2E11`. The element `x=E11`
is fixed while its commutator energy is1. Thus the fixed-algebra conclusion
would fail under `K=1` alone. The reviewed proof does not make that extension.
Full moment preservation concerns `aa*`, not commutation of `a` itself.

## Relative-gauge Kähler presentation

The relative result genuinely needs only `K=1`. The map `T(a)=(c_i a)`
satisfies `T*T=1`, with image projection `TT*` and the stated full dependency
equations. For a coefficient-commutant element h,
`sum c_i* h c_i=hK=h`; therefore the projected moment is preserved without
unitality. The complex-linear isometry and its inverse on its image are
equivariant for the **same coefficient-commutant unitary group**. They
identify invariant level/orbit sets and common smooth Kähler reduction strata.
No existence of a free or regular stratum follows merely from these formulas.

This is not just the trivial scalar trace moment. Tensor the preceding
nonunital coefficients with `I2`, and take `a=I2 tensor E12`. An independent
exact control gives

```text
relative moment = diag(1,-1,1,-1),
full residual  = diag(1, 0,-1, 0),
complex coefficient-commutant dimension = 4.
```

Complex unitary gauge equivariance and the Hermitian metric identity were
also checked. The API itself remains rational/transpose-based and rejects
complex entries; this separate star computation supports the general proof,
not a claim that the literal API executes complex inputs.

The image and gauge restrictions are essential. For
`c=(3X/5,4Z/5)`, `a=I2`, simultaneous conjugation by the Hadamard unitary
carries `T(a)` outside its dependency image. Its exact range residual is

```text
(I-TT*) b' = [96/125       0]
             [     0 -96/125]
             [     0  72/125]
             [72/125       0].
```

So enlarging to full U(2), or replacing the image by the unrestricted tuple
space, is a changed receiver, not the proved presentation theorem.

## Overlapping fillers, response and zero modes

The independently reconstructed oriented incidence matrices give
`d1 d2=0`, face Gram `[[3,1],[1,3]]`, and graph nonzero spectrum `2,4,4`.
The inverse face metric in the proof yields the displayed weighted adjoint.
Orthogonal exact/coexact splitting proves the all-positive-weight polynomial

```text
(z-2)(z-4)^2 (z^2-3(w1+w2)z+8w1w2).
```

Symbolic recomputation agrees. Successive and joint Schur elimination agree
as rational matrices, with all cross blocks retained. The two weight orders
are isospectral but have different addressed responses already at `z=0`;
the exact matrices and their difference are in the JSON. This is addressed
separation, not inequivalence under every possible relabelling.

Review found and the main author corrected:

1. The difference of boundary columns is a1-cycle, not a2-chain. The final
   proof now states that `sigma1-sigma2` is the2-chain whose boundary is
   `b1-b2`.
2. A Schur matrix can have genuine poles. Only the determinant product admits
   the stated polynomial continuation; final wording now says so and separates
   real versus rational coefficient fields.

The heat difference retains the removed zero mode. The positive-spectrum
Mellin formula is correct for `Re(s)>0`. The ratio8 compares full
determinant1536 with pseudodeterminant192 across different kernel dimensions,
as the corrected proof now explicitly states. It supplies no group/tube,
Fuglede–Kadison approximation or L2-torsion theorem.

## Reproducibility and remaining scope

The final accepted circulation proof hash is
`6a5bb926f9f2f2064e25e11c43d546c1d9347f310abd72699a58885462745d93`;
the accepted RDIC proof hash is
`294ae64b3d4d043e031cd93b827c70553567664a107fd3945ad1899baec3adf3`.
All implementations, tests and the inherited rational-matrix helper are pinned
in the JSON.

One independent review script initially used structural equality between two
different SymPy polynomial presentations. It failed that harness assertion;
replacing it by exact expansion of their difference returned zero and the
whole script passed. The failed command/output is preserved, not recast as a
production mathematical defect. No production code changed.

No formal kernel proof was supplied by this review. The general arguments,
finite computations, complex-star controls and scope counterexamples remain
distinct. All broad standing benchmark gates stay open pending their own
receiver-local obligations.

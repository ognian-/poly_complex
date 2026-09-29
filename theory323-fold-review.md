# Theory323 fold — independent skeptical review

Role: independent review of the ready draft, not coauthoring or mathematical
integration. Only this review file is owned by the reviewer. No target proof,
code, receipt, test, atlas or grammar was edited. `automatic_promotions=0`.

## 1. Snapshot and bounded verdict

Initial ready-draft pins:

| File | SHA256 |
|---|---|
| theory323-fold.md | eb7e2b6c351dae059b46411070072fbdc5c8d20861018ae1cdf9375c45bc4f5f |
| apoly/theory323_fold.py | 5500102d78470e694536e12ddca23218cb05b770b1d623b13dd59876e3422dc6 |
| tests/test_theory323_fold.py | e32b18f60f06c202de7f54ab8b375f033b5e3798d34e5c8d7d1ff6f171e6797a |

All eight tests in the initial ready draft pass under `python -m unittest
discover -s tests -p test_theory323_fold.py -v`. The written proof was also
checked against the inherited Theory321/322 fold constructions. The final
receipt was not yet frozen at this initial pass; final checks are appended
below when available. No corpus claim is independently source-verified by
this reviewer; the mathematical constructions below are reconstructed from
the displayed formulas and local inherited inputs.

No substantive mathematical defect was found. The all-Laurent-monomial
relative de Rham contraction is especially useful: it gives a genuine
algebraic filtered target rather than a cohomology label. The positive result
requires the newly declared Tate refiltration; it cannot be asserted for
the old depth-shifted filtration. The new comparison does not transport the
eight old mixed bulk periods into target relative cohomology. They may and
should remain explicitly retained source-side auxiliary data.

## 2. Exact source topology and the actual relative map

The planar source is not the pair consisting of a disk and its outer circle.
Its costar contains the filled triangle F=[0,1,3] and the two edges 02,12.
The four vertex4 triangles form the radial fan V whose cyclic boundary is
0,3,1,2. Their angles around zero increase by 45,45,135,135 degrees, so
each radial direction meets the fan boundary exactly once. The signed
triangles have the positive orientation stated in the proof.

Set-theoretically P=V union U and V intersection U=L. Both subspaces are
closed finite complexes. Collapsing U leaves exactly V/L; the resulting
continuous bijection is a homeomorphism because its source is compact and
target Hausdorff. The radial formula `q(s*y)=s/(1-s)*y/|y|` is bijective from
the interior of V to C, preserves angular order and increases the radial
coordinate. It extends continuously to infinity along L, and the constant
extension on U is continuous across the overlap. Thus q is an actual map of
pairs with the stated degree-one quotient homeomorphism.

It must not be strengthened to a componentwise pair homotopy equivalence:
P is contractible and P1 is not, while U retracts to a circle and the target
subspace is a point. The draft and code correctly reject this strengthening.

For the rational cone, Gamma=(V,-L) is closed by the displayed chain-cone
sign convention. Evaluation on Gamma is a literal cochain map, and z has
period one. The computed dimensions/ranks give H2=Q and no other cohomology.
This is sufficient to prove that the already constructed projection and
section are quasi-isomorphisms; it is not reliance on an abstract equality
of Betti numbers to invent a map. Their induced cohomology map matches q by
orientation and the single normalized period.

The selected K inclusion is also literal: the only bulk triangle containing
the edge12 is124, and its boundary restriction to U is the same edge12.
Hence de=z+r. The relative chain pairs with z,r as +1,-1. In particular the
flux r is not discarded by the rational contraction: its image is -u.

## 3. Algebraic target, signs and residue comparison

The kernel of `Omega_P1 -> i_*Omega_point` is degreewise
`[O(-infinity) -> Omega_P1^1]`, since restriction of functions is surjective
and the point has no positive differential forms. This agrees with
`Omega^bullet(log infinity)(-infinity)` and computes the relative pair;
the twist is essential. On the overlap the infinity-chart sections are
`z^-1 Q[z^-1]` for functions and `z^-2 Q[z^-1] dz` for one-forms. There is
no extra constant at infinity and no infinity-chart dz/z form.

For the totalization `D=delta+(-1)^Cech_degree d`, the displayed formulas
`D(f0,fi)=(fi-f0,df0,dfi)` and `D(g,a0,ai)=ai-a0-dg` give D squared zero.
The Laurent contraction was checked independently by cases:

- For f0 and fi, hD is the identity via their signed Cech images.
- For a0 and ai, hD is the identity via -b and +b, respectively.
- For g[k], Dh contributes g[k] plus a form term, and hD contributes its
  negative; at k=0 that form term vanishes.
- For b[k] with k>=0 or k<=-2, Dh is the identity. The remaining b[-1]
  is retained exactly by the residue projection.

Thus `Dh+hD=id-j res`, `h^2=0`, and `res D=0` for every Laurent monomial,
not merely the finite window checked by code. All maps preserve ordinary
form-degree F, and the F0 graded complex is acyclic. This proves strictness
and the filtered deformation retraction onto the residue class with F1=C,
F2=0. The infinity sign from dw=-z^-2 dz is harmless because chart form
coefficients range over all rationals; it is not the totalization sign.

The normalization in the comparison is correct. With a partition function
rho_i increasing from the finite chart toward infinity, take chart primitives
`a0=-rho_i dz/z`, `ai=(1-rho_i)dz/z`. Their difference is dz/z, and subtracting
their total coboundary from the Cech representative gives the global form
`d rho_i wedge dz/z`. Its integral is +2*pi*i in the complex orientation.
Hence the Betti class whose sphere period is one maps to
`(2*pi*i)^(-1)[dz/z]`, as stated, not to the unscaled rational de Rham basis.

## 4. The inherited filtration really is obstructed

In the old smooth cone, the closed boundary form r=(0,eta|U) has ambient
type (1,0) and boundary depth one, so it lies in Ftilde2. Its period -1
proves that its class is nonzero in the full cone, not only in a filtered
subcomplex. It equals -[z]. Any F-preserving quasi-isomorphism to the
algebraic target would therefore send a nonzero H2 class into F2 H2=0,
contradicting injectivity. A zigzag of filtered quasi-isomorphisms also
cannot evade the obstruction because it induces an isomorphism of filtered
cohomology. This argument does not require claiming a Hodge structure on
the old whole smooth cone.

On tensor powers, r^tensor m has pairing (-1)^m and belongs to Ftilde^(2m).
The target's sole degree2m class has Hodge type (m,m), so F^(m+1)=0.
In particular the triple Ftilde6 class cannot be identified filteredly with
the usual compact-support A3 class. Tensoring does not remove the obstruction.

## 5. New Tate refiltration and the mixed Hodge claim

The new K filtration places all of e,z,r in F1 and none in F2; its complex
weight filtration jumps at zero. Under exactly this newly declared data,
the maps `pi(z)=u`, `pi(r)=-u`, `i(u)=z`, and `h(r)=e` satisfy the rational
SDR and preserve the stated filtrations. The old filtration would fail on
r under pi, so this is not a hidden preservation claim.

The comparison to the algebraic Cech target factors through the explicitly
normalized Betti/de Rham comparison. The only nonzero cohomology is degree2
and carries type(1,1). Differential strictness is supplied by the displayed
filtered contractions. With complex W-jump0, `H^n(Gr_k^W)` has weight k+n,
so the surviving H2 has weight2, not weight0 and not weight4. These verify
the mixed Hodge complex conditions for the newly supplied selected model
and the displayed comparison. They do not identify its new filtration with
the old real-costar filtration or assert a native Kähler arrow.

The tensor homotopy uses `(i pi)` before the h position, with the Koszul
evaluation sign. The example H2(r,r)=(e,r)-(z,e) has the correct sign.
Since the first-factor h contributes (e,r) and the second sees pi(r)=-u,
there is no omitted negative sign. Tensoring preserves the stated weight
shift and multiplies the period normalization by `(2*pi*i)^(-m)`.

## 6. Eight-period retention is source-side, not transportation

The inherited factor evaluations are `integral_P T=1` and
`integral_L eta=1`; gauge subtraction adds an exact differential with zero
link period. Their threefold products give eight values one by Fubini, and
the coordinate-subtorus pairing remains the inherited eight-by-eight identity.
None of those calculations is altered by adding the rational comparison.

However, the new cohomology projection sends every word containing e to
zero. It therefore does not preserve the seven mixed correction-word period
evaluations as evaluations on the target relative cohomology generator.
Their source product chains were not all relative cycles to begin with.
The correct record is: source-side bulk period data retained, target relative
Thom/flux class compared, no eight-period transport claim. I communicated
this distinction to the author and requested an explicit receipt flag.

## 7. Residual and authority

The obstruction is receiver-local proved mathematics in the displayed scope.
The positive comparison is an actual rational/topological relative comparison
and a separately supplied Tate-refiltered algebraic comparison. Their guards
exclude preserving the old shifted filtration, making q holomorphic,
identifying arbitrary smooth integrals with rationals, erasing flux, strict
multiplicativity, native categorical reconstruction, or broad benchmark
discharge. Main-agent adjudication remains required; agreement in this review
does not itself promote an atlas or grammar edge.

## 8. Review response and updated mathematical endpoint

The author implemented the requested scope distinction without altering the
comparison theorem. The updated tensor receipt reconstructs all `2^m` bulk
periods from the literal disk/link chains and records
`bulk_periods_are_source_side_auxiliary_data=true`,
`mixed_bulk_period_cube_transported_by_comparison=false`, and
`bulk_test_chains_relabelled_relative_cycles=false`. The prose now explicitly
states that the projection kills e-containing words and transports the relative
Thom/flux class, not all eight auxiliary observers. These are the correct
guards; the concern in Section 6 is resolved rather than deferred.

Updated reviewed snapshots:

| File | SHA256 |
|---|---|
| theory323-fold.md | 559eddcf66c69c01761dcd11ab9aec3f6ccd62c2f913386ac4e8efb9aee51ddf |
| apoly/theory323_fold.py | e7a260cb7f241774be4f22aa04d71b5418fda8a3faacc4fc4fdfb7caadeec59a |
| tests/test_theory323_fold.py | 480c5dd2fc0fd99b605fad2913472c446a5707f6cb3966cdd977fdb31e1697df |

All eight updated tests pass, including the period-scope assertions. The
bounded verdict remains favorable for the exact guarded claims above.

## 9. Frozen receipt verification

The final `theory323-fold.json` has SHA256
`94394c92736abe59cf56d00761568a5ecde15524fb62b3ae345fb952db338c6e`.
Its parsed contents equal a fresh evaluation of the current `evidence()`
function exactly, and every one of its six file pins matches the current
file contents. The final example has all eight source bulk periods one,
explicit source-only/nontransport guards, nonzero old F2, the inherited
filtered-comparison obstruction, retained flux, and no old-filtration
preservation flag. No further mathematical change was required.

# Theory296 — independent hostile review of relative geometry

Reviewer: the fresh blind-halo/coherence agent, reviewing another agent's
relative proof after completing its own lane. Baseline
`d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`. Advisory; automatic promotions = 0.

## Verdict

No mathematical blocker was found in the scoped statements. The relative
Hilbert-spread/curve-trace argument, explicit cyclic-degree-six marked germ,
and rank6300 Tate-**surface receiver** reduction pass the checks below.
The last conclusion concerns rational (2,2) classes inside a rank6300
subspace; that subspace is emphatically not itself a Tate Hodge structure.
Existing geometry and source inputs remain named premises, not executable
geometric authentication. No original files were edited by this reviewer.

## Independent receiver checks

1. **All special fibres in spread.** Fixed Hilbert-polynomial parameter
   spaces are proper over the smooth algebraic base. A finite tuple with
   rational coefficients has countably many possibilities, and equality
   with the global marking is locally constant on each connected component.
   Proper images are closed; Baire forces a dominant retained component.
   Closing a generic-fibre closed point gives a projective generically finite
   surjection, and pulled-back universal families stay flat at every point.
   On a curve, normalization is proper and quasi-finite, hence finite.
   Trace descent uses actual finite pushforward and all ramification
   multiplicities; reduced integral horizontal images are flat over a smooth
   curve because their local coordinate rings are torsion-free over DVRs.
   Equality on the unramified generic locus extends by class constancy. No
   naive closure of arbitrary fibre representatives or global simultaneous
   resolution is used.

2. **Algebraic marked base and Picard guards.** The bounded-norm integral
   marking space is algebraic and finite over the smooth base after the
   required weight-zero Tate twist; the finite fibre product preserves the
   chosen markings. This matches [CDK Theorem 1.1 and Corollary 1.2](https://publications.ias.edu/sites/default/files/70_LocusHodgeClasses.pdf).
   The generic Picard alternative retains both an actual section and
   universally trivial pushforward of the structure sheaf, as required by
   [Stacks 0B9K, Lemma 44.4.3](https://stacks.math.columbia.edu/tag/0B9K).
   Smooth proper geometrically connected factors meet that hypothesis after
   splitting components. The claimed global special-fibre result comes
   from Hilbert spread, not the generic Picard alternative.

3. **Actual cyclic-six isogeny, not just a j-value.** The quartic-to-cubic
   formula and degree-two quotient have genuine rational inverses/kernel
   data. The differential multiplier is omega, so the origin-preserving
   endomorphism squares to [-2] by characteristic-zero tangent faithfulness.
   Its dual is -phi. Thus alpha=phi-[2] has alpha-dual times alpha=[6], and
   its order-six finite etale kernel is cyclic. The subgroup deformation
   sits inside the actual J[6]; translation is free, so the projective
   quotient meets [Stacks 07S7](https://stacks.math.columbia.edu/tag/07S7).

4. **Exact marked germ and variance.** The independently reconstructed
   connection reduces derivatives modulo exact d(R/y), not numerical periods.
   Eliminating the second period yields the stated P,Q and Schwarzian.
   The u(s) chain rule agrees identically with the inherited native r(s).
   The actual s-to-minus-s isogeny gives oddness in the marked eigenbasis.
   Equal Schwarzian, zero value and oddness force z=a r. The degree-six
   pullback has eigenvalues lambda=omega-2 and mu=-omega-2: pullback sends
   e+z(t) ebar to lambda e+mu z(t) ebar, hence z(t)=(lambda/mu)z(s).
   This confirms the direction of kappa=(1-2omega)/3 rather than its inverse.
   Nonzero j derivative at 8000 supplies local uniqueness. The native graph
   divisor's full Betti/residue column is correctly left uncalibrated.

5. **Actual projector and resolution.** The order512 action genuinely
   preserves both perturbations and lifts to the Fermat-surface factor of
   the degree64 map. Its character set is Galois-stable, so the projector
   is rational. Surface H0/H4 and ambient H2 have trivial character and are
   killed; H1/H3 vanish; deck invariance excludes unwanted curve H0/H2
   terms. The retained surface H2 is rational (1,1), so only divisor
   algebraicity is needed on the two-curve product. The resolved map's
   exceptional degree-four classes reduce to centre H2(-1) and H0(-2).
   Thus rational domination uses the morphism identity p_*p^*=64 and actual
   exceptional corrections, not the invalid unresolved-graph shortcut.

Fixed-polynomial projectivity and universal flat families were checked at
[Grothendieck, Bourbaki 221, Theorem 3.2 and Hilbert specialization](https://www.numdam.org/item/SB_1960-1961__6__249_0.pdf),
with the [published erratum](https://www.numdam.org/item/SB_1961-1962__7__302_1.pdf).
[Stacks 0CZX](https://stacks.math.columbia.edu/tag/0CZX) independently confirms
the flat/proper universal-functor condition; it was not misused by itself as
a projectivity theorem.

## Independent exact counts and strong hostile witnesses

An independent loop over all six-tuples in {1,...,7}^6, without importing the
candidate's counting function, recovered all14707 primitive characters,
175 rational-Tate surface characters, and exactly36 native characters per
such surface character. The decomposition is 6300+4536+3871=14707.

The **complex Hodge dimensions at the Fermat fibre** of the rank6300 receiver
are (H31,H22,H13)=(1351,3598,1351). Exactly2070 of its native characters
pass the separate all-Galois-conjugates-(2,2) test. These are finite character
counts, not a new variation-wide assertion about rational Hodge dimensions.

- alpha=(1,1,1,1,5,7) belongs to the rank6300 receiver but has total sum16,
  hence type(3,1), not(2,2).
- alpha=(1,1,3,6,6,7) is individually(2,2), but not all its conjugates are.
  Thus even3598 must not be relabelled as a rational Hodge-class count.
- Surface beta=(3,3,3,7) is individually(1,1), while its orbit also contains
  (1,1,1,5) of type(2,0); the all-conjugates Tate guard is necessary.

The candidate's five tests passed independently in0.238 seconds. They check
literal curve equations, exact connection/Schwarzian identities, complete
counts and scope rejection. The JSON distinguishes this replay from the
independent count above and from the written geometric reconstruction.

## Publication and API observations

The new supplied-input native services do not advertise geometric validation:
marked Betti coordinates remain the caller's premise, integral membership is
not an integral Chow construction, and unit cancellation is not a directed
filler or isospectral deletion. The publication schema's rational-H22 and
not-all6300-Hodge guards are correct. The parent was asked to make its short
coordinate label say "native Tate-surface receiver rank" to preserve that
distinction even when shown outside the full theorem prose.

A minor parser issue was identified: the relative-scope helper initially used
truthiness for Boolean premises, accepting the string "False". Exact-Boolean
hardening was requested from the owning agent. Its final disposition and
targeted regression receipt are recorded in the JSON. This helper validates
declared scope, never the geometric truth of supplied premises.

The owner repaired all four flag positions. The reviewer reran the final
six-test module independently: all passed in0.236 seconds, including36
non-Boolean flag rejections and5 invalid-dimension guards. The parent also
changed the short publication label to "native Tate-surface receiver rank".
Both review findings are resolved without changing the mathematical proof.

## Limits of this review

This is not a formal proof audit of CDK, resolution, representability or
Lefschetz (1,1), and not a reconstruction of native fourfold cycle equations.
No algorithm, denominator bound, effectivity, integral Chow saturation,
whole primitive cohomology theorem or universal Hodge conclusion is accepted.
No heavy source-index/materialization run was performed. Main-agent
receiver-local adjudication remains the only promotion boundary.

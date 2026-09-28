# Theory306 blind four-client sentinel

Status: frozen baseline-only advisory packet, 2026-09-28. Baseline commit:
`7167b0488ef73250facf822c724368dd04055ffe`. Role: fresh blind sentinel.
`automatic_promotions = 0`; no atlas, grammar, coordinate, or standing-client
change is authorized by this packet.

## Visibility and checks

The read allowlist and SHA256 byte pins are recorded in
`theory306-blind-agent.json`. No Theory306 draft, plan, expected conclusion,
successor seed, or corpus-mirror material was read before this packet was
frozen. Prior mathematical proofs were not replayed. The Theory305 blind
packet was read as historical benchmark state, not as evidence of a fresh
independent proof. The Theory305 atlas manifest was inspected only through
line 230 for version/configuration metadata; its underlying mathematical
collections were not explored. The coordinate delta was hash-only. A search
of the Theory305 baseline file exposed only lines matching halo/manifest.

All 16 input byte streams were compared with `git show` at the pinned commit
and were identical. Exact JSON checks established that all four v31 client
specification hashes, semantic digests, obligation arrays, and normalized
residual ASTs match the Theory305 conditioned receipt. Its `residual_before`,
`standing_residual_ASTs`, and `standing_residual_after` are identical to the
specifications. All 15 obligations remain open. The halo manifest retains the
same obligation digest, `a9ac7b06953edfe4e488fe5540f6bb054148bcc252e1a17f4704440d697a5c67`.

This is a manual type/guard sentinel with exact structural consistency checks:
zero route queries, zero newly supplied native maps, zero deep attacks, zero
discharges. It makes neither a no-path claim nor an impossibility claim.

## Four no-change receipts and next-input questions

| Client | Inherited bounded evidence | Next exact input and output sorts | Blind result |
|---|---|---|---|
| Classical Hodge | Finite quadratic form, isotropy count, integral cycle components, scoped smooth Prym source client | `ChowCarrier`, `SelectedHodgeClass`, `FilteredPeriodPacket`, `PositivityWall` on the same named smooth projective complex variety; native `CycleClassMap` and `FilteredPeriodComparison`, followed by a separately certified `AlgebraicCycleFamily` spanning the targeted rational class space | Three standing ASTs unchanged/open |
| Categorical Kahler | Same-carrier volume/canonical separator and bounded-complexity estimate | `HarmonicCarrier`, `MomentPacket`, `ResponseJet`, `OperationalHigherDiagram` retaining all carrier data; native `OffDiagonalResponse`, `GeometricMorphism`, and `SameObjectComparison`, with a separate nonlinear integration argument for `NonlinearMomentCorrespondence` | Four standing ASTs unchanged/open |
| Discrete-Lie | Ordered integral Massey triple, full ambiguity and native period comparison | `ActionGroupoid`, `BuildingApartment`, `CartanDefect`, `TraceRankPacket` with actual stabilizers, chain degrees and actions; `EquivariantChainMap` plus checked overlap/opposition data toward `GlobalBuildingMorphism`, then native `MeasurableBoundaryMap` and `RigidityRealization` | Four standing ASTs unchanged/open |
| Condensed-perfectoid | Laurent and separate-univariate completion with scoped section obstruction | `CondensedObject`, `FiniteFreeComparison`, `SolidBaseChange`, `PerfectoidTower` on one specified coefficient ring, tower and site; `FiniteFreeCondensedComparison`, compatible completed base change and `TensorLimitExchange`, followed by effective descent producing `PerfectoidRealization` | Four standing ASTs unchanged/open |

These are research questions and required interfaces, not executable
constructions. In particular the similarly named input `FiniteFreeComparison`
is not silently identified with the required output
`FiniteFreeCondensedComparison`.

Hodge guards: rational cycles and rational Hodge classes, codimension versus
bidegree, same projective receiver, proper-push/flat-pull variance, actual
descent through rational equivalence, and effectivity separate from a signed
class. Falsifiers are a Chow relation with nonzero claimed image, a failed
filtered comparison, or a targeted class outside the proved cycle image.
Actual compact-support trace, affine Chow, full support kernel, omitted
boundary, projective endpoint, and integral saturation are not supplied by
the finite quadratic or Prym receipt.

Kahler guards: fixed carrier, declared real/complex coefficients, analytic
branch, response order distinct from cohomological degree and rank, native
naturality direction, and a geometric rather than freely adjoined filler.
Falsifiers are a failed naturality square, a missing off-diagonal component,
incompatible carrier structures, or a nonzero higher nonlinear defect.
Volume/canonical comparison does not identify the nonlinear moment map.

Lie guards: named lattice action and building/boundary, declared
integral/real/local-field module and localization, stabilizers, augmentation,
chamber/place, cell degree, and boundary measure class. Falsifiers are a
nonzero action defect, nontrivial overlap/opposition composite, failure of
almost-everywhere equivariance, or failed lattice/field hypotheses. Ordered
Massey and period data alone do not extend a map to the ambient building or
establish rigidity.

Condensed guards: named condensed/solid category, coefficient topology,
ordinary/completed/solid tensor distinctions, derived versus underived limits,
completeness/exactness, untilt/place, coherent tower transition maps, variance,
and effective descent in the actual site. Falsifiers are incompatible
finite-stage maps, altered topology, a nonzero derived-limit defect, failure
of the claimed comparison equivalence, or ineffective descent. A faithful
algebra image is not a full endomorphism-algebra identification.

The inherited scoped `TensorLimitExchange` result is explicitly preserved:
`B=Z[t,(1+t)^-1]`, solid B-modules, compact
`E=Rlim iota(B/t^n)`, all small products and all actual countable inverse
towers. Its recorded proof is `theory271-solid-all-object.md`, SHA256
`6d3fceace34b5ab6fd66f1de2146a753980f4741e2acfe471a4f7c45c2a6a95b`.
This proof was not replayed. Identification with the benchmark's specified
perfectoid tower/site and effective descent remains unpaid; the scoped
discharge is neither erased nor widened.

## Cheap hostile controls

These elementary controls expose invalid promotion schemas only. They are
not counterexamples in the four native conjecture receivers.

1. **Rational span is not saturation.** The inclusion `2Z -> Z` has equal
   rank and becomes an isomorphism over Q, but its cokernel is `Z/2`. A
   rank/rational-span check cannot certify integral saturation. This is an
   inherited guard, not a replay of the lattice receiver.
2. **Finite response jets are not nonlinear equality.** For every fixed
   `N >= 1`, `f(t)=t` and `g(t)=t+t^(N+1)` have identical Taylor coefficients
   through order N at zero, but differ at every nonzero t. Thus matching any
   fixed finite jet does not prove the all-order correspondence. Both maps
   even have derivative one at zero; local invertibility does not repair the
   missing equality.
3. **Local triviality is not coherent globalization.** Put one-dimensional
   Q vector spaces on the three vertices of a cycle and invertible edge
   transports `1,1,-1`. Each edge is individually an isomorphism. A nonzero
   globally compatible section would satisfy `v=v` around the first two
   edges and `v=-v` after the last, hence `2v=0`, impossible over Q. The
   holonomy is `-1`; local isomorphisms alone do not trivialize it. This is a
   finite overlap control, not a building obstruction.
4. **Stagewise isomorphism is not a tower morphism.** Take identical inverse
   towers `V_n=Q`, with every transition the identity. Stage maps
   `f_n=(-1)^n id` are all isomorphisms, but commutation requires
   `f_n=f_(n+1)`, which fails since their difference is `2(-1)^n id`.
   Consequently they induce no map of these towers. This algebraic control
   does not contradict the inherited guarded solid exchange theorem.

## Bounded synthesis

All clients receive digest-preserving no-change receipts. Shared language
such as "same receiver" and "coherent comparison" suggests a question, not a
shared adapter: coefficient categories, variance and native realization have
not been identified. A conditioned deep attack should begin only when a new
typed output, exact receiver-valid obstruction, or matching source theorem
strictly changes one of the named obligations. Fresh corpus work may begin
after this packet is frozen; it cannot retroactively change this blind pass.

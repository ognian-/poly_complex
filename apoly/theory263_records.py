"""Fine-grained work addresses; commits remain coherent validated phases."""
from theory257_adjudication import ROOT,install
ROWS=[
('Baseline and inherited obligations','theory263-plan.md','Pin Theory262 and preserve all open native receivers.'),
('Fresh blind four-client sentinel','theory263-blind-halo.md','Freeze15 hard gates before new literature and expected conclusions.'),
('Wave35 intake identity','theory263-corpus-integration.md','Distinguish70 screened papers,22 second reads,24 cards and6 focused primary reads.'),
('Sixth disjoint review frame','theory263-bulk-preparation.md','Freeze27987 new records after excluding139959, plus208 prospective calibrations.'),
('Nonzero-target normalized contraction','theory263-transport.md','Retain the target differential in the normalized deformation-retract equations.'),
('Uniform completed product topology','theory263-transport.md','Uniform positive t-gain permits complete products; stagewise data alone do not.'),
('Two-order resolvent comparison','theory263-transport.md','Noncommutative factorization identifies stage-then-Roos and reverse transfer.'),
('Corrected Roos inclusion and projection','theory263-transport.md','Keep the lower KFI and PFK terms with their signs.'),
('Degree-minus-two correction','theory263-transport.md','KFK is generally nonzero and cannot be erased by a two-term simplification.'),
('Bond homotopy shear','theory263-transport.md','A supplied DS+SD difference determines the corrected lower shear.'),
('Homotopy naturality residual','theory263-transport.md','The inclusion square retains KSI; it is not silently strictly natural.'),
('Exact polynomial guards before jets','theory263-transport.md','Check all Q[t] input equations before reducing modulo requested t precision.'),
('Independent rational matrix reconstruction','theory263-independent-review.md','Cross-review signs, variance and independent matrix inversion.'),
('Scaled transport instance','theory263-search-adjudication.json','A fresh seven-basis packet exercises nonzero e and higher homotopy corrections.'),
('Prescribed incoming and outgoing legs','theory263-comparison.md','Construct allowed images for the specified map, not just any comparison.'),
('Coend constraint compatibility','theory263-comparison.md','Representative transport respects balancing and all specified legs.'),
('Internal-Hom constrained transpose','theory263-comparison.md','Transfer constraints through actual residual functions and untranspose.'),
('Bijectivity is tested on the original map','theory263-comparison.md','Do not confuse an invertible comparison with its curried shape.'),
('Pointwise feasibility versus naturality','theory263-search-adjudication.json','C3 fixed-to-free action supplies an exact naturality obstruction.'),
('Equal candidate-cap route separation','theory263-policy.md','Direct cap3 succeeds, backward cap3 stops, cap4 reopens; no CPU claim.'),
('Smooth fixed-pole base-change contract','theory263-corpus-review.md','Separate derived arbitrary base change from smooth connection base change and degeneration.'),
('Ramified node resolution','theory263-hodge-bridge.md','Resolve zs=R² with two charts and extend reciprocal/involution data.'),
('Rational bridge principal cancellation','theory263-hodge-bridge.md','Odd bridge graph differences are principal on their P1xP1 components.'),
('Proper push of nonzero graph boundary','theory263-hodge-bridge.md','Boundary2 beta-tilde pushes to2 beta; no octic fourfold lift inferred.'),
('Deck presentation and isotropy distinction','theory263-corpus-review.md','A diagonal torus has36 presentation vertices over18 image vertices.'),
('P1 gluing proof-gap control','theory263-corpus-review.md','The displayed fractured-section map fails restriction naturality; gluing truth not decided.'),
('Coefficient-aware braid determinant correction','theory263-corpus-review.md','B3 falsifies sparse scalar support while the coefficient-dependent norm identity survives.'),
('Graded tropical observer metric fold','theory263-metric.md','Lipschitz grades recover distances and quotient-shortcut loss.'),
('Leaf factorization and Fisher information','theory263-leaf-information.md','Leaf-product Gibbs law and guarded covariance ranks extend the exact Kirchhoff/Prüfer factorization.'),
('Complete wave dispositions and false friends','theory263-corpus-integration.md','All24 cards retained with bounded authority and lexical/category mismatch guards.'),
('Main quantified source-role contracts','theory263-bulk-adjudication.md','Nine main groups interpret65 exact predicates without claiming theorem reproof.'),
('Forty-seven individual nonobserver exceptions','theory263-bulk-exception-review.md','Read exact native operands, chronology, rankless horns and source constraints.'),
('Contradicted Work receipt bindings','theory263-bulk-adjudication.md','Three source-link rejections retain both identities; no mathematical refutation.'),
('Five hundred scoped residual declarations','theory263-bulk-adjudication.md','Retain per-row missing inputs and conditional meaning; no automatic vanishing iff.'),
('Forty-seven typed historical coordinates','theory263-coordinate-review.md','Twenty-eight rows gain explicit guard, axis, authority or provenance refinements.'),
('Supplemental interpretation preservation','apoly/theory263_bulk_admission.py','Carry exact meanings and companion pointers into indexed claims, validating transitive pins.'),
('Disjoint source-role registry merge','adjudication/theory263/coverage-v1.json','Preserve139959 old rows and add the approved sixth tranche, not executable bindings.'),
('Calibration and authority funnel','theory263-bulk-adjudication.md','Separate selection, source predicates, main role judgment, mathematical proof and runtime binding.'),
('Post-freeze independent questions','theory263-heldout-questions.json','Fourteen supplied instances and mathematical expectations; known-family exposure disclosed.'),
('Exact native candidate adjudication','theory263-search-adjudication.json','Requested occurrences, exact outputs, guards and bounded stops receive explicit decisions.'),
('Frozen bulk on-off retrieval contrast','theory263-source-search-review.md','Same atlas and ranking, differing role registry; source contacts manually scoped.'),
('Live proposal probe feedback cycle','theory263-live-feedback.md','Bound native construction stays separate from whole-atlas advisory retrieval.'),
('Verifier-constrained policy evaluation','theory263-policy.md','Export grouped trajectories; insufficient independent data for training or RL.'),
('Conditioned benchmark accounting','theory263-conditioned-halo.md','Hodge and complete-transfer prerequisites advance; all15 hard gates remain open.'),
('Six formal resolvent kernels','env-lean/EnvLean/Resolvent263.lean','Lean checks noncommutative ring identities, not analytic completion or Chow geometry.'),
('Append-only atlas grammar coordinates','theory263-publication.json','Publish native and source-scoped interfaces with separate authority and provenance.'),
('Proportional closure validation','theory263-validation.json','Check new tests, pins, disjoint registry, reconstruction, live search and selective Lean.'),
('Synthesis and strongest successor','theory263.md','Preserve discoveries and obstructions; continue supplied geometric transport and cost-aware search.')]

def build():
    assert len(ROWS)==48
    for n,(title,path,claim) in enumerate(ROWS,38531):
        assert (ROOT/path).is_file() or path in ('theory263-publication.json','theory263-validation.json',
          'theory263-live-feedback.md','theory263-leaf-information.md','theory263.md')
        install(f'work-{n}.md',f'''# Work {n} — {title}

Theory263; baseline `c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9`.

{claim}

Argument/evidence: [{path}]({path}). Its precise guards, authority, residuals
and non-claims govern this Work; the address adds no proof authority. Closure
pins the final evidence. `automatic_promotions=0`.
'''.encode())

if __name__=='__main__':build()

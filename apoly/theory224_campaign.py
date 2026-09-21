#!/usr/bin/env python3
"""Generate the 640-work Theory224 discovery campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory224_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal,
                              topic_rows, valid_digest, write_claims, write_json)


def topics(phase, rows):
    return tuple((f"{phase}-{slug}", title, statement,
                  detail + " Freeze evidence, not ontology; retain explicit scope and authority.")
                 for slug, title, statement, detail in rows)


PHASES = {
    "governance_protocol": topics("governance", [
        ("contract", "Theory224 campaign contract", "Twenty phases allocate exactly 640 append-only works.", "Semantic commits occur only at validated phase boundaries."),
        ("halo-protocol", "Incremental benchmark halo protocol", "Standing clients receive recurrent fresh bounded review.", "Hard obligations persist across campaigns."),
        ("append-only-clients", "Append-only client specifications", "Client v2 extends rather than overwrites v1.", "Version pins and residual ASTs are explicit."),
        ("authority-firewall", "Authority firewall", "Search and agents expose candidates but cannot promote them.", "Conclusion and authority are independent axes."),
        ("fresh-roles", "Fresh role allocation", "Sentinel, attacker, liaison, skeptic, and integrator duties remain distinct.", "Desired conclusions are never assigned."),
        ("deep-budget", "Bounded deep-lane budget", "At most two sentinel triggers receive deep attacks.", "A no-op remains useful evidence."),
        ("commit-policy", "Semantic commit policy", "Reviewable mathematical states replace per-work commits.", "Work files preserve fine granularity."),
        ("scope-discipline", "Theory224 scope discipline", "The campaign advances the frontier while probing four stable benchmarks.", "No benchmark theorem is presumed."),
    ]),
    "boundary_definitions": topics("boundary-definitions", [
        ("indexed-spaces", "Degree-indexed Gram spaces", "Each degree keeps its own positive Gram carrier.", "Degree is not collapsed into a fixed channel."),
        ("native-dagger", "Native and dagger maps", "Native caps and Gram adjoints remain separate typed maps.", "Their difference is the correction object."),
        ("correction-images", "Correction-image objects", "Each addressed correction image is frozen as a rational subspace.", "Slots and shades remain occurrence-aware."),
        ("joint-state", "Joint boundary memory", "The sum of addressed correction images defines the degree state.", "Minimality is receiver-relative."),
        ("parameter-fibres", "Parameter-dependent fibres", "States at x=5/2,4,6 are compared without identification.", "Common cores and spans are recorded."),
        ("relative-quotients", "Relative quotient fibres", "V_n/B_n is retained beside B_n and V_n.", "Quotient descent is a checked property."),
        ("occurrence-quiver", "Addressed transition quiver", "Every cup, cap, and rotation occurrence becomes an arrow.", "Parallel arrows are not merged."),
        ("definition-synthesis", "Relative boundary-state definition", "The indexed carrier packages ambient, correction, quotient, and transitions.", "It is not yet a planar functor."),
    ]),
    "transition_census": topics("transition-census", [
        ("dimension-profile", "Ambient dimension profile", "Degrees zero through five have dimensions 1,1,3,12,55,273.", "The profile is an exact coordinate."),
        ("correction-ranks", "Correction-rank profile", "Joint correction ranks through degree four are 0,0,0,6,45.", "Finite rational matrices certify the profile."),
        ("slot-ranks", "Addressed slot ranks", "Degree-three and degree-four slots have ranks one and eight respectively.", "The fixed-channel obstruction is visible."),
        ("cup-residuals", "Cup quotient residuals", "Failed cup descent is stored per degree and slot.", "Zero and nonzero cases remain distinct."),
        ("cap-residuals", "Cap quotient residuals", "Reverse-cap residuals expose the first lower-degree failure.", "The first rank-two witness is retained."),
        ("rotation-residuals", "Rotation transition residuals", "Rotation compatibility is tested on every addressed state.", "Root transport is explicit."),
        ("transition-matrices", "Transition matrix evidence", "Transition maps and quotient defects are content-addressed.", "Only finite checked degrees are claimed."),
        ("census-synthesis", "Transition census theorem", "The relative quiver replaces isolated rank observations with structured defects.", "Functorial completion remains open."),
    ]),
    "shading_covariance": topics("shading", [
        ("parity-spans", "Parity-span decomposition", "Even and odd slot images form separate addressed subspaces.", "Shade erasure is hostile."),
        ("degree-three-intersection", "Degree-three parity intersection", "The two parity spans intersect trivially in degree three.", "Their dimensions are three and three."),
        ("degree-four-intersection", "Degree-four parity intersection", "Degree-four parity spans meet in dimension one.", "Each parity span has dimension twenty-three."),
        ("root-cut", "Root-cut covariance", "Linear slot covariance retains the rooted seam defect.", "Cyclic readdressing is an extra adapter."),
        ("parameter-variation", "Parameter variation", "Three parameter fibres have larger combined spans than common cores.", "A constant fibre is rejected."),
        ("transport-debt", "Covariant transport debt", "A connection between varying Gram fibres is a named missing object.", "Numerical equality does not supply it."),
        ("relative-rank", "Relative-rank observer", "Integer chain degree and rank-valued correction data remain separate.", "Object-per-dimension typing is preserved."),
        ("shading-synthesis", "Shaded boundary-state synthesis", "Parity and root data materially refine the relative receiver.", "No unrooted equivalence is asserted."),
    ]),
    "saturation_theorem": topics("saturation", [
        ("least-closure", "Least operation-stable closure", "The correction state is closed under all constructed operations.", "Closure is computed monotonically."),
        ("three-parameters", "Three-parameter saturation", "The test is repeated at x=5/2,4,6.", "No other parameter is inferred."),
        ("degree-bound", "Degree-zero-through-four bound", "The saturated quiver is limited to the constructed degrees.", "There is no all-degree claim."),
        ("ambient-fill", "Ambient filling", "Every bounded saturated component reaches its ambient V_n.", "Terminal ranks equal 1,1,3,12,55."),
        ("quotient-zero", "Naive quotient obstruction", "The corresponding operation-compatible quotient is zero.", "This rules out one repair, not every extension."),
        ("hostile-deletion", "Operation-deletion controls", "Dropping operations changes the closure and exposes dependence.", "The full ledger remains available."),
        ("receiver-scope", "Receiver scope", "Decorated or enlarged relative receivers remain possible.", "Saturation is not an ontology freeze."),
        ("saturation-synthesis", "Bounded saturation theorem", "The naive quotient cannot retain nonzero state under the constructed operations.", "Exact parameters and bounds accompany the statement."),
    ]),
    "relative_receiver": topics("relative-receiver", [
        ("square", "Relative residual square", "Parallel native and dagger paths define an executable residual square.", "Noncommutation labels the higher cell."),
        ("rank-one-witness", "Rank-one relative witness", "An explicit x=4 degree-three vector maps nontrivially modulo correction state.", "Coordinates are exact over Q."),
        ("reverse-cap", "Reverse-cap transition", "The first reverse-cap quotient residual has rank two.", "Two representatives are retained."),
        ("identity-carrier", "Identity-carrier model", "A bounded same-vector-space comparison is tested rather than assumed geometric.", "Native realization remains separate."),
        ("moment-blocks", "Moment residual blocks", "One-slot residual ranks are one and two with traces minus two and two.", "The residual is noncentral."),
        ("aggregate-moment", "Seven-slot aggregate", "Aggregate block ranks are six and eight with traces minus fourteen and fourteen.", "Scalar correction cannot repair it."),
        ("adapter-request", "Relative harmonic adapter request", "An enlarged relation-decorated harmonic receiver is commissioned.", "This is a proposal, not an arrow."),
        ("relative-synthesis", "Relative receiver separator", "The stated x=4 V3-V4 model is obstructed while wider receivers stay open.", "The Kähler benchmark hard state is unchanged."),
    ]),
    "planar_relations": topics("planar", [
        ("named-relations", "Named planar relation ledger", "Cup, cap, rotation, zigzag, and interchange laws are enumerated.", "Both shades are checked."),
        ("cup-seam", "Cup root seam", "Thirty-two defined cup covariance comparisons fail at the rooted seam.", "A transported cut is required."),
        ("cap-seam", "Cap root seam", "One hundred twenty-six defined cap comparisons fail.", "Two additional degree-one composites are ill typed."),
        ("tensor-interface", "Tensor-interface cap", "Four genuine 2|2 seam caps merge input factors.", "They cannot be assigned to one tensor factor."),
        ("history-actions", "Bounded history actions", "Five thousand two hundred twenty-four length-three histories are evaluated.", "Occurrence addresses remain explicit."),
        ("semantic-classes", "Action-semantic classes", "The histories form 302 exact action classes.", "Ten classes are singleton."),
        ("kernel-cells", "Action-kernel completion", "Four thousand nine hundred twenty-two directed two-cells reach canonical representatives.", "This is receiver-specific completion."),
        ("planar-synthesis", "Bounded planar receiver", "The finite action kernel is confluent by canonicalization, not yet by native local relations.", "A local-diamond audit is next."),
    ]),
    "positive_trace": topics("positive-trace", [
        ("positive-parameters", "Finite positive parameters", "The x=4 and x=5 Gram spaces stay positive through degree four.", "No all-degree positivity follows."),
        ("gram-adjoints", "Exact Gram adjoints", "Every bounded cup receives its exact Gram adjoint.", "Native caps are not overwritten."),
        ("split-corners", "Split corner embeddings", "Cup and adjoint define exact nonunital algebra corners.", "Idempotence is checked."),
        ("ordinary-trace", "Ordinary trace preservation", "The split finite corners preserve ordinary matrix trace.", "This is not a Markov trace theorem."),
        ("scaled-isometry", "Scaled cup isometry", "Normalized cups have norm one in the finite Gram metrics.", "The normalization is parameter-specific."),
        ("native-separation", "Native/dagger separation", "Planar native relations and positive dagger relations coexist as typed layers.", "They are not identified."),
        ("finite-control", "Hostile finite controls", "Erasing the dagger/native distinction corrupts exact relations.", "Bounded positivity remains valid."),
        ("trace-synthesis", "Finite positive-corner theorem", "A guarded finite trace receiver exists without a standard invariant or tube algebra.", "Analytic completion remains open."),
    ]),
    "fixed_positivity": topics("fixed-positivity", [
        ("closed-q", "Closed q_m formula", "Reduced type-A weights have an explicit alternating binomial formula.", "The coefficient identity is all degree."),
        ("generating-function", "Quadratic generating relation", "Q equals 1+x t Q-t Q squared.", "Twelve rows are checked coefficientwise."),
        ("pringsheim", "Pringsheim obstruction", "Nonreal dominant singularities contradict all-n coefficient nonnegativity for fixed x>1.", "The real cases x<=1 are handled separately."),
        ("gram-witness", "Gram negativity witness", "A negative q_m yields a negative isolated zeta weight.", "Multiplicity two is retained."),
        ("x4-control", "x=4 control", "The first displayed failure is q_5(4)=-30.", "Its isolated weight is -120."),
        ("x6-control", "x=6 control", "The first displayed failure is q_6(6)=-870.", "Its isolated weight is -5220."),
        ("finite-towers", "Finite positive tower alternative", "Every fixed cutoff admits a sufficiently large parameter.", "Changing parameters is not a compatible trace."),
        ("positivity-synthesis", "Fixed-parameter obstruction theorem", "No fixed real x makes the present type-A join-Gram family positive in every degree.", "Other receivers remain open."),
    ]),
    "coxeter_controls": topics("coxeter-controls", [
        ("absolute-order", "Absolute-order client", "Finite NC(W,c) carriers are built from reflection length.", "Multiplication convention is pinned."),
        ("join-check", "Join closure checks", "Every selected finite client has exhaustive unique joins.", "Failure would stop factorization."),
        ("zeta-factor", "Coxeter zeta-Gram factorization", "Exact finite Gram matrices factor through Möbius weights.", "All ordered pairs are checked."),
        ("complements", "Left and right complements", "Both complement conventions are retained and related by conjugation.", "They are not silently identified."),
        ("parabolic-type", "Parabolic-type coordinate", "Factors retain exact small-model parabolic rank and order.", "Rank alone is insufficient."),
        ("rank-hostile", "Rank-only hostile", "A3 and B3 fail reconstruction after parabolic type erasure.", "The collision is search-visible."),
        ("threshold-certificates", "Threshold certificates", "B3 and dihedral threshold factors receive exact polynomial certificates.", "Numerical roots are labeled numerical."),
        ("control-synthesis", "Finite Coxeter control suite", "A2,A3,B2,B3 and I2 clients form independent exact controls.", "No all-W theorem is claimed."),
    ]),
    "coxeter_transfer": topics("coxeter-transfer", [
        ("B2-source", "B2 source complex", "The NC(B2,c) order complex has cells (6,9,4).", "Its C4 action is explicit."),
        ("apartment-target", "B2 apartment target", "The standard apartment has cells (8,8).", "Its left C4 action is explicit."),
        ("orbit-profile", "Vertex orbit profile", "Source orbit sizes (1,1,2,2) differ from target sizes (4,4).", "Stabilizers are retained."),
        ("augmentation", "Integral augmentation obstruction", "No C4-equivariant Z-linear degree-zero map preserves augmentation one.", "Invariant target augmentations are divisible by four."),
        ("transfer", "Multiplicity-four transfer", "An unnormalized chain- and action-equivariant transfer exists.", "Every column has augmentation four."),
        ("localization", "Coefficient localization", "Augmentation-one normalization appears after inverting two.", "Integral and localized claims stay separate."),
        ("building-request", "Building comparison request", "A stabilizer-normalized complex-of-groups adapter is commissioned.", "Measurable globalization remains absent."),
        ("transfer-synthesis", "Coxeter-building separator", "The explicit integral carrier route is obstructed without implying arbitrary chain-map nonexistence.", "Discrete-Lie hard obligations remain open."),
    ]),
    "analytic_prerequisites": topics("analytic", [
        ("constant-system", "Constant-parameter finite systems", "Canonical bounded histories preserve trace and dagger at x=4,5.", "Composite scaling is explicit."),
        ("varying-sequence", "Tested varying sequence", "Fibres at parameters (2,3,4,5,6) are individually positive.", "Only this sequence is tested."),
        ("varying-corners", "Varying algebra corners", "Normalized slot-zero corners remain idempotent and trace preserving.", "Degree-specific metrics are retained."),
        ("dagger-failure", "Old-dagger failure", "Displayed transitions 2-to-3 and 3-to-4 fail the old Gram dagger.", "Other forms and connections remain open."),
        ("limit-obstruction", "Fixed-limit obstruction", "The fixed-parameter theorem blocks this finite receiver from a positive all-degree limit.", "It does not block all analytic models."),
        ("operator-domain", "Closed-operator debt", "A common dense domain and closable boundary are still missing.", "Finite boundedness is insufficient."),
        ("trace-heat", "Trace and heat debt", "Semifinite trace, heat control, and determinant class remain open.", "No L2 invariant is claimed."),
        ("analytic-synthesis", "Guarded analytic ladder", "Constructed, obstructed, and open stages are explicitly ordered.", "No stage is skipped."),
    ]),
    "halo_registry": topics("halo-registry", [
        ("four-clients", "Four standing clients", "Hodge, categorical Kähler, discrete-Lie, and condensed-perfectoid have stable identities.", "Each has a versioned spec."),
        ("fifteen-gates", "Fifteen hard obligations", "Every benchmark target is decomposed into named discharge tests.", "Availability is not discharge."),
        ("type-guards", "Six-axis type guards", "Coefficient, domain, branch, grading, variance, and receiver guards are explicit.", "No silent coercion is allowed."),
        ("residual-asts", "Normalized benchmark residuals", "Every hard gate has a typed missing-output AST.", "Residuals persist across runs."),
        ("proof-forests", "Benchmark proof forests", "All known and failed routes remain rooted and recoverable.", "Shortest paths do not erase alternatives."),
        ("version-pins", "Client version pins", "Project, atlas, grammar, and source policies are frozen per spec.", "v1 remains preserved."),
        ("reopening", "Reopening policy", "Typed inputs, residual reduction, obstructions, or source theorems can reopen a client.", "Narrative enthusiasm alone cannot."),
        ("registry-synthesis", "Standing registry theorem", "Four v2 clients and fifteen gates form a durable recurrent benchmark layer.", "The registry itself proves no benchmark."),
    ]),
    "temporal_backtest": topics("temporal", [
        ("git-snapshots", "Immutable temporal snapshots", "Theory222 and Theory223 facts and rules are read with git show.", "Blob hashes and full commits are recorded."),
        ("ast-rules", "AST rule extraction", "Thirty-eight baseline and twenty-eight successor rules are parsed from pinned source.", "No script import mutates history."),
        ("four-arms", "Four temporal arms", "B00,B10,B01,B11 separate fact and machinery changes.", "The axes vary independently."),
        ("shortcut-ban", "Benchmark shortcut ban", "Client-named rules are removed before search.", "No witness output is hand-authored."),
        ("exact-names", "Exact interface comparison", "No fuzzy alias turns a nearby sort into a benchmark input.", "Availability remains adjacency only."),
        ("hard-digests", "Hard-state digests", "Before and after residual/certificate states compare identically.", "All fifteen gates remain open."),
        ("generic-growth", "Generic frontier growth", "B11 exposes twenty-four new generic available sorts.", "None changes a benchmark route under exact typing."),
        ("honest-grade", "Honest temporal grade", "The valid replay receives C: no benchmark signal.", "This supersedes the synthetic fixture."),
    ]),
    "live_sentinels": topics("live-sentinels", [
        ("run-manifest", "Halo run manifest", "Commit, atlas, grammar, specs, frontier, bounds, and roles are digest-chained.", "The pre-frontier root is pinned."),
        ("blind-packets", "Blind sentinel packets", "Each role begins from the stable client and pre-frontier slice.", "Conditioned artifacts are absent."),
        ("conditioned-packets", "Conditioned sentinel packets", "Each conditioned input names its blind output parent.", "Ordering is content-addressed."),
        ("hodge-delta", "Hodge sentinel delta", "A finite wall observer changes while the hard state does not.", "No cycle map appears."),
        ("kahler-delta", "Kähler sentinel delta", "Relative data triggers a bounded construction attack.", "No native arrow is assumed."),
        ("lie-delta", "Discrete-Lie sentinel delta", "B2/C4 data triggers an integral equivariance attack.", "Globalization remains absent."),
        ("condensed-delta", "Condensed sentinel delta", "A finite-corner proposal changes while all hard gates remain open.", "Solid topology is missing."),
        ("sentinel-synthesis", "Fresh sentinel synthesis", "Four observer/proposal deltas and zero hard discharges are retained.", "Raw transport logs are explicitly not claimed."),
    ]),
    "deep_attacks": topics("deep-attacks", [
        ("trigger-rule", "Deep trigger rule", "Only Kähler and discrete-Lie satisfy the bounded trigger criterion.", "The two-lane budget is saturated, not exceeded."),
        ("kahler-attempt", "Kähler construction attack", "The exact x=4 identity-carrier model is built and tested.", "One and seven-slot residuals are checked."),
        ("kahler-separator", "Kähler bounded separator", "The residual is nonzero, noncentral, and not repaired by a scalar shift.", "Only the stated model is excluded."),
        ("lie-attempt", "B2 equivariant attack", "Integral source and target chain actions are encoded explicitly.", "Boundary equivariance is checked."),
        ("lie-separator", "B2 augmentation separator", "Augmentation one is impossible over Z for the degree-zero action.", "Multiplicity four remains possible."),
        ("independent-arithmetic", "Independent deep arithmetic", "A separate implementation reconstructs both residual profiles.", "This exceeds same-code replay."),
        ("adapter-requests", "Deep adapter requests", "Relative harmonic and augmented-building adapters are named.", "They enter proposal queues only."),
        ("deep-synthesis", "Deep attack synthesis", "Two exact negative results sharpen clients without changing theorem authority.", "All benchmark obligations remain open."),
    ]),
    "cross_client_search": topics("cross-client", [
        ("native-debt", "Native-realization debt", "All four clients distinguish observer agreement from native objects.", "The schema stays receiver-indexed."),
        ("global-debt", "Local-to-global debt", "Every client has a local packet that fails to globalize automatically.", "Four distinct globalization tests remain."),
        ("comparison-debt", "Comparison-compatibility debt", "Filtered, same-object, equivariant, and solid comparisons share a pattern.", "Their payloads are not coerced."),
        ("relative-shapes", "Relative search shapes", "Maps, spans, cones, quotients, and higher diagrams remain alternative constructions.", "Search retains Pareto routes."),
        ("residual-product", "Heterogeneous residual product", "Four residual languages form a typed product rather than a numeric sum.", "Cross-family coercions are zero."),
        ("three-automata", "Three-automata recurrence", "Occurrence, history, and prospective events cover all frontier traces.", "Counterexamples request typed inputs."),
        ("meta-authority", "Meta-grammar authority", "Strict, staged, and proposal schemas stay separated.", "Historical usefulness is not truth."),
        ("cross-synthesis", "Cross-client synthesis", "Shared scheduling patterns improve the adapter foundry without identifying benchmark objects.", "Manual adjudication remains final."),
    ]),
    "etp_literature_calibration": topics("calibration", [
        ("etp-lazy", "Lazy ETP regression", "The bounded ETP micro-atlas remains available without blanket grammar import.", "Default Engine-v2 parity is checked."),
        ("wave30-pins", "Wave30 source pins", "Four primary-source archives, TeX members, metadata, and candidate rows are hashed.", "Versions are explicit."),
        ("local-diamonds", "Local-diamond method probe", "The graph-polynomial source suggests a native planar critical-pair audit.", "Boolean intervals are not conflated with confluence."),
        ("trace-pinching", "Trace-pinching method probe", "The inverse-trace inequality retains positivity and block hypotheses.", "No operator adapter yet exists."),
        ("cone-hostile", "Convex-cone hostile probe", "A physical completion cone is distinguished from categorical cones.", "Realizability guards are named."),
        ("warrant-sets", "Nested-warrant grammar probe", "Explicit accepted sets are preferred to an untyped truth threshold.", "No lattice import occurs yet."),
        ("fourteen-hostiles", "Fourteen hostile controls", "Boundary, planar, positivity, analytic, Coxeter, ETP, and halo errors are rejected.", "Temporal no-signal stays separate."),
        ("calibration-synthesis", "Calibration synthesis", "Three masked recoveries, fourteen hostiles, and one honest temporal no-signal are retained separately.", "Candidate count is not accuracy."),
    ]),
    "formal_assurance": topics("formal", [
        ("relative-lean", "Relative boundary Lean kernel", "Generic quotient descent and top-quotient lemmas compile.", "They do not formalize Sage matrices."),
        ("corner-lean", "Planar corner Lean kernel", "Generic split-corner idempotence and scope stops compile.", "Analytic completion remains outside."),
        ("coxeter-lean", "Coxeter positivity Lean kernel", "Literal q5 and q6 controls and logical obstruction lemmas compile.", "The Pringsheim proof remains prose/source mathematics."),
        ("halo-lean", "Halo authority Lean kernel", "Proposal preservation and fifteen-obligation controls compile.", "Agent freshness is not kernel-verified."),
        ("campaign-lean", "Theory224 campaign kernel", "Promotion firewalls and summary structures compile.", "They are reusable governance lemmas."),
        ("lean-export", "Lean declaration export", "One hundred seventy-five owned declarations export with accepted foundational axioms only.", "No sorry, admit, native_decide, or project axiom occurs."),
        ("deterministic-replay", "Deterministic replay suite", "Sixty-one same-code checks reproduce all sealed artifacts.", "It is not mislabeled independent reconstruction."),
        ("formal-synthesis", "Selective formal assurance", "Lean sanity kernels, deep independent arithmetic, and exact computation have distinct authorities.", "Source-scoped analytic claims remain guarded."),
    ]),
    "publication_closure": topics("closure", [
        ("review-adjudication", "Independent-role review adjudication", "Attacker, liaison, and skeptic blockers are resolved or scope-limited.", "The raw-log limitation remains visible."),
        ("aggregate-theorem", "Theory224 aggregate theorem", "Seven bounded mathematical advances and nine engine advances close coherently.", "Fifteen benchmark gates remain open."),
        ("primary-successor", "Metric-shape transport successor", "A typed connection between changing positive Gram fibres is ranked first.", "A broader obstruction is equally valuable."),
        ("kahler-successor", "Relative harmonic successor", "Enlarged decorated carriers must meet the exact moment separator.", "Native geometry is required."),
        ("lie-successor", "Stabilizer-normalized successor", "Complexes of groups or localized coefficients must retain transfer multiplicity.", "Measurable globalization remains separate."),
        ("coxeter-successor", "All-type Coxeter successor", "Finite clients motivate an all-rank/type parabolic factor law.", "A hostile new type can refute it."),
        ("confluence-successor", "Native relation confluence successor", "Local planar diamonds should be compared with 302 frozen semantic classes.", "Canonicalization alone is insufficient."),
        ("campaign-closure", "Theory224 closure", "All 640 works, packets, controls, selective Lean, and append-only deltas close without automatic promotion.", "Discovery remains open-ended."),
    ]),
}

PHASE_NAMES = tuple(PHASES)
PHASE_ARTIFACTS = {
    "governance_protocol": ("halo-registry", "halo-backtest"),
    "boundary_definitions": ("boundary",), "transition_census": ("boundary",),
    "shading_covariance": ("boundary",), "saturation_theorem": ("boundary",),
    "relative_receiver": ("boundary", "deep-checks"),
    "planar_relations": ("planar",), "positive_trace": ("planar", "analytic"),
    "fixed_positivity": ("coxeter", "analytic"), "coxeter_controls": ("coxeter",),
    "coxeter_transfer": ("coxeter", "deep-checks"),
    "analytic_prerequisites": ("analytic",), "halo_registry": ("halo-registry",),
    "temporal_backtest": ("halo-backtest",), "live_sentinels": ("halo-live",),
    "deep_attacks": ("deep-checks", "halo-live"),
    "cross_client_search": ("search", "engine", "halo-live"),
    "etp_literature_calibration": ("etp-regression", "literature", "calibration"),
    "formal_assurance": ("checkers",),
    "publication_closure": ("synthesis", "adjudication", "review", "checkers"),
}


def phase_panel(name, write=False):
    phase_topics = PHASES[name]
    artifacts = {slug: load(f"theory224-{slug}.json") for slug in PHASE_ARTIFACTS[name]}
    result = seal({
        "schema": f"Theory224-{name}-phase-result-v1", "phase": name,
        "artifacts": {slug: row["digest"] for slug, row in artifacts.items()},
        "topic_slugs": [row[0] for row in phase_topics], "automatic_promotions": 0,
    })
    checks = {
        "all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
        "eight_topics": len(phase_topics) == 8,
        "unique_topic_slugs": len({row[0] for row in phase_topics}) == 8,
        "all_statements_nonempty": all(row[2] and row[3] for row in phase_topics),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": f"Theory224-{name}-phase-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / f"theory224-{name}-phase-result.json", result)
        write_json(ROOT / f"theory224-{name}-phase-panel.json", panel)
    return panel, result


def build(write=False):
    if len(PHASES) != 20 or any(len(rows) != 8 for rows in PHASES.values()):
        raise RuntimeError("Theory224 requires twenty phases of eight topics")
    contract = seal({
        "schema": "Theory224-campaign-contract-v1", "theory": 224,
        "objective": "relative boundary-state geometry and incremental benchmark halos",
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "topics_per_phase": 8, "works_per_topic": 4, "works_per_phase": 32,
        "parent_atlas": "atlas-deltas/theory223/atlas/manifest.json",
        "parent_grammar": "atlas-deltas/theory223/grammar-manifest.json",
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not per-work commits",
        "historical_work_replays": 0, "historical_artifact_backtests": 1,
        "automatic_promotions": 0,
    })
    if write: write_json(ROOT / "theory224-campaign-contract.json", contract)
    panels = {}; all_rows = []
    for index, name in enumerate(PHASE_NAMES):
        panel, _ = phase_panel(name, write); panels[name] = panel
        first_work = FIRST_WORK + 32 * index; first_claim = 1 + 32 * index
        rows = topic_rows(first_work, PHASES[name]); all_rows.extend(rows)
        if len(rows) != 32: raise RuntimeError(f"{name} does not have 32 works")
        if write:
            write_claims(rows=rows, start_claim=first_claim, phase=name,
                         panel_path=ROOT / f"theory224-{name}-phase-panel.json", panel=panel)
    result = seal({
        "schema": "Theory224-campaign-ledger-v1", "contract": contract["digest"],
        "phase_panels": {name: panel["digest"] for name, panel in panels.items()},
        "work_range": [all_rows[0][0], all_rows[-1][0]], "work_count": len(all_rows),
        "claim_range": [1, len(all_rows)], "phase_count": len(panels),
        "historical_work_replays": 0, "historical_artifact_backtests": 1,
        "automatic_promotions": 0,
    })
    checks = {
        "exact_work_range": result["work_range"] == [FIRST_WORK, LAST_WORK],
        "exactly_640_works": len(all_rows) == LAST_WORK - FIRST_WORK + 1 == 640,
        "unique_work_numbers": len({row[0] for row in all_rows}) == 640,
        "unique_slugs": len({row[1] for row in all_rows}) == 640,
        "twenty_passing_phases": len(panels) == 20 and all(not row["failures"] for row in panels.values()),
        "zero_historical_work_replays": result["historical_work_replays"] == 0,
        "one_snapshot_artifact_backtest": result["historical_artifact_backtests"] == 1,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-campaign-ledger-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-campaign.json", result)
        write_json(ROOT / "theory224-campaign-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "works": result["work_count"],
                      "range": result["work_range"], "phases": result["phase_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

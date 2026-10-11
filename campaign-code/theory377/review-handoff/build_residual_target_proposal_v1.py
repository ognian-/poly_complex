"""Advisory binding proposal only. Never changes an atlas, scope, or ledger."""
from pathlib import Path
import hashlib
import json
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
M = runpy.run_path(str(ROOT / 'campaign-code/theory377/continuity-prep/read_inventory_v1.py'))
A = M['Adapter'](ROOT)


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


paths = [f'campaign-code/theory377/root/normalized-{lane}-candidates-v1.json'
         for lane in ('geometry', 'integral-history', 'analytic', 'root')]
paths += ['campaign-code/theory377/root/additional-review-discovery-candidates-v1.json']
records = {r['id']: r for path in paths for r in json.loads((ROOT/path).read_text())['records']}
targets = {}


def B(parent, facet):
    assert A.entries[parent, facet]['operative_assignment_required'], (parent, facet)
    return dict(commitment_id=parent, facet_id=facet)


def Bs(parents, facet):
    return [B(p, facet) for p in parents]


def C(text, bindings, next_action):
    return dict(remaining_operand=text, existing_bindings=bindings, next_action=next_action)


def add(rid, completed, clauses, *, parent_guards=(), cross_guards=(), qualifications=()):
    r = records[rid]
    bindings = {(b['commitment_id'], b['facet_id']): b for c in clauses for b in c['existing_bindings']}
    covered = {p for p, f in bindings} | {g['commitment_id'] for g in parent_guards}
    assert set(r['parents']) <= covered, (rid, set(r['parents'])-covered)
    targets[rid] = dict(
        candidate_parents=r['parents'], literal_candidate_remaining_operand=r['remaining_operand'],
        disposition='enrich-existing-residuals-with-completed-clause-annotations',
        existing_bindings=list(bindings.values()), parent_question_guards=list(parent_guards),
        cross_line_guard_bindings=list(cross_guards), completed_subtests=completed,
        remaining_operands=clauses, next_action=' '.join(c['next_action'] for c in clauses),
        new_pending_records=[], full_parent_closed=False, whole_facet_closure_inferred=False,
        qualifications=list(qualifications), automatic_promotions=0,
    )


cm = ['compiler-cm-primitive-field-extension']
add('t377-CM15-sufficient-global-common-Weil-level', [
    'The supplied pair of Schwartz vectors has the sufficient global common level M=2^23*3^10*5^15*31^10, including the actual good-prime nonsplit compact and center comparison. The global-level clause is completed; a new numerical-level search is not a residual.',
], [
    C('Same-surface rational H1 maps, nonzero ordered four-form period, and actual twelve exceptional cycles remain.',
      Bs(cm, 't376-CM15-unramified-compact-global-Weil-level-question'),
      'At the proved common level, construct both rational H1 maps on one declared projective surface and calculate their ordered four-form period; only a nonzero marked image can feed the twelve-cycle comparison.'),
    C('Any separately requested individual splitting phases/conductors, plus the older same-surface producer clause, remain distinct from the sufficient level.',
      Bs(cm, 't374-CM15-numerical-Weil-level-and-same-surface-producer-question'),
      'Annotate the sufficient-level clause as completed in the older mixed facet; preserve its literal phase/conductor request and its rational H1/period clause without reintroducing a missing global level.'),
], qualifications=['Geometry reviewer/root alone decide whole-local retirement of t375-CM15-local-unitary-phase-conductor-question; its literal question need not demand minimal conductors.'])

add('t377-CM19-fourbranch-actual-map-and-monodromy-tests', [
    'The stated fourbranch type count, the lambda=1/2 quotient/Prym comparison, and finite-dominant-base-change irreducibility for this family are completed scoped tests.',
], [
    C('A target-type special-fibre Hodge projector or a different actual correspondence remains; irreducibility of the whole family does not exclude untested special fibres.',
      Bs(cm, 't376-CM19-Fermat19-threebranch-type-exclusion-remaining-operand'),
      'Choose a new special fibre with exact field/marking and compute its rational Hodge endomorphism/projector or an actual nondeck correspondence; do not propose another finite base cover of the same irreducible family as its flat E-line producer.'),
    C('One proper nonzero mixed CH2 seed with exact Betti image, and the same-surface fourfactor map/period route, remain.',
      Bs(cm, 't376-CM19-one-nontautological-proper-seed-question') + Bs(cm, 't375-CM19-exact-fourfactor-surface-map-period-question'),
      'From a certified target-type map or a new proper surface correspondence, construct one proper CH2 cycle, evaluate its mixed projection and ordered period, and retain physical integral marking as a separate comparison.'),
])

ruled = 't368-later-actual-ruled-surface-nonlinear-third-jet-quotient'
add('t377-ruled-E35-full-transition-and-fibre-quotient', [
    'Full rank11 weight5 invariant-jet module, lower9/top2 transitions, inverse cocycles, and the negative fibre quotient are completed for the actual theta ruled surface.',
], [
    C('The original 376/EML/object map and retained metric/response comparison remain inside the same mixed facet.',
      Bs(['compiler-definable-algebraization'], ruled),
      'Supply a specific original argument DAG/object transition and its actual nonlinear jet map; compare lower, full and top transition matrices, pullback metric and response on both original charts.'),
], cross_guards=Bs(['376-eml-affine-jet', 'object-variety-law-adapter', 'object-jacobian-metric-gamma-rdic'], ruled),
    qualifications=['Cross-line entries are existing guarded receiver incidences, not a newly supplied original-object map or a new parent theorem.', 'All-weight and positive-characteristic extensions remain only where already contained in the full scope; this weight5 result does not generate automatic companions.'])

cubic = ['cubic329-planes-away-directrix', 'hodge-cubic329-producer-growth', 'hodge-cubic329-target-membership']
add('t377-cubic329-complete-projective-plane-exclusion', [
    'The literal cubic has no projective plane over Qbar or any characteristic-zero extension. Plane-only Hensel, ramified and residue-extension routes are excluded globally.',
    'This does not supply displayed QQ Bezout multipliers or previously uncomputed terminal-depth enumerations; keep those historical computational outcomes literal.',
], [
    C('A nonplane independent surface/codimension-two cycle and its marked residual modulo V remain; independently certified rational Hodge target membership remains separate.',
      Bs(cubic, 't365-standing-target-literal-operand-question') + Bs(cubic, 't367-literal329-sixparameter-unit-obstruction'),
      'Choose a genuinely nonplane surface/cycle family on the pinned cubic, construct it with exact coefficients and marked cycle image, and calculate its residual modulo V before claiming producer growth or target membership.'),
], qualifications=['The two additional cubic parents are proposed explicit parent expansions because the result changes their shared plane-producer input.', 'Separate geometry lifecycle proposal controls plane-only local retirements; both mixed plane-or-surface facets above remain pending.'])

poly = '376-poly-whole-box-map'
fill = 'compiler-general-higher-fillers'
prism = '376-compiler-swept-prism'
add('t377-native-rank-one-addressed-higher-and-prism', [
    'Every stated integral rank<=1 matrix has the constructed addressed circle-factorizing native map with zero higher action and restricted four-extension; the selected diagonal-column matrix has the explicit radial-to-stair singular prism.',
], [
    C('Rank2/3 addressed cellular/higher constructions and classification of maps/choices remain.',
      Bs([poly, fill], 't376-native-arbitrary-prescribed-pi1-existence-remaining-operand'),
      'Freeze one integral rank2 matrix and its actual ordered based 1-skeleton map; construct every addressed cellular column and lifted higher action, compare choices, then extend the same test to rank3.'),
    C('Full twisted local descent and Whitehead laws, and general5/7 native filler comparisons remain.',
      Bs([fill], 't374-prospective-twisted-first-Postnikov-local-descent') + Bs([fill], 't376-native-signed-semilinear-higher-and-ext-remaining-operand') + Bs([fill], 't368-general5-apex6-choice-coherence') + Bs([fill], 't368-general7-apex8-choice-coherence'),
      'Test the rank2 map on the full Laurent four-extension and its actual chosen partial attachments using coefficient restriction; compare one genuine native five/seven boundary only after all required preceding faces are present.'),
    C('Original EML/Fold/tagged-box, metric, force, and cellular-versus-singular prism adapters remain.',
      Bs([poly, prism], 't365-original-cubical-global-prism-projection-question') + Bs([poly, prism], 't368-whole-tagged-box-singular-prism'),
      'Bind the selected singular prism to every original tagged-box address and its declared projection/metric/forcing observer; a singular prism alone does not constitute that map.'),
])

elem = 'openai312-elementary-expansion'
add('t377-native-finite-chain-equality-distinct-Laurent-attachments', [
    'Two actual original maps agree on all ordinary finite cellular columns and pi1 yet have distinct Laurent pi3 actions and opposite extendability for the named ambient fourcube attachment.',
], [
    C('Faithful original higher/history comparison and general cellular elementary expansion remain.',
      Bs([fill, elem], 't373-native-infinite-pi3-Laurent-deck-module-pending-native-comparison') + Bs([fill, elem], 't376-native-arbitrary-prescribed-pi1-existence-remaining-operand'),
      'Use the pair as a required hostile for any map classifier or elementary-expansion adapter: compute the lifted attaching class with its whisker, not only the 1215 augmented columns.'),
    C('Full twisted Postnikov descent and universal higher/coherator operations remain.',
      Bs([fill], 't374-prospective-twisted-first-Postnikov-local-descent') + Bs([fill, elem], 't368-general7-apex8-choice-coherence'),
      'For a declared proposed extension or elementary move, retain the actual partial map and local coefficients and prove its attachment obstruction vanishes; vanishing of the restricted global Ext class alone is insufficient.'),
])

work = ['work2-original-nonuniform-radius']
add('t377-original-Work2-compact-puncture-phase-segment', [
    'The exact radius max(1/54,t/8), attained full486 primitives, and four-to-one initial minimizing-sector change are completed only for the frozen segment 0<=t<=1/6.',
], [
    C('Arbitrary84-phase chambers and all minimizer orbits remain.',
      Bs(work, 't372-frontier-full84-finite-rational-global-radius') + Bs(work, 't374-integral-period-selector-and-retained-orbit-remaining-operand'),
      'Choose a changed nonuniform84-phase family beyond this segment; enumerate actual joint branch cuts and all attaining integer sectors with independently checked lower and upper witnesses.'),
    C('Unequal/overlapping circuit families, generic solver complexity, and original polynomial/higher/metric maps remain.',
      Bs(work, 't365-three-star-original-work2-question') + Bs(work, 't373-generic-bounded-full84-native-Work2-certified-solver-pending-native-comparison') + Bs(work, 't374-changed-generic-full84-Work2-remaining-operand'),
      'Freeze an unequal overlapping original circuit input, run the exact generic fallback with explicit budgets, and compare its actual period section and full primitive with the original higher/polynomial/metric receiver.'),
])

hist = ['376-fold-full-tail-history', 'group-tree-path-presentation']
add('t377-native-free-graph-UT6-depth-five-observer', [
    'The actual graph UT6 observer detects the displayed depth-five word and fails the named torus two-cell relator; both are completed guarded tests.',
], [
    C('Initialized-machine/full-tail binding, faithful compression, higher-cell/group transformations and normal-state maps remain.',
      Bs(hist, 't371-native-free-graph-UT5-depth-four-observer') + Bs(hist, 't371-full-native-history-observer-binding') + Bs(hist, 't372-frontier-fullhistory-normal-finite-corner-marked-transport'),
      'Supply an actual initialized instruction-history-to-based-loop map and its full-tail decoder; test the UT6 word and all actual receiver relators, then construct a declared faithful/compressed or normal-state comparison without relabeling this finite observer as faithful.'),
])

eml = ['eml-generator-completeness-invariant', 'eml-generator-laws']
add('t377-affine-M-inverse-family-nongeneration', [
    'All real invertible affine f in the stated M=x-y finite S/constant signature satisfy the source axioms but remain affine-term nongenerators, including nonzero b.',
], [
    C('Nonaffine generating classification, full original argument-DAG, and complex/analytic branch laws remain.',
      Bs(eml, 't361-algebraic-eml-actual-operations') + Bs(eml, 't368-restricted-EML-composition-field-boundary') + Bs(eml, 't363-actual-exponential-eml-log-primitive'),
      'Choose a genuinely nonaffine admissible pair with a fixed domain and inverse branch; either construct the complete guarded arithmetic/exp/Log macrochain in the declared signature or exhibit a preserved obstruction, then compare the actual shared argument DAG.'),
])

ricci = ['ricci-normalized-spectral-trace-choice', 'ricci-spectral-rdic-bridge']
add('t377-analytic-contact-joint-critical-trace-crossover', [
    'The fixed-positive-ell, u>3 joint critical trace crossover and moving diagonal full-label binning law are completed with the stated observer qualifications. The exact u=3 trace still diverges.',
], [
    C('Simultaneous ell collapse and full noncommutative/original RDIC/core/period/native maps remain.',
      Bs(ricci, 't376-analytic-contact-conditioned-full-label-TV-remaining-original-receiver') + Bs(ricci, 't370-analytic-contact-critical-multiscale-product-law'),
      'Freeze a specific simultaneous ell,h,u path and its spectral observer; establish uniform estimates in that declared regime and separately construct an original noncommutative state/core/period comparison. Preserve endpoint divergence and the absence of a fixed-B(H) normal limit.'),
])

stein = ['gamma-stein-jump', 'gamma-stein-charts']
add('t377-analytic-exponential-selected-fractional-characteristic-Stein', [
    'For every c>0 and 0<r<1, the original exponentially selected jump operator and bounded characteristic fractional RKHS are completed with the stated geometric tail and independent shifted legs.',
], [
    C('Arbitrary selectors, hard-selection characteristicness, effective conditional evaluators, and native stochastic/RKHS/EML interfaces remain.',
      Bs(stein, 't376-analytic-fractional-characteristic-Stein-RKHS-remaining-original-receiver') + Bs(stein, 't375-analytic-independent-damped-Stein-family-remaining-native-and-full-scope'),
      'Choose a noneponential selector and its actual normalized law; derive the corrected operator and establish uniqueness/resolvent or characteristicness with a computable evaluator, retaining squared-envelope and independent-copy guards before any native port.'),
])

add('t377-analytic-hard-selection-incoming-jump-flux', [
    'The positive-interval hard-selection incoming-flux correction, outgoing-only hostile, compact operator-first tests and independent four-term PSD product are completed.',
], [
    C('Hard-selection uniqueness/resolvent bounds, lower endpoint a->0, and practical incoming-flux/score evaluation remain.',
      Bs(stein, 't367-selected-TV-compact-Stein') + Bs(stein, 't375-analytic-independent-damped-Stein-family-remaining-native-and-full-scope') + Bs(stein, 't376-analytic-fractional-characteristic-Stein-RKHS-remaining-original-receiver'),
      'At a fixed explicit positive interval first bound the corrected resolvent and certify the incoming integral/density ratio outward; then test uniformity as a tends to zero without asserting characteristicness from PSD alone.'),
])

law = ['gamma-stein-charts', 'foxh-positive-heat-producer']
add('t377-analytic-finite-bit-rounded-law-contract', [
    'The countable-output-versus-continuous TV obstruction, explicit rounded-law TV bound and terminating guarded CDF oracle schedule are completed written contracts; no practical outward run has been supplied.',
], [
    C('A useful outward-rounded sampler/evaluator with actual requested cost, lazy-real/native syntax, and the original-law comparison remain.',
      Bs(law, 't376-analytic-cusp-exact-Gamma-Poisson-physical-law-remaining-original-receiver') + Bs(law, 't375-analytic-corner-physical-density-native-DAG'),
      'Freeze numerical u, a named mesh, b, tail cutoff, and requested error; execute outward CDF boundary enclosures and the rounded pushforward table, recording actual runtime/call counts and certified BL or rounded-TV error. Use a declared lazy-real representation if an exact continuous output is intended.'),
], qualifications=['Original continuous-law comparisons must name two mathematical laws or a declared weak observer; finite-string output has TV distance one from a continuous law.'])

add('t377-analytic-original-changed-clock-fractional-transport', [
    'The common gamma-random-measure coupling gives the stated finite p-cost bound for 0<p<1, cancels the common infinite-mean low component, and proves original/changed laws unequal.',
], [
    C('Useful requested outward fractional error, original density/score/TV, and continued Fox-H/native comparisons remain.',
      Bs(law, 't376-analytic-cusp-exact-Gamma-Poisson-physical-law-remaining-original-receiver') + Bs(law, 't374-analytic-cusp-Euler-actual512-controls-remaining-operand') + Bs(law, 't375-analytic-corner-physical-density-native-DAG'),
      'With both literal Thorin measures retained, execute outward middle-quantization, original-tail and low-excess bounds for a specified p and useful tolerance; evaluate density/score or TV separately rather than promoting the fractional coupling to those observers.'),
])

entropy = ['gamma-relative-optimal-entropy', 'gamma-diffuse-torus-subordination']
add('t377-analytic-whole-Levy-reset-entropy-interval', [
    'The complete same-marginal entropy lower decay rate alpha_R and actual free-generator tangent upper bound 2Psi(1) are completed on the marked flat joint receiver.',
], [
    C('Optimal entropy/complete LSI, variable metrics and original fixed-B/E81/native maps remain.',
      Bs(entropy, 't376-analytic-whole-joint-sharp-scalar-reset-remaining-original-receiver') + Bs(entropy, 't375-analytic-sharp-all-positive-base-word-CP-floor-remaining-native-and-full-scope'),
      'Compare alpha_R to additional actual tangent/variational upper witnesses on the same marked receiver; prove any complete LSI on its own domain, and construct an explicit E81/reference/core or variable-metric map before importing the interval there.'),
])

anc = ['gamma-native-finite-ancilla', 'rdic-normalized-diffuse-gamma']
add('t377-analytic-block-original81-fixed-algebra-obstruction', [
    'An injective whole-system heat intertwiner to the un-enlarged original81 receiver is excluded by the 82-versus81 fixed-space dimension test.',
], [
    C('Declared ancillary, noninjective/state-specific or correspondence transport with actual original generator/reference/core data, and general unbounded entangled endpoint limits remain.',
      Bs(anc, 't376-analytic-unbounded-entangled-whole-jump-balance-remaining-original-receiver') + Bs(anc, 't376-analytic-whole-joint-sharp-scalar-reset-remaining-original-receiver'),
      'Choose and explicitly type one allowed alternative transport, including any ancillary label, and verify its fixed algebra, state/reference, generator and core diagrams; test endpoint entropy/energy convergence on a stated unbounded entangled family.'),
])

charts = ['gamma-stein-charts', 'object-jacobian-metric-gamma-rdic']
add('t377-analytic-retained-Gamma-reference-refinement', [
    'The B2>B1 Gamma/Poisson common generative refinement and deterministic reverse coarsening preserve the physical sum with every mark/count retained; full graph metrics change.',
], [
    C('An effective conditional forward bridge and actual native object/EML/Fold/integral-geometric maps remain.',
      Bs(charts, 't376-retained-Gamma-Poisson-chart-metric-fibres-remaining-operand'),
      'Condition on a declared retained B1 stratum and construct an effectively samplable marked B2 refinement kernel with normalization/cost; then compare the actual argument/history maps and pulled-back graph metrics instead of identifying them from scalar law equality.'),
])

degree = ['object-variety-law-adapter', '376-object-retained-transition', 'retained-splitting-parallel-transfer', 'object-jacobian-metric-gamma-rdic']
add('t377-native-integral-degree-two-stabilizers', [
    'The integral six-period feasibility criterion, maximum stabilizer/minimum invariant entropy and exact realization of every feasible subgroup are completed. Divisibility beyond mod3 and exact-stabilizer existence are not missing classifications.',
], [
    C('Actual original operation, metric and retained full-tail/history adapters remain; the actual cochain and marked action must be retained even when periods agree.',
      Bs(degree, 't376-native-degree-two-alternating-rank-choice-entropy-remaining-operand'),
      'Choose a pair of actual cochains with identical six periods and different exact stabilizers; construct the proposed original retained operation/history and metric interface and verify that it preserves the actual action and distinguishing fibre data.'),
], qualifications=['Append the completed classification clause to every existing incidence of the mixed facet; keep the original literal mod3-necessary-only historical guard as history, with the new sufficient theorem explicitly later.', 'The callable classification service does not construct a cocycle or an original receiver adapter.'])

polar = ['object-variety-law-adapter', 'compiler-global-retained-choice', 'retained-splitting-parallel-transfer']
add('t377-polarized-line-bundle-native-descent', [
    'The stated line-bundle descent criterion and marked (3,9) product example are completed with complex structure, positive Riemann form, flat twist and linearization choices retained.',
], [
    C('Original object/operation and metric adapters remain with actual complex/polarization/marking choices.',
      Bs(['object-variety-law-adapter', 'retained-splitting-parallel-transfer'], 't376-native-degree-two-alternating-rank-choice-entropy-remaining-operand') + Bs(['object-variety-law-adapter', 'retained-splitting-parallel-transfer'], '369-frontier-presentation-retained-choice-graph-metric-comparison'),
      'Supply a declared original object/operation map for the marked quotient isogeny and compare its metric/history after choosing the flat twist, linearization and section scalars; do not infer a canonical choice from lattice integrality.'),
    C('An actual geometric producer of the required mixed benchmark tensor remains; this even-parity product divisor example supplies no CM19 seed, same-surface map or Floer correspondence.',
      Bs(['compiler-global-retained-choice'], 't375-CM19-proper-elliptic-cross-cycle-producer-question') + Bs(['compiler-global-retained-choice'], 't375-CM19-exact-fourfactor-surface-map-period-question'),
      'Use the existing proper mixed-cycle and fourfactor same-surface questions to test a genuinely nondivisorial producer; retain the product example only as a marked integral-descent input.'),
], qualifications=['The existing compiler parent question guard below retains the broader flat-twist/linearization choice problem; no unrelated jet facet is used as a substitute for a polarized-torus original operation map.'],
    parent_guards=[dict(commitment_id='compiler-global-retained-choice', match_status='existing-parent-question-guard', reason='Noncanonical flat twist, linearization and section-scalar choices belong to the retained-choice parent; no dedicated polarized-torus native-operation facet is invented.')])

add('t377-exponential-selected-allorder-Hilbert-domains', [
    'For c>0 on the same nonnegative selfadjoint generator, every real nonnegative Hilbert graph domain agrees with the stated norm ratio; a separate joint-eigenmode test distinguishes shared and independent selected clocks.',
], [
    C('Literal Linfinity, cb and complex-sector comparisons and original metric/core/EML or RDIC transport remain.',
      Bs(['semigroup-difference-regularity'], 't368-Gamma-L2-allorder-difference-domain') + Bs(['semigroup-difference-regularity', 'cosine-metric-gamma-native-adapter'], 't375-analytic-common-Dirac-four-coordinate-pair-remaining-native-and-full-scope'),
      'Freeze a concrete shared generator/core and observer norm and prove or refute the selected/unselected comparison in that norm; supply the original metric/coefficient/core map separately from the Hilbert spectral bound.'),
    C('Independent-clock products require independently supplied clock copies and a declared joint normal state.',
      Bs(['cosine-metric-gamma-native-adapter'], 't367-cosine-nonlumpability-shared-clock'),
      'Run the exact selected-clock joint-eigenmode discrepancy in the proposed receiver and retain independent clock copies when asserting an independent product.'),
], parent_guards=[dict(commitment_id='gamma-stein-charts', match_status='existing-parent-question-guard-no-narrow-facet-match', reason='The original Gamma measure/chart comparison parent contains selection-law identification and retained parameters. No current binding specifically requests selected-clock all-order Hilbert domains, so retain this as a parent-level measure/selection guard without fabricating a facet.', next_action='Retain c,u and the selected intrinsic measure in any chart/law comparison; bind a proposed selected chart to its actual generator before applying the same-carrier graph-domain result.')])

assert set(targets) == set(records), (set(records)-set(targets), set(targets)-set(records))

# Bind all proposed locations to literal historical/current payloads. No string
# truncation, current-guard projection, or ontology replacement is used here.
unique = {(b['commitment_id'], b['facet_id']) for t in targets.values()
          for b in t['existing_bindings']+t['cross_line_guard_bindings']}
binding_index = []
for parent, facet in sorted(unique):
    b = A.binding_payload(parent, facet)
    aliases = A.guard_alias_payload(parent, facet)
    binding_index.append(dict(
        commitment_id=parent, facet_id=facet,
        original_operative_row_sha256=hashlib.sha256(canonical(b['original_operative_row'])).hexdigest(),
        original_operative_reconstruction_chain=b['original_operative_reconstruction_chain'],
        all_context_refs=b['all_context_refs'],
        literal_parent_question_record_ref=b['literal_parent_question_record_ref'],
        original_registered_context_sha256=hashlib.sha256(canonical(b['original_registered_context'])).hexdigest(),
        current_context_sha256=hashlib.sha256(canonical(b['current_context'])).hexdigest(),
        every_guard_alias_canonical_sha256=hashlib.sha256(canonical(aliases)).hexdigest(),
        guard_alias_count=len(aliases),
        all_original_questions_contexts_and_guard_aliases_remain_operative=True,
        operation='append-completed-clause-and-refined-next-test-without-replacing-historical-payload',
    ))

parent_ids = sorted({p for t in targets.values() for p in t['candidate_parents']} | {p for p,f in unique})
parent_index = [dict(commitment_id=p, question=A.parent_payload(p)['question'],
                     completion_test=A.parent_payload(p)['completion_test'],
                     full_question_ref=A.parent_payload(p)['full_question_ref']) for p in parent_ids]
verified = A.verify()
provenance = dict(
    repository_head=subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
    input_candidates=[pin(p) for p in paths],
    adapter=pin('campaign-code/theory377/continuity-prep/read_inventory_v1.py'),
    protocol=pin('research-continuity-protocol.md'),
    baseline=pin('theory377-baseline.json'),
    frozen_bundle=M['BUNDLE'], frozen_documents=A.documents,
    full_original_scope_counts=A.counts(), verified_loaded_documents=verified,
)

result = dict(schema='Theory377ResidualTargetAdvisory-v1', status='advisory-root-review-required',
              automatic_promotions=0, mathematics_admission=False, author_future_plan_counts_as_execution=False,
              provenance=provenance, residual_targets=targets, new_pending_records=[],
              binding_provenance_index=binding_index, parent_provenance_index=parent_index,
              complete_successor_parent_ids=sorted(A.parents),
              all_original_operative_bindings=[dict(commitment_id=p, facet_id=f)
                  for (p,f),entry in A.entries.items() if entry['operative_assignment_required']],
              full_scope_rule='Carry all 63 original parents and every original pending binding, question, guard, source action and context into the successor. Only separately root-adjudicated local lifecycle retirements may change operative counts; these 20 outputs are refinements, not the replacement scope.',
              whole_facet_lifecycle_authority='No whole-facet closure is authorized by this file. Use the separately reviewed geometry lifecycle proposal and root adjudication. This file marks completed clauses of mixed facets.',
              validation=dict(candidate_count=len(records), mapped_candidate_count=len(targets),
                candidate_parent_coverage_pass=True, all_referenced_bindings_operative=True,
                unique_existing_bindings=len(unique), existing_parent_guards=sum(len(t['parent_question_guards']) for t in targets.values()),
                new_pending_record_count=0, unbound_remaining_candidate_count=0,
                all_full_original_documents_verified=True, automatic_companion_duplication=False,
                mathematical_sufficiency_checked_by_this_engineering_validation=False))
(OUT/'residual-target-proposal-v1.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(result['validation'], sort_keys=True))

#!/usr/bin/env python3
"""Integrate the bounded blind pass as an unadjudicated advisory packet."""
from pathlib import Path
import hashlib
import json
import subprocess
from run_v1 import ROOT, OUT, BASELINE, CLIENTS, now, write, pin


def read(rel):
    return json.loads((OUT / rel).read_text())


assert not (OUT / 'seal-v1.json').exists(), 'Final seal is append-only'
baseline = read('baseline-pins-v1.json')
questions = read('questions-and-bounds-v1.json')
commands = read('commands-v1.json')['receipts']
assert len(commands) == 22 and all(c['exit_code'] == 0 for c in commands)
for c in commands:
    for stream in ['stdout', 'stderr']:
        assert pin(c[stream]['path']) == c[stream]
for p in baseline['pins']:
    actual = pin(p['path'])
    assert all(actual[k] == p[k] for k in ['path', 'bytes', 'sha256'])
    assert (ROOT / p['snapshot']).read_bytes() == (ROOT / p['path']).read_bytes()
write('post-run-baseline-unchanged-v1.json', dict(schema='Theory415BlindBaselineIntegrity-v1',
      baseline_commit=BASELINE, checked_at=now(), baseline_pins_checked=len(baseline['pins']),
      all_unchanged=True, corpus_reads=0, automatic_promotions=0, root_adjudicated=False))

portfolios = []
for name in questions['queries']:
    query = read('outputs/query-' + name + '.stdout.txt')['result']['reviewed_frontier']
    assert query['native_checker_calls'] == 0 and query['atlas_mutations'] == 0
    portfolios.append(dict(question=name, query=query['query'], limit=4,
                     library_records=query['library_records'], eligible_records=query['eligible_records'],
                     ranking=query['ranking'], records=[m['record'] for m in query['matches']],
                     receipt='receipts/query-' + name + '.json'))
write('retrieved-portfolio-v1.json', dict(schema='Theory415BlindRetrievedPortfolio-v1',
      baseline_commit=BASELINE, portfolios=portfolios, automatic_promotions=0,
      root_adjudicated=False, authority='Unchanged root-reviewed record contents are provenance, not new sentinel proof authority.'))
grammar = []
for q in questions['typed_questions']:
    for o in q['obligations']:
        filename = 'outputs/grammar-' + o['id'].lower() + '.stdout.txt'
        result = read(filename)['result']
        grammar.append(dict(client=q['client'], obligation=o['id'], expected_type=o['expected_type'],
                            matched_before_cap=result['matched_before_cap'], matches=result['matches'],
                            authority=result['authority'], output=filename))
assert sum(g['matched_before_cap'] for g in grammar) == 8
assert sum(g['matched_before_cap'] > 0 for g in grammar) == 6
write('exact-output-declarations-v1.json', dict(schema='Theory415BlindDeclarationScan-v1',
      baseline_commit=BASELINE, scanned_grammar='atlas-deltas/theory368/grammar-manifest.json',
      current_written_grammar='atlas-deltas/theory414/grammar-manifest.json',
      distinction='The public operator scans its declared retained Source grammar. Current reviewed written records are queried separately. These are not the same grammar visibility.',
      obligations=grammar, automatic_promotions=0, root_adjudicated=False))

notes = {
 'classical-hodge': dict(
    hypothesis='Fixed subcatalog principal-function producers may support a coefficient-correct same-object cycle comparison, conditional on all required target and transport data.',
    observation='Top-k records preserve explicit 24-conic principal functions and local algebraic-family results. They also preserve the separate full catalog, marking, generic transport and comparison debts. The CycleClassMap and FilteredPeriodComparison declarations remain conditional/open schemas.',
    missing_producer='Same-object comparison square with a RationalCycleBasis spanning the named rational target, plus the full coefficient/filtration-correct chain map. Fixed principal functions do not provide AlgebraicCycleFamily for every target class.',
    falsifier='A complex-only period match, a wrong carrier, or a fixed subcatalog mistaken for the full rational target invalidates the proposed bridge.',
    residual='All three Hodge hard gates remain open. Existing local Chow-function production is preserved as an input, with zero new execution/proof credit.'),
 'categorical-kahler': dict(
    hypothesis='The actual conductor cross-Ext and marked moment responses could be compared only after the original extension receiver and physical insertion map are identified.',
    observation='Retrieved records distinguish sheaf cross-Ext, same Chow character, physical moment responses and original Cech cochains. P40353 still asks for SphericalFunctorMatrix and all-cut naturality; off-diagonal lexical overlap supplies neither.',
    missing_producer='Original Cech cochains on the actual extension receiver, its Atiyah/Kuranishi map, and a natural physical-response comparison on the same carrier. A native GeometricMorphism and nonlinear correspondence remain separate outputs.',
    falsifier='Identify equal Chow characters or matching dimensions with identical sheaves/carriers, or treat an infinitesimal response as a nonlinear natural identity.',
    residual='All four categorical Kahler hard gates remain open; retrieved scoped geometric work supplies no new native response binding.'),
 'discrete-lie': dict(
    hypothesis='The explicit Q2 lattice/apartment calculations could contribute to globalization if whole-orbit, overlap and action data are supplied in the same declared group receiver.',
    observation='The finite edge-star and PGL3(Q2) transports are receiver-scoped. The Heisenberg quotient remains nonfaithful and its contact period is not the original closed H1 period. P40354 retains globalization-open.',
    missing_producer='Faithful original group identification and chosen action-compatible cellular/cochain comparison, complete ApartmentOverlapData with opposition coherence, measurable whole-boundary map and lattice/field rigidity hypotheses.',
    falsifier='A finite star or one apartment is claimed to give a whole building; a nonfaithful quotient or contact-period equality is used as an original marked cohomology equivalence.',
    residual='All four discrete-Lie hard gates remain open; finite local calculations do not change their global discharge conditions.'),
 'condensed-perfectoid': dict(
    hypothesis='The finite-perfect solid W-module exchange theorem is a guarded historical route, but its receiver must not be replaced by the unspecialized original A_inf tower.',
    observation='t381 proves exchange after crystalline specialization for finite-perfect coefficients. t383 gives a nonzero ordinary A_inf source limit whose ordinary specialization differs from the limit of finite specializations. P44469 additionally names FixedBESolidReceiver, CompactDualPresentation and IndependentDerivedAB6, none supplied by declaration matching.',
    missing_producer='Original nonsplit geometric prismatic transition maps and full Frobenius/filtration; R1lim and derived/solid completed specialization; the named compact-dual/AB6 inputs where used; effective perfectoid descent on the original receiver.',
    falsifier='Replace completed/derived solid tensor by ordinary tensor, omit finite-perfect dualizability, interchange specialization with inverse limit without its comparison map, or infer the infinite limit from finite r,s checks.',
    residual='All four condensed-perfectoid hard gates remain open. Preserve the existing finite-perfect W exchange and nonzero ordinary-source result; neither answers the distinct original derived/solid descent comparison.')
}

sentinels = []
for q in questions['typed_questions']:
    c = q['client']
    spec = read('snapshots/benchmark-clients/' + c + '-v31.json')
    portfolio = next(p for p in portfolios if p['question'] == c)
    sentinels.append(dict(client=c, spec_version=31, baseline_spec_digest=spec['digest'],
                         baseline_spec_pin=pin('benchmark-clients/' + c + '-v31.json'),
                         blind_status='preexisting-scoped-results-only; hard-gates-unclosed',
                         conditioned_status='not-run-in-this-blind-packet',
                         guards=q['guards'], hostile_controls=q['hostile_controls'],
                         retrieved_record_ids=[r['id'] for r in portfolio['records']],
                         declaration_obligations=[g for g in grammar if g['client'] == c],
                         hypothesis=notes[c]['hypothesis'], observation=notes[c]['observation'],
                         missing_producer=notes[c]['missing_producer'], falsifier=notes[c]['falsifier'],
                         residual=notes[c]['residual'], residual_before=spec['normalized_residuals'],
                         residual_after=spec['normalized_residuals'], new_hard_discharges=[],
                         reopening_condition='A pinned changed producer supplies the exact missing input and receiver-local discharge certificate; then compare this baseline with the affected conditioned slice.',
                         authority_class='fresh-advisory-sentinel; inherited record authority retained separately',
                         root_adjudicated=False, automatic_promotions=0))
write('sentinels-v1.json', dict(schema='Theory415BlindSentinels-v1', baseline_commit=BASELINE,
      standing_clients=CLIENTS, sentinels=sentinels, corpus_reads=0, automatic_promotions=0, root_adjudicated=False))

orthogonal = dict(schema='Theory415OrthogonalHistoricalPass-v1', baseline_commit=BASELINE,
    roles=['orthogonal-surprise reader', 'historical-reopening sentinel'], corpus_reads=0,
    automatic_promotions=0, root_adjudicated=False,
    questions=[dict(
        id='Jones-factor-versus-central-index',
        hypotheses='Can the retained conditional-expectation construction be read as an actual subfactor inclusion in a named factor receiver?',
        observed_records=['t391-cantor-haar-walsh-nonlinear-fold','t392-cantor-haar-walsh-nonlinear-fold','t412-analytic-74','t412-analytic-62'],
        observation='The basic-construction route is already present. Cylinder depth differs from Jones depth; weighted central index differs from scalar subfactor index. The reviewed relative-grade expectation has C^5 relative commutant per ambient phase, 45 range factors and a central corner with identity inclusion index 1.',
        guards=['Keep the exact state, trace, center and receiver inclusion.', 'Do not infer factorhood from a scalar positive-order/Watatani bound.', 'H-invariance and F2-equivariance are different conditions.'],
        missing_producer='An expectation-preserving factor adapter to the declared target, with source-action and state data, would be required for a different receiver claim.',
        falsifier='Claim index 5 supplies a new Jones subfactor while retaining the displayed nontrivial center; or erase the center by compression without transporting the expectation.',
        residual='Preexisting nonfactor construction and guarded factor-adapter debt preserved. No new construction or reopening producer is supplied.',
        authority='retrieved inherited written result plus unadjudicated receiver mismatch analysis'),
      dict(id='path-integral-guarded-no-path',
        hypotheses='Does this bounded reviewed query expose a same-path physical reconstruction with reflection positivity?',
        observed_records=['t408-analytic-14-prospective-stein-compose-new-source-law-family','t408-analytic-49-rounded-gamma-dag-native-lowering-and-law-separation','t408-analytic-8-gamma-small-shape-cost-and-native-law-port','t412-analytic-11'],
        observation='The literal query returns broad analytic/no-native qualifications and finite-prefix/clock residuals. No reflection-positive same-path reconstruction is demonstrated by these four records.',
        guards=['Retain unresolved random tails, same-path clock, actual physical generator and domain.', 'Completed Theory365 total-variation predicates are preserved inputs, with zero new credit.', 'A bounded lexical miss is not absence from the atlas.'],
        missing_producer='An explicitly named physical receiver with its same-path generator/clock comparison and reflection-positive reconstruction data.',
        falsifier='Promote finite arithmetic prefixes, tube bounds or a finite polynomial obstruction to a full native path integral or unrestricted PDE impossibility.',
        residual='No-path only in this query, cap 4, reviewed library of 3020 pinned records; no native path search or mathematical impossibility proof was attempted.',
        reopening_conditions='Different exact receiver/record address, changed producer, or enlarged pinned query visibility; no new successor task is recommended solely from retrieval.',
        authority='bounded retrieval observation')])
write('orthogonal-historical-v1.json', orthogonal)

triggers = [dict(client='condensed-perfectoid', candidate='finite-perfect-solid-exchange',
    status='not-activated', reason='Exact guarded historical exchange route exists, but no changed input discharges original A_inf specialization/descent or the separate AB6 declaration inputs. Replaying it would not be a new deep attack.'),
  dict(client='discrete-lie', candidate='finite-edge-star-to-global-building',
    status='not-activated', reason='Named finite Q2 receiver overlaps the global building target, but whole-orbit overlap and faithful original action producers remain absent from the displayed packet.'),
  dict(client='orthogonal-jones', candidate='conditional-expectation-to-subfactor',
    status='not-activated', reason='Retrieved center/relative-commutant obstruction is inherited; no changed factor adapter or receiver was supplied.')]

advisory = dict(schema='Theory415SealedBlindAdvisory-v1', campaign='Theory415', baseline_commit=BASELINE,
    created_at=now(), standing_clients=CLIENTS, corpus_reads=0, automatic_promotions=0, root_adjudicated=False,
    blindness_attestations=dict(expected_Theory415_conclusions_received=False,
      successor_scope_read=False, corpus_mirror_read=False, literature_queries_run=False,
      source_files_read=0, prior_Theory414_blind_packet_content_read=False,
      baseline_manual_and_specs_only_before_questions=True,
      source_anchor_paths_in_retrieved_records_are_provenance_only=True),
    execution=dict(commands=22, successful_commands=22, reviewed_queries=6, query_display_cap=4,
      displayed_records=24, standing_clients_sentinel_count=4, exact_output_sort_scans=15,
      matching_declarations=8, output_sorts_with_matches=6, deep_attacks_activated=0,
      native_checker_calls=0, service_calls=0, corpus_search_calls=0,
      learned_models_used=0, atlas_mutations=0, backend='theory368_live_search_current',
      native_Source_rules=427, native_Source_interfaces=439, current_entrypoint_union_rules=430,
      current_entrypoint_union_interfaces=440, reviewed_records=3020),
    bounded_conclusion='The pinned baseline exposes preexisting scoped mathematical work and eight conditional/open output declarations, but this blind packet discharges none of the 15 standing hard gates. No universal no-path or novelty claim follows.',
    hypotheses=[dict(client=c,hypothesis=notes[c]['hypothesis']) for c in CLIENTS],
    triggers=triggers,
    authority_classes=dict(packet='advisory; awaits root receiver-local adjudication',
      commands='actual computational command/output receipts',
      declarations='exact historical declaration visibility; not native execution bindings',
      records='inherited reviewed authority exactly as returned, not newly reconstructed',
      mathematical_new_proofs=0, formal_verification_claims=0),
    residuals=[dict(client=c,missing_producer=notes[c]['missing_producer'],residual=notes[c]['residual']) for c in CLIENTS],
    provenance=dict(baseline='baseline-pins-v1.json', frozen_questions='questions-and-bounds-v1.json',
      prequery_seal='freeze-seal-v1.json', commands='commands-v1.json', full_records='retrieved-portfolio-v1.json',
      declarations='exact-output-declarations-v1.json', sentinels='sentinels-v1.json',
      orthogonal='orthogonal-historical-v1.json', integrity='post-run-baseline-unchanged-v1.json'),
    unchanged_clients=CLIENTS,
    no_ops=['No guarded native benchmark input was supplied or inferred.', 'No deep attack qualified on a changed typed producer.', 'No literature or corpus source phase ran.'],
    scope_limits=['No all-atlas completeness claim: reviewed query cap 4 with literal overlap ranking.',
      'Public grammar scan uses retained Source368 grammar; current written414 results are separately retrieved.',
      'No current native-interface discovery or execution was performed.',
      'No new source-derived theorem, parent closure, ontology freeze or successor recommendation.'],
    source_phase_may_begin_after_this_packet_seal=True)
write('advisory-v1.json', advisory)

(OUT / 'README.md').write_text('''# Theory415 blind benchmark advisory

Baseline: `2b853d8aef25d522f9d224df51fee018d18729b2` (closed Theory414).
The question ledger and 28 byte-verified baseline pins were sealed before the
22 fresh commands. All commands completed successfully. Six reviewed queries
displayed four records each; 15 exact output-sort scans found eight historical
declarations across six sorts. Their conditional/open residuals are preserved.

All four standing clients retain their 15 open hard gates in this advisory.
No native execution, service call, corpus read, source read or atlas mutation
occurred. The orthogonal pass records the already-known nonfactor index
boundary and a bounded path-integral query miss. No deep attack was justified
by a new typed producer. This is neither a mathematical impossibility claim
nor proof from retrieval. Root alone adjudicates any integration.

`advisory-v1.json` uses `Theory415SealedBlindAdvisory-v1`. `seal-v1.json`
hashes the entire packet. Actual command arguments, stdout, stderr, return
codes and timing are in `receipts/` and `outputs/`. Full returned records,
guards and evidence references are preserved in `retrieved-portfolio-v1.json`.
The public operator's Source368 grammar and current reviewed written414
library are explicitly distinguished. Direct corpus mirror/paper reads are
zero; source-anchor metadata returned inside existing records was not opened.
''')
files = [pin(str(p.relative_to(ROOT))) for p in sorted(OUT.rglob('*')) if p.is_file()]
write('seal-v1.json', dict(schema='Theory415BlindAdvisorySeal-v1', sealed_at=now(), baseline_commit=BASELINE,
      standing_clients=CLIENTS, corpus_reads=0, automatic_promotions=0, root_adjudicated=False,
      files=files, source_phase_may_begin=True))
print(json.dumps(dict(status='sealed', files=len(files), commands=len(commands),
      schema=advisory['schema'], matching_declarations=8, hard_discharges=0,
      corpus_reads=0, source_phase_may_begin=True)))

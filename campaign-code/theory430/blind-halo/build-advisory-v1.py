#!/usr/bin/env python3
"""Assemble advisory sentinel judgments; does not edit authoritative state."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + '\n')


def pin(path):
    b = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def main():
    freeze = read(OUT / 'frozen-input-manifest-v1.json')
    log = read(OUT / 'commands-and-results-v1.json')
    assert log['command_status'] == 'PASS'
    manifest = read(OUT / 'snapshots/benchmark-clients/manifest.json')
    rows = {}
    for name in ['hodge-exact', 'kahler-exact', 'lie-exact']:
        q = read(OUT / 'results' / (name + '.json'))
        assert q['matches'][0]['exact_address']
        rows[name] = q['matches'][0]['record']
    assessment = {
      'classical-hodge': {
        'anchor': 'hodge-exact',
        'obligation_assessments': [
          'Scoped rational plane equations and their primitive correction are admitted on the actual octic. This is a concrete producer, but the complete Chow-to-filtered comparison on the requested original receiver is not supplied by the probed record.',
          'The joint 36-dimensional algebraic producer and its intersection with the old 36-dimensional span are concrete scoped progress already in the baseline. Four old CM constant classes still need expanded equations, and full target coverage is not established.',
          'The probed record retains original24/Pham marking, descent/Chow and broader-variety debts. Entire-germ flat Hodge counts do not certify the required filtered comparison square.'
        ],
        'hypothesis': 'A coefficient-correct comparison from the explicit octic plane producers to a named original target marking could turn this existing local cycle construction into a further scoped benchmark instance.',
        'missing_operands': ['Four expanded CM-i cycle ideals', 'Original24/Pham marking and integral saturation when claimed', 'Declared descent/Chow passage and the filtered comparison square', 'A specified target space whose entire rational Hodge class span is covered'],
        'falsifiers': ['Dropping the -8h² correction for the six literal inverse classes or -2(sum c_j)h² generally', 'Treating rational cycle coefficients as field descent or Chow equality', 'Identifying fiber automorphisms with root-cover monodromy', 'Replacing entire-germ counts 40/42 by per-fiber dimensions'],
        'trigger': {'decision': 'eligible-bounded-deep-attack', 'kind': 'new output type matches named obligation', 'scope': 'Compare the existing explicit octic algebraic-cycle producer with HODGE-CYCLE-CLASS-PASSAGE on a named receiver; attack one exact missing comparison or CM cycle ideal.', 'reason': 'The record contains actual plane equations on the original smooth family, not only period observations. The trigger is pre-existing at the Theory429 publication baseline; it is not a Theory430 discovery.'},
        'reopening': 'A checked original-target class/filtration comparison, the missing CM equations, or a counterexample to their existence in a specified family.',
        'no_change_receipt': 'All three standing hard obligations remain open under this sentinel; completed local plane producers retain their admitted status.'
      },
      'categorical-kahler': {
        'anchor': 'kahler-exact',
        'obligation_assessments': [
          'The perfect cyclic pairing and contraction belong to the changed cotangent double. They do not verify the full named original response matrix.',
          'The actual geometric/elliptic/Floer adapter and source analytic hypotheses remain missing.',
          'The double adds cohomology and changes the receiver. A perfect pairing there does not repair the original degenerate pairing.',
          'An algebraic all-arity cyclic completion on the changed formal receiver does not supply the natural receiver-valid nonlinear geometric correspondence.'
        ],
        'hypothesis': 'The cotangent double may support an independent changed-receiver construction once an actual geometric/elliptic adapter is supplied; comparison to the original response is a separate obligation.',
        'missing_operands': ['Actual geometric/elliptic/Floer adapter with source hypotheses', 'Same-object comparison preserving original response and pairing', 'Integral and g=0 extensions if requested'],
        'falsifiers': ['Inferring original perfectness from the enlarged perfect pairing', 'Calling a formal cotangent completion a native geometric arrow', 'Counting moment and moment-homotopy as independent constructions'],
        'trigger': {'decision': 'watch-only-no-deep-attack', 'kind': 'changed receiver with missing native producer', 'scope': 'Keep the changed double available as a candidate receiver.', 'reason': 'A changed receiver and missing geometric producer do not currently match the original same-object completion predicate.'},
        'reopening': 'An actual elliptic/geometric adapter plus a typed original-response comparison, or an exact receiver-local impossibility result.',
        'no_change_receipt': 'All four hard gates and the spec digest are preserved. The changed-receiver algebraic pairing is not demoted or promoted by this sentinel.'
      },
      'discrete-lie': {
        'anchor': 'lie-exact',
        'obligation_assessments': [
          'An actual boundary Radon–Nikodym cocycle is not an incidence-preserving comparison on the named action complex. The chain-map predicate remains unmet by this probe.',
          'The actual P²(Q₂) quasi-regular measure-class action is a scoped operand; a density formula alone is not the required named measurable boundary map with all original hypotheses.',
          'No global building morphism with all panel overlap and opposition coherences is provided by the boundary-density record.',
          'No lattice/covolume/field rigidity realization is provided. The shrinking-event mass escape forbids treating finite levels as an automatically normal invariant limit.'
        ],
        'hypothesis': 'Binding the actual boundary cocycle to the named panel/operator coefficients may yield a useful same-action comparison, while quantitative mass escape supplies an adversarial limit test.',
        'missing_operands': ['Actual373 panel/operator coefficient binding with moving vertices', 'Same-action incidence comparison retaining stabilizers', 'Named measurable boundary map and original lattice/field hypotheses', 'Global panel/opposition coherences'],
        'falsifiers': ['Replacing the quasi-regular boundary representation by the suspended373 operator/PF/core without a map', 'Inferring a normal invariant limit from finite cocycle squares', 'Erasing stabilizers or inferring globalization from finite apartments', 'Ignoring mass 6/(7·2^n) versus pushed mass 6/7 on the shrinking event'],
        'trigger': {'decision': 'eligible-bounded-deep-attack', 'kind': 'exact obstruction sharpens target and actual boundary output matches a named missing operand', 'scope': 'Test one explicit panel/operator-to-Radon–Nikodym binding and its mass-escape guard.', 'reason': 'This is on the actual original P²(Q₂) boundary, with an exact cocycle and an adversarial nonuniform family. The still-missing global comparison must be constructed explicitly.'},
        'reopening': 'A named boundary/panel comparison satisfying the original action and topology guards, or a precise obstruction to that comparison.',
        'no_change_receipt': 'All four standing hard obligations remain open; the actual boundary cocycle is retained as scoped admitted input.'
      },
      'condensed-perfectoid': {
        'anchor': None,
        'obligation_assessments': [
          'No finite-free condensed comparison meeting the literal named source hypotheses was established by these bounded probes.',
          'No topology-preserving solid base-change comparison was established by these bounded probes.',
          'No completed tensor/limit equivalence under named completeness guards was established by these bounded probes.',
          'No effective descent plus limit-coherence construction of the named perfectoid global section was established by these bounded probes.'
        ],
        'hypothesis': 'A genuine effective solid-descent construction could connect local comparison data to the standing client; current literal retrieval alone cannot produce that adapter.',
        'missing_operands': ['Named condensed/solid coefficient ring and completed tensor', 'Specified perfectoid tower/site and effective nonsplit descent', 'Topology-preserving finite-free/base-change comparison', 'Coherent tensor/limit exchange with completeness hypotheses'],
        'falsifiers': ['Substituting ordinary tensor for completed tensor', 'Extending a finite-stage comparison without continuity/uniformity', 'Treating a descent cocycle as effective gluing', 'Promoting a filtered-crystal calculation on specified lifts to a solid/perfectoid realization'],
        'trigger': {'decision': 'no-trigger-digest-preserving-sentinel', 'kind': 'no admitted matching producer established in bounded slice', 'scope': 'Retain all four stable obligations and guards.', 'reason': 'The explicit429 publication adds no native interfaces or native rules. Neither exact-type lexical probes nor the small general-text portfolio certify a native solid/descent adapter.'},
        'reopening': 'An admitted map with named solid topology, completed tensor, effective descent and compatible tower/limit data; changed grammar or expanded search visibility also reopens this bounded retrieval result.',
        'no_change_receipt': 'All four hard gates and their baseline digest are preserved; no impossibility theorem or exhaustive no-path claim is made.'
      }
    }
    clients = []
    for entry in manifest['clients']:
        spec = read(OUT / 'snapshots' / entry['path'])
        a = assessment[entry['client_id']]
        obligations = []
        for ob, reason in zip(spec['hard_obligations'], a['obligation_assessments'], strict=True):
            obligations.append({**ob, 'literal_completion_predicate': ob['discharge_test'],
                                'sentinel_status': 'unchanged-open', 'assessment': reason,
                                'discharge_claimed': False})
        anchor = rows.get(a['anchor'])
        clients.append(dict(
          client_id=entry['client_id'], spec_version=entry['spec_version'], baseline_spec_digest=entry['digest'],
          baseline_spec_file=pin(OUT / 'snapshots' / entry['path']),
          obligations=obligations, type_guards=spec['type_guards'],
          normalized_residuals_before=spec['normalized_residuals'],
          normalized_residuals_after=spec['normalized_residuals'],
          forbidden_relaxations=spec['forbidden_relaxations'],
          hypothesis=a['hypothesis'], missing_operands=a['missing_operands'],
          falsifiers=a['falsifiers'], deep_attack_trigger=a['trigger'],
          reopening_condition=a['reopening'], no_change_receipt=a['no_change_receipt'],
          anchor_record_id=anchor['id'] if anchor else None,
          anchor_authority=anchor['authority_class'] if anchor else None,
          anchor_current_guards=anchor['guards'] if anchor else [],
          source_provenance=anchor['evidence'] if anchor else [],
          probes=[p for p in log['probes'] if p['client']==entry['client_id']],
          automatic_promotions=0, authority_after='unchanged; this packet is advisory only'))
    packet = dict(
      schema='Theory430BlindHaloAdvisory-v1', role='fresh blind sentinel',
      status='FROZEN-ADVISORY-PREPARATION-NOT-CAMPAIGN-OPENING',
      frozen_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
      repository_commit=freeze['repository_commit'],
      baseline_publication='theory429-scoped-math-publication-v1.json',
      baseline_search='theory429-search-current-v1.json',
      closure_status='Theory429 canonical closure remains pending at assignment; mathematical publication is a separate installed baseline.',
      blind_integrity=freeze['forbidden_context_not_read'],
      input_manifest=pin(OUT/'frozen-input-manifest-v1.json'),
      backend_dependency_manifest=pin(OUT/'backend-verified-dependencies-v1.json'),
      search_receipt=pin(OUT/'commands-and-results-v1.json'),
      condensed_displayed_match_adjudications=[dict(
          record_id=m['id'], current_actual_receiver=m['record']['actual_receiver'],
          verdict='typed-receiver-mismatch; no hard-predicate discharge',
          reason='Current qualifications refer to local conductor, theta/K3, mixed-generator, C49 and octic geometry. The matching solid-limit language is a retained boundary, not a solid/perfectoid construction.',
          relevant_literal_guard='Finite PD/filtered crystalline and solid limits stay separate.',
          source_provenance=m['record']['evidence'])
          for m in read(OUT/'results/condensed-text.json')['matches']],
      clients=clients, literal_hard_predicates=15, hard_discharges=[],
      automatic_promotions=0, authoritative_mutations=0, mathematical_executions=0,
      bounds={'written_library_records':4134,'probes':8,'display_limit_per_probe':[1,2],
              'native_search_depth':0,'native_checker_budget':0,'scope':'Current-qualified reviewed written records only; all fifteen original client predicates retained.'},
      retrieval_limitations=[
        'Exact CamelCase target-type token queries can return zero even when mathematically relevant records exist under other language. Zero lexical matches are not absence of a mathematical path.',
        'Parent lists and inherited guard text can create lexical matches unrelated to the actual receiver; displayed matches require manual receiver-local assessment.',
        'The current benchmark manifest is v31, with inherited campaign_state from Theory253. It supplies stable predicates, not a complete enumeration of subsequent mathematical progress.',
        'The live generic search manual remains Theory428 in the frozen read. All probes explicitly use the immutable429 configuration and retained428 qualified frontend.',
        'No original proof is replayed merely to re-establish trust. No corpus, source downloads, native execution or checked-service replay occurs.'
      ],
      cross_client_synthesis='Same-object/native-realization debt recurs, but coefficients, categories and target types differ. No shared adapter is promoted or asserted from similar residual wording.',
      effort={'active_effort_estimate_minutes':[6,10], 'measurement':'coarse human-style estimate of reading, query setup and receiver-local adjudication; not telemetry',
              'probe_wall_seconds':log['elapsed_seconds'], 'fresh_blind_lane_ran':True,
              'deep_attacks_run':False,'literature_lane_run':False,'trajectory_lane_run':False,
              'reason':'Bounded preparation assignment; root owns campaign integration and any later lanes.'})
    write(OUT/'advisory-v1.json',packet)
    md = '''# Theory430 blind four-client advisory, v1

This is a frozen preparation packet, not a Theory430 opening or authoritative atlas delta. It uses the installed Theory429 mathematical publication while Theory429 canonical closure is pending. No successor plan, root priority list, literature suggestion or corpus was read. The current benchmark manifest is v31; its fifteen literal completion predicates remain open in this sentinel.

| Client | Baseline observation | Trigger decision |
|---|---|---|
| Classical Hodge | Actual octic plane equations provide a scoped algebraic producer; Chow/filtered comparison, original markings and missing CM equations remain. | Eligible bounded attack on one exact original-target comparison or missing cycle equation. |
| Categorical Kähler | The perfect cyclic pairing is on the changed twelve-dimensional cotangent double, which adds cohomology. | Watch for a native geometric adapter and original-response comparison; no deep attack from pairing alone. |
| Discrete-Lie | The actual P²(Q₂) boundary has a precise Radon–Nikodym cocycle and a nonuniform shrinking-event control; panel/operator and globalization comparisons remain. | Eligible bounded attack on the literal panel/operator binding with the mass-escape guard. |
| Condensed-perfectoid | The probes establish no native solid-descent/tensor-limit producer satisfying the original predicates. | Digest-preserving no-change receipt; reopen on an explicitly guarded producer. |

The Hodge and Lie triggers are already present in the Theory429 baseline; they are not claimed as Theory430 discoveries. Their mathematical authority remains that of their root-admitted records. This packet performs zero promotions, native searches, mathematical checker executions or authoritative mutations.

Eight bounded searches retain raw results and actual invocation details in `commands-and-results-v1.json` and `results/`. The owner verifies cumulative evidence pins around every query. `frozen-input-manifest-v1.json` pins the commit, protocols, exact configuration/publication, atlas/grammar manifests, frontend and client specifications; `backend-verified-dependencies-v1.json` pins the backend evidence closure. The JSON advisory preserves each literal predicate, original residual AST, guards, missing operands, falsifiers and reopening conditions.

Exact target-type lexical misses are retrieval limits, not impossibility results. General text can match inherited guards and parent labels without a compatible receiver. The live manual still shows Theory428 recipes, so every probe explicitly uses the immutable429 configuration. Stable v31 client predicates are inherited from Theory253 and are not treated as an exhaustive inventory of later progress.

Estimated active effort: 6–10 minutes, a coarse estimate rather than telemetry. The probe runner separately records elapsed wall time. Deep attacks, literature and trajectory work were outside this bounded preparation assignment; root retains those decisions.
'''
    (OUT/'advisory-v1.md').write_text(md)
    context_paths = ['theory227-halo-registry.json', 'theory226-halo-registry.json',
                     'theory225-halo-registry.json', 'theory224-halo-registry.json',
                     'apoly/theory227_halo_registry.py', 'apoly/theory224_halo_registry.py',
                     'evidence/Theory225-halo-registry-stable-ids-v1.json',
                     'theory225-halo-registry-stable-ids.md', 'theory225-halo-registry-Hodge.md',
                     'theory225-halo-registry-Kahler.md', 'theory225-halo-registry-Lie.md',
                     'theory225-halo-registry-condensed.md']
    write(OUT/'ancillary-read-provenance-v1.json',dict(
        schema='Theory430BlindHaloAncillaryReads-v1',
        purpose='Historical registry discovery context; current mathematical judgments use exact429 publication, current qualified query output and manifest-v31 predicates.',
        inputs=[pin(ROOT/p) for p in context_paths]))
    outputs=[pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'artifact-manifest-v1.json']
    write(OUT/'artifact-manifest-v1.json',dict(schema='Theory430BlindHaloArtifacts-v1',artifacts=outputs,automatic_promotions=0))
    assert len(clients)==4 and sum(len(c['obligations']) for c in clients)==15
    assert all(c['normalized_residuals_before']==c['normalized_residuals_after'] for c in clients)
    print(json.dumps({'status':'PASS','clients':4,'literal_predicates':15,'hard_discharges':0,'artifacts':len(outputs)}))


if __name__=='__main__':
    main()

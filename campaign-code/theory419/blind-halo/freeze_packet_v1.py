"""Freeze observed blind results and advisory receiver-local assessments."""
import json
from pathlib import Path
from hashlib import sha256
from run_blind_v1 import OUT, ROOT, CLIENTS, QUERIES, SORTS, now, pin, write

def result(name):
    return json.loads((OUT/'runs'/f'{name}.stdout.json').read_text())['result']['result']

assessments = {
 'classical-hodge': dict(
  question='Does the newly published effective octic cycle construction supply a coefficient-correct marked cycle-class map on the same original target?',
  proposal='Use the reduced graph divisor and multiplicity-one degree896 surface as actual cycle input, then compute the original24 marked columns and inverse exceptional correction.',
  source_type='Actual Theory295-296 octic family, specified smooth parameter cover, degree-six isogeny and explicit saturated cycle ideals',
  target_type='CycleClassMap on the original marked rational Hodge target, followed by a same-object filtered comparison',
  hypothesis='The explicit cycles may reduce the missing input to an exact marked period matrix and exceptional correction; they do not establish its rank or comparison square.',
  guard='Retain the square-root twist and smooth parameter domain, rational coefficients, proper-push/flat-pull directions, reduced graph, and original markings. Direct cycle push has multiplicity one; ambient degree64 is not that multiplicity.',
  falsifier='A singular parameter, missing twist, incorrect multiplicity, rank-deficient original24 matrix, or noncommuting filtered comparison defeats the proposed route.',
  trigger='An exact original24 marked cycle matrix with verified exceptional correction and coefficient-correct comparison square; narrower rank or obstruction results also justify a bounded deep attack.',
  feedback='Existing local effective cycles are retrieved successfully. The historical CycleClassMap declaration remains conditional with same-object-square-open. No named broad Hodge gate is discharged.'),
 'categorical-kahler': dict(
  question='Do signed local Atiyah gauge maps now give a global same-object categorical comparison?',
  proposal='Assemble the actual nonzero normalization-pushforward resolution over a real Cech cover, retain the signed Atiyah class, and test all overlap and global Ext differentials.',
  source_type='Same finite ramified normalization summand with invertible quadratic generator changes and local resolution chain maps',
  target_type='SameObjectComparison on the actual categorical carrier, including global Cech and Ext coherence',
  hypothesis='Strict local composition supplies useful overlap operands, but a global cover and the nonzero global obstruction still require receiver-local construction.',
  guard='Keep the actual nonzero W/object and coefficients. The local cocycle -partial(d) is opposite the pinned source convention. Pic0 twists can preserve cohomology while changing Chow data.',
  falsifier='A zero norm denominator, missing exceptional chart, failed global overlap differential, or replacement of the original object by a cohomologically equal twist invalidates the comparison.',
  trigger='An explicit actual cover with compatible maps and all required global Ext/semiregularity terms, or an exact same-object global obstruction.',
  feedback='Current local gauge data and the retained global residual are retrieved. No SameObjectComparison declaration appears in the pinned declaration slice; this is a bounded declaration result, not impossibility.'),
 'discrete-lie': dict(
  question='Does the full restricted Q8-preimage H2 calculation supply an action-compatible geometric chain comparison?',
  proposal='Use the actual lifted presentation and E8(-2) module as a finite donor, then construct the original geometric cochain/cup/deRham map with every action and marking retained.',
  source_type='Restricted Q8 preimage in SL2(Z[1/2]) on the specified integral E8(-2) module, H2=(Z/2)^4',
  target_type='EquivariantChainMap on the original geometric receiver; later measurable boundary/global building maps remain separate',
  hypothesis='The completed restricted cohomology group is a stable input to comparison, but does not identify the full120 module or original134 geometric marking.',
  guard='Retain integral coefficients, central action, chosen module, stabilizers, cup products, cellular degrees and original marking. No replacement by equal ranks or group-order numerology.',
  falsifier='Failure to intertwine a generator, dropped stabilizer/central action, wrong coefficient module, or absence of geometric cup compatibility blocks the route.',
  trigger='A supplied original geometric chain comparison or the full120 action with an exact compatible restriction map; a rank-two apartment alone is insufficient.',
  feedback='The restricted H2 donor is retrieved with explicit missing original comparison. No EquivariantChainMap declaration appears in the pinned slice. Boundary, building and arithmeticity gates remain open.'),
 'condensed-perfectoid': dict(
  question='Does the actual AS3 rank-six F/V modulo9 calculation provide the finite-free comparison needed for a solid/perfectoid receiver?',
  proposal='Use the precision-accounted AS3 lattice as a finite donor; construct marked transition maps and F/V/R/d-compatible comparisons before any completed tensor or limit exchange.',
  source_type='AS3 Jac(v^3-v=y^4-y^2)/F3 on its actual integral six-form lattice, F/V modulo9 with precision budget',
  target_type='FiniteFreeCondensedComparison with named coefficients/topology and compatible transition maps',
  hypothesis='Actual finite F/V matrices provide stronger operands than scalar returns, but neither a full Z3 operator nor a solid-limit comparison follows at finite precision.',
  guard='Retain AS3 versus A5/J7 receiver identity, integral lattice and precision loss. Witt Verschiebung has [t]V(e9)=V(t^3 e9); ordinary coefficient-linearity is not available.',
  falsifier='An incompatible transition map, unjustified precision recovery, incorrect V coefficient direction, or nonuniform tensor/limit family defeats the extension.',
  trigger='A marked finite-free comparison compatible with the actual coefficient/deck maps and explicit uniform completeness/limit guards, or an exact obstruction on that receiver.',
  feedback='The modulo9 donor is retrieved successfully. Historical finite-free declarations remain conditional with native-square-check/open residuals. No solid base-change, tensor-limit or perfectoid gate closes.')
}

indices=[json.loads((OUT/n).read_text()) for n in ['execution-index-v1.json','interface-execution-index-v1.json']]
assert all(i['all_passed'] for i in indices), 'Cannot freeze successful sentinel from a failed process'
prospective=json.loads((OUT/'prospective-ledger-v1.json').read_text())
for p in prospective['inputs']:
    assert pin(p['path'])==p, 'Changed pinned blind input: '+p['path']

packets=[]
for client in CLIENTS:
    spec=json.loads((ROOT/f'benchmark-clients/{client}-v31.json').read_text())
    review=result(client+'-reviewed')['reviewed_frontier']
    assert len(review['matches'])==1 and review['matches'][0]['id']==QUERIES[client]
    row=review['matches'][0]['record']
    assert row['automatic_promotions']==0 and row['native_composable'] is False
    assert row.get('executor') is None and row['full_parent_closed'] is False
    grammar=result(client+'-grammar')
    native=result(client+'-interfaces')
    q=assessments[client]
    packet=dict(schema='Theory419BlindSentinelDelta-v1', client=client, phase='blind-pre419-frontier',
      spec_version=31, client_spec=pin(f'benchmark-clients/{client}-v31.json'),
      baseline_spec_digest=spec['digest'], source_record_id=QUERIES[client],
      authority='advisory receiver-local assessment of existing root-adjudicated records; no new promotion',
      source_record_authority=row['authority_class'], source_record_evidence=row['evidence'],
      source_record_native_composable=row['native_composable'], source_record_executor=row.get('executor'),
      target_sort=SORTS[client], standing_obligation_ids=[o['id'] for o in spec['hard_obligations']],
      guard_axes=spec['type_guards'], hostile_controls=spec['hostile_controls'],
      inherited_normalized_residuals_before=spec['normalized_residuals'], inherited_normalized_residuals_after=spec['normalized_residuals'],
      scoped_remaining_operand=row['remaining_operand'], scoped_next_exact_test=row['next_exact_test'],
      question_proposal_probe_feedback=dict(question=q['question'],proposal=q['proposal'],
        probe=[pin((OUT/'runs'/f'{client}-{kind}.receipt.json').relative_to(ROOT)) for kind in ['reviewed','grammar','interfaces']],feedback=q['feedback']),
      candidate_packet=dict(typed_source=q['source_type'],typed_target=q['target_type'],hypothesis=q['hypothesis'],guards=q['guard'],falsifier=q['falsifier'],
        native_realization_debt=row['remaining_operand'],entry_authority='candidate-advisory',proposed_checker=q['trigger']),
      observed=dict(exact_reviewed_hit=review['matches'][0]['id'],reviewed_library_records=review['library_records'],
        grammar_matched_before_cap=grammar['matched_before_cap'],historical_declarations=[m['declaration'] for m in grammar['matches']],
        actual_native_interface_result=native),
      hostile_authority_checks=dict(written_record_not_native=row['native_composable'] is False,
        written_record_has_no_executor=row.get('executor') is None,broader_parent_not_closed=row['full_parent_closed'] is False,
        historical_declarations_grant_no_execution=all(m['execution_binding_admitted_by_this_command'] is False for m in grammar['matches'])),
      no_change_receipt='No419 frontier delta was exposed; original15 broad gates stay open. Baseline input digests verified unchanged.',
      bounded_conclusion=q['feedback'],reopening_condition=q['trigger'],deep_attack_now=False,automatic_promotions=0)
    write(OUT/f'{client}-sentinel-v1.json',packet)
    packets.append(pin((OUT/f'{client}-sentinel-v1.json').relative_to(ROOT)))

orthogonal_ids=[m['id'] for m in result('orthogonal-historical-reopening')['reviewed_frontier']['matches']]
orthogonal=dict(schema='Theory419BlindHistoricalReopening-v1',role='orthogonal surprise / historical-reopening skeptic',
 question='Can the known nonclosable original-L2 corrected representation be repaired without erasing domain, state, source-action or clock data?',
 proposal='Construct a stronger trace-augmented Hilbert/form carrier with explicit forgetful map and compare it with the actual completed AF compression receiver.',
 probe=[pin((OUT/'runs'/f'{n}.receipt.json').relative_to(ROOT)) for n in ['orthogonal-unbounded-representation','orthogonal-historical-reopening']],
 observed_ids=['t418-analytic-12']+orthogonal_ids,
 feedback='The exact current nonclosability record and older AF compression records are reachable, but they refer to distinct carriers. Lexical retrieval supplies no embedding or representation.',
 source_independent_guard_derivation='If x_n tends to0 and T x_n tends to nonzero y in the original Hilbert topologies, any equivalent norms preserve both convergences. Thus equivalent renorming cannot make T closable. A genuine reopening must change the domain/topology/receiver or operator, and explicitly track the original comparison.',
 derivation_authority='Elementary receiver-local implication independently reconstructed in this packet; inherited nonclosability itself is not reproved here.',
 guards=['The81 diagonal corrections span80 dimensions across operators; this is not the multivalued part of one operator.',
         'The finite AF compression and original cable L2 are distinct receivers.',
         'Any new carrier must declare its domain, topology, source action, state and physical clock.'],
 falsifier='An alleged repair uses only an equivalent norm, silently drops a trace datum, or equates the finite compression with the original L2 action.',
 residual='Actual minimal augmented carrier and closable compatible action; original state/energy/source-action/clock comparison.',
 reopening_condition='A constructed trace/form topology with a proven closable action and explicit comparison maps, or an exact minimality obstruction.',
 changed_dependency_justifying_reopening='Published418 corrected nonclosability receiver, contrasted with historical413 compression operands; no419 input used.',
 automatic_promotions=0)
write(OUT/'orthogonal-reopening-v1.json',orthogonal)

info=result('info')
advisory=dict(schema='Theory419SealedBlindAdvisory-v1',campaign='Theory419',frozen_utc=now(),baseline_commit=prospective['baseline_commit'],
 corpus_reads=0,standing_clients=[dict(client_id=c,packet=packets[i]) for i,c in enumerate(CLIENTS)],
 blind_ledger=str((OUT/'prospective-ledger-v1.json').relative_to(ROOT)),
 role='fresh blind benchmark sentinel plus orthogonal historical-reopening skeptic',
 blind_attestation=dict(theory419_expected_conclusions_seen=False,theory419_plans_or_successor_portfolios_read=False,literature_suggestions_seen=False,corpus_sources_read=False,
   allowed_material='AGENTS, benchmark/search protocols, current config/frontend, v31 client specifications and published418/baseline atlas records only.',
   source_versions='No external source is consumed in the blind phase. All inherited source provenance remains inside the pinned record evidence and configuration.'),
 automatic_promotions=0,atlas_mutations=0,grammar_mutations=0,mathematical_checker_calls=0,
 commands_executed=16,counts=dict(preparation=1,info=1,reviewed_queries=6,grammar_declaration_probes=4,actual_interface_probes=4),
 search_bounds=dict(reviewed_display_limits=[1,2],grammar_limit=4,native_interface_limit=4,catalogue_enabled_only_for_interface_probes=True,model='none',learned_policy='none'),
 execution_cost_qualification=dict(cheap_sentinel_lane='Four exact reviewed-record queries and four exact declaration probes, plus info and orthogonal retrieval.',
   expensive_supplement='Four independent native-interface catalogue invocations each initialize the full frozen Source engine. This overhead is separate from cheap sentinel cost; no additional probes are needed.',
   actual_elapsed_seconds={r['name']:r['elapsed_seconds'] for idx in indices for r in idx['receipts']},
   future_recommendation='Review a single batch catalogue invocation or a reusable immutable verified catalogue for four exact output-sort queries on the same pinned configuration. This is an operational proposal, not an implemented frontend change.'),
 actual_routes=dict(current_frontend='apoly/current_atlas_search_417.py',wrapper='apoly/policy_bound_search_417.py',
   reviewed_written_frontier='Theory418 through the configured reviewed branch',
   inherited_Source_grammar=info['data']['grammar'],
   distinction='Exact grammar queries inspect the pinned inherited Source declaration chain; reviewed queries inspect the separately admitted written418 frontier. Neither declares written rows natively executable.',
   current_native_union=info['native_principal_product_extension'],actual_interpreter_and_cwd='Recorded separately in every full literal command output.'),
 sentinel_packets=packets,orthogonal_packet=pin((OUT/'orthogonal-reopening-v1.json').relative_to(ROOT)),
 hard_gates_total=15,hard_gates_closed=0,all_four_clients_ran=True,orthogonal_lane_ran=True,
 broad_gate_decision='No change: all15 remain open. No global no-path or impossibility claim.',
 inputs=prospective['inputs'],execution_indices=[pin((OUT/n).relative_to(ROOT)) for n in ['execution-index-v1.json','interface-execution-index-v1.json']],
 note='The actual sentinel interface results are availability tests on a frozen catalogue, not proof-search exhaustions. Unavailable producers reopen on a new admitted interface, a supplied raw receiver, or a changed guard.')
write(OUT/'advisory-v1.json',advisory)
files=sorted(p for p in OUT.rglob('*') if p.is_file() and p.name!='seal-v1.json')
write(OUT/'seal-v1.json',dict(schema='Theory419BlindHaloSeal-v1',frozen_utc=now(),advisory=pin((OUT/'advisory-v1.json').relative_to(ROOT)),
      files=[pin(p.relative_to(ROOT)) for p in files],phase='FROZEN-BEFORE-LITERATURE-CONDITIONING',automatic_promotions=0))
print(json.dumps(dict(status='FROZEN',advisory=pin((OUT/'advisory-v1.json').relative_to(ROOT)),seal=pin((OUT/'seal-v1.json').relative_to(ROOT)),files=len(files))))

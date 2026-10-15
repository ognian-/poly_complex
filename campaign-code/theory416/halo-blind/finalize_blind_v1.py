"""Seal advisory receipts; root alone adjudicates any mathematical delta."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from collections import Counter
import json
import subprocess
import time
import run_blind_v1 as b

out = b.OUT
frozen = json.loads((out / 'question-freeze-v1.json').read_text())

command = ['/usr/bin/python3.14', '-B', str((out / 'inspect_current_delta_v1.py').relative_to(b.ROOT))]
started = b.stamp()
timer = time.monotonic()
process = subprocess.run(command, cwd=b.ROOT, capture_output=True, check=False)
streams = {}
for name, raw in [('stdout', process.stdout), ('stderr', process.stderr)]:
    path = out / ('current415-delta.' + name + '.txt')
    if path.exists(): raise ValueError('Existing output')
    path.write_bytes(raw)
    streams[name] = b.pin(path.relative_to(b.ROOT))
b.write('current415-delta.receipt.json', {'label': 'current415-delta', 'category': 'read-only-current-delta-inspection',
        'argv': command, 'cwd': str(b.ROOT), 'started_utc': started, 'ended_utc': b.stamp(),
        'elapsed_seconds': time.monotonic()-timer, 'exit_code': process.returncode, **streams,
        'native_execution_requested': False, 'corpus_reads': 0, 'automatic_promotions': 0})
assert process.returncode == 0

receipts = [json.loads(path.read_text()) for path in sorted(out.glob('*.receipt.json'))]
assert len(receipts) == 24 and all(row['exit_code'] == 0 for row in receipts)
assert Counter(row['category'] for row in receipts) == {
    'reviewed-query': 6, 'adaptive-reviewed-query': 2, 'exact-grammar': 15,
    'read-only-current-delta-inspection': 1}
for row in receipts:
    for stream in ('stdout', 'stderr'):
        assert b.pin(row[stream]['path']) == row[stream]

queries = {}
for row in receipts:
    if 'query' not in row['category']: continue
    packet = json.loads((b.ROOT / row['stdout']['path']).read_text())
    result = packet['result']['reviewed_frontier']
    assert result['native_checker_calls'] == result['Source_instances'] == result['automatic_promotions'] == 0
    assert packet['atlas_mutated'] is False
    queries[row['label']] = {'receipt': b.pin((out / (row['label'] + '.receipt.json')).relative_to(b.ROOT)),
        'query': result['query'], 'eligible_records': result['eligible_records'],
        'library_records': result['library_records'], 'limit': 2,
        'returned': [{'id': x['id'], 'exact_address': x['exact_address'],
            'statement': x['record'].get('statement'),
            'remaining_operand': x['record'].get('current_remaining_operand', x['record'].get('remaining_operand')),
            'native_ports': x['record'].get('native_ports'),
            'semantic_executable': x['record'].get('semantic_executable'),
            'authority': x['record'].get('authority_class', x['record'].get('authority'))} for x in result['matches']]}

client_notes = {
 'classical-hodge': {
    'observation': 'Broad retrieval returns older qualified conic/filtered-comparison records; the exact current415 address returns actual NS18 discriminant gluing and its geometric complement obstruction. Fixed60 principal-function completion and rank90 of the rank174 catalog relation module are retained scoped inputs, not arbitrary cycle reconstruction.',
    'hypothesis': 'An actual complementary rank8 transport compatible with index16 discriminant gluing could narrow the named same-object period comparison.',
    'falsifier': 'Identity extension on the rank8 complement already gives 37,34,61 nonintegral entries on the three named loops. An arbitrary lattice isometry or same numerical period cannot replace geometric transport.',
    'residual': 'Full18 geometric transport, original relative18/special84/integral134 marking, cochain/deRham/filtered comparison, remaining84 catalog relation directions and original312 product relations; broad cycle-span and cycle-class obligations remain.',
    'trigger': 'A receiver-labelled integral geometric complement transport, or a new effective cycle direction with a commuting coefficient-correct cycle/period comparison. PrincipalPower60_415 scaling of a supplied relation seed is insufficient.'},
 'categorical-kahler': {
    'observation': 'The returned conductor Ext/flux and local ruled third-jet results are explicit but remain in different or local receivers. They do not provide the full off-diagonal response, native categorical arrow, same-object comparison or nonlinear naturality.',
    'hypothesis': 'A constructed fourfold conductor resolution with the original categorical filtered trace/Cech comparison could make a receiver-specific response test possible.',
    'falsifier': 'Nonzero anti-diagonal translation flux prevents global Hamiltonian realization on the literal moment carrier; local Hamiltonian branch jets do not remove it. Proper curve Ext dimensions do not supply fourfold Ext or original physical insertions.',
    'residual': 'Actual fourfold resolution, Atiyah/HKR/regularity, original Cech and categorical filtered trace, physical insertions/disk/quilts and all-cut naturality remain.',
    'trigger': 'An explicit original-receiver off-diagonal map with a checked naturality square or a genuinely identified same carrier. Shared terminology or an unconstrained formal filler does not trigger deep work.'},
 'discrete-lie': {
    'observation': 'The actual rational g^-1 line-plane flag map and index7 signed induced module are present as scoped written inputs. The nonextendable subgroup character and retained framing/stabilizer data prevent a rank1 or bare-quotient shortcut.',
    'hypothesis': 'An induced-coefficient building chain map respecting actual incidence and Schreier transport could connect the rational flag result to the benchmark chain-map obligation.',
    'falsifier': 'The subgroup sign character does not extend to perfect SL3(Z). Forty-two finite cocycle tests and one rational flag construction are not full measurable or global building realization.',
    'residual': 'Coefficient-correct chain comparison, original graph/legal-move/loop realization, extended apartments/framing/scaled rays, Work2 group identification and measurable/global rigidity hypotheses remain.',
    'trigger': 'A same-action chain comparison with induced rank7 coefficients and verified overlaps, or actual measurable/global geometry. Changed measure or erased stabilizers requires a new receiver guard.'},
 'condensed-perfectoid': {
    'observation': 'Finite-perfect solid W tensor exchange is proved only after crystalline specialization in the returned scoped record. A distinct ordinary CM Nygaard source limit is nonzero although the limit of ordinary finite specializations is zero.',
    'hypothesis': 'Derived inverse-limit and derived/solid specialization data for the original alternating-divisor tower could separate the missing A_inf exchange operands.',
    'falsifier': 'W[1/p] separates unrestricted coefficient exchange; ordinary specialization of the nonzero rank2 A_inf limit differs from the ordinary finite-stage limit. Ordinary and derived/solid receivers cannot be identified.',
    'residual': 'Original nonsplit geometric/prismatic tower maps, R1lim, derived/solid completed specialization, filtration/Frobenius, A_inf limit exchange and perfectoid descent remain.',
    'trigger': 'An explicit derived/solid specialization comparison with topology and coefficient hypotheses, or effective original-tower descent. Reusing finite-perfect W exchange without these operands does not trigger discharge.'}
}
standing = []
sources = set()
for client in frozen['standing_clients']:
    gates = []
    for obligation in client['hard_obligations']:
        name = 'grammar-' + obligation['id'].lower()
        result = json.loads((out / (name + '.stdout.txt')).read_text())['result']
        declarations = []
        for hit in result['matches']:
            declaration = hit['declaration']
            assert hit['execution_binding_admitted_by_this_command'] is False
            sources.add(hit['source']['source'])
            declarations.append({k: declaration.get(k) for k in
                ('id', 'name', 'input_sorts', 'output_sort', 'status', 'residual', 'semantic_executable', 'guards')})
        gates.append({'obligation_id': obligation['id'], 'expected_type': obligation['expected_type'],
                      'status': 'unchanged-open', 'matched_before_cap': result['matched_before_cap'],
                      'declarations': declarations,
                      'receipt': b.pin((out / (name + '.receipt.json')).relative_to(b.ROOT)),
                      'bound': 'Exact output-sort selector in public configured Source368 grammar; no exhaustive route/native search; historical declarations grant no current binding.'})
    standing.append({'client_id': client['client_id'], 'spec_version': client['spec_version'],
                     'baseline_spec': b.pin('benchmark-clients/' + client['client_id'] + '-v31.json'),
                     'conclusion_class': 'no hard-gate progress under this pinned blind inspection',
                     'authority': 'advisory-sentinel; original record authority retained',
                     'status': 'unchanged-open', 'gates': gates, 'type_guards': client['type_guards'],
                     'hostile_controls': client['hostile_controls'], **client_notes[client['client_id']],
                     'deep_attack_trigger_fired': False,
                     'trigger_reason': 'No new Theory416 frontier delta is visible in this blind pass; these are conditional reopening tests, not a campaign conclusion.'})

pin_checks = [{'input': old, 'current': b.pin(old['path']), 'unchanged': b.pin(old['path']) == old}
              for old in frozen['inputs']]
assert all(row['unchanged'] for row in pin_checks)
b.write('final-input-pin-check-v1.json', {'schema': 'Theory416BlindInputPinCheck-v1',
        'baseline_commit': b.BASELINE, 'checked_utc': b.stamp(), 'inputs': pin_checks,
        'grammar_hit_sources': [b.pin(path) for path in sorted(sources)], 'all_unchanged': True})

ledger = '''# Theory416 blind ledger

This fresh agent was assigned only the blind sentinel role. Before freezing the packet it read the governing AGENTS.md and benchmark-halo protocol, the explicitly allowed predecessor-final-readiness receipt, the public Theory415 configuration and manual, the four standing v31 specifications, and public search/grammar implementation needed to use the interfaces. It did not read planning/after-theory415, Theory416 mathematical/frontier/conditioned packets, source-suggestion packets, corpus bodies, or ../poly-assist.

The public manual/configuration themselves include historical source/corpus metadata and a successor path. Those incidental labels were visible; their linked materials were not opened or used to choose literature. All query selection came from the standing clients, an ETP calibration surprise, a subfactor/Jones surprise, and one literal current Hodge address in the allowed public manual.

The prospective question freeze set eight reviewed queries, fifteen exact grammar selectors, limits two, and zero native checker calls. Six initial queries were followed by two explicitly recorded precision queries. All23 public commands exited zero. One additional read-only inspection of the current415 written/native grammar delta exited zero. Exact argv, cwd, timestamps, exits and stdout/stderr pins are retained per command. Only lane files were written; no policy view, corpus, authoritative atlas, grammar, git commit or global file was created or modified by this agent.

Direct current_atlas_search_415.py reviewed-only and grammar commands are implemented public routes that do not instantiate Source; they were chosen to preserve the lane-only write boundary and corpus blindness. They validate current admissions and qualifications. A sibling historical-policy view was unnecessary for these read-only routes. Native execution, full Source search, deep attacks and old mathematics replay were intentionally not run in this cheap blind sentinel.

Grammar inspection is specifically the public config data grammar at Source368, not a claim that all current written415 rows are native. The separately inspected415 delta has89 ScopedWrittenResult390 rows, two native rules and one native interface. Its two native output sorts do not equal any broad benchmark gate type. Historical semantic_executable flags did not admit a binding. All15 gates retain their original discharge requirements.

The failed convenience output-summary script in the tool transcript encountered a string in full_eligible_order and exited1; it did not run or change any probe. The corrected summary read matches only. This postprocessing error has no mathematical or backend significance; original command outputs are preserved.

Corpus reads0. Automatic promotions0. The seal freezes this advisory and its actual evidence; it does not authorize an atlas update or a permanent absence claim.
'''
ledger_path = out / 'blind-ledger-v1.md'
if ledger_path.exists(): raise ValueError('Existing ledger')
ledger_path.write_text(ledger)

elapsed = (datetime.now(timezone.utc)-datetime.fromisoformat(frozen['created_utc'])).total_seconds()
advisory = {'schema': 'Theory416SealedBlindAdvisory-v1', 'campaign': 416,
    'baseline_commit': b.BASELINE, 'created_utc': b.stamp(), 'standing_clients': standing,
    'blind_ledger': str(ledger_path.relative_to(b.ROOT)), 'blind_ledger_pin': b.pin(ledger_path.relative_to(b.ROOT)),
    'blindness': frozen['blindness'], 'scope': frozen['scope'], 'non_claims': frozen['non_claims'],
    'question_freeze': b.pin((out/'question-freeze-v1.json').relative_to(b.ROOT)),
    'adaptive_question_freeze': b.pin((out/'adaptive-question-freeze-v1.json').relative_to(b.ROOT)),
    'final_input_pin_check': b.pin((out/'final-input-pin-check-v1.json').relative_to(b.ROOT)),
    'queries': queries, 'public_command_count': 23, 'read_only_delta_inspections': 1,
    'budget': frozen['budget'], 'native_checker_calls': 0, 'Source_instances': 0,
    'grammar_summary': {'gate_selectors': 15, 'gate_sorts_with_declarations': 6,
        'gate_sorts_without_exact_declarations': 9, 'historical_or_proposal_declarations': 8,
        'current_native_bindings_admitted': 0},
    'current415_authority_boundary': {'Source_rules': 427, 'Source_interfaces': 439,
        'public_rule_union': 432, 'public_interface_union': 441, 'checked_services': 270,
        'written_library_records': 3109, 'written_delta_rows': 89,
        'new_component_rules': 2, 'new_component_interfaces': 1,
        'new_component_outputs': ['RecordedIntegerProduct415', 'PrincipalPower60_415'],
        'broad_gate_type_casts': 0, 'snapshot': b.pin((out/'current415-delta.stdout.txt').relative_to(b.ROOT))},
    'orthogonal_surprises': [
        {'client': 'ETP calibration', 'observations': ['Broad query returned two unrelated CM question records.', 'The precision acronym ETP returned zero eligible reviewed records.'],
         'conclusion': 'Bounded lexical coverage miss in the reviewed library only; no statement about the complete ETP corpus or exact graph.',
         'trigger': 'An explicitly pinned ETP calibration adapter or native exact-graph receiver with countermodel checks.',
         'status': 'no typed deep-attack trigger'},
        {'client': 'Subfactor/Jones', 'records': ['t415-analytic-34', 't415-analytic-62'],
         'observation': 'Full54-prefix Morita corners and M6 adapters coexist with unital target-inclusion, source-action, state/domain and physical-clock residuals.',
         'falsifier': 'Full corner support alone gives no unital target isomorphism; classical Gamma-Haar order positivity does not yield arbitrary quantum/ancillary CP minorization.',
         'trigger': 'An actual unital inclusion/conditional-expectation square preserving the prescribed source action and state, or a typed quantum CP minorization under the actual domain guards.',
         'status': 'guard retained; no typed deep-attack trigger'}],
    'overall_conclusion': 'All four clients and15 broad gates remain open in this blind baseline. Search exposes scoped mathematics and exact obstructions, but no new receiver-local benchmark discharge or current native gate binding was established.',
    'conditioned_handoff': 'Root should compare only its eventual typed delta against these exact operands and triggers; unchanged clients require compact no-change receipts. This blind pass does not choose Theory416 conclusions.',
    'substantive_effort': {'estimate_person_minutes': 7, 'estimate_uncertainty_minutes': 2,
        'measured_seconds_since_question_freeze': elapsed,
        'actual_subprocess_seconds_sum': sum(row['elapsed_seconds'] for row in receipts),
        'basis': 'Fresh protocol/interface/spec reading, explicit bounded probing, receiver-local guard assessment and sealing. Approximate effort, not CPU telemetry; two precision probes overlapped.',
        'new_math_proofs': 0, 'source_reading_minutes': 0, 'deep_attack_minutes': 0},
    'corpus_reads': 0, 'automatic_promotions': 0, 'global_mutations': 0,
    'root_is_sole_authority': True, 'status': 'SEALED-ADVISORY'}
b.write('advisory-v1.json', advisory)
seal_inputs = [b.pin(path.relative_to(b.ROOT)) for path in sorted(out.iterdir()) if path.is_file()]
b.write('seal-v1.json', {'schema': 'Theory416BlindSeal-v1', 'sealed_utc': b.stamp(),
    'baseline_commit': b.BASELINE, 'files': seal_inputs,
    'advisory': b.pin((out/'advisory-v1.json').relative_to(b.ROOT)),
    'command_exit_codes': [row['exit_code'] for row in receipts], 'corpus_reads': 0,
    'automatic_promotions': 0, 'blind_ledger': str(ledger_path.relative_to(b.ROOT)),
    'status': 'SEALED', 'sealed_before_corpus_or_conditioned_exposure': True})
print(json.dumps({'advisory': b.pin((out/'advisory-v1.json').relative_to(b.ROOT)),
                  'seal': b.pin((out/'seal-v1.json').relative_to(b.ROOT)),
                  'commands': len(receipts), 'all_exits_zero': True,
                  'frozen_inputs': len(pin_checks), 'all_inputs_unchanged': True}, indent=2))

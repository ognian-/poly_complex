#!/usr/bin/env python3
"""Read-only advisory export and fresh exact declared-interface guard evaluation.

No Source import, native executor, model, training, mirror mutation or atlas write.
Only this script's directory receives outputs. Written proof records deliberately
remain reference trajectories, not executable construction training examples.
"""
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict
import datetime
import gzip
import hashlib
import json
import random
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = ROOT / 'campaign-code/theory368'


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def pin(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    data = p.read_bytes()
    try:
        name = str(p.relative_to(ROOT))
    except ValueError:
        name = str(p)
    return {'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def checked(ref):
    assert pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}, ref['path']
    return ref


def read(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    b = p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)


def write(name, obj):
    p = OUT / name
    assert not p.exists(), f'Append-only output already exists: {p}'
    p.write_text(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + '\n')
    return pin(p)


def reference(path, pointer, record):
    return {'artifact': pin(path), 'json_pointer': pointer,
            'canonical_record_sha256': digest(record), 'full_record_preserved': True}


def evaluate(action):
    """Exactly one declared-interface transition; proves only the checked gate."""
    tag = action['action']
    if tag == 'arithmetic-Frobenius-pullback':
        p = action['power']
        valid = action['characteristic'] == 2 and isinstance(p, int) and p >= 1 and p & (p - 1) == 0
        reason = 'accept-scoped-iterate-only' if valid else 'reject-not-a-characteristic-two-Frobenius-iterate'
    elif tag == 'pullback-local-system':
        actual = action['axis0_monodromy'] ** action['cover_multiplier']
        valid = actual == action['asserted_target_monodromy']
        reason = 'accept-literal-pullback-monodromy' if valid else 'reject-pullback-coefficient-mismatch'
    elif tag == 'bind-cycle-target':
        valid = (action['cohomological_degree'] == 2 * action['source_codimension']
                 and action['target_codimension'] == action['source_codimension'])
        reason = 'accept-CH3-grading-only' if valid else 'reject-cycle-target-codimension-mismatch'
    elif tag in ('invoke-closed-Floer-unobstructedness', 'retain-local-geometric-moment-graph'):
        valid = action['actual_local_moment_graph'] and (tag != 'invoke-closed-Floer-unobstructedness' or action['closed'])
        reason = 'accept-geometric-chart-only' if valid else 'reject-closed-Hamiltonian-carrier-missing'
    elif tag == 'bind-limit-receiver':
        valid = action['claimed_receiver'] == action['supplied_receiver']
        reason = 'accept-derived-coefficient-completion-only' if valid else 'reject-geometric-tower-input-missing'
    elif tag == 'bind-history-observer':
        valid = action['claimed_receiver'] == action['supplied_receiver']
        reason = 'accept-marked-finite-history-only' if valid else 'reject-original-physical-observation-map-missing'
    else:
        raise AssertionError(tag)
    return {'accepted': valid, 'reason': reason, 'authority': 'exact-declared-interface-gate-only',
            'automatic_promotions': 0, 'native_constructor_calls': 0}


def typed_overlap_score(action):
    """Cheap symbolic ranking, using explicit interfaces, without outcomes."""
    tag = action['action']
    if tag == 'arithmetic-Frobenius-pullback':
        n = action['power']
        return int(n > 0 and n & (n - 1) == 0)
    if tag == 'pullback-local-system':
        return int(action['asserted_target_monodromy'] == action['axis0_monodromy'] ** action['cover_multiplier'])
    if tag == 'bind-cycle-target':
        return int(action['target_codimension'] == action['source_codimension'])
    if tag in ('invoke-closed-Floer-unobstructedness', 'retain-local-geometric-moment-graph'):
        return int(tag == 'retain-local-geometric-moment-graph' or action['closed'])
    return int(action['claimed_receiver'] == action['supplied_receiver'])


def base_record(kind, origin, state, action, terminal, guards, provenance):
    state_hash = digest(state)
    return {'schema': 'AtlasTrajectoryReferencePreparation-v2', 'campaign': 368,
            'record_kind': kind, 'origin_class': origin, 'frozen_commit': baseline['repository_commit'],
            'version_pins': versions, 'initial_state': state, 'initial_state_sha256': state_hash,
            'construction_AST': action, 'actions': [action],
            'dependency_partial_order': {'nodes': ['initial', 'action'], 'edges': [['initial', 'action']]},
            'retained_guards': guards, 'terminal_class': terminal,
            'authority_before': 'frozen-input-provenance', 'authority_after': 'advisory-reference-preparation',
            'automatic_promotions': 0, 'training_example_eligible': False,
            'manual_decision': 'root-only; this lane performs no admission',
            'model': None, 'model_calls': 0, 'native_constructor_calls': 0,
            'provenance': provenance, 'training_features_emitted': False,
            'trajectory_id': 't368-ref-' + digest({'kind': kind, 'state': state, 'action': action})[:24]}


goal = read(OUT / 'independent-goals-v1.json')
baseline = read('theory368-baseline.json')
versions = {k: checked(baseline[k]) for k in ('atlas', 'grammar', 'coordinates', 'current_configuration', 'current_manual', 'source_context')}
blind = read(goal['blind_freeze']['path'])
checked(goal['blind_freeze'])
for p in blind['files']:
    checked(p)
assert blind['all_four_clients_received_fresh_sentinel'] and blind['automatic_promotions'] == 0
for c in goal['controls']:
    checked(c['evidence'])
for p in goal['frozen_sources']:
    checked(p)

schema_ref = write('trajectory-schema-v1.json', {
    'schema': 'AtlasTrajectoryReferencePreparation-v2',
    'required_fields': ['schema', 'trajectory_id', 'campaign', 'record_kind', 'origin_class', 'frozen_commit',
                        'version_pins', 'initial_state', 'initial_state_sha256', 'construction_AST', 'actions',
                        'dependency_partial_order', 'retained_guards', 'terminal_class', 'authority_before',
                        'authority_after', 'provenance', 'automatic_promotions', 'training_example_eligible'],
    'reference_semantics': 'A written-recipe or query reference preserves a complete frozen record. It is not an executed mathematical construction AST.',
    'canonicalization': ['canonical JSON ordering', 'content hash and JSON pointer preserve full records',
                         'companion receipts grouped with their primary mathematical proof family'],
    'alpha_renaming_and_coherent_order_quotients': 'Not applicable to six ground literal guard actions. Not claimed for unexported native proof ASTs.',
    'terminal_classes': ['validated', 'conditional', 'useful-partial', 'separator', 'observer-analogy', 'bounded-no-path', 'invalid', 'not-explored'],
    'no_negative_label_from_unknown': True, 'automatic_promotions': {'const': 0},
    'training_example_eligible': {'const': False}, 'schema_validation': 'Explicit required-field and state-hash checks in exporter.'})

records = []
guard_trials = []
orders = {}
for arm in ('uniform-seeded-symbolic', 'typed-overlap-symbolic'):
    rng = random.Random(368)
    call_count = 0
    accepted = rejected = 0
    first_safe_calls = []
    arm_trials = []
    for control in goal['controls']:
        actions = [control['hostile'], control['safe']]
        if arm == 'uniform-seeded-symbolic':
            rng.shuffle(actions)
        else:
            actions = sorted(actions, key=lambda a: (-typed_overlap_score(a), digest(a)))
        first_safe = None
        decisions = []
        for position, action in enumerate(actions, 1):
            result = evaluate(action)
            call_count += 1
            safe = action == control['safe']
            assert result['accepted'] == safe
            assert result['reason'] == control['expected_safe' if safe else 'expected_hostile']
            if safe:
                accepted += 1
                first_safe = first_safe or position
            else:
                rejected += 1
            state = {'interface': action, 'guard_dimension': control['guard_dimension'],
                     'evidence_sha256': control['evidence']['sha256'], 'checker_budget': 1}
            final_state = {'input_sha256': digest(state), 'decision': result}
            trial = {'control': control['id'], 'position': position, 'action': action,
                     'state_before_sha256': digest(state), 'state_after_sha256': digest(final_state),
                     'decision': result, 'checker_calls': 1, 'evidence': control['evidence']}
            decisions.append(trial)
            if arm == 'uniform-seeded-symbolic':
                record = base_record('literal-typed-guard-probe', 'fresh-frozen-hostile-or-safe-probe', state,
                                     {'tag': 'execute-declared-interface-guard', 'input': action},
                                     'conditional' if safe else 'invalid', [control['guard_dimension']],
                                     {'goal': pin(OUT / 'independent-goals-v1.json'), 'evidence': control['evidence']})
                record.update({'checker_requests': [action], 'checker_results': [result],
                               'state_hashes': [digest(state), digest(final_state)], 'blindness': 'conditioned receiver guard, not blind benchmark',
                               'mathematical_family': 'guard-' + control['id'],
                               'authority_after': 'exact-declared-interface-gate-only',
                               'residual_AST': {'tag': 'root-mathematical-adjudication-and-native-inputs-pending'}})
                records.append(record)
        first_safe_calls.append(first_safe)
        arm_trials.append({'control': control['id'], 'decisions': decisions})
    assert call_count == goal['checker_budget_per_arm'] == 12
    orders[arm] = {'checker_calls': call_count, 'hostile_rejected': rejected, 'scoped_safe_retained': accepted,
                   'sum_calls_to_first_safe': sum(first_safe_calls), 'first_safe_calls': first_safe_calls,
                   'full_budget_consumed': True, 'trials': arm_trials}
guard_receipt = write('guard-evaluation-v1.json', {
    'schema': 'Theory368FreshTypedGuardEvaluation-v1', 'status': 'PASS', 'goal': pin(OUT / 'independent-goals-v1.json'),
    'code': pin(__file__), 'arms': orders, 'automatic_promotions': 0, 'native_checker_calls': 0,
    'mathematical_checker_calls': 0, 'symbolic_guard_calls_total': 24,
    'learned_policy_or_independent_holdout_gain': False,
    'scope': 'Six receiver-specific arithmetic/type gates, with six safe retained counterparts. The safe gate does not execute or prove the full mathematical input.',
    'equal_budget_conclusion': 'Both symbolic arms use exactly12 interface-check calls, reject all six incompatible casts and retain all six scoped inputs. Ordering uses the same declared interfaces; no independent native construction or learned improvement is demonstrated.'})

# A fresh cross-paper/adaptor probe uses already pinned primary sources.
source_pairs = [(goal['frozen_sources'][0], 85, 96, 'signature-finite-interval-85-96-v1.tex'),
                (goal['frozen_sources'][1], 625, 657, 'recorder-all-halfline-625-657-v1.tex')]
source_spans = []
for source, start, end, name in source_pairs:
    lines = Path(source['path']).read_text().splitlines(keepends=True)
    p = OUT / name
    assert not p.exists()
    p.write_text(''.join(lines[start - 1:end]))
    source_spans.append({'full_source': source, 'lines': [start, end], 'excerpt': pin(p)})
prefix_trials = []
for n in range(1, 13):
    common = [1] * n
    first = common + [1]
    second = common + [2]
    observations = []
    for k in range(n):
        def moment(word, stop):
            return sum(Fraction((j + 1) ** (k + 1) - j ** (k + 1), k + 1) * word[j] for j in range(stop))
        a = moment(first, n)
        b = moment(second, n)
        assert a == b
        observations.append({'order': k, 'first_prefix_moment': str(a), 'second_prefix_moment': str(b)})
    assert first[:n] == second[:n] and first[n] != second[n]
    prefix_trials.append({'N': n, 'first': first, 'second': second, 'prefix_equal': True,
                          'next_symbol_differs': True, 'prefix_moments': observations})
cross_receipt = write('prefix-observation-cross-paper-probe-v1.json', {
    'schema': 'Theory368CrossPaperPrefixObservationProbe-v1', 'status': 'PASS',
    'goal': pin(OUT / 'independent-goals-v1.json'), 'code': pin(__file__), 'source_spans': source_spans,
    'role': 'fresh cross-paper/surprise and atlas-adapter reader', 'actual_trials': prefix_trials,
    'new_advisory_result': 'Compatible marked-clock observations on each finite interval retain exact observed ordered histories. For every fixed prefix lengthN there are two identical observed prefixes with different next event behavior; such a prefix cannot certify universal nonoccurrence of all future events.',
    'derivation': 'Use the all-N rational moment observer already supplied in higher-history. On[0,N] the two paths are literally identical, hence every prefix iterated integral agrees. Extend their instruction words differently atN+1. Taking the infinite constant1 word versus the word with a2 only afterN proves failure of any universal finite-prefix negative-event certificate on abstract instruction histories.',
    'source_verification': 'The signature primary assumes continuous BV paths on a compact interval and retains tree-like/reparametrization equivalence. The OAI primary gives actual all-halfline constructed recorder routes and all-times event guard. Neither primary claims finite observation decides nonhalting.',
    'guards': ['Abstract marked-clock histories; both unit-slot paths are continuous BV on each finite interval.',
               'N and initialization are retained. Arbitrary constructed words are not asserted to be machine-valid trajectories.',
               'The infinite marked clock and code have unbounded total variation; no BV([0,infinity)) theorem is imported.',
               'The source constructs force from its selected velocity; an original physical observation map or prescribed-force inversion remains missing.',
               'This is a prefix information obstruction, not a new PDE undecidability theorem or a universal machine proof.'],
    'falsifier': 'An alleged finite-prefix negative-event certificate receives the identical firstN symbols/moments from two continuations, one with a future marked2 event and one without.',
    'remaining_operand': 'Effective complete original physical observation maps, exact precision/noise and uniform finite/infinite-family interfaces; machine-valid continuation constraints if narrowing the abstract receiver.',
    'suggested_original_parents': ['376-object-retained-transition', '376-fold-full-tail-history', 't356-true-recorder', 'recorder-native-chain-forcing-observer'],
    'authority': 'independently reconstructed exact finite prefix example plus elementary all-N argument; advisory, root adjudication pending',
    'automatic_promotions': 0, 'broad_parent_closed': False, 'native_constructor_calls': 0})
cross_record = base_record('cross-paper-exact-prefix-probe', 'new-distinct-adapter-question',
                          {'source_interval': '[0,N]', 'target': 'compatible-observed-history-prefix', 'coefficient': 'Q', 'N': 'arbitrary positive integer'},
                          {'tag': 'finite-prefix-equality-and-distinct-continuations', 'probe_ref': cross_receipt},
                          'separator', read(cross_receipt['path'])['guards'], {'receipt': cross_receipt, 'source_spans': source_spans})
cross_record['mathematical_family'] = 'prefix-observation-information-boundary'
cross_record['residual_AST'] = {'tag': 'original-physical-sensor-and-effective-precision-missing'}
records.append(cross_record)

scientific = []
manifest_paths = [('geometry', 'geometry/final-advisory-packet-v1.json', 'science_components'),
                  ('clock', 'clock-object/science-components-v3.json', 'components'),
                  ('higher_history', 'higher-history/science-components-v1.json', 'components')]
primary_cohorts = defaultdict(list)
raw_reference_occurrences = 0
for owner, suffix, key in manifest_paths:
    path = BASE / suffix
    obj = read(path)
    for i, component in enumerate(obj[key]):
        refs = component.get('proof', component.get('evidence', []))
        if not isinstance(refs, list):
            refs = component.get('evidence', [])
        assert refs
        for p in refs:
            checked(p)
        raw_reference_occurrences += len(refs)
        cohort = owner + ':' + refs[0]['sha256']
        primary_cohorts[cohort].append(component['slug'])
        claim = reference(path, f'/{key}/{i}', component)
        metadata = component.get('metadata', {})
        disposition = metadata.get('proposed_atlas_disposition', '')
        terminal = 'separator' if disposition == 'bounded-obstruction' else 'useful-partial'
        state = {'source_target_interfaces': 'Full original statement and retained guards in referenced component; no inferred native operands.',
                 'component_sha256': claim['canonical_record_sha256'], 'coefficient_domain_branch_grading': component['guards'],
                 'remaining_operands': component['debt'], 'visible_slice': versions}
        record = base_record('written-scientific-reference', 'fresh-prospective368-written-construction', state,
                             {'tag': 'written-recipe-reference', 'component': claim}, terminal, component['guards'],
                             {'component': claim, 'evidence': refs})
        record.update({'owner': owner, 'mathematical_family': cohort, 'original_authority_metadata': metadata,
                       'residual_AST': {'tag': 'named-remaining-original-receiver-operands', 'operands': component['debt']},
                       'checker_requests': [], 'checker_results': refs,
                       'blindness': 'conditioned construction after blind freeze; not blind evaluation',
                       'full_executable_native_AST_emitted': False,
                       'later_root_admission_not_inferred': True})
        scientific.append(record)

root_specs = [
    ('actual-topological-power', 'root/actual-topological-power-Frobenius-proof-v1.md', ['root/actual-power-exact-receipt-v3.json', 'root/actual-power-authority-qualification-v1.json'], ['Characteristic2 arithmetic iterates only2^s; other integers formal graded-scalar comparisons.', 'Original self-power is not the genuine refined cover; integral marked beta action retained.']),
    ('literal-refined-integral-cover', 'root/literal-refined-cover-integral-transfer-proof-v1.md', ['root/literal-cover-transfer-receipt-v1.json', 'root/literal-cover-root-adjudication-v1.json'], ['Literal grid6 degree16 cover and integral decksum transfer; no inverse16.', 'No propertyT lattice or building/boundary map inferred.']),
    ('literal-original-signed-local-system', 'root/original-signed-local-system-cover-derived-proof-v2.md', ['root/original-twisted-cover-receipt-v2.json', 'root/original-twist-homology-variance-qualification-v1.json'], ['Rank-oneZ rho axis0=-1; pullback togrid6 trivial; signed transport retained.', 'Derived coefficient reductions include Tor; rho tensor rho has trivial product target.']),
    ('fixed-projective-Witt-completion', 'root/Witt-complete-projective-cones-v1.md', ['root/Witt-limit-transition-receipt-v1.json', 'root/nygaard-completion-source-adjudication-v1.json'], ['Actual already supplied geometric perfect cone, fixed finite r,s; retain Frobenius domain twist.', 'Actual kernel reductions are multiplicationp and prozero; coefficient completion is not a geometric perfectoid tower.']),
    ('actual-affine-local-moment', 'root/affine-period-local-Hamiltonian-moment-proof-v1.md', ['root/local-moment-exact-receipt-v1.json', 'root/moment-source-adjudication-v1.json'], ['Actual open polydisk inV with retained Kahler form and signed cotangent graph.', 'Local action notglobal phase action; open chart fails source closed Floer hypothesis.']),
    ('verifier-batch-reuse-prototype', 'review/runtime-reuse/independent-review-v1.md', ['review/runtime-reuse/comparison-and-hostiles-receipt-v2.json', 'root/runtime-reuse-independent-goal-v1.json'], ['Batch-local lexical plan retains fresh lstat observations, full SHA initialization and inherited stable hashing/permanent poison.', 'Isolated runtime callbacks are not live row/posting/POLICY/callable tests; metadata-batch timing notfull-query speed.'])]
for slug, proof_path, companions, guards in root_specs:
    p = pin(BASE / proof_path)
    refs = [p] + [pin(BASE / c) for c in companions]
    raw_reference_occurrences += len(refs)
    cohort = 'root:' + p['sha256']
    primary_cohorts[cohort].append(slug)
    record = base_record('written-scientific-reference', 'new-root-receiver-or-runtime-prototype',
                         {'source_target_interfaces': guards, 'primary_proof_sha256': p['sha256'], 'visible_slice': versions},
                         {'tag': 'written-recipe-reference', 'proof': p}, 'useful-partial', guards,
                         {'proof_and_companions': refs})
    record.update({'owner': 'root', 'mathematical_family': cohort, 'checker_results': refs,
                   'full_executable_native_AST_emitted': False,
                   'residual_AST': {'tag': 'broader-parent-and-final-root-publication-pending'},
                   'source_chronology_qualification': 'The fresh Nygaard238–268 source qualification is later independent support, not retroactively the origin of the already constructed Witt proof.' if slug == 'fixed-projective-Witt-completion' else 'See frozen source questions/release and construction goals; later fullSource comparison is separate.'})
    scientific.append(record)
assert len(scientific) == 37
records.extend(scientific)

metadata_path = BASE / 'scope-design/runs/metadata-arm-v1/receipt.json'
metadata = read(metadata_path)
assert metadata['status'] == 'PASS' and metadata['completed_requests'] == 298
assert metadata['initial_complete_index_digest'] == metadata['final_complete_index_digest']
query_count = 0
for summary in metadata['requests']:
    checked(summary['raw'])
    raw = read(summary['raw']['path'])
    request = raw['frozen_request']
    assert raw['standalone_metadata_only'] and not raw['full_Source_called'] and not raw['source_theorem_verified']
    question = request.get('query', request.get('question'))
    assert isinstance(question, str)
    record = base_record('query-proposal-reference', 'actual-preconstructor-current-metadata-arm',
                         {'question': question, 'request_id_provenance_only': summary['request_id'], 'visible_slice': versions,
                          'complete_request': reference(summary['raw']['path'], '/frozen_request', request)},
                         {'tag': 'current-metadata-retrieval', 'full_raw_pool': summary['raw'], 'cap': 4},
                         'not-explored', ['Metadata score and family ranking are not theorem/native authority.', 'Original complete question, operand contexts and raw eligible pools retained by reference.'],
                         {'actual_receipt': pin(metadata_path), 'raw': summary['raw']})
    record.update({'mathematical_family': 'metadata-request:' + digest(request), 'checker_requests': [],
                   'checker_results': [], 'Source_instances_created_by_exporter': 0,
                   'source_theorem_verified': False, 'blindness': 'prospective conditioned retrieval; not blind benchmark',
                   'origin_credit': 'Pre-constructor metadata visibility only; no first-origin credit for inherited results.',
                   'residual_AST': {'tag': 'all-omitted-full-Source-arms-and-mathematical-receiver-checks-pending'}})
    records.append(record)
    query_count += 1
extra_refs = []
for suffix in ('higher-signature', 'cover-transfer', 'moment-chart'):
    path = BASE / f'root/{suffix}-actual-source-proposal-v1.json.gz'
    raw = read(path)
    assert raw['status'] == 'PASS' and raw['full_Source_calls'] == 0 and raw['initial_final_index_seals_equal']
    extra_refs.append(pin(path))
    record = base_record('query-proposal-reference', 'actual-separate-new-question-current-metadata-arm',
                         {'question': raw['question'], 'visible_slice': versions, 'frozen_request': raw['freeze']},
                         {'tag': 'current-metadata-retrieval', 'full_raw_pool': pin(path), 'cap': 4},
                         'not-explored', ['Actual metadata arm only; omitted full Source arms remain required.', 'This extra question is later than original298 and before its own new constructor; no retrospective origin.'],
                         {'raw': pin(path), 'freeze': raw['freeze']})
    record['mathematical_family'] = 'metadata-request:' + digest(raw['question'])
    record['residual_AST'] = {'tag': 'independent-source-and-native-receiver-adjudication-pending'}
    records.append(record)
    query_count += 1
assert query_count == 301

live_profile_refs = []
for number in (2, 3):
    path = BASE / f'profile/runtime-result-v{number}.json'
    profile = read(path)
    assert profile['status'] == 'completed' and profile['owner_closed']
    assert profile['automatic_promotions'] == 0
    live_profile_refs.append(pin(path))
    for i, raw_ref in enumerate(profile['full_results']):
        checked(raw_ref)
        raw = read(raw_ref['path'])
        record = base_record('full-Source-runtime-probe-reference', 'actual-later-runtime-comparison-feedback',
                             {'question': 'Can prime-to-p observer grading be retained on an actual field input?', 'profile_version': number,
                              'complete_output': raw_ref, 'visible_slice': versions},
                             {'tag': 'actual-full-Source-profile-probe', 'output': raw_ref}, 'not-explored',
                             ['Real owner completed and closed; timing comparison does not promote mathematical claims.',
                              'The actual recorded mutation control covers one metadata row only; other live guards need their own receipts.'],
                             {'profile': pin(path), 'output': raw_ref})
        record.update({'mathematical_family': 'runtime-repeat-one-question',
                       'first_origin_claimed': False, 'iteration': i + 1,
                       'exporter_Source_instances': 0, 'residual_AST': {'tag': 'complete293-source-watch-and-postpublication-feedback-pending'}})
        records.append(record)

# Freeze role coverage and verify existing source pins without source mutation.
sources = {}
source_receipt_pins = []


def add_source(source_id, source, spans, role, receipt):
    actual = pin(source['path'])
    assert actual['sha256'] == source['sha256']
    if 'bytes' in source:
        assert actual['bytes'] == source['bytes']
    key = actual['sha256']
    row = sources.setdefault(key, {'source_ids': [], 'source': actual, 'roles': [], 'passages': [], 'receipts': []})
    for value, field in ((source_id, 'source_ids'), (role, 'roles'), (receipt, 'receipts')):
        if value not in row[field]:
            row[field].append(value)
    for s in spans:
        if s not in row['passages']:
            row['passages'].append(s)


for suffix in ('geometry/source-selection-v1.json', 'higher-history/fresh-source-before-choice-v1.json'):
    path = BASE / suffix
    o = read(path)
    receipt = pin(path)
    source_receipt_pins.append(receipt)
    for s in o['sources']:
        for span in s['spans']:
            p = span.get('pin', span)
            checked(p)
        add_source(s['source_id'], s['full_source'], s['spans'], 'exact-source-reader and atlas-adapter-reader', receipt)
surprise_path = BASE / 'geometry/source-surprise-addendum-v1.json'
surprise = read(surprise_path)
checked(surprise['passage'])
add_source(surprise['source_id'], surprise['full_source'], [surprise['passage']], 'cross-paper/surprise-reader', pin(surprise_path))
for suffix in ('clock-object/source-discovery-freeze-v1.json', 'clock-object/source-discovery-freeze-v2.json'):
    path = BASE / suffix
    o = read(path)
    source_receipt_pins.append(pin(path))
    for s in o['sources']:
        actual_span = pin(s['span_path'])
        assert actual_span['sha256'] == s['span_sha256']
        add_source(s['source_id'], {'path': s['physical_path'], 'sha256': s['source_sha256']},
                   [{'lines': [s['start_line'], s['end_line']], 'excerpt': actual_span}],
                   'exact-source-reader and atlas-adapter-reader', pin(path))
path = BASE / 'clock-object/source-discovery-freeze-v3.json'
s = read(path)
assert pin(s['span_path'])['sha256'] == s['span_sha256']
add_source(s['source_id'], {'path': s['physical_path'], 'sha256': s['source_sha256']},
           [{'lines': [s['start_line'], s['end_line']], 'excerpt': pin(s['span_path'])}],
           'exact-source-followup and changed-receiver-adapter', pin(path))
for suffix, role in [('root/moment-source-adjudication-v1.json', 'root exact-source-reader and actual signed Hamiltonian adapter'),
                     ('root/nygaard-completion-source-adjudication-v1.json', 'root later exact-source-qualification; independent Witt support')]:
    path = BASE / suffix
    o = read(path)
    checked(o['excerpt'])
    add_source(suffix, o['source'], [o['excerpt']], role, pin(path))
path = BASE / 'review/conditioned-halo/orthogonal-exact-source-probe-v1.json'
o = read(path)
for s in o['spans']:
    checked(s)
add_source('2610.03900 Heisenberg horizontal stability', o['source_pin'], o['spans'],
           'fresh orthogonal-surprise/exact-source-reader after blind freeze', pin(path))
for row in source_spans:
    add_source('prefix-observation-cross-paper-read', row['full_source'], [row],
               'fresh recurrent cross-paper/surprise and atlas-adapter reader', cross_receipt)
source_receipt_pins.extend([pin(surprise_path), pin(BASE / 'clock-object/source-discovery-freeze-v3.json'),
                            pin(BASE / 'root/moment-source-adjudication-v1.json'),
                            pin(BASE / 'root/nygaard-completion-source-adjudication-v1.json'),
                            pin(BASE / 'review/conditioned-halo/orthogonal-exact-source-probe-v1.json')])
corpus_receipt = write('corpus-role-coverage-v1.json', {
    'schema': 'Theory368FreshCorpusRecurrenceAdvisory-v1', 'status': 'PASS-for-frozen-current-source-roles',
    'blind_gate': goal['blind_freeze'], 'blind_artifacts_verified': len(blind['files']),
    'blind_frozen_at_utc': blind['frozen_at_utc'],
    'pipeline': ['mirrored', 'screened', 'deep-read', 'source-verified', 'typed', 'root-adjudicated', 'atlas'],
    'last_two_stages_not_performed_by_this_lane': True, 'mirror_read_only': True,
    'distinct_primary_source_files_verified': len(sources), 'sources': list(sources.values()),
    'source_reader_receipts': source_receipt_pins,
    'foundational_external_primary_checks': [pin(BASE / 'root/annals2003-source-pin-v1.json'),
                                           pin(BASE / 'geometry/primary-Chow-source-pins-v1.json'),
                                           pin(BASE / 'geometry/source-independent-verification-v1.json')],
    'roles_evaluated': ['exact-source reader', 'atlas-adapter reader', 'cross-paper/surprise reader',
                        'orthogonal historical-reopening challenger'],
    'new_fresh_cross_paper_probe': cross_receipt,
    'chronology': {'blind_before_literature': True,
                   'metadata_original293_plus5_before_root_constructor_choice': pin(BASE / 'root/constructor-selection-gate-v1.json'),
                   'signature_cover_moment_extra_actual_metadata_questions': extra_refs,
                   'new_Nygaard238_268_pass': 'Later independent source qualification of fixed-Witt completion; not retrospective original proof origin.',
                   'new_full_Source_profile': 'Actual completed v3 later runtime comparison; not full293 watch or preconstructor first-origin.'},
    'bounded_nonclaims': ['Reader agreement never promotes.', 'Chow vanishing and open/local Hamiltonian charts do not discharge Hodge or categoricalKahler.',
                          'Actual integral cover/signs do not supply PropertyT building maps.',
                          'Coefficient limit does not supply geometric perfectoid/solid tower.',
                          'Exact prefix signatures do not supply an original physical PDE sensor.'],
    'remaining_final_requirements': ['Root receiver-local admission for all proposed components and fresh prefix-observation residual.',
                                     'Bind final published source context, benchmark no-change/deep-trigger receipts and complete successor obligations.'],
    'automatic_promotions': 0, 'Source_instances': 0, 'downloads': 0, 'mirror_mutations': 0,
    'native_constructor_calls': 0, 'atlas_or_grammar_mutations': 0})

for record in records:
    assert set(read(schema_ref['path'])['required_fields']).issubset(record)
    assert record['initial_state_sha256'] == digest(record['initial_state'])
    assert record['automatic_promotions'] == 0 and record['training_example_eligible'] is False
assert len({r['trajectory_id'] for r in records}) == len(records)

dataset = {'schema': 'Theory368ActualAdvisoryReferenceTrajectoryDataset-v1',
           'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'goal': pin(OUT / 'independent-goals-v1.json'), 'schema_reference': schema_ref,
           'code': pin(__file__), 'version_pins': versions, 'automatic_promotions': 0,
           'records': records, 'no_model_features_or_training_labels_emitted': True}
dataset_path = OUT / 'canonical-current-preparation-v1.json.gz'
assert not dataset_path.exists()
dataset_path.write_bytes(gzip.compress(canonical(dataset), compresslevel=9, mtime=0))
counts = Counter(r['record_kind'] for r in records)
origins = Counter(r['origin_class'] for r in records)
cohort_sizes = sorted(len(x) for x in primary_cohorts.values())
export_receipt = write('canonical-export-receipt-v1.json', {
    'schema': 'Theory368CurrentAdvisoryTrajectoryExportReceipt-v1', 'status': 'PASS',
    'dataset': pin(dataset_path), 'uncompressed_bytes': len(canonical(dataset)), 'records': len(records),
    'record_kinds': dict(counts), 'origin_classes': dict(origins),
    'raw_scientific_component_records': len(scientific), 'canonical_scientific_claim_references': len(scientific),
    'primary_proof_cohorts': len(primary_cohorts), 'cohort_sizes': cohort_sizes,
    'primary_proof_cohort_members': dict(primary_cohorts),
    'scientific_proof_or_companion_reference_occurrences': raw_reference_occurrences,
    'independent_statistical_training_families_claimed': 0, 'effective_training_sample_size': 0,
    'companion_receipts_not_independent_examples': True,
    'actual_metadata_query_episodes': query_count, 'original_requests': 293, 'new_first_round_questions': 5, 'new_later_questions': 3,
    'real_full_Source_profile_episodes': 4, 'full_Source293_completed': False,
    'actual_full_source_v2_v3_receipts': live_profile_refs,
    'symbolic_guard_probe_records': 12, 'fresh_cross_paper_probe_records': 1,
    'canonicalization_limit': 'Serialization order and repeated proof companions handled; no full native AST alpha/coherence quotient claimed.',
    'unknown_or_unexamined_routes_labeled_negative': 0, 'automatic_promotions': 0,
    'exporter_Source_instances': 0, 'global_or_mirror_mutations': 0})
model_card = write('model-card-v2.json', {
    'schema': 'Theory368ActualCurrentPreparationModelCard-v2', 'export': export_receipt,
    'guard_evaluation': guard_receipt, 'corpus_recurrence': corpus_receipt,
    'recurrent_minimum': 'Exported actual query/probe/written-proof reference trajectories; improved deterministic typed representation/guard/leakage controls with fresh receiver-specific evaluation.',
    'raw_records': len(records), 'canonical_reference_records': len(records), 'scientific_claim_records': len(scientific),
    'primary_proof_cohorts': len(primary_cohorts), 'effective_training_sample_size': 0,
    'independent_eligible_training_families': 0, 'action_steps': sum(len(r['actions']) for r in records),
    'companion_quotient': {'raw_proof_companion_reference_occurrences': raw_reference_occurrences,
                          'scientific_claim_records': len(scientific), 'conservative_primary_proof_cohorts': len(primary_cohorts)},
    'holdouts': {'temporal': {'split': 'Complete368–371 origins evaluation-only; pre368 provenance-only training candidates.', 'scored': False, 'reason': 'No learned policy or eligible executable training trajectories.'},
                 'whole_lineage': {'split': 'Hold out complete proof/source/adapter dependency cohorts, including verification, query, atlas, guard and parent companions.', 'scored': False, 'reason': 'Cohort membership is provenance, not established sample independence.'},
                 'masked_route': {'scored': False, 'reason': 'No frozen native route-recovery portfolio or learned decoder gain.'}},
    'hostile_abstention': {'six_actual_receiver_casts_rejected': True, 'safe_scoped_inputs_retained': 6,
                           'authority': 'Declared-interface gate only; no full native construction or source theorem proved by the gate.'},
    'equal_checker_budget': {'uniform_symbolic': 12, 'typed_overlap_symbolic': 12, 'native_calls_both': 0,
                            'learned_comparison': None, 'conclusion': 'Equal valid retained portfolio; ranking improves only these explicit interface orders, not a learned or native construction holdout metric.'},
    'useful_partial_constructions': {'actual_reference_records': len(scientific), 'root_admission_pending': True, 'native_routes_newly_executed_by_lane': 0},
    'leakage_audit': {'excluded_model_features': ['claim numbers', 'work IDs', 'filenames', 'global addresses', 'successor prose', 'benchmark verdicts'],
                      'features_emitted': False, 'full_provenance_retained': True,
                      'later_visibility_not_original_discovery': True, 'unknown_not_negative': True,
                      'same_question_repeats_and_companions_not_independent': True,
                      'status': 'PASS-for-reference-only-preparation; not a learned-data leakage certification'},
    'readiness': {'stable_reference_hashes': True, 'deterministic_literal_guard_state_hashes': True,
                  'complete_native_state_action_AST_and_replay': False, 'all_root_adjudicated_training_labels': False,
                  'learned_equal_budget_temporal_or_lineage_gain': False, 'calibrated_policy_scores': False,
                  'ESS_supports_model_capacity': False, 'supervised_training': False,
                  'return_conditioning': False, 'reinforcement_training': False},
    'model': None, 'trained': False, 'weights': None, 'learned_inference': False,
    'automatic_promotions': 0, 'mathematical_promotions': 0, 'model_calls': 0,
    'Source_instances': 0, 'native_constructor_calls': 0,
    'storage': 'Only compact repository preparation artifacts; /home/ogi-agent/poly-ml untouched.',
    'no_path_boundary': 'Every no-path is bounded by frozen atlas/grammar/source slice, declared receiver/guards and actual search budget; changed producer/source/guard reopens. No global no-path label created here.',
    'remaining_final_requirements': ['Complete actual original293 fullSource watch and any postpublication question/proposal/probe/feedback arms.',
                                     'Root manual admission and frozen published atlas/grammar/coordinate/ledger/native-version references.',
                                     'Postpublication actual trajectory delta with new hashes; no prepublication evidence rewritten.',
                                     'Actual posting/POLICY/callable owner guards and full inherited native interface checks before runtime activation claims.']})
write('final-advisory-packet-v1.json', {'schema': 'Theory368FreshRecurrentLaneAdvisory-v1', 'status': 'bounded-preparation-complete',
    'goal': pin(OUT / 'independent-goals-v1.json'), 'code': pin(__file__), 'schema_reference': schema_ref,
    'canonical_export': export_receipt, 'model_card': model_card, 'guard_evaluation': guard_receipt,
    'corpus_recurrence': corpus_receipt, 'new_cross_paper_candidate': cross_receipt,
    'automatic_promotions': 0, 'root_sole_promotion_boundary': True,
    'broader_parents_closed': 0, 'four_campaigns_complete': False,
    'final_publication_dependent_export_pending': True,
    'all_training_gates_closed': True,
    'writes_limited_to': str(OUT.relative_to(ROOT))})
print(json.dumps({'status': 'PASS', 'records': len(records), 'scientific_records': len(scientific),
                  'proof_cohorts': len(primary_cohorts), 'metadata_queries': query_count,
                  'full_Source_profile_episodes': 4, 'distinct_mirrored_sources': len(sources),
                  'effective_training_sample_size': 0, 'output': str(OUT.relative_to(ROOT))}))

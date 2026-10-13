"""Fresh literal-input and prospective-boundary audit; no publication claims."""
from pathlib import Path
from hashlib import sha256
import collections, gzip, importlib.util, json, sys

sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
cache, pins, checks = {}, {}, []


def need(value, reason):
    if not value:
        raise ValueError(reason)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    need(path.resolve().is_relative_to(R) and not path.is_symlink(), 'Contained input required')
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def doc(ref):
    ref = ref if isinstance(ref, dict) else pin(ref)
    path = ref['path']
    actual = pins.get(path)
    if actual is None:
        actual = pin(path)
        pins[path] = actual
    need(actual == {k: ref[k] for k in ('path', 'bytes', 'sha256')}, 'Changed pin ' + path)
    if path not in cache:
        raw = (R / path).read_bytes()
        cache[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return cache[path]


def at(value, pointer):
    need(pointer == '' or pointer.startswith('/'), 'Invalid pointer')
    for token in pointer.split('/')[1:]:
        token = token.replace('~1', '/').replace('~0', '~')
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def resolve(ref):
    return at(doc(ref['manifest']), ref['json_pointer'])


def check(name, condition):
    need(condition, name)
    checks.append(dict(name=name, status='PASS'))


def leaves(value, pointer=''):
    if isinstance(value, dict):
        return [x for key, child in value.items() for x in leaves(child, pointer + '/' + key)]
    if isinstance(value, list):
        return [x for i, child in enumerate(value) for x in leaves(child, pointer + '/' + str(i))]
    return [(pointer, value)]


def main():
    scope = doc('campaign-code/theory394/execution-scope-v1.json')
    inherited = scope['complete_inputs']
    old = doc(inherited['current_coverage'])['rows']
    oldquestions = doc('campaign-code/theory393/continuity-review/literal-producer-questions-v1.json.gz')['rows']
    qref = pin('campaign-code/theory394/continuity-review/literal-producer-questions-v1.json.gz')
    questions = doc(qref)['rows']
    probes = doc('campaign-code/theory394/continuity-review/producer-probe-results-v1.json.gz')['rows']
    parents = doc('campaign-code/theory394/continuity-review/parent-substantive-passes-v1.json')['parents']
    candidates = doc('campaign-code/theory394/continuity-review/candidate-catalogue-v1.json')['records']
    contexts = doc(inherited['historical_contexts'])
    lifecycle = doc(inherited['local_debt_lifecycle'])
    view = doc(inherited['operative_binding_view'])
    sources = doc(inherited['literal_and_supplemental_sources'])
    portfolio = doc(inherited['portfolio'])
    pair = lambda row: (row['commitment_id'], row['facet_id'])
    operative = [tuple(p) for p in view['operative_pairs']]
    completed = {pair(x) for x in lifecycle['completed_bindings']}
    check('Exact 2290 operative identities and 94 completed identities are disjoint',
          len(operative) == len(set(operative)) == 2290 and len(completed) == 94
          and not set(operative) & completed
          and set(operative) | completed == {tuple(p) for p in view['all_historical_pairs']})
    check('All 63 parents and 556 facets remain visible',
          len({p for p, f in operative}) == 63 and len({f for p, f in operative}) == 556)
    check('Literal source and test inputs remain complete',
          len(sources['source_actions']) == 46 and len(sources['additional_source_followups']) == 17
          and len(portfolio['tests']) == 72)
    check('Every prospective question and probe corresponds to one operative binding',
          len(questions) == len(probes) == len(old) == len(oldquestions) == 2290
          and [pair(q) for q in questions] == [pair(q) for q in probes] == operative)
    preserved = ['binding_index', 'commitment_id', 'facet_id', 'all_historical_context_indices',
                 'literal_facet_question', 'literal_completion_test', 'guards', 'original_parent_question',
                 'original_parent_completion_test', 'original_question_ref',
                 'original_registered_test_payload', 'registered_producer_obligation']
    active, subclauses = [], 0
    for q, previous, coverage, probe in zip(questions, oldquestions, old, probes):
        need(all(q[k] == previous[k] for k in preserved), 'Changed literal receiver predicate')
        need(q['incoming_current_residual'] == coverage['current_residual'], 'Wrong inherited residual')
        need(q['all_historical_context_indices'] == coverage['all_context_indices'], 'Lost context')
        need([(c['literal_completion_pointer'], c['required_original_operand'])
              for c in probe['literal_subclause_probes']] == leaves(q['literal_completion_test']),
             'Completion subclause omitted or changed')
        need(not probe['whole_binding_closed'] and probe['automatic_promotions'] == 0,
             'Prospective probe was promoted')
        need(all(c['original_operand_discharged'] is False for c in probe['literal_subclause_probes']),
             'Unadjudicated original operand closure')
        need(probe['service_probe']['executed_mathematical_services'] == 0,
             'Prose inspection claimed service execution')
        need(probe['service_probe']['inspected_contract_indices'] == list(range(190)),
             'Service catalogue inspection incomplete')
        need(len(probe['bounded_all73_candidate_incidence']) == 73, 'Incomplete donor comparison')
        subclauses += len(probe['literal_subclause_probes'])
        active.extend(q['all_historical_context_indices'])
    check('All original questions, guards, 3311 completion clauses and residual inputs are preserved',
          subclauses == 3311)
    check('5213 active contexts and 94 completed contexts partition all 5307 occurrences',
          len(contexts['contexts']) == 5307 and len(active) == len(set(active)) == 5213
          and {pair(contexts['contexts'][i]) for i in set(range(5307)) - set(active)} == completed)
    for context in contexts['contexts']:
        literal = at(doc(contexts['documents'][context['document']]), context['json_pointer'])
        raw = json.dumps(literal, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
        need(len(raw) == context['canonical_bytes'] and sha256(raw).hexdigest() == context['canonical_sha256'],
             'Historical context points to changed canonical payload')
    check('All 5307 original context pointers resolve to their exact canonical source payloads', True)
    parentmap = {row['commitment_id']: row for row in parents}
    check('All 63 original parent questions have a fresh bounded argument',
          len(parents) == len(parentmap) == 63 and set(parentmap) == set(scope['carried_commitment_ids']))
    for original in scope['questions']:
        current = parentmap[original['commitment_id']]
        need(current['original_parent_question'] == original['question'] and
             current['original_completion_test'] == original['completion_test'], 'Parent question narrowed')
        need(current['all_binding_indices'] == [q['binding_index'] for q in questions
                                               if q['commitment_id'] == current['commitment_id']],
             'Parent argument drops a binding')
        need(len(current['receiver_local_argument']) > 200 and current['broader_parent_closed'] is False,
             'Missing parent argument or false closure')
    check('73 current candidate receiver sidecars resolve semantically',
          len(candidates) == 73 and [r['ordinal'] for r in candidates] == list(range(1, 74)))
    for candidate in candidates:
        need(resolve(candidate['current_receiver_ref'])['actual_receiver'] == candidate['actual_receiver'],
             'Candidate uses an obsolete receiver description')
        need(candidate['native_composable'] is False and candidate['automatic_promotions'] == 0,
             'Candidate authority boundary changed')
    # No execution or prepared public plan is claimed while root selection is absent.
    spec = importlib.util.spec_from_file_location('prepared_public_check', D / 'check_public_v1.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    commands = module.manual_commands((R / 'campaign-code/theory394/root/manual-input-v1.md').read_text())
    check('Current draft has exactly thirteen parseable literal recipes', len(commands) == 13)
    report = dict(schema='Theory394IndependentPublicationPhase1-v1', status='PASS-INPUT-CONSERVATION-ONLY',
                  implementation=pin(__file__), public_runner=pin(D / 'check_public_v1.py'),
                  question_file=qref, baseline_inputs=inherited, checks=checks,
                  counts=dict(parents=63, facets=556, operative_bindings=2290, completed_inputs=94,
                              contexts=5307, active_contexts=5213, completion_subclauses=3311,
                              candidate_records=73, literal_source_actions=46, inherited_supplements=17,
                              manual_recipes=len(commands)),
                  known_final_corrections_to_verify={
                      '4': 'Saturated integral reconstruction: Z/10 to Z/10 by9 isomorphism; withdraw Z/20/cokernel2.',
                      '22': 'Actual Rees double-cover base is elliptic; keep unrelated P1 log-CY factors distinct.',
                      '70': 'Two-sided conductance comparison requires 0<=epsilon<1.',
                      '71': 'PF state is nontracial; v1 trace assertion withdrawn, v2 actual density retained.',
                      '73': 'Original B/Bt commuting positive metric iff alpha=beta=0.'},
                  outstanding=['Root mathematical selection and donor qualifications are not frozen.',
                               'Final complete coverage, residual handoff and unopened395 remain to be inspected.',
                               'Actual current CLI execution must follow publication and activation.'],
                  current_aliases_tested=False, publication_review_complete=False,
                  final_local_binding_review_complete=False, root_adjudicated=False,
                  automatic_promotions=0, no_mathematical_proofs_replayed=True)
    raw = (json.dumps(report, sort_keys=True, indent=2) + '\n').encode()
    path = D / 'phase1-review-v1.json'
    need(not path.exists() or path.read_bytes() == raw, 'Immutable output differs')
    path.write_bytes(raw)
    print(json.dumps(dict(status=report['status'], receipt=pin(path), checks=len(checks))))


if __name__ == '__main__':
    main()

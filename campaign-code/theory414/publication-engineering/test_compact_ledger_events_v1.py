"""Changed serialization: exact historical corpus and adversarial equivalence."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import importlib.util
import json
from compact_ledger_events_v1 import compact_event, expand_event, validate_suffix, canonical

R = Path(__file__).resolve().parents[3]
P = 'campaign-code/theory413/root/ledger-append-proposal-v1.json'


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    proposal = json.loads((R / P).read_bytes())
    pref = pin(P)
    ledger = (R / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = ledger[:proposal['original_prefix']['bytes']]
    full = proposal['events']
    compact = [compact_event(e, i, pref) for i, e in enumerate(full)]
    receipt, suffix = validate_suffix(prefix, pref, compact, R)
    assert [expand_event(e, R) for e in compact] == full
    source = R / 'apoly/research_commitments.py'
    assert pin('apoly/research_commitments.py')['sha256'] == 'fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb'
    spec = importlib.util.spec_from_file_location('unchanged_commitment_checker', source)
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    before = [json.loads(line) for line in prefix.splitlines()]
    old_projection = checker.project(before + full)
    new_projection = checker.project(before + compact)
    fields = ['status', 'question', 'completion_test', 'revisit_after', 'lines',
              'dependencies', 'watch_lines', 'watch_inputs']
    assert old_projection.keys() == new_projection.keys()
    for cid in old_projection:
        for field in fields:
            assert old_projection[cid][field] == new_projection[cid][field]
    scope = json.loads((R / 'campaign-code/theory413/executed-scope-v1.json').read_bytes())
    assert checker.closure_check(before + full, scope) == checker.closure_check(before + compact, scope)
    checks = []

    def hostile(name, mutate=None, altered_prefix=None, altered_pin=None, reader=None):
        rows = deepcopy(compact)
        if mutate:
            mutate(rows)
        try:
            validate_suffix(prefix if altered_prefix is None else altered_prefix,
                            pref if altered_pin is None else altered_pin, rows, R, reader)
        except (ValueError, KeyError, IndexError, TypeError, FileNotFoundError):
            checks.append(dict(name=name, result='REJECTED'))
            return
        raise AssertionError('Accepted hostile: ' + name)

    hostile('drop_row_predicate', lambda rows: rows[1]['evidence'].pop(0))
    hostile('drop_full_proposal_predicate', lambda rows: rows[1]['evidence'].pop())
    hostile('different_parent', lambda rows: rows[1].update(commitment_id=rows[2]['commitment_id']))
    hostile('sequence_gap', lambda rows: rows[1].update(sequence=rows[1]['sequence'] + 1))
    hostile('reordered_attempts', lambda rows: rows.reverse())
    hostile('dropped_attempt', lambda rows: rows.pop())
    hostile('expanded_digest', lambda rows: rows[1]['exact_expanded_event'].update(expanded_sha256='0' * 64))
    hostile('next_action_occurrence', lambda rows: rows[1]['next_action'].update(json_pointer='/events/2/next_action'))
    hostile('watch_occurrence', lambda rows: rows[1]['revisit_triggers'].update(json_pointer='/events/2/revisit_triggers'))
    hostile('alter_completion', lambda rows: rows[1].update(original_completion_test='omitted'))
    hostile('unreviewed_closure', lambda rows: rows[1].update(outcome='closed', full_parent_closed=True))
    hostile('alter_prefix', altered_prefix=prefix + b'\n')
    hostile('proposal_digest', altered_pin={**pref, 'sha256': '0' * 64})
    hostile('proposal_size', altered_pin={**pref, 'bytes': pref['bytes'] + 1})
    hostile('escaping_path', altered_pin={**pref, 'path': '../poly_complex/' + P})
    evidence_path = full[1]['evidence'][0]['path']

    def changed_input(path):
        data = (R / path).read_bytes()
        return data + b' ' if path == evidence_path else data

    hostile('changed_coverage_file', reader=changed_input)
    # A newly pinned proposal with the wrong row is still rejected, even when
    # the compact event matches it exactly. This tests parent identity, not the
    # mere equality of encoder and decoder.
    bad = deepcopy(proposal)
    bad['events'][1]['evidence'][0]['json_pointer'] = full[2]['evidence'][0]['json_pointer']
    badraw = canonical(bad) + b'\n'
    badpin = dict(path=P, bytes=len(badraw), sha256=sha256(badraw).hexdigest())
    badrows = [compact_event(e, i, badpin) for i, e in enumerate(bad['events'])]
    try:
        validate_suffix(prefix, badpin, badrows, R,
                        lambda path: badraw if path == P else (R / path).read_bytes())
    except ValueError as exc:
        assert 'different parent' in str(exc)
        checks.append(dict(name='self_consistent_but_wrong_parent_coverage_row', result='REJECTED'))
    else:
        raise AssertionError('Accepted wrong row identity')
    print(json.dumps(dict(schema='Theory414CompactLedgerValidation-v1', status='PASS',
         input_proposal=pref, implementation=pin('campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py'),
         exact_actual_historical_suffix=receipt, expanded_events=len(full),
         original_scheduling_fields_equal=fields, original_coverage_only_closure_equal=True,
         unchanged_official_checker=pin('apoly/research_commitments.py'), hostile_controls=checks,
         guard='Historical corpus serialization test, not actual Theory414 closure; current append preview must be checked separately.',
         root_adjudicated=False, automatic_promotions=0, paper_execution_credit=0), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

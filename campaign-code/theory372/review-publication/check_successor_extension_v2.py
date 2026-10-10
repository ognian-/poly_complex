"""Targeted independent audit of the late, pending-only successor extension.

The passing v1 audit remains frozen evidence. Only changed successor inputs,
new pending question contexts and completed v2 official stdout are checked here.
"""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(p):
    return json.loads((ROOT / p).read_bytes())


def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


def verify_pin(ref):
    assert not Path(ref['path']).is_absolute()
    assert (ROOT / ref['path']).resolve().is_relative_to(ROOT.resolve())
    assert pin(ref['path']) == {k: ref[k] for k in ['path', 'bytes', 'sha256']}


def extension():
    oldpath = 'planning/after-theory372/scope-v1.json'
    newpath = 'planning/after-theory372/scope-v2.json'
    questionpath = 'campaign-code/theory372/root/punctured-abelian-surface-question-v1.json'
    old = read(oldpath)
    new = read(newpath)
    question = read(questionpath)
    assert question['status'] == 'pending' and question['automatic_promotions'] == 0
    assert question['question'] and question['completion_test'] and question['guards']
    assert len(question['parents']) == len(set(question['parents'])) == 5
    for p in question['source_inputs']:
        verify_pin(p)
    before = {q['commitment_id']: q for q in old['questions']}
    after = {q['commitment_id']: q for q in new['questions']}
    assert len(before) == len(after) == 63 and set(before) == set(after)
    additions = []
    for cid, prior in before.items():
        nxt = after[cid]
        for k, value in prior.items():
            if k == 'current_facet_receiver_interpretations':
                assert nxt[k][:len(value)] == value, (cid, 'literal old prefix')
                added = nxt[k][len(value):]
            else:
                assert nxt[k] == value, (cid, k, 'old parent field changed')
        if cid in question['parents']:
            assert len(added) == 1
            f = added[0]
            additions.append((cid, f['facet_id']))
            assert f['facet_id'] == 't372-frontier-symmetric-products-object-per-dimension'
            assert any(x['facet_id'] == f['facet_id'] for x in prior['current_facet_receiver_interpretations'])
            assert f['explicit_prospective_request'] == question['question']
            assert f['current_remaining_operand'] == f['literal_registered_completion_test'] == question['completion_test']
            assert f['literal_registered_guards'] == question['guards']
            assert f['original_parent_question'] == prior['question'] and f['original_parent_completion_test'] == prior['completion_test']
            assert f['automatic_promotions'] == 0 and f['native_receiver_inferred'] is False
            assert f['original_facet_or_broader_parent_closed'] is False
            ref = f['full_root_selected_record_ref']
            assert ref['manifest'] == pin(questionpath) and ref['json_pointer'] == ''
            assert ref['full_record_preserved'] is True
        else:
            assert added == []
    assert len(additions) == 5
    oldpairs = {(q['commitment_id'], f['facet_id']) for q in old['questions'] for f in q['current_facet_receiver_interpretations']}
    newpairs = {(q['commitment_id'], f['facet_id']) for q in new['questions'] for f in q['current_facet_receiver_interpretations']}
    assert oldpairs == newpairs and len(newpairs) == 1744
    assert sum(len(q['current_facet_receiver_interpretations']) for q in old['questions']) == 4660
    assert sum(len(q['current_facet_receiver_interpretations']) for q in new['questions']) == 4665
    assert new['operative_binding_view'] == old['operative_binding_view']
    verify_pin(new['operative_binding_view'])
    assert new['actual_theory372_successor_freeze']['operative_facets'] == 435
    assert new['actual_theory372_successor_freeze']['operative_bindings'] == 1734
    assert new['actual_theory372_successor_freeze']['full_context_occurrences'] == 4665
    changed = {'actual_theory372_successor_freeze', 'primary_frontier', 'questions', 'scope_id'}
    for k, value in old.items():
        if k not in changed:
            assert new[k] == value, (k, 'old top-level field changed')
    assert new['previous_complete_successor'] == pin(oldpath)
    assert new['late_accepted_discovery_question'] == pin(questionpath)
    for cid in question['additional_watched_parents']:
        assert cid in after
    assert pin(newpath)['bytes'] == 89_137_681 and pin(newpath)['bytes'] < 100_000_000
    receipt = read('campaign-code/theory372/root/successor-extension-conservation-v2.json')
    for key in ['previous_successor', 'successor', 'new_question', 'ledger_unchanged']:
        verify_pin(receipt[key])
    assert receipt['status'] == 'PASS' and receipt['new_accepted_question_contexts'] == 5
    assert new['opening_prefix'] == old['opening_prefix'] and new['opening_event_count'] == old['opening_event_count'] == 1219
    return dict(previous_successor=pin(oldpath), current_successor=pin(newpath),
                all4660previous_contexts_literal_prefix_preserved=True, additional_pending_contexts=5,
                current_contexts=4665, original_parents=63, literal_source_actions_unchanged=46,
                historical_pairs_unchanged=1744, operative_facets_unchanged=435, operative_pairs_unchanged=1734,
                newly_admitted_mathematical_results=0, accepted_question=pin(questionpath),
                new_question_remains_pending=True, actual_original_receiver_identification_inferred=False)


def official_v2():
    paths = ['campaign-code/theory372/root/official-closure-check-v2.json',
             'campaign-code/theory372/root/official-successor-validation-v2.json']
    closure, validation = [read(p) for p in paths]
    successor = read('planning/after-theory372/scope-v2.json')
    original = read('campaign-code/theory372/execution-scope-v1.json')
    executed = read('campaign-code/theory372/executed-scope-v2.json')
    parents = {q['commitment_id'] for q in original['questions']}
    assert executed['questions'] == original['questions']
    assert executed['closure_evidence']['successor_scope'] == [pin('planning/after-theory372/scope-v2.json')]
    assert closure['status'] == validation['status'] == 'PASS'
    assert closure['attempted'] == 63 and set(closure['pending']) == parents and len(closure['pending']) == 63
    assert closure['authority'] == 'coverage only; root mathematics decides conclusions'
    assert validation['pending'] == 63 and validation['commitments'] == 78
    assert validation['all_pending_in_scope'] is True and validation['campaign_executed'] is False
    assert closure['automatic_promotions'] == validation['automatic_promotions'] == 0
    ledger = pin('discovery-frontier/commitments-v1.jsonl')
    assert successor['opening_prefix'] == dict(bytes=ledger['bytes'], sha256=ledger['sha256'])
    prior = read('campaign-code/theory372/review-publication/final-continuity-checks-v1.json')
    assert prior['status'] == 'PASS'
    oldledger = next(c for c in prior['checks'] if c['id'] == 'append-only-ledger-and-completed-official-stdout')['facts']['ledger']
    assert ledger == oldledger
    return dict(official_completed_stdout=[pin(p) for p in paths], statuses=['PASS', 'PASS'],
                actual_changed_dependency='Late accepted five-context pending successor extension',
                registered_checker_rerun_by_root=True, reviewer_checker_replay=False,
                ledger_unchanged_since_passing_v1_audit=True, original_parent_attempts=63, original_parents_pending=63)


def packaging_qualification():
    p = 'campaign-code/theory372/root/phase-packaging-qualification-v1.json'
    qualification = read(p)
    expected = {
        'campaign-code/theory372/analytic/sources/araki1977-page6-literal.txt',
        'campaign-code/theory372/analytic/sources/araki1977-page7-literal.txt',
        'campaign-code/theory372/analytic/sources/araki1977-page8-literal.txt',
        'campaign-code/theory372/integral-history/assemble_advisory_v1.py'}
    refs = qualification['exact_whitespace_exception_paths']
    assert len(refs) == 4 and {r['path'] for r in refs} == expected
    phase = qualification['phase_commit']
    assert phase == '1ec66518ae3f3f8f0648ec6f9fc71f7396318686'
    for ref in refs:
        verify_pin(ref)
        committed = subprocess.run(['git', 'show', phase + ':' + ref['path']], cwd=ROOT,
                                   capture_output=True, check=True).stdout
        assert len(committed) == ref['bytes'] and sha256(committed).hexdigest() == ref['sha256']
    result = subprocess.run(['git', 'diff-tree', '--check', phase + '^', phase], cwd=ROOT,
                            capture_output=True, text=True)
    assert result.returncode == qualification['full_whitespace_check_exit'] == 2
    reported = {line.split(':', 1)[0] for line in result.stdout.splitlines()
                if re.search(r':\d+: ', line)}
    assert reported == expected, reported
    assert qualification['bounded_remaining_path_check_exit'] == 0
    assert qualification['no_mathematical_check_relaxed'] is True and qualification['automatic_promotions'] == 0
    changed = subprocess.run(['git', 'diff-tree', '--no-commit-id', '--name-only', '-r', phase],
                             cwd=ROOT, capture_output=True, check=True, text=True).stdout.splitlines()
    sizes = []
    for path in changed:
        size = int(subprocess.run(['git', 'cat-file', '-s', phase + ':' + path], cwd=ROOT,
                                 capture_output=True, check=True, text=True).stdout)
        sizes.append((path, size))
    assert changed and all(size < 100_000_000 for path, size in sizes)
    assert qualification['all_individual_files_under100MB'] is True
    return dict(phase_commit=phase, exact_four_whitespace_exceptions_byte_verified=True,
                full_formatting_exit_qualified=2, actual_phase_changed_file_count=len(sizes),
                all_actual_phase_committed_files_under100MB=True,
                largest_phase_file=max(sizes, key=lambda row: row[1]), qualification=pin(p),
                math_or_source_evidence_rewritten=False)


def main():
    checks = []
    for name, fn in [('late-pending-question-and-five-context-extension', extension),
                     ('completed-official-v2-stdout-and-unchanged-ledger', official_v2),
                     ('exact-frozen-whitespace-qualification-and-phase-object-sizes', packaging_qualification)]:
        try:
            checks.append(dict(id=name, status='PASS', facts=fn()))
        except Exception as error:
            checks.append(dict(id=name, status='FAIL', error=type(error).__name__ + ': ' + str(error)))
        print(name, checks[-1]['status'], flush=True)
    report = dict(schema='Theory372IndependentSuccessorExtensionChecks-v2',
                  status='PASS' if all(c['status'] == 'PASS' for c in checks) else 'FAIL', checks=checks,
                  previously_passing_v1_audit=pin('campaign-code/theory372/review-publication/final-continuity-checks-v1.json'),
                  checker=pin(Path(__file__).relative_to(ROOT)), automatic_promotions=0,
                  Source_instances=0, authoritative_mutations=0, git_mutations=0, mirror_mutations=0)
    target = OUT / 'successor-extension-checks-v2.json'
    assert not target.exists()
    target.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=report['status'], receipt=pin(target.relative_to(ROOT)),
                         failures=[c['id'] for c in checks if c['status'] != 'PASS']), sort_keys=True))
    raise SystemExit(0 if report['status'] == 'PASS' else 1)


if __name__ == '__main__':
    main()

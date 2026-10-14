"""Validate the advisory packet and actual read-only view behavior."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import tempfile
import importlib.util

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BACKEND = ROOT / 'campaign-code/theory410/review-publication/reviewed_frontier_qualified_before_v1.py'
spec = importlib.util.spec_from_file_location('tv_history_frozen_backend', BACKEND)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
QualifiedReviewedFrontier = module.QualifiedReviewedFrontier
canonical = module.canonical
checked_read = module.checked_read


def digest(value):
    return sha256(canonical(value)).hexdigest()


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads(path.read_text())


def main():
    proposal_path = HERE / 'historical-TV-qualification-proposal-v1.json'
    proposal = read(proposal_path)
    old = json.loads(checked_read(ROOT, proposal['prior_qualifications']))
    dispositions = json.loads(checked_read(ROOT, proposal['dispositions']))
    candidates = json.loads(checked_read(ROOT, proposal['frozen_candidate_packet']))['rows']
    checks = []

    def require(name, condition):
        assert condition, name
        checks.append(name)

    require('all 26 prior qualification rows retain their exact canonical hashes',
            {q['record_id']: digest(q) for q in old['qualifications']} == proposal['prior_qualification_hashes'])
    require('complete 44-candidate one-to-one disposition coverage',
            len(dispositions['dispositions']) == 44 and
            [d['record_id'] for d in dispositions['dispositions']] == [r['id'] for r in candidates])
    require('32 receiver-distinct candidates remain unchanged',
            sum(d['disposition'] == 'unchanged' for d in dispositions['dispositions']) == 32)
    rows = proposal['qualifications']
    require('12 exact new addresses and 38 prospective distinct IDs',
            len(rows) == 12 and
            {q['record_id'] for q in rows} == {r['id'] for r in candidates[32:]} and
            len({q['record_id'] for q in rows} | set(proposal['prior_qualification_hashes'])) == 38)
    require('all 6 inherited t407 generic-TV residuals explicitly disclosed',
            len(proposal['inherited_stale_TV_residuals_outside_frozen_packet']) == 6)
    require('advisory authority only',
            proposal['root_adjudicated'] is False and proposal['adjudicated_by'] is None and
            proposal['automatic_promotions'] == 0 and proposal['native_execution'] is False and
            proposal['new_proof_credit'] == 0)
    for evidence in proposal['source_and_independent_review']:
        checked_read(ROOT, evidence)
    checks.append('all exact primary, frozen-copy, independent-review, root-integration and current-recovery pins verified')
    proof = proposal['source_and_independent_review'][:2]
    require('source and historically frozen reviewed proof agree byte-for-byte',
            checked_read(ROOT, proof[0]) == checked_read(ROOT, proof[1]))

    frozen = {}
    for d in dispositions['dispositions']:
        ref = d['historical_record_manifest']
        path = ref['path']
        if path not in frozen:
            frozen[path] = {r['id']: r for r in json.loads(checked_read(ROOT, ref))['records']}
        require('exact immutable candidate record: ' + d['record_id'],
                digest(frozen[path][d['record_id']]) == d['historical_record_sha256'])

    view = QualifiedReviewedFrontier.__new__(QualifiedReviewedFrontier)
    view._qualifications = {q['record_id']: q for q in rows}
    for q in rows:
        row = frozen[q['historical_record_manifest']['path']][q['record_id']]
        historical = canonical(row)
        require('literal historical snapshot: ' + q['record_id'],
                q['historical_statement'] == row['statement'] and
                q['historical_guards'] == row['guards'] and
                q['historical_remaining_operand'] == row['remaining_operand'] and
                q['historical_next_exact_test'] == row['next_exact_test'])
        replacement = q['literal_residual_replacement']
        old_text, new_text = replacement['old'], replacement['new']
        require('only the exact TV residual clause is replaced: ' + q['record_id'],
                q['retained_residual'].startswith(row['remaining_operand'].replace(old_text, new_text)) and
                q['current_guards'][:len(row['guards'])] ==
                [g.replace(old_text, new_text) for g in row['guards']] and
                q['current_statement'].startswith(row['statement'] + ' '))
        require('same GEM, all-a selection, effectivity and no-transfer guards: ' + q['record_id'],
                all(word in canonical(q['current_guards']).decode() for word in [
                    '0<p<1/2', 'every a>0', 'No p<a', 'ell_n<=A_n<=A',
                    'finite independent Gamma', 'finite digital output',
                    'finite Poisson', 'predual norm-continuity', 'No W1',
                    'density/score/Mellin', 'general(k,r)']))
        require('row cannot claim root authority or completion: ' + q['record_id'],
                q['root_adjudicated'] is False and q['adjudicated_by'] is None and
                q['automatic_promotions'] == 0 and q['native_execution'] is False and
                q['new_proof_credit'] == 0 and 'current_local_status' not in q and
                'completed_local_bindings' not in q)
        current = view.current_view(row)
        require('actual current-view residual and statement projection: ' + q['record_id'],
                current['statement'] == q['current_statement'] and
                current['guards'] == q['current_guards'] and
                current['remaining_operand'] == q['retained_residual'] and
                current['historical_statement'] == row['statement'] and
                current['historical_guards'] == row['guards'] and
                current['historical_remaining_operand'] == row['remaining_operand'] and
                current['next_exact_test'] == row['next_exact_test'] and
                canonical(row) == historical)
        require('all status and mathematical authority fields preserved: ' + q['record_id'],
                all(current.get(k) == row.get(k) for k in [
                    'status', 'record_kind', 'original_completion_tests_pending',
                    'full_parent_closed', 'semantic_executable', 'native_ports']))

    for d in dispositions['dispositions'][:32]:
        row = frozen[d['historical_record_manifest']['path']][d['record_id']]
        require('unchanged receiver projects byte-identically: ' + d['record_id'],
                canonical(view.current_view(row)) == canonical(row))

    # Exercise the real root-admission rejection without a synthetic admission.
    with tempfile.TemporaryDirectory(prefix='advisory-rejection-', dir=HERE) as directory:
        tmp = Path(directory)
        manifest = tmp / 'manifest.json'
        qdoc = tmp / 'qualifications.json'
        manifest.write_bytes(canonical(dict(schema='ReviewedFrontierManifest-v1',
                                           automatic_promotions=0, libraries=[])))
        qdoc.write_bytes(canonical(dict(schema='ReviewedRecordReceiverQualifications-v1',
                                      automatic_promotions=0, root_adjudicated=False,
                                      adjudicated_by=None, qualifications=rows)))
        configuration = dict(reviewed_frontier=dict(
            automatic_promotions=0, native_execution=False,
            entrypoint='apoly/reviewed_frontier_qualified.py', manifest=pin(manifest),
            current_receiver_qualifications=pin(qdoc),
            required_qualification_record_ids=[q['record_id'] for q in rows]))
        rejected = False
        try:
            QualifiedReviewedFrontier(configuration, root=ROOT)
        except ValueError as exc:
            rejected = str(exc) == 'Current record qualifications require root admission'
        require('actual backend rejects the unadjudicated advisory as current authority', rejected)
        bad_pin = dict(pin(manifest), sha256='0' * 64)
        rejected = False
        try:
            checked_read(ROOT, bad_pin)
        except ValueError as exc:
            rejected = str(exc).startswith('Changed reviewed evidence:')
        require('actual backend rejects changed exact evidence pins', rejected)

    output = dict(
        schema='Theory410HistoricalTVQualificationValidation-v1',
        status='PASS-ADVISORY-WITH-EXPLICIT-PUBLICATION-LIMITATIONS',
        proposal=pin(proposal_path), validator=pin(Path(__file__)),
        backend_tested=pin(BACKEND),
        initial_failed_invocation='Plain Python package import required unavailable sympy; resolved by loading the exact frozen standalone backend, avoiding unrelated apoly package imports.',
        checks=checks, passed_checks=len(checks), failed_checks=0,
        limitations=[
            'Existing six t407 qualification residuals remain unchanged and require separate precedence/revision.',
            'At this frozen backend, current_next_exact_test is present only inside the qualification; old top-level next_exact_test remains until root adds a read-only projection.'
        ],
        native_execution=False, root_adjudicated=False, automatic_promotions=0,
        mathematical_authority='Semantic audit and exact schema/pin/projection checks; recovered written theorem retains Theory365 authority.')
    target = HERE / 'validation-v1.json'
    raw = (json.dumps(output, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    if target.exists():
        assert target.read_bytes() == raw, 'Append-only validation output changed'
    else:
        target.write_bytes(raw)
    print(f'{len(checks)} checks passed; 12 proposed, 32 unchanged, 26 prior preserved; 2 explicit publication limitations.')


if __name__ == '__main__':
    main()

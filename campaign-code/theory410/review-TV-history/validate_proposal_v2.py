"""Validate all proposed fields with the explicit-next-test backend projection."""
from pathlib import Path
from hashlib import sha256
import json
import importlib.util
import tempfile

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BACKEND = ROOT / 'apoly/reviewed_frontier_qualified.py'
spec = importlib.util.spec_from_file_location('tv_history_current_backend', BACKEND)
backend = importlib.util.module_from_spec(spec)
spec.loader.exec_module(backend)


def read(path):
    return json.loads(path.read_text())


def digest(value):
    return sha256(backend.canonical(value)).hexdigest()


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def main():
    proposal_path = HERE / 'historical-TV-qualification-adoption-proposal-v2.json'
    proposal = read(proposal_path)
    prior = json.loads(backend.checked_read(ROOT, proposal['prior_qualifications']))
    prior_by_id = {q['record_id']: q for q in prior['qualifications']}
    proposed = {q['record_id']: q for q in proposal['qualifications']}
    replacements = set(proposal['replacement_record_ids'])
    additions = set(proposal['new_record_ids'])
    checks = []

    def require(name, condition):
        assert condition, name
        checks.append(name)

    require('exact 6 replacements plus 12 disjoint new IDs',
            len(replacements) == 6 and len(additions) == 12 and not replacements & additions and
            set(proposed) == replacements | additions and
            replacements <= set(prior_by_id) and not additions & set(prior_by_id))
    require('all 26 historical qualification rows remain exact',
            {ident: digest(q) for ident, q in prior_by_id.items()} == proposal['prior_qualification_hashes'])
    cumulative = {**prior_by_id, **proposed}
    require('cumulative adoption has 38 unique IDs and 20 unchanged prior rows',
            len(cumulative) == 38 and len(set(prior_by_id) - replacements) == 20 and
            all(digest(cumulative[k]) == digest(prior_by_id[k])
                for k in set(prior_by_id) - replacements))
    require('new rows remain advisory and never claim completion',
            all(q['root_adjudicated'] is False and q['adjudicated_by'] is None and
                q['automatic_promotions'] == 0 and q['native_execution'] is False and
                q['new_proof_credit'] == 0 and 'current_local_status' not in q and
                'completed_local_bindings' not in q for q in proposed.values()))
    for p in proposal['source_and_independent_review']:
        backend.checked_read(ROOT, p)
    checks.append('all source and independent-review evidence pins verified')
    amendment_path = ROOT / 'campaign-code/theory410/review-publication/qualified-next-test-amendment-v1.json'
    require('amended backend exact reviewed version',
            pin(BACKEND)['sha256'] == '71514926533cfa0f3d0855a5b59b7ea856568a44c16d802542d150aab3353f4a')

    view = backend.QualifiedReviewedFrontier.__new__(backend.QualifiedReviewedFrontier)
    view._qualifications = cumulative
    previous_view = backend.QualifiedReviewedFrontier.__new__(backend.QualifiedReviewedFrontier)
    previous_view._qualifications = prior_by_id
    manifest_cache = {}

    def historical(q):
        ref = q['historical_record_manifest']
        if ref['path'] not in manifest_cache:
            manifest_cache[ref['path']] = {r['id']: r for r in json.loads(backend.checked_read(ROOT, ref))['records']}
        return manifest_cache[ref['path']][q['record_id']]

    for ident, q in proposed.items():
        row = historical(q)
        frozen_row = backend.canonical(row)
        require('exact historical record pin: ' + ident, digest(row) == q['historical_record_sha256'])
        require('literal historical statement/guards retained: ' + ident,
                row['statement'] == q['historical_statement'] and row['guards'] == q['historical_guards'])
        if ident in replacements:
            old = prior_by_id[ident]
            require('versioned immediate-prior qualification association: ' + ident,
                    q['previous_qualification_sha256'] == digest(old) and
                    q['previous_qualification_ref']['qualification_sha256'] == digest(old) and
                    q['previous_qualification_ref']['manifest'] == proposal['prior_qualifications'])
            require('all prior result and guard clauses remain prefixes: ' + ident,
                    q['current_statement'].startswith(old['current_statement'] + ' ') and
                    q['current_guards'][:len(old['current_guards'])] == old['current_guards'] and
                    q['qualification_precedence'].startswith(old['qualification_precedence'] + ' ') and
                    q['previous_retained_residual'] == old['retained_residual'])
            base_residual = old['retained_residual']
        else:
            require('all original result clauses remain prefix: ' + ident,
                    q['current_statement'].startswith(row['statement'] + ' '))
            base_residual = row['remaining_operand']
        replacement = q['literal_residual_replacement']
        require('only scoped generic-TV residual phrase replaced: ' + ident,
                base_residual.count(replacement['old']) == 1 and
                q['retained_residual'].startswith(base_residual.replace(replacement['old'], replacement['new'])))
        for evidence in q['evidence']:
            backend.checked_read(ROOT, evidence)
        current = view.current_view(row)
        require('actual next-test projection with literal provenance: ' + ident,
                current['next_exact_test'] == q['current_next_exact_test'] and
                current['historical_next_exact_test'] == row.get('next_exact_test') and
                current['remaining_operand'] == q['retained_residual'] and
                current['statement'] == q['current_statement'] and
                current['guards'] == q['current_guards'] and
                current['historical_statement'] == row['statement'] and
                current['historical_guards'] == row['guards'] and
                current['historical_remaining_operand'] == row.get('remaining_operand'))
        require('no mutation or status/authority/completion promotion: ' + ident,
                backend.canonical(row) == frozen_row and
                all(current.get(k) == row.get(k) for k in [
                    'status','record_kind','original_completion_tests_pending',
                    'full_parent_closed','semantic_executable','native_ports']))

    for ident in sorted(set(prior_by_id) - replacements):
        q = prior_by_id[ident]
        row = historical(q)
        require('unaffected prior current projection exact: ' + ident,
                backend.canonical(view.current_view(row)) == backend.canonical(previous_view.current_view(row)))

    dispositions = json.loads(backend.checked_read(ROOT, proposal['frozen_44_dispositions']))
    for d in dispositions['dispositions'][:32]:
        row = historical(dict(record_id=d['record_id'], historical_record_manifest=d['historical_record_manifest']))
        require('receiver-distinct TV guard remains unqualified: ' + d['record_id'],
                d['record_id'] not in cumulative and
                backend.canonical(view.current_view(row)) == backend.canonical(row))
    with tempfile.TemporaryDirectory(prefix='v2-authority-rejection-', dir=HERE) as directory:
        tmp = Path(directory)
        manifest = tmp / 'manifest.json'
        qfile = tmp / 'qualifications.json'
        manifest.write_bytes(backend.canonical(dict(schema='ReviewedFrontierManifest-v1',
                                                   automatic_promotions=0, libraries=[])))
        qfile.write_bytes(backend.canonical(dict(schema='ReviewedRecordReceiverQualifications-v1',
                                                root_adjudicated=False, adjudicated_by=None,
                                                automatic_promotions=0, qualifications=list(proposed.values()))))
        config = dict(reviewed_frontier=dict(
            entrypoint='apoly/reviewed_frontier_qualified.py', automatic_promotions=0,
            native_execution=False, manifest=pin(manifest),
            current_receiver_qualifications=pin(qfile), required_qualification_record_ids=list(proposed)))
        rejected = False
        try:
            backend.QualifiedReviewedFrontier(config, root=ROOT)
        except ValueError as exc:
            rejected = str(exc) == 'Current record qualifications require root admission'
        require('amended backend rejects unadjudicated v2 as current authority', rejected)

    result = dict(
        schema='Theory410HistoricalTVQualificationIntegrationValidation-v2',
        status='PASS-ADVISORY', proposal=pin(proposal_path), validator=pin(Path(__file__)),
        backend_tested=pin(BACKEND), backend_independent_review=pin(amendment_path),
        prior_validation=pin(HERE / 'validation-v1.json'),
        passed_checks=len(checks), failed_checks=0, checks=checks,
        counts=dict(frozen_candidates=44, unchanged_candidates=32,
                    revised_prior=6, new_ids=12, unchanged_prior_current=20,
                    cumulative_unique_ids=38),
        root_adjudicated=False, automatic_promotions=0, native_execution=False,
        remaining_action='Root receiver-local adjudication and publication only; no current authority file is changed by this advisory validation.')
    output = HERE / 'validation-v2.json'
    raw = (json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    if output.exists():
        assert output.read_bytes() == raw, 'Append-only validation output changed'
    else:
        output.write_bytes(raw)
    print(f'{len(checks)} checks passed; 6 replacements + 12 additions; 38 unique prospective current IDs.')


if __name__ == '__main__':
    main()

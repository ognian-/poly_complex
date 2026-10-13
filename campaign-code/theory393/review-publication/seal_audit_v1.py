"""Seal fresh advisory publication checks after validating their raw CLI receipts."""
from pathlib import Path
from hashlib import sha256
import gzip
import json

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
PUBLIC = R / 'campaign-code/theory393/root/public-validation'
PINS = {}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    need(path.resolve().is_relative_to(R) and not path.is_symlink(), 'Repository-contained evidence required')
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads(Path(path).read_bytes())


def freeze(name, value):
    path = D / name
    data = (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()
    need(len(data) < 100_000_000, 'Artifact bound')
    need(not path.exists() or path.read_bytes() == data, 'Frozen output differs: ' + name)
    if not path.exists():
        path.write_bytes(data)
    return pin(path)


def checkpins(value):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= value.keys():
            if value['path'] not in PINS:
                PINS[value['path']] = pin(value['path'])
            actual = PINS[value['path']]
            need(actual['bytes'] == value['bytes'] and actual['sha256'] == value['sha256'], 'Changed reviewed evidence: ' + value['path'])
        for child in value.values():
            checkpins(child)
    elif isinstance(value, list):
        for child in value:
            checkpins(child)


def main():
    public = read(PUBLIC / 'review-v1.json')
    local = read(D / 'local-binding-review-v1.json')
    selection = read(D / 'selection-qualification-audit-v1.json')
    contract = read(R / 'campaign-code/theory393/root/publication-contract-v1.json')
    need(public['status'] == local['status'] == 'PASS', 'Both actual validation gates must pass')
    need(selection['status'] == 'PASS-STATIC-QUALIFICATION-AUDIT', 'Qualification audit required')
    for value in [public, local, selection]:
        need(value['automatic_promotions'] == 0, 'Promotion boundary')
        checkpins(value)
    need(len(public['checked_invocations']) == 3 * contract['new_checked_services'] and all(r['passed'] for r in public['checked_invocations']), 'All new-service controls required')
    need(len(public['native_invocations']) == 4 and {r['case_class'] for r in public['native_invocations']} == {'positive', 'changed', 'partial', 'hostile'}, 'Native control coverage')
    need(public['literal_fenced_commands'] == len(public['manual_commands']), 'All literal manual commands required')
    need(local['new_whole_binding_closures'] == local['broad_parent_closures'] == 0 and local['total_completed_inputs'] == 94 and local['pending_bindings'] == 2290, 'Binding conservation')
    calls = public['checked_invocations'] + public['native_invocations'] + public['policy_rejections'] + public['manual_commands'] + public['retrieval_invocations'] + [public['current_info'], public['service_discovery'], public['authorized_policy_view']['setup'], public['authorized_policy_view']['info']]
    for call in calls:
        raw = json.loads(gzip.decompress((R / call['output']['path']).read_bytes()))
        need(raw['returncode'] == call['returncode'] == call['expected_returncode'], 'Raw CLI exit changed')
        need(raw['command'] == call.get('actual_argv', call['command']), 'Raw command differs')
        need(isinstance(raw['stdout'], str) and isinstance(raw['stderr'], str), 'Full CLI streams absent')
    counts = dict(exact_retrievals=len(public['retrieval_invocations']), services=len(public['checked_invocations']), native=len(public['native_invocations']), policy_rejections=len(public['policy_rejections']), authorized_view_calls=2, literal_manual_commands=len(public['manual_commands']), total_reviewed_cli_receipts=len(calls), total_preserved_actual_cli_calls=len(list(PUBLIC.glob('*-output-v1.json.gz'))))
    summary = dict(schema='Theory393IndependentPublicationAuditSummary-v1', status='PASS-ADVISORY',
                   root_adjudicated=False, automatic_promotions=0,
                   scope='Actual installed current public backend, independent publication qualifications and complete binding conservation; no mathematical promotion.',
                   static_qualifications=pin(D / 'selection-qualification-audit-v1.json'), local_binding_review=pin(D / 'local-binding-review-v1.json'), actual_public_review=pin(PUBLIC / 'review-v1.json'),
                   reviewed_library=public['reviewed_library'], checked_services=public['checked_services_discovered'], public_invocations=counts,
                   current_selection_records=contract['record_count'], fresh_mathematical_review_partition=selection['review_partition'], published_coordinates=public['published_coordinate_count'], published_works=public['published_work_count'],
                   binding_counts=local['counts'], local_checks=len(local['checks']), local_hostile_controls=len(local['hostile_controls']),
                   no_authoritative_records_mutated=True, new_whole_binding_closures=0, broad_parent_closures=0, goal_scope_achieved=False, enclosing_goal_still_active=True,
                   implementation=pin(__file__), unexecuted_intermediate_script=pin(D / 'complete_public_v2.py'), limitations=['Public retrieval validates current receiver descriptions, statements and guards without reproving mathematics.', 'Exact89 retrieval calls ran on activatedv1 and remain applicable under exact semantic config equality; service/native/manual/view calls were repeated on root-admittedv2.', 'The failed legacy wrapper invocation is retained as an actual routing refusal; only the new pinned wrapper supplies the current authorized-view success.', 'Root remains responsible for commitment closure, authoritative adoption, commits, and the enclosing goal.'])
    summaryref = freeze('audit-summary-v1.json', summary)
    paths = [p for base in [D, PUBLIC] for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name not in ['seal-v1.json', 'manifest-v1.json']]
    refs = [pin(path) for path in sorted(paths)]
    need(all(r['bytes'] < 100_000_000 for r in refs), 'Individual artifact bound')
    manifest = freeze('manifest-v1.json', dict(schema='Theory393IndependentPublicationAuditManifest-v1', files=refs, summary=summaryref, automatic_promotions=0, root_adjudicated=False))
    result = freeze('seal-v1.json', dict(schema='Theory393IndependentPublicationAuditSeal-v1', status='PASS-ADVISORY', summary=summaryref, manifest=manifest, files=refs, automatic_promotions=0, root_adjudicated=False, goal_scope_achieved=False, no_atlas_configuration_ledger_or_goal_mutation=True))
    print(json.dumps(dict(status='PASS-ADVISORY', seal=result, files=len(refs), public_invocations=counts)))


if __name__ == '__main__':
    main()

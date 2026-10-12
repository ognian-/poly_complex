"""Seal completed advisory validation only after actual public calls succeed."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
PUBLIC = R / 'campaign-code/theory392/root/public-validation'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    need(path.resolve().is_relative_to(R), 'Repository-contained evidence required')
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads(Path(path).read_bytes())


def freeze(name, value):
    path = D / name
    data = (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()
    need(len(data) < 100_000_000, 'Artifact bound')
    if path.exists():
        need(path.read_bytes() == data, 'Frozen output differs: ' + name)
    else:
        with path.open('xb') as handle:
            handle.write(data)
    return pin(path)


def checkpins(value):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= value.keys():
            need(pin(value['path']) == {k: value[k] for k in ['path', 'bytes', 'sha256']}, 'Changed reviewed evidence: ' + value['path'])
        for child in value.values():
            checkpins(child)
    elif isinstance(value, list):
        for child in value:
            checkpins(child)


def main():
    public = read(PUBLIC / 'review-v1.json')
    local = read(D / 'local-binding-review-v1.json')
    selection = read(D / 'selection-qualification-audit-v1.json')
    need(public['status'] == local['status'] == 'PASS', 'Both actual validation gates must pass before sealing')
    need(selection['status'] == 'PASS-STATIC-QUALIFICATION-AUDIT', 'Static qualification audit required')
    for value in [public, local, selection]:
        need(value['automatic_promotions'] == 0, 'Promotion boundary')
        checkpins(value)
    need(len(public['checked_invocations']) == 12 and all(r['passed'] for r in public['checked_invocations']), 'All service controls required')
    need(len(public['native_invocations']) == 4 and {r['case_class'] for r in public['native_invocations']} == {'positive', 'changed', 'partial', 'hostile'}, 'Native control coverage')
    need(public['literal_fenced_commands'] == 13 and len(public['manual_commands']) == 13, 'All manual commands required')
    need(local['new_whole_binding_closures'] == local['broad_parent_closures'] == 0 and local['total_completed_inputs'] == 94 and local['pending_bindings'] == 2290, 'Binding conservation')
    summary = dict(schema='Theory392IndependentPublicationAuditSummary-v1', status='PASS-ADVISORY',
                   root_adjudicated=False, automatic_promotions=0,
                   scope='Actual installed public backend, publication qualifications and complete binding conservation; no mathematical promotion.',
                   static_qualifications=pin(D / 'selection-qualification-audit-v1.json'),
                   local_binding_review=pin(D / 'local-binding-review-v1.json'),
                   actual_public_review=pin(PUBLIC / 'review-v1.json'),
                   reviewed_library=public['reviewed_library'], checked_services=public['checked_services_discovered'],
                   public_invocations=dict(exact_retrievals=len(public['retrieval_invocations']), services=12, native=4,
                                           policy_rejections=len(public['policy_rejections']), literal_manual_commands=13),
                   current_selection_records=71, fresh_mathematical_review_partition=[45, 26],
                   binding_counts=local['counts'], local_checks=len(local['checks']),
                   local_hostile_controls=len(local['hostile_controls']),
                   preserved_qualification_ordinals=[4, 5, 23, 27, 39, 71],
                   independent_script_review=dict(agent='/root/t392_publication_audit/public_script_review',
                       mode='Read-only static and current-data review, no public execution or file writes.',
                       finding='Capitalization-sensitive Aspherical assertion corrected before local audit execution.',
                       additional_checks='All2290 coverage rows,15361 donor comparisons,71 successor tests,70 inherited consumer references, source obligations and13 literal command argument shapes reviewed.',
                       remaining_current_schema_failures_reported=0),
                   no_authoritative_records_mutated=True, new_whole_binding_closures=0, broad_parent_closures=0,
                   goal_scope_achieved=False, enclosing_goal_still_active=True,
                   implementation=pin(__file__),
                   limitations=['Retrieval tests exact admitted statements and guards without reproving receiver mathematics.',
                                'Inherited native execution checks routing and budget/guard behavior; unchanged Source proofs were not replayed.',
                                'Root remains responsible for campaign closure, complete successor, ledger checks and the enclosing five-campaign goal.'])
    summary_ref = freeze('audit-summary-v1.json', summary)
    paths = [p for base in [D, PUBLIC] for p in base.rglob('*')
             if p.is_file() and '__pycache__' not in p.parts and p.name != 'seal-v1.json']
    refs = [pin(path) for path in sorted(paths)]
    need(all(r['bytes'] < 100_000_000 for r in refs), 'Individual artifact bound')
    result = freeze('seal-v1.json', dict(schema='Theory392IndependentPublicationAuditSeal-v1',
                    status='PASS-ADVISORY', summary=summary_ref, files=refs,
                    automatic_promotions=0, root_adjudicated=False, goal_scope_achieved=False,
                    no_atlas_configuration_ledger_or_goal_mutation=True))
    print(json.dumps(dict(status='PASS-ADVISORY', seal=result, files=len(refs), public_invocations=summary['public_invocations'])))


if __name__ == '__main__':
    main()

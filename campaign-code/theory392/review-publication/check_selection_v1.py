"""Publication-boundary audit of already adjudicated mathematical text.

This verifies explicit qualifications and review coverage, not the underlying
theorems, and does not activate or admit any records.
"""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((R / path).read_bytes())


def checked(ref):
    need(pin(ref['path']) == {k: ref[k] for k in ['path', 'bytes', 'sha256']}, 'Changed evidence: ' + ref['path'])


def main():
    selected_path = 'campaign-code/theory392/root/selected-records-input-v1.json'
    selected = read(selected_path)
    rows = selected['records']
    need(len(rows) == 71 and [r['ordinal'] for r in rows] == list(range(1, 72)), 'All 71 ordered clauses required')
    need(len({r['id'] for r in rows}) == 71, 'Duplicate record ID')
    analytic_path = 'campaign-code/theory392/review-analytic-integral/advisory-review-v1.json'
    geometry_path = 'campaign-code/theory392/review-geometry-root/per-test-review-v1.json'
    a, g = read(analytic_path), read(geometry_path)
    ao, go = [r['ordinal'] for r in a['rows']], [r['ordinal'] for r in g['records']]
    need(len(ao) == 45 and len(go) == 26 and not set(ao) & set(go) and sorted(ao + go) == list(range(1, 72)), 'Fresh review partition incomplete')
    need(a['unresolved_fatal_defects_in_current_scoped_results'] == [] and all(not r['blocking_fault'] for r in g['records']), 'Unresolved review fault')
    identity_path = 'campaign-code/theory392/review-geometry-root/identity-addendum-v1.json'
    identity = read(identity_path)
    need(identity['ordinal'] == 71 and identity['canonical_producer_id'] == rows[70]['id'], 'Test71 identity mismatch')
    checked(identity['producer'])
    checked(identity['sealed_review'])
    for row in rows:
        need(row['automatic_promotions'] == 0 and row['root_adjudicated'] is True and row['adjudicated_by'] == 'root', 'Missing root authority')
        need(row['record_kind'] == 'scoped-result' and row['full_parent_closed'] is False and row['native_composable'] is False, 'Scoped authority boundary changed')
        need(row['remaining_operand'] and row['guards'], 'Missing residual or guard')
        for ref in row['evidence']:
            checked(ref)
    terms = {
        4: ['cokernel', 'typed proof-step defect', 'not a refutation', 'source20'],
        5: ['chain-nullhomotopic', 'kernel inclusion splits', 'nonzero H3'],
        23: ['abstract', 'candidate', 'geometric', 'unproved'],
        27: ['distinct row h', 'fixed phase p', 'scalar j', 'graph domain', 'unspecialized inverse'],
        39: ['aspherical', 'sphere-pinch', 'nullhomotopic', 'sourceMHS'],
        71: ['307', '35 endpoint', 'PF-state-preserving', 'index5I', 'compatible', 'graph relations'],
    }
    observations = []
    for ordinal, required in terms.items():
        row = rows[ordinal - 1]
        text = ' '.join([row['statement'], row['remaining_operand'], *row['guards']])
        need(all(term in text for term in required), 'Required receiver qualification absent: test' + str(ordinal))
        observations.append(dict(ordinal=ordinal, record_id=row['id'], required_qualifications=required,
                                 statement=row['statement'], remaining_operand=row['remaining_operand'],
                                 checked=True, mathematical_reproof_claimed=False))
    old = read('atlas-deltas/theory391/checked-source-services-v1.json')['services']
    registry_path = 'campaign-code/theory392/root/proposed-service-registry-v3.json'
    services = read(registry_path)['services']
    need(len(old) == 182 and len(services) == 186 and services[:182] == old, 'Service prefix changed')
    for service in services[182:]:
        need(service['automatic_promotions'] == 0 and service['native_source_port'] is False and service['native_composable'] is False, 'New service native overclaim')
        for role in ['implementation', 'positive_example', 'changed_example', 'hostile_example']:
            checked(service[role])
        for ref in service['dependencies'] + service['evidence']:
            checked(ref)
    report = dict(schema='Theory392StaticPublicationQualificationAudit-v1', status='PASS-STATIC-QUALIFICATION-AUDIT',
                  authority='Advisory publication-text and pin audit; no new mathematical proof, admission, or public activation.',
                  automatic_promotions=0, selected=pin(selected_path), selected_records=71,
                  reviews=[pin(analytic_path), pin(geometry_path)], review_partition=[45, 26],
                  identity_addendum=pin(identity_path), qualification_observations=observations,
                  proposed_registry=pin(registry_path), inherited_exact_service_prefix=182, proposed_new_services=4,
                  adjudication=pin('campaign-code/theory392/root/mathematical-adjudication-v1.md'),
                  draft_manual=pin('campaign-code/theory392/root/manual-input-v1.md'),
                  implementation=pin(str(Path(__file__).relative_to(R))),
                  public_validation_performed=False, local_binding_review_pending=True,
                  broad_parent_closures=0, new_whole_binding_closures=0, goal_scope_achieved=False)
    data = (json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()
    target = D / 'selection-qualification-audit-v1.json'
    if target.exists():
        need(target.read_bytes() == data, 'Frozen report differs')
    else:
        target.write_bytes(data)
    print(json.dumps(dict(status=report['status'], report=pin(str(target.relative_to(R))), selected=71, review_partition=[45, 26])))


if __name__ == '__main__':
    main()

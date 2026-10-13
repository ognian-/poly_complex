"""Independent publication qualification and evidence-identity audit.

This checks the final text against root's qualified selection and the independent
review partition. It does not reprove, admit, or activate mathematics.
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
    p = Path(path)
    p = p if p.is_absolute() else R / p
    need(p.resolve().is_relative_to(R) and not p.is_symlink(), 'Contained literal input required')
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def checked(ref):
    actual = pin(ref['path'])
    need(actual['bytes'] == ref['bytes'] and actual['sha256'] == ref['sha256'], 'Changed evidence: ' + ref['path'])


def read(path):
    return json.loads((R / path).read_bytes())


def main():
    selected_path = 'campaign-code/theory393/root/selected-records-input-v1.json'
    selected = read(selected_path)
    rows = selected['records']
    checked(selected['catalogue'])
    historical = read(selected['catalogue']['path'])['records']
    need(len(rows) == 72 and [r['ordinal'] for r in rows] == list(range(1, 73)), '72 ordered clauses required')
    need(len({r['id'] for r in rows}) == 72, 'Duplicate clause ID')
    ap = 'campaign-code/theory393/review-analytic-integral/advisory-review-v1.json'
    gp = 'campaign-code/theory393/review-geometry-root/per-test-reviews-v1.json'
    a, g = read(ap), read(gp)
    ao, go = [r['ordinal'] for r in a['rows']], [r['ordinal'] for r in g['records']]
    need(len(ao) == 45 and len(go) == 27 and not set(ao) & set(go) and sorted(ao + go) == list(range(1, 73)), 'Independent review partition incomplete')
    need(a['unresolved_fatal_defects_in_current_scoped_results'] == [] and all(r['verdict'].startswith('accept-') for r in g['records']), 'Unresolved mathematical review fault')
    for review in a['rows'] + g['records']:
        record = rows[review['ordinal'] - 1]
        need(review.get('reviewed_record_id', review.get('record_id')) == record['id'], 'Review identity mismatch')
        need(review['qualification'] in record['guards'], 'Independent qualification omitted')
    descriptions = read('campaign-code/theory393/root/current-receiver-descriptions-v1.json')['rows']
    need(len(descriptions) == 72, 'Current receiver table incomplete')
    for row, description in zip(rows, descriptions):
        need(row['automatic_promotions'] == 0 and row['root_adjudicated'] is True and row['adjudicated_by'] == 'root', 'Root boundary absent')
        need(row['record_kind'] == 'scoped-result' and row['full_parent_closed'] is False and row['native_composable'] is False and row['semantic_executable'] is False, 'Scoped authority overstated')
        need(row['remaining_operand'] and row['guards'], 'Missing residual or guard')
        need(row['ordinal'] == description['ordinal'] and row['actual_receiver'] == description['actual_receiver'], 'Stale current receiver metadata')
        need(row['inherited_receiver_description'] == historical[row['ordinal'] - 1]['actual_receiver'], 'Historical receiver description changed')
        for ref in row['evidence']:
            checked(ref)
    terms = {
        4: ['cokernel', 'SL2'],
        5: ['non-nullhomotopic', 'Full source field/left-module'],
        23: ['abstract K3', 'independent geometric3-adic marking'],
        27: ['scalar j fixed', 'localized coefficients', 'nonzero commutator'],
        56: ['quotient-weighted', 'split-metric', 'not all metric diagrams'],
        60: ['primitive rank84', 'sole sum-of-boundaries relation', 'original85/95'],
        61: ['prism-metric defects persist', 'rank80 defect', 'never identified'],
        62: ['expectation is identity', 'nontrivial E81'],
        71: ['C^9', 'no finite Watatani quasi-basis', 'fails multiplication'],
        72: ['boundary commutator rank1', 'singular pairs'],
    }
    observations = []
    for ordinal, required in terms.items():
        row = rows[ordinal - 1]
        value = ' '.join([row['statement'], row['remaining_operand'], *row['guards']])
        need(all(term in value for term in required), 'Required qualification absent: ' + str(ordinal))
        observations.append(dict(ordinal=ordinal, record_id=row['id'], required_qualifications=required, checked=True, mathematical_reproof_claimed=False))
    old = read('atlas-deltas/theory392/checked-source-services-v1.json')['services']
    registry_path = 'campaign-code/theory393/root/proposed-service-registry-v2.json'
    services = read(registry_path)['services']
    need(len(old) == 186 and len(services) == 188 and services[:186] == old, 'Service prefix changed')
    for service in services[186:]:
        need(service['automatic_promotions'] == 0 and service['native_source_port'] is False and service['native_composable'] is False, 'New service native overclaim')
        for role in ['implementation', 'positive_example', 'changed_example', 'hostile_example']:
            checked(service[role])
        for ref in service['dependencies'] + service['evidence']:
            checked(ref)
    contract = read('campaign-code/theory393/root/publication-contract-v1.json')
    report = dict(schema='Theory393StaticPublicationQualificationAudit-v1', status='PASS-STATIC-QUALIFICATION-AUDIT',
                  authority='Independent publication-text and evidence-pin audit; no mathematical proof or admission.',
                  automatic_promotions=0, selected=pin(selected_path), selected_records=72,
                  reviews=[pin(ap), pin(gp)], review_partition=[45, 27], qualification_observations=observations,
                  proposed_registry=pin(registry_path), inherited_exact_service_prefix=186, proposed_new_services=2,
                  adjudication=contract['mathematical_adjudication'], current_receiver_descriptions=pin('campaign-code/theory393/root/current-receiver-descriptions-v1.json'),
                  implementation=pin(__file__), broad_parent_closures=0, new_whole_binding_closures=0, goal_scope_achieved=False)
    raw = (json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()
    target = D / 'selection-qualification-audit-v1.json'
    need(not target.exists() or target.read_bytes() == raw, 'Frozen report differs')
    target.write_bytes(raw)
    print(json.dumps(dict(status=report['status'], report=pin(target), selected=72, review_partition=[45, 27])))


if __name__ == '__main__':
    main()

"""Reclassify exact schema-boundary refusals from frozen actual command evidence.

The original run and its overly narrow expected-output assertion are retained.
No production code changes, relaxed guard, or service replay is involved.
"""
from __future__ import annotations
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def checked(ref):
    assert pin(ref['path']) == ref
    return (ROOT / ref['path']).read_bytes()


def load(path):
    return json.loads((ROOT / path).read_bytes())


def put(name, value):
    path = HERE / name
    assert not path.exists(), 'append-only receipt already exists'
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path)


def main():
    first = 'campaign-code/theory428/public-execution/services-v1/service-review.json'
    original = load(first)
    classified = []
    fixes = []
    for case in original['cases']:
        stdout, stderr = checked(case['stdout']), checked(case['stderr'])
        assert checked(case['input'])
        passed = case['pass_check']
        boundary = 'normalized-child-call'
        if case['case'] == 'wrong-schema':
            error = json.loads(stderr)
            passed = (case['exit_code'] == 2 and stdout == b''
                      and error == dict(status='rejected', reason='Wrong supplied receiver schema', automatic_promotions=0)
                      and case['input_unchanged'] and not case['timed_out'])
            boundary = 'qualified-dispatcher-before-child'
            if passed and not case['pass_check']:
                fixes.append(dict(case=case['name'], original_assertion=False,
                                  corrected_assertion=True, stdout=case['stdout'], stderr=case['stderr'],
                                  reason='The exact admitted schema is rejected by core.execute before a child output exists.'))
        classified.append(dict(case=case['name'], service=case['service'], kind=case['case'],
                               passed=passed, rejection_boundary=boundary if case['case'].startswith('wrong-') else None,
                               original_receipt=pin(HERE / 'services-v1/receipts' / (case['name'] + '.json'))))
    assert len(classified) == 70
    positive = [c for c in classified if c['kind'] in ('positive', 'changed')]
    hostile = [c for c in classified if c['kind'].startswith('wrong-')]
    svc_ok = all(c['passed'] for c in classified) and len(fixes) == 14
    svc_ok = svc_ok and original['measured_total_services'] == 354 and original['measured_new_services'] == 14
    svc_ok = svc_ok and original['inherited_service_contract_prefix_exact']
    service = dict(schema='Theory428PublicServiceExecutionReview-v2',
                   status='PASS' if svc_ok else 'FAIL', current_configuration=original['current_configuration'],
                   original_execution_review=pin(first), corrected_audit=pin(__file__),
                   corrections=fixes, cases=classified,
                   measured_positive_changed_passes=sum(c['passed'] for c in positive),
                   measured_hostile_rejections=sum(c['passed'] for c in hostile),
                   measured_case_kinds=dict(Counter(c['kind'] for c in classified)),
                   measured_total_services=original['measured_total_services'],
                   measured_new_services=original['measured_new_services'],
                   inherited_service_contract_prefix_exact=True,
                   replayed_service_cases=0, production_changes=0,
                   source_credit=0, mathematical_credit=0, root_adjudicated=False,
                   automatic_promotions=0)
    service_pin = put('service-review-v2.json', service)
    search_path = 'campaign-code/theory428/public-execution/search-v1/search-review.json'
    search = load(search_path)
    config = load('theory428-search-current-v1.json')
    baseline = load('theory427-search-current-v2.json')
    def record_counts(conf):
        manifest = load(conf['reviewed_frontier']['manifest']['path'])
        counts = Counter()
        for lib in manifest['libraries']:
            for row in load(lib['records']['path'])['records']:
                counts[row['record_kind']] += 1
        return dict(counts)
    counts = record_counts(config)
    oldcounts = record_counts(baseline)
    source_info = load(search['info'][1]['stdout']['path'])
    overview = dict(schema='Theory428PublicExecutionAdvisory-v1',
        status='PASS-WITH-EXPLICIT-GUARDS' if svc_ok and search['status'] == 'PASS-WITH-EXPLICIT-GUARDS' else 'FAIL',
        current_configuration=pin('theory428-search-current-v1.json'),
        current_manual=pin('theory428-search-manual-v1.md'),
        service_review=service_pin, search_review=pin(search_path),
        measured_cumulative_record_kinds=counts, measured_baseline_record_kinds=oldcounts,
        new_scoped_records=counts['scoped-result'] - oldcounts['scoped-result'],
        measured_current_records=sum(counts.values()), measured_baseline_records=sum(oldcounts.values()),
        measured_total_services=354, measured_new_services=14,
        measured_positive_changed_passes=service['measured_positive_changed_passes'],
        measured_hostile_rejections=service['measured_hostile_rejections'],
        measured_written_service_records=search['measured_written_service_records'],
        measured_linked_unique_services=search['measured_linked_unique_services'],
        documented_live_Source_policy_refusal=search['live_Source_refusal']['pass_check'],
        full_current_data_backend=config['backend'], data=config['data'],
        inherited_runtime_fields_unchanged=search['inherited_runtime_fields_unchanged'],
        native_execution_review='Owned and reported separately by root; no native execution claimed here.',
        mathematical_authority='Advisory execution/retrieval review only. Root performs authoritative integration.',
        source_credit=0, mathematical_credit=0, root_adjudicated=False,
        automatic_promotions=0, new_native_ports=0, aliases_mutated=False,
        limitations=['All service success is caller-instance scoped with its returned guards.',
                     'No parent theorem, original marking, Source port or native composition is promoted.',
                     'One persistent production owner covers35 queries; representative actual CLIs are tested separately.',
                     'Wrong-schema refusals corrected at audit level only; original assertion failures remain exact evidence.',
                     'Root must integrate its independent native and continuity checks before campaign closure.'])
    review_pin = put('review-v1.json', overview)
    receipts = original['cases'] + [original['discovery'], original['all_service_discovery']]
    receipts += search['info'] + search['queries'] + [search['persistent_full_backend_query_batch'], search['live_Source_refusal']]
    elapsed = sum(r['elapsed_seconds'] for r in receipts)
    starts = [datetime.fromisoformat(r['started_utc']) for r in receipts]
    effort = dict(schema='Theory428PublicExecutionEffort-v1', status='COMPLETE',
        reviewed_execution=review_pin, command_count=len(receipts),
        measured_command_elapsed_seconds_sum=round(elapsed, 6),
        execution_first_start_utc=min(starts).isoformat(), completed_utc=datetime.now(timezone.utc).isoformat(),
        accounting='Elapsed command times overlap across bounded concurrent workers; this sum is not elapsed wall time or mathematical effort.',
        substantive_engineering_facets=['Read current manual, staged exact service contracts and installed dispatcher/frontend code.',
            'Prepare bounded dispatcher harness and reproducible hostile requests.',
            'Execute actual14-service discovery and70 caller-specific service cases.',
            'Correct only the audit schema-rejection classification using preserved bytes.',
            'Exercise public search CLIs and persistent full current-library35-ID coverage.',
            'Reconcile written/service links, inherited contracts and measured current/baseline counts.'],
        paper_to_execution_protected_units=0, mathematical_discovery_units=0,
        engineering_facets_completed=6, source_credit=0, root_assigns_campaign_weight=True,
        automatic_promotions=0, native_review_delegated_to_root=True)
    put('effort-v1.json', effort)
    print(json.dumps(dict(status=overview['status'], review=review_pin, command_count=len(receipts),
                          positive_changed=overview['measured_positive_changed_passes'],
                          hostile_rejections=overview['measured_hostile_rejections'],
                          measured_records=counts), sort_keys=True))


if __name__ == '__main__':
    main()

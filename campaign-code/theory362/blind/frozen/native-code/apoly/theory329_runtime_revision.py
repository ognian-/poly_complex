"""Append-only v2 repair of the inherited direct-service dependency boundary.

The v1 receipts and their service/interface sources remain recoverable.  This
builder explicitly records the revised interface source, checks every other
old pin, and flattens the full reviewed Theory328 v2 closure into the new
Theory329 manifest.  It does not activate the service or change mathematics.
"""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data

DEPENDENCY_PATH = 'theory329-runtime-dependencies-v2.json'
ACTIVATION_PATH = 'theory329-runtime-activation-v2.json'
NATIVE_PROBES_PATH = 'theory329-native-probes-v2.json'
SKETCH_FEEDBACK_PATH = 'theory329-sketch-feedback-v2.json'
OLD_DEPENDENCY_PATH = 'theory329-runtime-dependencies.json'
PARENT_DEPENDENCY_PATH = 'theory328-runtime-dependencies-v2.json'
OLD_ACTIVATION_PATH = 'theory329-runtime-activation.json'
OLD_INTERFACE_SOURCE = 'apoly/history/theory329_interfaces-v1.py'
OLD_SERVICE_SOURCE = 'apoly/history/theory329_services-v1.py'
INTERFACE_SOURCE = 'apoly/theory329_interfaces.py'
SERVICE_SOURCE = 'apoly/theory329_services.py'
REVISION_SOURCES = (
    'apoly/theory329_runtime_revision.py', 'apoly/theory329_prepare.py',
    'apoly/theory329_activate.py', 'apoly/theory329_probe.py',
    'apoly/theory329_discovery.py', 'apoly/theory329_validation_run.py',
    'tests/test_theory329_runtime.py',
)


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT/path)}


def checked_rows(manifest):
    rows = manifest['pins']
    result = {}
    for row in rows:
        path, expected = row['path'], row['sha256']
        if path in result:
            raise ValueError('duplicate dependency pin: '+path)
        if file_sha(ROOT/path) != expected:
            raise ValueError('changed reviewed dependency: '+path)
        result[path] = expected
    return result


def build():
    old = json.loads((ROOT/OLD_DEPENDENCY_PATH).read_text())
    parent = json.loads((ROOT/PARENT_DEPENDENCY_PATH).read_text())
    activated_v1 = json.loads((ROOT/OLD_ACTIVATION_PATH).read_text())
    if file_sha(ROOT/OLD_SERVICE_SOURCE) != activated_v1['service']['sha256']:
        raise ValueError('historical activated v1 service source was not preserved')
    rows = {}
    revised = []
    for row in old['pins']:
        path, expected = row['path'], row['sha256']
        if path in rows:
            raise ValueError('duplicate old329 dependency pin: '+path)
        if path == INTERFACE_SOURCE:
            if file_sha(ROOT/OLD_INTERFACE_SOURCE) != expected:
                raise ValueError('historical v1 interface source was not preserved')
            current = pin(path)
            revised.append({'path': path, 'old_sha256': expected,
                            'old_source': pin(OLD_INTERFACE_SOURCE),
                            'current_sha256': current['sha256'],
                            'reason': 'use the reviewed flattened v2 closure without overriding inherited pins'})
            rows[path] = current['sha256']
        else:
            if file_sha(ROOT/path) != expected:
                raise ValueError('changed old329 dependency outside reviewed interface repair: '+path)
            rows[path] = expected
    parent_rows = checked_rows(parent)
    for path, expected in parent_rows.items():
        if path in rows and rows[path] != expected:
            raise ValueError('conflicting old329/parent328 dependency: '+path)
        rows[path] = expected
    additions = [OLD_DEPENDENCY_PATH, OLD_ACTIVATION_PATH, OLD_INTERFACE_SOURCE,
                 OLD_SERVICE_SOURCE, PARENT_DEPENDENCY_PATH,
                 'apoly/theory328_services.py'] + list(REVISION_SOURCES)
    for path in additions:
        expected = file_sha(ROOT/path)
        if path in rows and rows[path] != expected:
            raise ValueError('conflicting reviewed revision dependency: '+path)
        rows[path] = expected
    draft = (ROOT/SERVICE_SOURCE).read_text()
    if draft.count("DEPENDENCY_SHA='PENDING'") != 1:
        raise ValueError('reviewed v2 service must still contain its sole PENDING digest')
    if old['main_review']['sha256'] != file_sha(ROOT/old['main_review']['path']):
        raise ValueError('main mathematical review changed during closure-only repair')
    manifest = {
        'schema': 'Theory329RuntimeDependencies-v2',
        'pins': [{'path': path, 'sha256': expected} for path, expected in sorted(rows.items())],
        'main_review': old['main_review'],
        'reviewed_unactivated_service_draft': pin(SERVICE_SOURCE),
        'activation_allowed_change': 'replace sole PENDING dependency hash by this manifest sha256',
        'supersedes_incomplete_closure': {**pin(OLD_DEPENDENCY_PATH),
            'reason': 'v1 direct service verified only parent manifest bytes; v2 freezes every inherited parent file'},
        'inherited_flattened_manifest': pin(PARENT_DEPENDENCY_PATH),
        'inherited_flattened_pin_count': len(parent_rows),
        'old329_pin_count': len(old['pins']),
        'revised_sources': revised,
        'historical_activated_service_source': pin(OLD_SERVICE_SOURCE),
        'closure_builder': pin('apoly/theory329_runtime_revision.py'),
        'interpreter_and_guard_trusted': True,
        'not_a_malicious_code_sandbox': True,
        'mathematical_claims_changed': False,
        'automatic_promotions': 0,
    }
    install(DEPENDENCY_PATH, json_data(manifest))
    print('PASS flattened reviewed v2 closure', len(rows), 'pins;', len(parent_rows), 'inherited pins')
    print('DEPENDENCY_SHA', file_sha(ROOT/DEPENDENCY_PATH))
    return manifest


if __name__ == '__main__':
    build()

#!/usr/bin/env python3
"""Read-only preparation assessment; never creates or alters a runtime view.

Verifies the inherited v3 route and its exact intake caches, then probes
copy-on-write support using one temporary independent metadata copy. No
native engine, authoritative configuration, old admission or old view changes.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
WRAPPER = 'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py'
WRAPPER_SHA = 'a59c27fc85c75251301e44ffde519484accb4cf336bf12186f4552c3ce0f8777'
CACHE = 'campaign-code/theory438/review-runtime/readonly-intake-cache-pins-v1.json'
CACHE_SHA = '637c4680cb8d71d580ecc00367d5199a7b8156edcf5db269aed94e1d96c91cfd'


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def identity(path):
    s = path.stat()
    return [s.st_dev, s.st_ino, s.st_size, s.st_nlink, s.st_mtime_ns, s.st_ctime_ns]


def assess(source):
    if digest(ROOT / WRAPPER) != WRAPPER_SHA or digest(ROOT / CACHE) != CACHE_SHA:
        raise ValueError('Changed reviewed wrapper or cache manifest')
    spec = importlib.util.spec_from_file_location('policy438', ROOT / WRAPPER)
    policy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(policy)
    source = policy.location(source)
    before = policy.verify(source)
    if before['configuration'] != 'theory439-search-current-v2.json':
        raise ValueError('Assessment requires the exact reviewed Theory439 v2 source')
    cache_pins = json.loads((ROOT / CACHE).read_bytes())
    if before.get('readonly_intake_cache_pins') != cache_pins:
        raise ValueError('Source view omitted reviewed intake-cache declarations')
    paths = [ROOT / 'AGENTS.md', ROOT / before['configuration'], source / policy.MANIFEST]
    paths += [source / ref['path'] for ref in cache_pins]
    states = {str(path): identity(path) for path in paths}
    for ref in cache_pins:
        for tree in (ROOT, source):
            path = tree / ref['path']
            if (not path.is_file() or path.is_symlink() or
                    path.stat().st_size != ref['bytes'] or digest(path) != ref['sha256']):
                raise ValueError('Changed exact intake-cache bytes: ' + str(path))
    original = ROOT / before['configuration']
    with tempfile.TemporaryDirectory(prefix='poly-complex-t440-copy-probe-', dir=ROOT.parent) as temp:
        copied = Path(temp) / original.name
        clone = subprocess.run(['cp', '--reflink=always', '--', str(original), str(copied)],
                               capture_output=True, text=True)
        if clone.returncode:
            subprocess.run(['cp', '--reflink=auto', '--', str(original), str(copied)], check=True)
        if original.read_bytes() != copied.read_bytes() or identity(original)[:2] == identity(copied)[:2]:
            raise ValueError('Metadata copy is not independent and byte-identical')
        copy_result = dict(reflink_supported=clone.returncode == 0,
            fallback='none' if clone.returncode == 0 else 'independent regular-file copy',
            independent_inode=True, exact_bytes=True)
    if states != {str(path): identity(path) for path in paths} or policy.verify(source) != before:
        raise ValueError('Assessment changed source/live file identity or metadata')
    return dict(schema='Theory440RuntimeReuseAssessment-v1',
        source_directory=str(source), source_configuration=before['configuration'],
        source_configuration_sha256=before['configuration_sha256'],
        source_files=before['files'], source_route_status='verified-inherited-v3-policy-route',
        exact_cache_pins=cache_pins, source_and_live_cache_bytes_verified=True,
        copy_probe=copy_result, observed_source_ctime_mtime_nlink_unchanged=True,
        full_view_built=False, native_execution_performed=False,
        native_engine_changes=0, root_admission_created=False, automatic_promotions=0,
        authority='Preparation assessment only; no new view or Theory440 runtime qualification.',
        recommendation=('Reuse the verified439 view for unchanged native dispatch. '
            'A new440 configuration needs separately reviewed materialization; '
            'do not clone hardlinks or silently copy all source bytes when reflinks are unavailable.'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    output = Path(args.output).resolve()
    if output.parent != HERE or output.exists():
        raise ValueError('Choose a new assessment filename in this runtime directory')
    result = assess(args.source)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))

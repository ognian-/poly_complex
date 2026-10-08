"""Freeze root-published dependencies and emit a sole-PENDING activation patch.

Draft preparation is not publication or review. No current routing, atlas,
grammar, receiver, service digest or mathematical authority is mutated here.
Only an explicit root-authorized invocation may write the dependency artifact.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

from theory257_adjudication import ROOT, file_sha, install, json_data

DEPENDENCY_PATH = 'theory345-runtime-dependencies.json'
SERVICE_PATH = 'apoly/theory345_services.py'
CAPTURE_PATH = 'hierarchy-captures/theory345/manifest.json'
REVIEW_PATH = 'theory345-main-integration.md'
PENDING_LITERAL = "DEPENDENCY_SHA = 'PENDING'"
FAMILIES = ('overlap', 'normalization', 'uniform', 'pole', 'geometric', 'cross')


def repository_path(root, relative):
    if type(relative) is not str or not relative or Path(relative).is_absolute():
        raise ValueError('repository-relative pinned path required')
    target = (root/relative).resolve()
    if not target.is_relative_to(root.resolve()) or not target.is_file():
        raise ValueError('missing or escaping root-reviewed dependency: '+relative)
    return target


def digest(root, relative):
    return sha256(repository_path(root, relative).read_bytes()).hexdigest()


def capture_paths(root=ROOT):
    manifest = json.loads(repository_path(root, CAPTURE_PATH).read_text())
    if (manifest.get('schema') != 'Theory345CompleteHierarchyCapture-v1' or
            type(manifest.get('automatic_promotions')) is not int or manifest['automatic_promotions'] != 0 or
            type(manifest.get('chunks')) is not list or len(manifest['chunks']) != 12):
        raise ValueError('reviewed complete twelve-chunk capture required')
    paths = [CAPTURE_PATH]; offset = 0; raw_bytes = 0
    for index, row in enumerate(manifest['chunks']):
        expected = f'hierarchy-captures/theory345/columns-{index:03d}.jsonl.gz'
        if (row.get('path') != expected or type(row.get('offset')) is not int or row['offset'] != offset or
                type(row.get('count')) is not int or row['count'] <= 0 or
                type(row.get('raw_bytes')) is not int or not 0 < row['raw_bytes'] <= 700000 or
                digest(root, expected) != row.get('sha256')):
            raise ValueError('changed or missing capture occurrence: '+expected)
        paths.append(expected); offset += row['count']; raw_bytes += row['raw_bytes']
    if offset != manifest.get('row_count') or raw_bytes != manifest.get('raw_bytes') or raw_bytes > 64000000:
        raise ValueError('capture aggregate/count guard')
    return paths


def publication_paths(root=ROOT):
    # Pin a VERSIONED config, not mutable global current pointers inherited by346.
    config_path = 'theory345-current-config.json'
    config = json.loads(repository_path(root, config_path).read_text())
    current = json.loads(repository_path(root, 'search-current.json').read_text())
    expected_data = {'atlas': 'atlas-deltas/theory345/atlas/manifest.json',
                     'grammar': 'atlas-deltas/theory345/grammar-manifest.json',
                     'coordinates': 'theory345-coordinate-delta.json',
                     'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
    if (config.get('backend') != 'theory345_live_search_current' or config.get('data') != expected_data or
            current.get('backend') != config['backend'] or current.get('data') != expected_data):
        raise ValueError('root-published345 versioned/current data routing required')
    paths = [config_path]+list(expected_data.values())
    atlas = json.loads(repository_path(root, expected_data['atlas']).read_text())
    grammar = json.loads(repository_path(root, expected_data['grammar']).read_text())
    for row in atlas['deltas'].values():
        if digest(root, row['path']) != row['file_sha256']:
            raise ValueError('changed root atlas delta: '+row['path'])
        paths.append(row['path'])
    if digest(root, grammar['delta_path']) != grammar['delta_sha256']:
        raise ValueError('changed root grammar delta')
    paths.append(grammar['delta_path'])
    coordinate_metadata = json.loads(repository_path(root, expected_data['coordinates']).read_text())
    # Same jsonl/jsonl_sha256 descriptor as the inspected344 coordinate metadata.
    if type(coordinate_metadata) is not dict or not {'jsonl', 'jsonl_sha256'} <= coordinate_metadata.keys():
        raise ValueError('root-published versioned coordinate jsonl descriptor required')
    if digest(root, coordinate_metadata['jsonl']) != coordinate_metadata['jsonl_sha256']:
        raise ValueError('changed root coordinate delta')
    paths.append(coordinate_metadata['jsonl'])
    return paths


def collect_dependencies(root=ROOT):
    paths = ['apoly/autonomous_runtime.py', 'apoly/theory344_inherited_guard.py',
             'apoly/theory344_interfaces.py', 'apoly/theory344_services.py',
             'apoly/theory344_live_search_current.py', 'apoly/theory344_search.py',
             'theory344-inherited-declaration-correction.json',
             'theory344-runtime-dependencies-v2.json', REVIEW_PATH]
    paths.extend(str(path.relative_to(root)) for path in sorted(root.glob('apoly/theory345_*.py'))
                 if str(path.relative_to(root)) != SERVICE_PATH)
    paths.extend(str(path.relative_to(root)) for path in sorted(root.glob('theory345-*.md')))
    paths.extend(str(path.relative_to(root)) for path in sorted(root.glob('tests/test_theory345_*.py')))
    lean_path = 'env-lean/EnvLean/Theory345Core.lean'
    if (root/lean_path).is_file(): paths.append(lean_path)
    for family in FAMILIES:
        paths.extend(['apoly/theory345_'+family+'.py', 'theory345-'+family+'.md'])
    paths.extend(capture_paths(root)); paths.extend(publication_paths(root))
    return [dict(path=path, sha256=digest(root, path)) for path in sorted(set(paths))]


def pending_patch(expected):
    if type(expected) is not str or len(expected) != 64 or any(c not in '0123456789abcdef' for c in expected):
        raise ValueError('literal reviewed SHA256 required')
    return ('*** Begin Patch\n*** Update File: apoly/theory345_services.py\n@@\n-'
            +PENDING_LITERAL+"\n+DEPENDENCY_SHA = '"+expected+"'\n*** End Patch\n")


def build(*, root_authorized_publication=False):
    if root_authorized_publication is not True:
        raise ValueError('explicit root-authorized publication is required before dependency freeze')
    source = repository_path(ROOT, SERVICE_PATH).read_text()
    if source.splitlines().count(PENDING_LITERAL) != 1:
        raise ValueError('reviewed unactivated service must contain the sole PENDING declaration')
    if (ROOT/DEPENDENCY_PATH).exists():
        raise ValueError('append-only dependency manifest already exists; use a reviewed new version')
    result = dict(schema='Theory345RuntimeDependencies-v1', automatic_promotions=0,
        main_review=dict(path=REVIEW_PATH, sha256=digest(ROOT, REVIEW_PATH)),
        pins=collect_dependencies(),
        reviewed_unactivated_service=dict(path=SERVICE_PATH, sha256=sha256(source.encode()).hexdigest()),
        allowed_activation='root applies sole DEPENDENCY_SHA PENDING-to-reviewed-digest patch; no other source change',
        capture_closure='manifest and all12 compressed chunks individually pinned; semantic row verification remains native receiver work',
        inherited_corrections='344 forcing override and declaration cautions remain active in345; old342 evidence unchanged',
        mutable_routing_snapshots=[dict(path=p, sha256=digest(ROOT, p)) for p in ('search-current.json', 'search-manual.md')],
        not_a_malicious_code_sandbox=True)
    install(DEPENDENCY_PATH, json_data(result))
    expected = file_sha(ROOT/DEPENDENCY_PATH)
    print(expected, flush=True)
    print(pending_patch(expected), flush=True)
    return result


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--root-authorized-publication', action='store_true')
    args = parser.parse_args()
    build(root_authorized_publication=args.root_authorized_publication)

"""Read the complete root registry through the unchanged visibility algorithm."""
import importlib.util
import json
import sys
from hashlib import sha256
from theory257_adjudication import ROOT

MANIFEST='adjudication/theory361/manifest.json'


def records():
    manifest=json.loads((ROOT/MANIFEST).read_text())
    if type(manifest.get('automatic_promotions')) is not int or manifest['automatic_promotions'] != 0 or manifest.get('adjudicated_by') != 'root':
        raise ValueError('root-reviewed zero-promotion registry required')
    for ref in [manifest['records'], manifest['parent_manifest']]+manifest['pins']:
        path=(ROOT/ref['path']).resolve()
        if not path.is_relative_to(ROOT) or sha256(path.read_bytes()).hexdigest() != ref['sha256']:
            raise ValueError('changed reviewed binding evidence: '+ref['path'])
    raw=(ROOT/manifest['records']['path']).read_bytes()
    parent=json.loads((ROOT/manifest['parent_manifest']['path']).read_text())
    parent_raw=(ROOT/parent['records']['path']).read_bytes()
    if not raw.startswith(parent_raw) or len(parent_raw) != manifest['inherited_prefix_bytes'] or sha256(parent_raw).hexdigest() != manifest['inherited_prefix_sha256']:
        raise ValueError('inherited complete registry prefix changed')
    rows=[json.loads(line) for line in raw.splitlines()]
    if len(rows) != manifest['record_count'] or len({r['id'] for r in rows}) != len(rows):
        raise ValueError('binding count or identity changed')
    if any(r.get('adjudicated_by') != 'root' or type(r.get('automatic_promotions')) is not int or r['automatic_promotions'] != 0 for r in rows):
        raise ValueError('unreviewed binding')
    return rows, manifest


_algorithm=None


def algorithm():
    global _algorithm
    if _algorithm is None:
        spec=importlib.util.spec_from_file_location('_theory361_root_binding_index_v1', ROOT/'apoly/theory359_binding_search.py')
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.inherited=sys.modules[__name__]
        module.MANIFEST=MANIFEST
        _algorithm=module
    return _algorithm


def query(question, *, limit=4, **intent):
    from theory361_services import verify
    verify()
    result=algorithm().query(question, limit=limit, **intent)
    verify()
    result['authority']='advisory retrieval of root-reviewed literal361 registry; no execution or promotion'
    result['registry_version']='theory361-v1'
    return result

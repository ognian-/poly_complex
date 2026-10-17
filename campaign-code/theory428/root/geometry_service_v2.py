"""Pinned strict adapter for the two sealed Theory428 geometry operations.

The original mathematical constructor remains immutable. This adapter adds raw
JSON and before/after dependency validation; it adds no mathematical authority.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import os
import sys
ROOT = Path(__file__).resolve().parents[3]
MANIFEST = Path(__file__).with_name('geometry-service-dependencies-v2.json')
MANIFEST_SHA256 = '4ab6a60e23323c34730e390687cdc03c9c0198fba8e02c312a3f6311c215ee16'

def pairs(rows):
    out = {}
    for key, value in rows:
        if key in out:
            raise ValueError('duplicate JSON key')
        out[key] = value
    return out

def reject_constant(value):
    raise ValueError('nonfinite JSON literal')

def verify():
    raw = MANIFEST.read_bytes()
    if sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise ValueError('dependency manifest digest mismatch')
    rows = json.loads(raw)['dependencies']
    for row in rows:
        p = ROOT / row['path']
        if not p.resolve().is_relative_to(ROOT):
            raise ValueError('dependency outside repository')
        b = p.read_bytes()
        if len(b) != row['bytes'] or sha256(b).hexdigest() != row['sha256']:
            raise ValueError('dependency digest mismatch: ' + row['path'])

def run(req):
    verify()
    os.chdir(ROOT)
    path = ROOT / 'campaign-code/theory428/geometry/geometry_checked_service_v1.py'
    spec = importlib.util.spec_from_file_location('theory428_sealed_geometry', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.run(req)
    verify()
    result.update(automatic_promotions=0, atlas_mutations=0,
                  native_composable=False, root_adjudicated=False,
                  adapter='Theory428PinnedGeometryAdapter-v2')
    return result

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('one JSON input path required')
        raw = Path(sys.argv[1]).read_bytes()
        if len(raw) > 100000:
            raise ValueError('request exceeds 100000 bytes')
        req = json.loads(raw, object_pairs_hook=pairs, parse_constant=reject_constant)
        print(json.dumps(run(req), indent=2))
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OSError) as error:
        print(json.dumps(dict(status='REJECT', reason=str(error), automatic_promotions=0)))
        sys.exit(2)

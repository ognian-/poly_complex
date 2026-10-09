"""Read-only canonical evidence helpers; importing does not start a search."""
from __future__ import annotations
from hashlib import sha256
from pathlib import Path
import gzip
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.dont_write_bytecode = True

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()

def digest(value):
    return sha256(canonical(value)).hexdigest()

def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)

def walk(value, pointer=''):
    if isinstance(value, dict):
        yield pointer, value
        for key, child in value.items():
            yield from walk(child, pointer + '/' + key.replace('~', '~0').replace('/', '~1'))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from walk(child, pointer + '/' + str(i))

def pointer(document, address):
    value = document
    for part in address.split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value

class Resolver:
    """Pin entire containers once and check each referenced canonical value."""
    def __init__(self, registry):
        self.registry = registry
        self.cache = {}
        self.checked_pins = {}
        self.checked_refs = set()
        sys.path.insert(0, str(ROOT / 'apoly'))
        from research_commitments import check_ref
        self.qualified_check_ref = check_ref

    def verify_pin(self, ref):
        key = (ref['path'], ref['sha256'], ref.get('commit'), ref.get('bytes'))
        if key in self.checked_pins:
            return
        self.qualified_check_ref(ROOT, ref)
        if 'bytes' in ref and not ref.get('commit') and not Path(ref['path']).is_absolute() and not ref['path'].startswith('../'):
            if (ROOT / ref['path']).stat().st_size != ref['bytes']:
                raise ValueError('wrong pinned byte size: ' + ref['path'])
        self.checked_pins[key] = True

    def resolve(self, ref):
        container = ref.get('manifest') or self.registry[ref['scope_key']]
        self.verify_pin(container)
        key = (container['path'], container['sha256'])
        if key not in self.cache:
            self.cache[key] = read(container['path'])
        result = pointer(self.cache[key], ref['json_pointer'])
        expected = ref.get('canonical_sha256') or ref.get('record_canonical_sha256')
        if expected != digest(result):
            raise ValueError('changed canonical reference: ' + container['path'] + ref['json_pointer'])
        self.checked_refs.add((key, ref['json_pointer'], expected))
        return result

    def verify_document(self, doc, errors=None):
        for address, row in walk(doc):
            try:
                if {'json_pointer', 'canonical_sha256'} <= row.keys() and ('manifest' in row or 'scope_key' in row):
                    self.resolve(row)
                elif {'path', 'sha256'} <= row.keys():
                    self.verify_pin(row)
            except (ValueError, KeyError, OSError) as exc:
                if errors is None:
                    raise
                errors.append(dict(address=address, error=str(exc), original_ref=row))

def write_new(path, value):
    p = Path(path).resolve()
    allowed = [ROOT / 'campaign-code/theory367/recurrent', ROOT / 'campaign-code/theory367/continuity-prep']
    if not any(p.is_relative_to(d) for d in allowed):
        raise ValueError('advisory output outside assigned ownership')
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False).encode() + b'\n'
    with p.open('xb') as f:
        f.write(gzip.compress(raw, mtime=0) if p.suffix == '.gz' else raw)
    return pin(p)

"""Read-only continuity primitives; import never opens a search or constructor."""
from __future__ import annotations
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import gzip
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
ALLOWED = (OWN, OWN.parent / 'recurrent')


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def escape(key):
    return str(key).replace('~', '~0').replace('/', '~1')


def walk(value, address=''):
    if isinstance(value, dict):
        yield address, value
        for key, child in value.items():
            yield from walk(child, address + '/' + escape(key))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from walk(child, address + '/' + str(i))


def pointer(value, address):
    for part in address.split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def read(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)


def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def reference(address, value, scope_key='opening'):
    return dict(scope_key=scope_key, json_pointer=address,
                canonical_sha256=digest(value), full_record_preserved=True)


def manifest_reference(manifest, address, value):
    return dict(manifest=manifest, json_pointer=address,
                canonical_sha256=digest(value), full_record_preserved=True)


class Resolver:
    """Verify frozen containers once; canonical hashes still bind every record."""
    def __init__(self, registry, initial=None):
        self.registry = registry
        self.cache = dict(initial or {})
        self.checked_pins = set()
        self.checked_refs = set()

    def verify_pin(self, ref):
        key = (ref['path'], ref['sha256'], ref.get('bytes'), ref.get('commit'))
        if key in self.checked_pins:
            return
        # Preserve the repository's historical/git/prefix qualification semantics.
        sys.path.insert(0, str(ROOT / 'apoly'))
        from research_commitments import check_ref
        check_ref(ROOT, ref)
        if 'bytes' in ref and not ref.get('commit') and not Path(ref['path']).is_absolute() and not ref['path'].startswith('../'):
            if (ROOT / ref['path']).stat().st_size != ref['bytes']:
                raise ValueError('Wrong container size: ' + ref['path'])
        self.checked_pins.add(key)

    def resolve(self, ref):
        container = ref.get('manifest') or self.registry[ref['scope_key']]
        self.verify_pin(container)
        key = (container['path'], container['sha256'])
        if key not in self.cache:
            self.cache[key] = read(container['path'])
        value = pointer(self.cache[key], ref['json_pointer'])
        if digest(value) != ref['canonical_sha256']:
            raise ValueError('Changed canonical record: ' + container['path'] + ref['json_pointer'])
        self.checked_refs.add((key, ref['json_pointer'], ref['canonical_sha256']))
        return value

    def verify_references(self, document):
        for _, row in walk(document):
            if {'json_pointer', 'canonical_sha256'} <= row.keys() and ('scope_key' in row or 'manifest' in row):
                self.resolve(row)

    def verify_document(self, document):
        for _, row in walk(document):
            if {'json_pointer', 'canonical_sha256'} <= row.keys() and ('scope_key' in row or 'manifest' in row):
                self.resolve(row)
            elif {'path', 'sha256'} <= row.keys():
                self.verify_pin(row)


def write_new(path, value):
    p = Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    if not any(p.is_relative_to(d) for d in ALLOWED):
        raise ValueError('Output outside scope-design/recurrent ownership')
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False,
                     allow_nan=False).encode() + b'\n'
    with p.open('xb') as h:
        h.write(gzip.compress(raw, mtime=0) if p.suffix == '.gz' else raw)
    return pin(p)


def zero_invariant(document):
    for address, row in walk(document):
        if 'automatic_promotions' not in row:
            continue
        value = row['automatic_promotions']
        # A field-reference registry binds the scalar; it is not an authority
        # declaration. The resolver separately verifies its referenced value.
        if isinstance(value, dict) and {'scope_key','json_pointer','canonical_sha256'} <= set(value):
            if not value['json_pointer'].endswith('/automatic_promotions'):
                raise ValueError('Wrong promotion scalar reference: ' + address)
            continue
        if type(value) is not int or value != 0:
            raise ValueError('automatic_promotions invariant: ' + address)

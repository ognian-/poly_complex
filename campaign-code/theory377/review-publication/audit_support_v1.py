"""Read-only pin/address utilities for the independent Theory377 audit."""
from pathlib import Path
import gzip, hashlib, json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
PREFIX = 'campaign-code/theory377/'
CACHE, PINS, FILE_CHECKS, ADDRESS_CHECKS = {}, {}, {}, {}

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()

def local(path):
    p = Path(path)
    return p if p.is_absolute() else ROOT / p

def pin(path):
    p = local(path).resolve(); stat = p.stat()
    key = (str(p), stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)
    if key not in PINS:
        h = hashlib.sha256()
        with p.open('rb') as f:
            for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
        try: name = str(p.relative_to(ROOT))
        except ValueError: name = str(p)
        PINS[key] = dict(path=name, bytes=stat.st_size, sha256=h.hexdigest())
    return PINS[key]

def read(path):
    p = local(path); key = str(p.resolve())
    if key not in CACHE:
        with (gzip.open(p, 'rt') if p.suffix == '.gz' else p.open()) as f:
            CACHE[key] = json.load(f)
    return CACHE[key]

def check_pin(expected):
    key = (expected['path'], expected['sha256'], expected.get('bytes'))
    if key not in FILE_CHECKS:
        actual = pin(expected['path'])
        assert actual['sha256'] == expected['sha256'], ('pin-digest', expected, actual)
        assert 'bytes' not in expected or actual['bytes'] == expected['bytes'], ('pin-bytes', expected)
        FILE_CHECKS[key] = dict(expected=expected, actual=actual, status='PASS')
    return FILE_CHECKS[key]['actual']

def walk_pins(value):
    if isinstance(value, dict):
        if {'path', 'sha256'} <= value.keys(): check_pin(value)
        for v in value.values(): walk_pins(v)
    elif isinstance(value, list):
        for v in value: walk_pins(v)

def pointer(value, path):
    for segment in path.split('/')[1:] if path else []:
        key = segment.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value

def address(ref, documents=None, override=None, ascii_encoding=False):
    doc = override or (ref if {'path', 'sha256'} <= ref.keys() else None) or ref.get('manifest') or ref.get('document_pin') or (documents or {}).get(ref.get('document'))
    assert doc is not None, ('unowned-document-namespace', ref)
    check_pin(doc)
    value = pointer(read(doc['path']), ref['json_pointer'])
    raw = (json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
           if ascii_encoding else canonical(value))
    digest = hashlib.sha256(raw).hexdigest()
    assert 'canonical_sha256' not in ref or digest == ref['canonical_sha256'], ('address-digest', ref, digest)
    assert 'canonical_bytes' not in ref or len(raw) == ref['canonical_bytes'], ('address-bytes', ref)
    key = (doc['path'], ref['json_pointer'], digest)
    ADDRESS_CHECKS[key] = dict(manifest=doc, json_pointer=ref['json_pointer'],
                              canonical_sha256=digest, canonical_bytes=len(raw),
                              canonical_ensure_ascii=ascii_encoding, status='PASS')
    return value

def ref(path, path_pointer=''):
    raw = canonical(pointer(read(path), path_pointer))
    return dict(manifest=pin(path), json_pointer=path_pointer,
                canonical_sha256=hashlib.sha256(raw).hexdigest(), canonical_bytes=len(raw),
                full_record_preserved=True)

def direct(value, documents):
    return dict(value, manifest=documents[value['document']])

def save(filename, value, compact=False):
    p = OUT / filename
    assert p.resolve().is_relative_to(OUT.resolve())
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True,
                     indent=None if compact else 2, allow_nan=False).encode() + b'\n'
    assert len(raw) < 100_000_000, ('individual-artifact-limit', filename, len(raw))
    if p.exists(): assert p.read_bytes() == raw, ('append-only-output-exists', filename)
    else: p.write_bytes(raw)
    return pin(p)

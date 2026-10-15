"""Small, repository-relative helpers for the bounded Theory418 candidates."""
from pathlib import Path
from hashlib import sha256
import gzip, json, types

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent

def need(ok, message):
    if not ok:
        raise ValueError(message)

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

def put(name, value):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    p.write_bytes(gzip.compress(raw, mtime=0) if p.suffix == '.gz' else raw)
    return pin(p)

def checked(ref):
    p = Path(ref['path'])
    need(not p.is_absolute() and '..' not in p.parts, 'repository-relative dependency required')
    p = ROOT / p
    need(p.resolve() == p and not p.is_symlink(), 'symlink dependency')
    with p.open('rb') as f:
        raw = f.read(ref['bytes'] + 1)
    need(len(raw) == ref['bytes'] and sha256(raw).hexdigest() == ref['sha256'], 'changed dependency ' + ref['path'])
    return raw

def module(ref, name):
    m = types.ModuleType(name)
    m.__file__ = str(ROOT / ref['path'])
    exec(compile(checked(ref), m.__file__, 'exec'), m.__dict__)
    return m

def closure(paths):
    done = {}
    todo = list(paths)
    def refs(obj):
        if type(obj) is dict:
            if {'path', 'bytes', 'sha256'} <= obj.keys() and type(obj['path']) is str:
                p = Path(obj['path'])
                if p.is_absolute() and p.is_relative_to(ROOT):
                    p = p.relative_to(ROOT)
                if not p.is_absolute() and '..' not in p.parts and (ROOT / p).is_file():
                    ref = dict(obj, path=str(p))
                    checked(ref)
                    yield str(p)
            for value in obj.values():
                yield from refs(value)
        elif type(obj) is list:
            for value in obj:
                yield from refs(value)
    while todo:
        path = todo.pop()
        if path in done:
            continue
        done[path] = pin(path)
        if path.endswith(('.json', '.json.gz')):
            todo.extend(refs(read(path)))
    return [done[p] for p in sorted(done)]

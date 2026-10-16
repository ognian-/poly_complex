"""In-memory publication plan, immutable installation, and guarded ledger append.

The root runs run_publication_v8.py. Importing a serializer directly cannot write.
This is serialization engineering, never a mathematical admission boundary.
"""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
import fcntl
import json,gzip
import os
import tempfile

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
LEDGER = 'discovery-frontier/commitments-v1.jsonl'
CAP = 100_000_000
ACTIVE = False
PLAN = {}
LEDGER_CHANGE = None


def require(condition, message):
    if not condition:
        raise ValueError(message)


def require_runner():
    require(ACTIVE, 'Use run_publication_v8.py; default execution is a dry run.')
    require(__debug__, 'Optimized Python disables inherited guards; use ordinary python3.')


def path_for(path, write=False):
    value = (ROOT / path).resolve()
    allowed = value.is_relative_to(ROOT)
    if not write:
        allowed |= value.is_relative_to(ROOT.parent / 'poly-assist')
        allowed |= value.is_relative_to(ROOT.parent / 'openai' / 'math')
    require(allowed, 'Path outside repository/read-only corpus: ' + str(path))
    if write:
        require(not (ROOT / path).is_symlink(), 'Refuse output symlink: ' + str(path))
    return value


def raw_bytes(path):
    return PLAN[path] if path in PLAN else path_for(path).read_bytes()


def exists(path):
    return path in PLAN or path_for(path).is_file()


def read(path):
    raw=raw_bytes(path)
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def pin(path, prefix_bytes=None):
    raw = raw_bytes(path)
    if prefix_bytes is not None:
        require(len(raw) >= prefix_bytes, 'Truncated historical prefix: ' + path)
        raw = raw[:prefix_bytes]
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def data(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def canon(value):
    return compact(value)+b'\n'


def freeze(path, value, raw=False):
    require_runner()
    payload = value if raw else (canon(value) if path.endswith('scope-v1.json') else data(value))
    require(isinstance(payload, bytes), 'Frozen payload must be bytes: ' + path)
    require(len(payload) < CAP, 'Artifact exceeds decimal 100MB cap: ' + path)
    path_for(path, write=True)
    if exists(path):
        require(raw_bytes(path) == payload, 'Immutable output differs: ' + path)
    PLAN[path] = payload
    return pin(path)


def stage_ledger(old, new):
    global LEDGER_CHANGE
    require_runner()
    require(LEDGER_CHANGE is None, 'Ledger already staged in this execution')
    require(raw_bytes(LEDGER) == old, 'Commitment ledger changed while planning')
    require(new.startswith(old) and len(new) > len(old), 'Ledger update must be a nonempty append')
    require(len(new) < CAP, 'Ledger exceeds decimal 100MB cap')
    require(old.endswith(b'\n'), 'Opening ledger lacks final newline')
    events = [json.loads(line) for line in new[len(old):].splitlines()]
    opening = len(old.splitlines())
    require([event['sequence'] for event in events] == list(range(opening+1, opening+1+len(events))), 'Nonconsecutive ledger sequence')
    require(all(type(event.get('automatic_promotions')) is int and event['automatic_promotions'] == 0 and not event.get('full_parent_closed') for event in events), 'Unauthorized ledger closure/promotion')
    LEDGER_CHANGE = old, new


@contextmanager
def publication_lock():
    # Persistent .git lock inode avoids two processes acquiring different files.
    git = ROOT / '.git'
    if git.is_file():
        git = (ROOT / git.read_text().split(':', 1)[1].strip()).resolve()
    require(git.is_dir(), 'Cannot locate repository Git directory')
    with (git / 'theory424-publication.lock').open('a+b') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def atomic_write(path, payload, immutable=False):
    target = path_for(path, write=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temp = tempfile.mkstemp(prefix='.'+target.name+'.', dir=target.parent)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        if immutable:
            try:
                os.link(temp, target)
            except FileExistsError:
                require(target.read_bytes() == payload, 'Immutable output conflict: ' + path)
        else:
            os.replace(temp, target)
        directory = os.open(target.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def commit_plan():
    require_runner()
    if LEDGER_CHANGE:
        require(path_for(LEDGER).read_bytes() == LEDGER_CHANGE[0], 'Ledger changed before installation')
    # Check every existing destination before creating any immutable artifact.
    for path, payload in PLAN.items():
        target = path_for(path, write=True)
        require(not target.exists() or target.read_bytes() == payload, 'Immutable destination conflict: ' + path)
    for path, payload in PLAN.items():
        atomic_write(path, payload, immutable=True)
    if LEDGER_CHANGE:
        # Only the root may mutate the ledger during this run. The shared lock
        # serializes these tools; unrelated legacy writers do not honor it.
        require(path_for(LEDGER).read_bytes() == LEDGER_CHANGE[0], 'Ledger changed after artifact installation; ledger untouched')
        atomic_write(LEDGER, LEDGER_CHANGE[1])


def plan_summary():
    return dict(artifacts=[dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest(), already_present=path_for(p).exists()) for p,b in PLAN.items()],
                ledger_append_events=len(LEDGER_CHANGE[1].splitlines())-len(LEDGER_CHANGE[0].splitlines()) if LEDGER_CHANGE else 0,
                aliases_changed=False, automatic_promotions=0)

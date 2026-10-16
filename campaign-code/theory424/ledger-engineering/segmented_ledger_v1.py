"""Exact append-only ledger transport. No mathematical adjudication or default writes.

All physical files are strictly smaller than 100MB. Historical legacy bytes stay
at their literal path. A selected manifest is pinned for an entire invocation.
Only install(plan, root_lock) writes; preparation and validation are read-only.
"""
from __future__ import annotations
from contextlib import contextmanager
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import fcntl
import io
import json
import os
import tempfile

CAP = 100_000_000
LEGACY = 'discovery-frontier/commitments-v1.jsonl'
DIRECTORY = 'discovery-frontier/commitment-segments'
ALIAS = 'discovery-frontier/commitments-current-v1.json'
SCHEMA = 'ResearchCommitmentSegments-v1'
ADDRESS = 'logical-segment-prefix-v1'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'),
                       ensure_ascii=True, allow_nan=False) + '\n').encode()


def decode(raw):
    def pairs(values):
        result = {}
        for key, value in values:
            need(key not in result, 'Duplicate JSON member')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=pairs,
                      parse_constant=lambda _: need(False, 'Nonfinite JSON'))


def contained(root, path):
    need(type(path) is str and path and not Path(path).is_absolute() and
         '..' not in Path(path).parts and str(Path(path)) == path,
         'Noncanonical repository path')
    result = Path(root).resolve() / path
    need(result.resolve() == result and not result.is_symlink(),
         'Symlink or escaping repository path: ' + path)
    return result


def metadata(path):
    s = path.stat()
    return (s.st_dev, s.st_ino, s.st_mode, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def pin_bytes(path, raw):
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def valid_pin(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'},
         'Expected unambiguous physical file pin')
    need(type(ref['bytes']) is int and 0 < ref['bytes'] < CAP and
         type(ref['sha256']) is str and len(ref['sha256']) == 64 and
         all(c in '0123456789abcdef' for c in ref['sha256']), 'Invalid physical pin')


class LedgerSnapshot:
    """Streaming immutable snapshot; overlay is a proposed in-memory publication.

    Overlay cannot shadow legacy bytes. finish() must precede releasing successful
    checker output. iter_records yields literal bytes; iter_events yields JSON.
    """
    def __init__(self, root, manifest_ref=None, *, overlay=None):
        self.root = Path(root).resolve()
        self.overlay = dict(overlay or {})
        need(LEGACY not in self.overlay and ALIAS not in self.overlay,
             'Overlay cannot replace legacy or current alias')
        self.watched = {}
        if manifest_ref is None:
            raw = self._small_file(ALIAS)
            pointer = decode(raw)
            need(set(pointer) == {'schema', 'manifest', 'automatic_promotions'} and
                 pointer['schema'] == 'ResearchCommitmentSegmentPointer-v1' and
                 type(pointer['automatic_promotions']) is int and pointer['automatic_promotions'] == 0,
                 'Invalid current ledger pointer')
            manifest_ref = pointer['manifest']
        valid_pin(manifest_ref)
        self.manifest_ref = dict(manifest_ref)
        self.manifest = decode(self._pinned_file(manifest_ref))
        self._validate_manifest()
        self._validate_stream()

    def _open(self, path):
        target = contained(self.root, path)
        if path in self.overlay:
            raw = self.overlay[path]
            need(type(raw) is bytes and len(raw) < CAP, 'Invalid staged physical artifact')
            return io.BytesIO(raw)
        before = metadata(target)
        need(path not in self.watched or self.watched[path] == before,
             'Input changed during invocation: ' + path)
        self.watched[path] = before
        return target.open('rb')

    def _small_file(self, path):
        with self._open(path) as stream:
            raw = stream.read(CAP)
        need(len(raw) < CAP, 'Physical artifact reaches strict decimal100MB cap')
        return raw

    def _pinned_file(self, ref):
        valid_pin(ref)
        raw = self._small_file(ref['path'])
        need(pin_bytes(ref['path'], raw) == ref, 'Changed pinned physical file: ' + ref['path'])
        return raw

    def _validate_manifest(self):
        m = self.manifest
        need(type(m) is dict and set(m) == {'schema', 'version', 'parent_manifest',
             'segments', 'logical', 'automatic_promotions'}, 'Unexpected manifest fields')
        need(m['schema'] == SCHEMA and type(m['version']) is int and m['version'] >= 1 and
             type(m['automatic_promotions']) is int and m['automatic_promotions'] == 0,
             'Invalid manifest schema/version/authority')
        need(self.manifest_ref['path'] == f"{DIRECTORY}/manifest-v{m['version']:06d}.json",
             'Manifest must have its explicit versioned path')
        if m['parent_manifest'] is not None:
            valid_pin(m['parent_manifest'])
        need((m['parent_manifest'] is None) == (m['version'] == 1), 'Invalid manifest ancestry')
        segments = m['segments']
        need(type(segments) is list and segments, 'Missing ledger segments')
        byte_start = 0
        count = 0
        paths = set()
        for index, s in enumerate(segments):
            need(type(s) is dict and set(s) == {'path', 'bytes', 'sha256', 'events',
                 'global_byte_start', 'first_sequence', 'last_sequence'}, 'Invalid segment fields')
            valid_pin({k:s[k] for k in ('path', 'bytes', 'sha256')})
            contained(self.root, s['path'])
            need(s['path'] not in paths and (s['path'] == LEGACY if index == 0 else
                 s['path'].startswith(DIRECTORY + '/events-') and s['path'].endswith('.jsonl')),
                 'Wrong, duplicate or reordered segment')
            paths.add(s['path'])
            need(all(type(s[k]) is int for k in ('events', 'global_byte_start', 'first_sequence', 'last_sequence')) and
                 s['events'] > 0 and s['global_byte_start'] == byte_start and
                 s['first_sequence'] == count + 1 and s['last_sequence'] == count + s['events'],
                 'Segment position or sequence mismatch')
            byte_start += s['bytes']
            count += s['events']
        need(type(m['logical']) is dict and set(m['logical']) == {'bytes', 'events', 'sha256'} and
             type(m['logical']['bytes']) is int and type(m['logical']['events']) is int and
             m['logical']['bytes'] == byte_start and m['logical']['events'] == count,
             'Logical manifest totals differ')
        if m['parent_manifest'] is None:
            need(len(segments) == 1, 'Rollover manifest must contain only unchanged legacy')
        else:
            parent = decode(self._pinned_file(m['parent_manifest']))
            need(parent.get('schema') == SCHEMA and parent.get('version') == m['version']-1 and
                 m['parent_manifest']['path'] == f"{DIRECTORY}/manifest-v{m['version']-1:06d}.json" and
                 parent.get('segments') == segments[:-1] and
                 parent.get('logical', {}).get('bytes') == segments[-1]['global_byte_start'] and
                 parent.get('logical', {}).get('events') == segments[-1]['first_sequence']-1,
                 'Manifest does not extend its pinned predecessor exactly')

    def iter_records(self):
        sequence = 0
        for segment in self.manifest['segments']:
            digest, size, count = sha256(), 0, 0
            with self._open(segment['path']) as stream:
                for raw in stream:
                    need(raw.endswith(b'\n') and raw.strip(), 'Truncated newline or blank event')
                    event = decode(raw)
                    sequence += 1
                    need(type(event) is dict and type(event.get('sequence')) is int and
                         event['sequence'] == sequence, 'Nonconsecutive event sequence')
                    digest.update(raw)
                    size += len(raw)
                    count += 1
                    need(size < CAP, 'Physical segment reaches strict decimal100MB cap')
                    yield raw
            need(size == segment['bytes'] and count == segment['events'] and
                 digest.hexdigest() == segment['sha256'], 'Changed segment length/count/digest')

    def iter_events(self):
        for raw in self.iter_records():
            yield decode(raw)

    def _validate_stream(self):
        digest, size, count = sha256(), 0, 0
        for raw in self.iter_records():
            digest.update(raw)
            size += len(raw)
            count += 1
        need(dict(bytes=size, events=count, sha256=digest.hexdigest()) == self.manifest['logical'],
             'Logical concatenation differs')

    def prefix(self, events=None):
        total = self.manifest['logical']['events']
        events = total if events is None else events
        need(type(events) is int and 0 < events <= total, 'Invalid opening event count')
        digest, size = sha256(), 0
        for count, raw in enumerate(self.iter_records(), 1):
            digest.update(raw)
            size += len(raw)
            if count == events:
                break
        return dict(address_type=ADDRESS, manifest=dict(self.manifest_ref),
                    bytes=size, events=events, sha256=digest.hexdigest())

    def verify_prefix(self, ref, event_count):
        need(type(ref) is dict, 'Invalid opening prefix')
        if ref.get('address_type') == ADDRESS:
            need(set(ref) == {'address_type', 'manifest', 'bytes', 'events', 'sha256'} and
                 ref['events'] == event_count, 'Ambiguous logical prefix')
            if ref['manifest'] != self.manifest_ref:
                old = LedgerSnapshot(self.root, ref['manifest'], overlay=self.overlay)
                need(self.manifest['segments'][:len(old.manifest['segments'])] == old.manifest['segments'],
                     'Opening manifest is not an exact segment prefix')
                need(event_count <= old.manifest['logical']['events'], 'Opening exceeds its pinned manifest')
                old.finish()
                need(all(path not in self.watched or self.watched[path] == state
                         for path, state in old.watched.items()), 'Observed opening manifest changed')
                self.watched.update(old.watched)
            expected = self.prefix(event_count)
            need(all(ref[k] == expected[k] for k in ('bytes', 'events', 'sha256')),
                 'Opening logical prefix differs')
        else:
            # Original scope pins retain literal legacy byte-offset meaning only.
            need(set(ref) == {'bytes', 'sha256'}, 'Ambiguous physical/logical prefix')
            legacy = self.manifest['segments'][0]
            need(type(ref['bytes']) is int and ref['bytes'] <= legacy['bytes'] and
                 event_count <= legacy['events'], 'Untyped prefix crosses legacy boundary')
            expected = self.prefix(event_count)
            need(all(ref[k] == expected[k] for k in ('bytes', 'sha256')),
                 'Historical physical opening prefix differs')
        return True

    def finish(self):
        # Rehash all bytes and check metadata, including the selected alias if used.
        for path, before in list(self.watched.items()):
            need(metadata(contained(self.root, path)) == before,
                 'Input changed before final audit: ' + path)
        self._pinned_file(self.manifest_ref)
        self._validate_stream()
        for path, before in self.watched.items():
            need(metadata(contained(self.root, path)) == before,
                 'Input changed during final audit: ' + path)


def segment_row(root, path, start=0, count=0, raw=None):
    digest, size, events = sha256(), 0, 0
    stream = io.BytesIO(raw) if raw is not None else contained(root, path).open('rb')
    with stream:
        for line in stream:
            need(line.endswith(b'\n') and line.strip(), 'Truncated newline or blank event')
            event = decode(line)
            need(type(event) is dict and type(event.get('sequence')) is int and
                 event['sequence'] == count + events + 1, 'Nonconsecutive event sequence')
            digest.update(line)
            size += len(line)
            events += 1
            need(size < CAP, 'Physical segment reaches strict decimal100MB cap')
    need(events > 0, 'Empty segment')
    return dict(path=path, bytes=size, sha256=digest.hexdigest(), events=events,
                global_byte_start=start, first_sequence=count+1, last_sequence=count+events)


@dataclass
class InstallPlan:
    root: Path
    expected_alias: bytes | None
    base: LedgerSnapshot | None
    outputs: dict
    manifest_ref: dict
    alias: bytes
    snapshot: LedgerSnapshot


def prepare_rollover(root):
    root = Path(root).resolve()
    need(not contained(root, ALIAS).exists(), 'Ledger already segmented')
    row = segment_row(root, LEGACY)
    manifest = dict(schema=SCHEMA, version=1, parent_manifest=None, segments=[row],
                    logical={k:row[k] for k in ('bytes', 'events', 'sha256')}, automatic_promotions=0)
    path = f'{DIRECTORY}/manifest-v000001.json'
    raw = encode(manifest)
    ref = pin_bytes(path, raw)
    outputs = {path:raw}
    snapshot = LedgerSnapshot(root, ref, overlay=outputs)
    alias = encode(dict(schema='ResearchCommitmentSegmentPointer-v1', manifest=ref, automatic_promotions=0))
    return InstallPlan(root, None, None, outputs, ref, alias, snapshot)


def prepare_append(snapshot, suffix):
    need(type(suffix) is bytes and suffix, 'Nonempty literal suffix required')
    for raw in io.BytesIO(suffix):
        event = decode(raw)
        need(type(event) is dict and type(event.get('automatic_promotions')) is int and
             event['automatic_promotions'] == 0 and not event.get('full_parent_closed'),
             'Unauthorized ledger closure/promotion')
    snapshot.finish()
    root = snapshot.root
    current = contained(root, ALIAS).read_bytes()
    need(decode(current)['manifest'] == snapshot.manifest_ref, 'Append requires current manifest')
    logical = snapshot.manifest['logical']
    provisional = segment_row(root, 'unused', logical['bytes'], logical['events'], suffix)
    path = (f"{DIRECTORY}/events-{provisional['first_sequence']:09d}-"
            f"{provisional['last_sequence']:09d}-{provisional['sha256'][:16]}.jsonl")
    row = dict(provisional, path=path)
    digest = sha256()
    for raw in snapshot.iter_records():
        digest.update(raw)
    digest.update(suffix)
    version = snapshot.manifest['version'] + 1
    manifest = dict(schema=SCHEMA, version=version, parent_manifest=snapshot.manifest_ref,
                    segments=snapshot.manifest['segments']+[row],
                    logical=dict(bytes=logical['bytes']+len(suffix), events=row['last_sequence'],
                                 sha256=digest.hexdigest()), automatic_promotions=0)
    manifest_path = f'{DIRECTORY}/manifest-v{version:06d}.json'
    raw = encode(manifest)
    ref = pin_bytes(manifest_path, raw)
    outputs = {path:suffix, manifest_path:raw}
    proposed = LedgerSnapshot(root, ref, overlay=outputs)
    alias = encode(dict(schema='ResearchCommitmentSegmentPointer-v1', manifest=ref, automatic_promotions=0))
    return InstallPlan(root, current, snapshot, outputs, ref, alias, proposed)


@dataclass
class RootLock:
    root: Path
    active: bool = True


@contextmanager
def root_lock(root):
    root = Path(root).resolve()
    git = root / '.git'
    if git.is_file():
        git = (root / git.read_text().split(':', 1)[1].strip()).resolve()
    need(git.is_dir(), 'Missing repository Git directory')
    with (git / 'commitment-ledger-v1.lock').open('a+b') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        token = RootLock(root)
        try:
            yield token
        finally:
            token.active = False
            fcntl.flock(stream, fcntl.LOCK_UN)


def atomic_write(root, path, raw, *, immutable):
    need(type(raw) is bytes and len(raw) < CAP, 'Physical output reaches cap')
    target = contained(root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.' + target.name + '.', dir=target.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        if immutable:
            try:
                os.link(name, target)
            except FileExistsError:
                need(target.read_bytes() == raw, 'Immutable output conflict: ' + path)
        else:
            os.replace(name, target)
        fd = os.open(target.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def install(plan, lock):
    """Root-only integration point. Caller installs admitted evidence first.

    Immutable segments/manifests can survive interruption as unreferenced files;
    the current alias is switched last. Repeating an exact installation is safe.
    This transport does not supply root mathematical authorization.
    """
    need(type(lock) is RootLock and lock.active and lock.root == plan.root,
         'Live root ledger lock required')
    need(plan.outputs == plan.snapshot.overlay and plan.snapshot.root == plan.root and
         plan.manifest_ref == plan.snapshot.manifest_ref and
         all(path.startswith(DIRECTORY + '/') for path in plan.outputs) and
         plan.alias == encode(dict(schema='ResearchCommitmentSegmentPointer-v1',
             manifest=plan.manifest_ref, automatic_promotions=0)), 'Install plan changed')
    alias_path = contained(plan.root, ALIAS)
    current = alias_path.read_bytes() if alias_path.exists() else None
    if current == plan.alias:
        actual = LedgerSnapshot(plan.root, plan.manifest_ref)
        actual.finish()
        return dict(status='ALREADY-INSTALLED', manifest=plan.manifest_ref, automatic_promotions=0)
    need(current == plan.expected_alias, 'Current manifest changed before installation')
    if plan.base is not None:
        plan.base.finish()
    plan.snapshot.finish()
    for path, raw in plan.outputs.items():
        p = contained(plan.root, path)
        need(not p.exists() or p.read_bytes() == raw, 'Immutable destination conflict')
    for path, raw in plan.outputs.items():
        atomic_write(plan.root, path, raw, immutable=True)
    # Validate installed bytes before pointer publication; legacy is never written.
    actual = LedgerSnapshot(plan.root, plan.manifest_ref)
    actual.finish()
    need((alias_path.read_bytes() if alias_path.exists() else None) == plan.expected_alias,
         'Current manifest changed during installation')
    atomic_write(plan.root, ALIAS, plan.alias, immutable=False)
    return dict(status='INSTALLED', manifest=plan.manifest_ref, automatic_promotions=0)

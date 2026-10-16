"""Candidate logical-ledger integration points for Theory425 and later.

No default writes and no mathematical authorization. Physical file pin/read APIs
stay physical. Only install_staged writes, under the caller's live root lock.
The caller must retain the campaign's complete opening/publication/closure gates.
"""
from __future__ import annotations
import ast
import importlib.util
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[2]
PIN_FILE = HERE / 'dependency-pins-v1.json'


def need(condition, message):
    if not condition:
        raise ValueError(message)


def dependency_pins():
    return json.loads(PIN_FILE.read_bytes())['implementations']


def checked_source(relative):
    refs = {x['path']: x for x in dependency_pins()}
    need(relative in refs, 'Implementation is not in frozen dependency set')
    raw = (REPOSITORY / relative).read_bytes()
    need(len(raw) == refs[relative]['bytes'] and
         sha256(raw).hexdigest() == refs[relative]['sha256'],
         'Frozen implementation changed: ' + relative)
    return raw


def load_dependency(name):
    path = 'campaign-code/theory424/ledger-engineering/' + name + '.py'
    raw = checked_source(path)
    if name in sys.modules:
        module = sys.modules[name]
        need(Path(module.__file__).resolve() == REPOSITORY / path,
             'Foreign module occupies reviewed dependency name')
        return module
    spec = importlib.util.spec_from_loader(name, loader=None)
    module = importlib.util.module_from_spec(spec)
    module.__file__ = str(REPOSITORY / path)
    sys.modules[name] = module
    try:
        exec(compile(raw, module.__file__, 'exec'), module.__dict__)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


transport = load_dependency('segmented_ledger_v1')
compact_adapter = load_dependency('compact_segment_suffix_v1')


def verify_dependencies():
    need(__debug__, 'Use ordinary Python; optimized mode is unsupported')
    for ref in dependency_pins():
        checked_source(ref['path'])


def normalize_capture_prefix(snapshot, ref, event_count):
    """Only the old literal legacy path may lose its physical path/events keys.

    A typed logical address must remain typed, including its manifest pin.
    This is the only supported bridge for pre-rollover capture JSON.
    """
    need(type(event_count) is int and event_count > 0, 'Invalid event count')
    need(type(ref) is dict, 'Prefix must be a mapping')
    if ref.get('address_type') == transport.ADDRESS:
        snapshot.verify_prefix(ref, event_count)
        return dict(ref)
    if set(ref) == {'path', 'bytes', 'sha256', 'events'}:
        legacy = snapshot.manifest['segments'][0]
        need(ref['path'] == transport.LEGACY and type(ref['events']) is int and
             ref['events'] == event_count and event_count <= legacy['events'],
             'Physical capture is not confined to frozen legacy')
        result = {key: ref[key] for key in ('bytes', 'sha256')}
    else:
        need(set(ref) == {'bytes', 'sha256'}, 'Ambiguous physical/logical capture')
        result = dict(ref)
    snapshot.verify_prefix(result, event_count)
    return result


class CampaignLedger:
    """One logical snapshot per invocation; stage at most one exact suffix."""
    def __init__(self, root, manifest_ref=None):
        verify_dependencies()
        self.snapshot = transport.LedgerSnapshot(root, manifest_ref)
        self.plan = None
        self.legacy_preview = False

    @classmethod
    def preview_legacy(cls, root):
        """Read-only transition audit before installation, never an append base."""
        verify_dependencies()
        obj = cls.__new__(cls)
        obj.snapshot = transport.prepare_rollover(root).snapshot
        obj.plan = None
        obj.legacy_preview = True
        return obj

    @property
    def event_count(self):
        return self.snapshot.manifest['logical']['events']

    def ledger_prefix(self):
        return self.snapshot.prefix()

    def ledger_events(self):
        return self.snapshot.iter_events()

    def verify_prefix(self, ref, count):
        return normalize_capture_prefix(self.snapshot, ref, count)

    def iter_range(self, after, through=None):
        through = self.event_count if through is None else through
        need(type(after) is int and type(through) is int and
             0 <= after <= through <= self.event_count, 'Invalid event range')
        for index, raw in enumerate(self.snapshot.iter_records(), 1):
            if after < index <= through:
                yield raw
            if index == through:
                break

    def range_receipt(self, after, through=None):
        digest, size, count = sha256(), 0, 0
        for raw in self.iter_range(after, through):
            digest.update(raw)
            size += len(raw)
            count += 1
        return dict(bytes=size, events=count, sha256=digest.hexdigest())

    def verify_opening_capture(self, capture, scope):
        before = capture['pre_opening_ledger_prefix']
        count0 = before['events']
        count1 = capture['ledger_events']
        self.verify_prefix(before, count0)
        captured = self.verify_prefix(capture['ledger_prefix'], count1)
        scope_prefix = self.verify_prefix(scope['opening_prefix'], scope['opening_event_count'])
        need(scope['opening_event_count'] == count1 and scope_prefix == captured,
             'Execution opening does not equal captured opening')
        actual = self.range_receipt(count0, count1)
        need(actual['events'] == capture['opening_ledger_suffix_events'] and
             actual['sha256'] == capture['opening_ledger_suffix_sha256'],
             'Accepted opening suffix differs')
        return actual

    def stage_ledger_suffix(self, suffix):
        need(not self.legacy_preview, 'Install root rollover before staging a campaign suffix')
        need(self.plan is None, 'Only one ledger suffix per campaign invocation')
        self.plan = transport.prepare_append(self.snapshot, suffix)
        return self.plan

    def stage_opening(self, events):
        need(type(events) is list and events, 'Opening requires explicit admitted events')
        suffix = b''.join(transport.encode(event) for event in events)
        plan = self.stage_ledger_suffix(suffix)
        return dict(opening_event_count=plan.snapshot.manifest['logical']['events'],
                    opening_prefix=plan.snapshot.prefix(),
                    opening_ledger_suffix_events=len(events),
                    opening_ledger_suffix_sha256=sha256(suffix).hexdigest())

    def verify_encoding_opening(self, admission, scope):
        # All non-transport admission checks remain in the campaign caller.
        prefix = self.ledger_prefix()
        need(admission['opening_prefix'] == prefix and
             scope['opening_prefix'] == prefix and
             scope['opening_event_count'] == self.event_count,
             'Encoding admission does not pin exact logical opening')
        return True

    def stage_compact_publication(self, proposal_pin, compact_events, read_bytes=None):
        receipt, suffix = compact_adapter.validate_suffix(
            self.snapshot, proposal_pin, compact_events, read_bytes=read_bytes)
        codec = compact_adapter.load_codec()
        read_ref = codec.pinned_reader(self.snapshot.root, read_bytes)
        full = read_ref(proposal_pin)['events']
        need([codec.expand_event(e, self.snapshot.root, read_bytes=read_bytes)
              for e in compact_events] == full, 'Full event expansion differs')
        plan = self.stage_ledger_suffix(suffix)
        return dict(encoding_validation=receipt,
                    closing_events=plan.snapshot.manifest['logical']['events'],
                    successor_opening_prefix=plan.snapshot.prefix())

    def verify_finalized(self, successor, conservation, *, staged=False):
        need(not staged or self.plan is not None, 'Missing staged ledger suffix')
        snapshot = self.plan.snapshot if staged else self.snapshot
        need(conservation['closing_events'] == snapshot.manifest['logical']['events'],
             'Conservation closing event count differs')
        need(successor['opening_event_count'] == conservation['closing_events'] and
             successor['opening_prefix'] == snapshot.prefix(),
             'Successor does not pin exact finalized logical stream')
        snapshot.finish()
        verify_dependencies()
        return True

    def verify_installed_compact_suffix(self, opening_prefix, opening_count,
                                       proposal_pin, read_bytes=None):
        """Closure uses the exact historical manifest, not a physical concatenation."""
        self.verify_prefix(opening_prefix, opening_count)
        need(opening_prefix.get('address_type') == transport.ADDRESS,
             'Post-rollover publication needs an explicit logical opening pin')
        before = transport.LedgerSnapshot(self.snapshot.root, opening_prefix['manifest'])
        need(before.prefix() == opening_prefix and
             before.manifest['logical']['events'] == opening_count,
             'Publication proposal must start at an entire frozen manifest')
        raw_rows = list(self.iter_range(opening_count))
        need(raw_rows and sum(map(len, raw_rows)) < transport.CAP,
             'Installed campaign suffix must fit one physical segment')
        encoded = [transport.decode(raw) for raw in raw_rows]
        receipt, suffix = compact_adapter.validate_suffix(
            before, proposal_pin, encoded, read_bytes=read_bytes)
        need(suffix == b''.join(raw_rows), 'Installed compact suffix bytes differ')
        codec = compact_adapter.load_codec()
        read_ref = codec.pinned_reader(self.snapshot.root, read_bytes)
        need([codec.expand_event(e, self.snapshot.root, read_bytes=read_bytes)
              for e in encoded] == read_ref(proposal_pin)['events'],
             'Installed full expansion differs')
        before.finish()
        self.finish()
        return receipt

    def install_staged(self, artifacts, lock):
        """Caller retains all root authorization and finalized-evidence checks.

        Precheck all immutable evidence; install evidence first and manifest alias
        last. Activate the research/search pointers only after this returns.
        """
        need(self.plan is not None and not self.legacy_preview, 'Missing staged append')
        need(type(lock) is transport.RootLock and lock.active and
             lock.root == self.snapshot.root, 'Live shared root ledger lock required')
        need(type(artifacts) is dict, 'Immutable artifact mapping required')
        alias_path = transport.contained(self.snapshot.root, transport.ALIAS)
        already_installed = alias_path.read_bytes() == self.plan.alias
        if already_installed:
            self.plan.snapshot.finish()
        else:
            self.snapshot.finish()
        verify_dependencies()
        for path, raw in artifacts.items():
            need(path not in (transport.LEGACY, transport.ALIAS) and
                 not path.startswith(transport.DIRECTORY + '/'),
                 'Ledger transport paths cannot be ordinary artifacts')
            target = transport.contained(self.snapshot.root, path)
            need(type(raw) is bytes and len(raw) < transport.CAP,
                 'Immutable evidence reaches physical cap')
            need(not target.exists() or target.read_bytes() == raw,
                 'Immutable evidence conflict: ' + path)
        for path, raw in artifacts.items():
            transport.atomic_write(self.snapshot.root, path, raw, immutable=True)
        result = transport.install(self.plan, lock)
        verify_dependencies()
        return result

    def canonical_check(self, command, scope_path, *, changed_lines=()):
        need(not self.legacy_preview, 'Canonical campaign checks require installed segmentation')
        checker = load_dependency('research_commitments_segmented_v1')
        result = checker.run(self.snapshot, command, scope_path, changed_lines=changed_lines)
        self.finish()
        return result

    def finish(self):
        self.snapshot.finish()
        verify_dependencies()


def source_growth_contract(*args):
    """Execute the exact frozen424 pure source-prefix predicate, unchanged."""
    path = 'campaign-code/theory424/publication-engineering/finish_campaign_v9.py'
    tree = ast.parse(checked_source(path), filename=path)
    function = next(node for node in tree.body
                    if isinstance(node, ast.FunctionDef) and node.name == 'source_growth_contract')
    namespace = dict(need=need,
                     zero=lambda value, label: need(type(value.get('automatic_promotions')) is int and
                         value['automatic_promotions'] == 0, label + ' promotion boundary'))
    exec(compile(ast.Module(body=[function], type_ignores=[]), path, 'exec'), namespace)
    return namespace['source_growth_contract'](*args)

"""Future installed-owner controls. Importing this file creates no Source owner.

The independent expected goals predate this driver. Root readiness and the
closed, complete old293 receipt are mandatory before the first backend import.
Each hostile uses a new owner and restores the changed binding before closing.
"""
from copy import deepcopy
from hashlib import sha256
import argparse
import gc
import importlib
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
GOAL = OWN / 'root-current-runtime-expected-goals-v1.json'


def pin(path):
    p = Path(path)
    resolved = p.resolve()
    mirrors = (ROOT.parent / 'poly-assist', ROOT.parent / 'openai' / 'math')
    if not (resolved.is_relative_to(ROOT) or any(resolved.is_relative_to(m) for m in mirrors)):
        raise ValueError('Unreviewed physical pin route')
    # Preserve the frozen literal path: relative and absolute mirror aliases
    # name the same read-only bytes but remain distinct provenance addresses.
    try:
        label = str(p.relative_to(ROOT))
    except ValueError:
        label = str(p)
    raw = p.read_bytes()
    return dict(path=label, bytes=len(raw), sha256=sha256(raw).hexdigest())


def save(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')


def require_ready(path):
    ready = json.loads(Path(path).read_text())
    goal = json.loads(GOAL.read_text())
    if (ready.get('authorized_by') != 'root'
            or ready.get('root_ready') is not True
            or ready.get('all_prepublication_owners_closed') is not True
            or ready.get('actual_current_data') != goal['actual_current_data']
            or ready.get('automatic_promotions') != 0):
        raise ValueError('Root-reviewed installed current368 readiness required')
    for ref in ready['pins']:
        actual = pin(ROOT / ref['path'])
        if actual['bytes'] != ref['bytes'] or actual['sha256'] != ref['sha256']:
            raise ValueError('Changed installed-readiness pin: ' + ref['path'])
    old = json.loads((ROOT / ready['full_source293']['path']).read_text())
    if (old.get('status') != 'PASS' or old.get('request_count') != 293
            or old.get('all_actual_owners_closed') is not True):
        raise ValueError('Complete closed old293 owner required')
    if pin(ROOT / ready['full_source293']['path']) != ready['full_source293']:
        raise ValueError('Changed fullSource293 receipt')
    if pin(ROOT / goal['adjudication']['path']) != goal['adjudication']:
        raise ValueError('Changed independent scientific goals')
    return ready, goal


def run(args):
    ready, goal = require_ready(args.ready)
    kinds = {row['kind'] for row in goal['controls']}
    if args.kind not in kinds:
        raise ValueError('Unknown independently declared hostile')
    out = OWN / 'current-runtime-output-v1' / ('hostile-' + args.kind)
    if not out.is_dir() or (out / 'freeze.json').exists():
        raise ValueError('Fresh precreated append-only output route required')
    save(out / 'freeze.json', dict(goal=pin(GOAL), code=pin(Path(__file__).resolve()),
                                  readiness=pin(Path(args.ready).resolve()),
                                  kind=args.kind, automatic_promotions=0))
    sys.path.insert(0, str(ROOT / 'apoly'))
    backend = importlib.import_module('theory368_live_search_current')
    owner = None
    restore = None
    try:
        begin = time.perf_counter()
        owner = backend.AtlasObjectBoundSearch(use_catalogue=False,
                                               config=deepcopy(goal['actual_current_data']))
        initialized = time.perf_counter() - begin
        owner.verify()
        if len(owner.native._rules) != 427 or len(owner.native._interfaces) != 439:
            raise ValueError('Inherited native declarations changed')
        if args.kind == 'legacy-guard':
            cls = backend.legacy.AtlasObjectBoundSearch
            old = cls.__dict__['_runtime_invariants']
            cls._runtime_invariants = lambda self: True

            def restore():
                cls._runtime_invariants = old

            def exact():
                return cls.__dict__['_runtime_invariants'] is old

        elif args.kind == 'snapshot-method':
            cls = backend.planned_helper.VerifiedPinSnapshot
            old = cls.__dict__['check']
            cls.check = lambda self, *a, **k: True

            def restore():
                cls.check = old

            def exact():
                return cls.__dict__['check'] is old

        elif args.kind == 'external-path':
            source = owner._current365_source.external
            old = source.path
            source.path = 'theory367-external-sourcecards-v1.json'

            def restore():
                source.path = old

            def exact():
                return source.path == old and type(source.path) is type(old)

        elif args.kind == 'historical-inventory':
            inventory = owner._current365_source.parent.external.inventory
            old = deepcopy(inventory)
            inventory['automatic_promotions'] = 1

            def restore():
                inventory.clear()
                inventory.update(old)

            def exact():
                return inventory == old

        else:
            function = backend.current_source.Source.query
            old = function.__code__
            function.__code__ = (lambda self, question, **kw: {}). __code__

            def restore():
                function.__code__ = old

            def exact():
                return function.__code__ is old

        first = second = None
        try:
            try:
                owner.verify()
            except ValueError as exc:
                first = dict(type=type(exc).__name__, message=str(exc))
        finally:
            restore()
        try:
            owner.verify()
        except ValueError as exc:
            second = dict(type=type(exc).__name__, message=str(exc))
        receipt = dict(schema='Theory368InstalledFreshOwnerHostile-v1', kind=args.kind,
                       first_rejection=first, restoration_rejection=second,
                       restored_exactly=exact(), owner_failed=owner._failed,
                       snapshot_poisoned=owner._snapshot._poisoned,
                       initialization_seconds=initialized, native_rules=427,
                       native_interfaces=439, native_checker_calls=0,
                       full_questions_after_mutation=0, automatic_promotions=0,
                       goal=pin(GOAL), code=pin(Path(__file__).resolve()))
        passed = all((first, second, receipt['restored_exactly'],
                      receipt['owner_failed'], receipt['snapshot_poisoned']))
        owner.close()
        owner = None
        receipt.update(status='PASS' if passed else 'FAIL', owner_closed=True)
        save(out / 'receipt.json', receipt)
        print(receipt['status'], args.kind, flush=True)
        return 0 if passed else 1
    except BaseException as exc:
        save(out / 'failure.json', dict(status='FAIL', error_type=type(exc).__name__,
                                       error=str(exc), automatic_promotions=0))
        raise
    finally:
        if restore is not None:
            restore()
        if owner is not None:
            owner.close()
        gc.collect()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ready', required=True)
    parser.add_argument('--kind', required=True)
    raise SystemExit(run(parser.parse_args()))

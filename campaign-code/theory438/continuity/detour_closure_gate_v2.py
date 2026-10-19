#!/usr/bin/env python3
"""Theory438 closure type hardening over the unchanged reviewed v1 opening.

The historical helper and admitted opening remain byte-identical. This wrapper
adds exact nonboolean integer-zero checks for closure credit and the successor
execution view. It supplies no mathematical authority or successor opening.
"""
from pathlib import Path
import argparse
import json
import detour_gate_v1 as opening
from detour_gate_v1 import (ROOT, HERE, SCOPE_ID, ACTIVE, LANES, RECURRING,
    read_pin, all_pins, validate_effort, affected_ids, load_canonical,
    validate_scope, LedgerSnapshot, decode, encode, need, pin_bytes, contained)


def check(root, scope, snapshot, mode, *, canonical=None):
    if mode == 'closure':
        closure = scope.get('closure')
        need(type(closure) is dict, 'Actual closure evidence required')
        need(type(closure.get('deferred_execution_credit')) is int and
             closure['deferred_execution_credit'] == 0,
             'Deferred execution credit must be integer zero')
        successor = decode(read_pin(root, closure['successor_scope'], snapshot.overlay))
        need(type(successor.get('automatic_promotions')) is int and
             successor['automatic_promotions'] == 0,
             'Successor automatic promotions must be integer zero')
    return opening.check(root, scope, snapshot, mode, canonical=canonical)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('opening', 'closure'))
    parser.add_argument('--scope', required=True)
    parser.add_argument('--manifest-pin')
    parser.add_argument('--overlay-root')
    args = parser.parse_args()
    scope = decode(contained(ROOT, args.scope).read_bytes())
    manifest = decode(Path(args.manifest_pin).read_bytes()) if args.manifest_pin else None
    overlay = {}
    if args.overlay_root:
        base = Path(args.overlay_root)
        overlay = {str(f.relative_to(base)): f.read_bytes() for f in
                   (base / 'discovery-frontier/commitment-segments').glob('*') if f.is_file()}
    snapshot = LedgerSnapshot(ROOT, manifest, overlay=overlay)
    canonical, cache, before = load_canonical()
    result = check(ROOT, scope, snapshot, args.mode, canonical=canonical)
    snapshot.finish()
    need(cache.trail(cache.CHECKER) == before, 'Canonical checker changed during invocation')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Versioned segment-aware canonical commitment checker; coverage, never promotion.

Canonical source and the unmodified397v2 invocation-local cache are digest pinned.
The root-dependent closure branch is reproduced explicitly because canonical
closure reads its successor prefix from a hardcoded physical file. Every original
predicate is retained; only ledger transport and prefix validation are replaced.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import importlib.util
import json
import sys

from segmented_ledger_v1 import LedgerSnapshot, need, decode

ROOT = Path(__file__).resolve().parents[3]
CACHE_PATH = 'campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py'
CACHE_SHA256 = 'ec080fa48b7d365d8a1550247f736fcdeb62af84e21b998e77df7da89f10b339'


def load_canonical():
    path = ROOT / CACHE_PATH
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == CACHE_SHA256, 'Preserved397v2 cache changed')
    spec = importlib.util.spec_from_loader('_theory424_preserved_cache', loader=None)
    cache_module = importlib.util.module_from_spec(spec)
    cache_module.__file__ = str(path)
    sys.modules[spec.name] = cache_module
    exec(compile(raw, str(path), 'exec'), cache_module.__dict__)
    canonical, original_trail = cache_module.load_checker()
    return canonical, cache_module, original_trail


def validate_scope(canonical, snapshot, events, scope):
    opening = canonical.validate_scope(events, scope)
    snapshot.verify_prefix(scope['opening_prefix'], scope['opening_event_count'])
    return opening


def closure(canonical, snapshot, events, scope, changed_lines=()):
    """Exact original closure checks, with explicit evidence and successor reads.

    Mapping to canonical closure_check:
    * project(events, root): original event origin/evidence checks, unchanged.
    * closure_check(root=None): every mathematical/scheduling/coverage predicate.
    * below: all four lane pins, singleton successor, successor scope and prefix,
      latest-event count and exact pending partition from the original root branch.
    No root-dependent predicate is delegated to the root=None call.
    """
    root = snapshot.root
    canonical.project(events, root)
    validate_scope(canonical, snapshot, events, scope)
    result = canonical.closure_check(events, scope, None, changed_lines)
    for lane in ('prospective_search', 'source_mechanisms', 'atlas_publication', 'successor_scope'):
        for ref in scope['closure_evidence'][lane]:
            canonical.check_ref(root, ref)
    refs = scope['closure_evidence']['successor_scope']
    canonical.require(len(refs) == 1, 'require one complete successor scope')
    # Canonical check_ref has already checked this exact file's evidence digest.
    successor = decode(snapshot._small_file(refs[0]['path']))
    validate_scope(canonical, snapshot, events, successor)
    canonical.require(successor['opening_event_count'] == len(events),
                      'successor omits latest discoveries')
    canonical.require(set(successor['carried_commitment_ids']) == set(result['pending']),
                      'successor loses residuals')
    return result


def run(snapshot, command, scope_path=None, *, changed_lines=(), line=None):
    canonical, cache_module, before = load_canonical()
    root = snapshot.root
    events = list(snapshot.iter_events())
    pointer_path = root / 'research-frontier-current.json'
    maintained = decode(snapshot._small_file('research-frontier-current.json')) if pointer_path.exists() else {}
    scope_path = scope_path or maintained.get('commitment_scope', {}).get('path', canonical.SCOPE)
    scope = decode(snapshot._small_file(scope_path))
    cache = cache_module.EvidenceCache(canonical)
    with cache.installed():
        items = canonical.project(events, root)
        if command == 'list':
            result = dict(automatic_promotions=0, commitments=[
                {key:item[key] for key in ('commitment_id', 'status', 'question', 'next_action',
                                          'lines', 'dependencies', 'watch_lines', 'watch_inputs')}
                for item in items.values() if item['status'] != 'closed' and
                (not line or line in item['lines'])])
        elif command == 'validate':
            canonical.validate_historical_frontier(root)
            for key in ('frontier_manifest', 'scope', 'commitment_scope'):
                canonical.check_ref(root, maintained[key])
            validate_scope(canonical, snapshot, events, scope)
            result = dict(status='PASS', commitments=len(items),
                          pending=sum(i['status'] != 'closed' for i in items.values()),
                          all_pending_in_scope=True, campaign_executed=False, automatic_promotions=0)
        else:
            need(command == 'closure', 'Unknown commitment check')
            result = closure(canonical, snapshot, events, scope, changed_lines)
        cache.finish()
    snapshot.finish()
    need(cache_module.trail(cache_module.CHECKER) == before and
         sha256(cache_module.CHECKER.read_bytes()).hexdigest() == cache_module.EXPECTED_CHECKER_SHA256,
         'Canonical checker changed during invocation')
    need(sha256((ROOT / CACHE_PATH).read_bytes()).hexdigest() == CACHE_SHA256,
         'Preserved cache changed during invocation')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('list', 'validate', 'closure'))
    parser.add_argument('--scope')
    parser.add_argument('--manifest-pin', help='JSON file containing an exact versioned manifest pin; otherwise pin current alias')
    parser.add_argument('--changed-line', action='append', default=[])
    parser.add_argument('--line')
    args = parser.parse_args()
    manifest = decode(Path(args.manifest_pin).read_bytes()) if args.manifest_pin else None
    snapshot = LedgerSnapshot(ROOT, manifest)
    result = run(snapshot, args.command, args.scope, changed_lines=args.changed_line, line=args.line)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

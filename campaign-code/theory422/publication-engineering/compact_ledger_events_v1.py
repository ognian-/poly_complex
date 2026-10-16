"""Lossless references for NEW attempt events; never rewrite an old prefix.

The immutable full proposal remains the mathematical evidence. This adapter
does not change the official commitment checker or its scheduling predicates.
Publication must review the full proposal and call validate_suffix before
staging its actual append. Reading, imports and encoding never mutate files.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json

CAP = 100_000_000


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True, allow_nan=False).encode()


def _strict_pairs(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, 'Duplicate JSON member')
        out[key] = value
    return out


def decode(raw):
    return json.loads(raw, object_pairs_hook=_strict_pairs,
                      parse_constant=lambda _: need(False, 'Nonfinite JSON'))


def semantic(ref, pointer):
    return dict(manifest=deepcopy(ref), json_pointer=pointer,
                full_record_preserved=True)


def compact_event(full, index, proposal_pin):
    """Deterministic representation, with all original ordinary predicates."""
    need(type(index) is int and index >= 0, 'Invalid event occurrence')
    out = deepcopy(full)
    if full['event'] != 'attempt':
        return out
    need('exact_expanded_event' not in full, 'Cannot compact an already compact event')
    need(type(full.get('evidence')) is list and full['evidence'], 'Missing evidence')
    refs = []
    for ref in full['evidence']:
        need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256', 'json_pointer'},
             'Attempt evidence must retain its full row pointer in the proposal')
        bare = {k: ref[k] for k in ('path', 'bytes', 'sha256')}
        if bare not in refs:
            refs.append(bare)
    if proposal_pin not in refs:
        refs.append(deepcopy(proposal_pin))
    out['evidence'] = refs
    for field in ('next_action', 'revisit_triggers'):
        need(field in full and full[field], 'Missing original continuation field')
        out[field] = semantic(proposal_pin, f'/events/{index}/{field}')
    out['exact_expanded_event'] = semantic(proposal_pin, f'/events/{index}')
    out['exact_expanded_event']['expanded_sha256'] = sha256(canonical(full)).hexdigest()
    return out


def resolve_pointer(value, pointer):
    need(type(pointer) is str and (pointer == '' or pointer.startswith('/')), 'Invalid JSON pointer')
    for part in pointer.split('/')[1:]:
        # Reject malformed escapes rather than treating them as literal names.
        import re
        need(re.search(r'~(?![01])', part) is None, 'Invalid pointer escape')
        part = part.replace('~1', '/').replace('~0', '~')
        if type(value) is list:
            need(part == '0' or (part.isascii() and part.isdigit() and not part.startswith('0')),
                 'Noncanonical array occurrence')
            index = int(part)
            need(index < len(value), 'Array occurrence out of range')
            value = value[index]
        else:
            need(type(value) is dict and part in value, 'Missing pointer member')
            value = value[part]
    return value


def pinned_reader(root, read_bytes=None):
    """Supports publication's in-memory immutable plan as well as disk files."""
    root = Path(root).resolve()
    cache = {}

    def read_ref(ref, pointer=False):
        fields = {'path', 'bytes', 'sha256'} | ({'json_pointer'} if pointer else set())
        need(type(ref) is dict and set(ref) == fields, 'Unexpected reference fields')
        path = ref['path']
        need(type(path) is str and path and not Path(path).is_absolute() and
             '..' not in Path(path).parts and str(Path(path)) == path, 'Uncontained reference')
        p = root / path
        need(p.resolve().is_relative_to(root) and p.resolve() == p and not p.is_symlink(),
             'Reference must be a contained literal path')
        need(type(ref['bytes']) is int and 0 <= ref['bytes'] < CAP and
             type(ref['sha256']) is str and len(ref['sha256']) == 64, 'Invalid reference metadata')
        key = (path, ref['bytes'], ref['sha256'])
        if key not in cache:
            raw = read_bytes(path) if read_bytes is not None else p.read_bytes()
            need(type(raw) is bytes and len(raw) == ref['bytes'] and
                 sha256(raw).hexdigest() == ref['sha256'], 'Changed pinned input: ' + path)
            data = gzip.decompress(raw) if path.endswith('.gz') else raw
            cache[key] = decode(data)
        value = cache[key]
        return resolve_pointer(value, ref['json_pointer']) if pointer else value

    return read_ref


def validate_suffix(original_prefix, proposal_pin, compact_events, root,
                    read_bytes=None):
    """Check actual new evidence, exact expansion, sequence, and decimal cap.

    The caller supplies the actual current ledger bytes, not a forecast. The
    proposal's prefix pins those complete bytes. Existing rows stay byte exact.
    Additional row metadata is checked here; the official check_ref predicate
    still has precisely its old path/SHA scope.
    """
    need(type(original_prefix) is bytes and original_prefix.endswith(b'\n'), 'Invalid ledger prefix')
    read_ref = pinned_reader(root, read_bytes)
    proposal = read_ref(proposal_pin)
    need(type(proposal) is dict and set(proposal) == {'original_prefix', 'events'},
         'Unexpected full proposal schema')
    need(proposal['original_prefix'] == dict(path='discovery-frontier/commitments-v1.jsonl',
         bytes=len(original_prefix), sha256=sha256(original_prefix).hexdigest()),
         'Full proposal does not pin the current original prefix')
    full = proposal['events']
    need(type(full) is list and full and type(compact_events) is list and
         len(full) == len(compact_events), 'Event count differs')
    opening_count = len(original_prefix.splitlines())
    last = decode(original_prefix.splitlines()[-1])
    need(last['sequence'] == opening_count, 'Original prefix sequence endpoint differs')
    parents = set()
    checked_rows = 0
    ordinary = set()
    for i, (event, compact) in enumerate(zip(full, compact_events)):
        need(type(event) is dict and event.get('sequence') == opening_count + i + 1,
             'New event sequence differs')
        need(compact == compact_event(event, i, proposal_pin), 'Lossless event representation differs')
        if event['event'] != 'attempt':
            need(event['event'] == 'change' and i == 0, 'Only initial change and attempts permitted')
            for ref in event.get('evidence', []):
                read_ref(ref)
            continue
        cid = event.get('commitment_id')
        need(type(cid) is str and cid and cid not in parents, 'Duplicate or invalid parent')
        parents.add(cid)
        need(event.get('adjudicated_by') == 'root' and event.get('full_parent_closed') is False and
             type(event.get('automatic_promotions')) is int and event['automatic_promotions'] == 0,
             'Unexpected authority or parent closure')
        need(event.get('outcome') == 'partial', 'Broader completion needs a separate reviewed policy')
        for ref in event['evidence']:
            row = read_ref(ref, pointer=True)
            need(type(row) is dict and row.get('commitment_id') == cid,
                 'Coverage row belongs to a different parent')
            ordinary.add((ref['path'], ref['sha256']))
            checked_rows += 1
        need({(r['path'], r['sha256']) for r in event['evidence']} <=
             {(r['path'], r['sha256']) for r in compact['evidence']},
             'Original ordinary evidence predicate lost')
    suffix = b''.join(canonical(e) + b'\n' for e in compact_events)
    need(len(original_prefix) + len(suffix) < CAP, 'Actual new ledger exceeds decimal100MB cap')
    return dict(status='PASS', original_prefix=proposal['original_prefix'], full_proposal=proposal_pin,
                events=len(full), attempts=len(parents), checked_coverage_rows=checked_rows,
                original_ordinary_predicates=len(ordinary), full_expansion_equal=True,
                original_prefix_preserved=True, suffix_bytes=len(suffix),
                new_ledger_bytes=len(original_prefix) + len(suffix),
                automatic_promotions=0), suffix


def expand_event(compact, root, read_bytes=None):
    """Read-only human/CLI expansion, validating the exact compact event."""
    if 'exact_expanded_event' not in compact:
        return deepcopy(compact)
    ref = compact['exact_expanded_event']
    need(type(ref) is dict and set(ref) == {'manifest', 'json_pointer',
         'full_record_preserved', 'expanded_sha256'} and ref['full_record_preserved'] is True,
         'Invalid expansion reference')
    parts = ref['json_pointer'].split('/')
    need(len(parts) == 3 and parts[0] == '' and parts[1] == 'events' and
         (parts[2] == '0' or (parts[2].isascii() and parts[2].isdigit() and
                             not parts[2].startswith('0'))), 'Invalid event occurrence pointer')
    read_ref = pinned_reader(root, read_bytes)
    proposal = read_ref(ref['manifest'])
    full = resolve_pointer(proposal, ref['json_pointer'])
    need(compact == compact_event(full, int(parts[2]), ref['manifest']),
         'Compact event does not equal its pinned original')
    return deepcopy(full)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', default='discovery-frontier/commitments-v1.jsonl')
    parser.add_argument('--sequence', required=True, type=int)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    need(args.sequence > 0, 'Positive sequence required')
    found = None
    with (root / args.ledger).open('rb') as stream:
        for raw in stream:
            event = decode(raw)
            if event.get('sequence') == args.sequence:
                need(found is None, 'Duplicate sequence')
                found = event
    need(found is not None, 'Sequence not found')
    print(json.dumps(expand_event(found, root), indent=2, sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()

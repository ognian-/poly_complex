"""423 compact-event predicates with explicit logical prefix and per-segment cap.

Only the prefix address and physical size accounting change. This imports the
pinned423 codec unchanged; full proposals and root admission remain mandatory.
"""
from hashlib import sha256
import importlib.util
from pathlib import Path
from segmented_ledger_v1 import CAP, need

ROOT = Path(__file__).resolve().parents[3]
CODEC_PATH = 'campaign-code/theory423/publication-engineering/compact_ledger_events_v1.py'
CODEC_SHA256 = '58b3392527232d3d451b0d48d4bfe14e72e2db5bdb8aba9649f5cbf4e58ca956'


def load_codec():
    path = ROOT / CODEC_PATH
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == CODEC_SHA256, 'Preserved423 compact codec changed')
    spec = importlib.util.spec_from_loader('_theory424_preserved_codec', loader=None)
    codec = importlib.util.module_from_spec(spec)
    codec.__file__ = str(path)
    exec(compile(raw, str(path), 'exec'), codec.__dict__)
    return codec


def validate_suffix(snapshot, proposal_pin, compact_events, read_bytes=None):
    codec = load_codec()
    read_ref = codec.pinned_reader(snapshot.root, read_bytes)
    proposal = read_ref(proposal_pin)
    need(type(proposal) is dict and set(proposal) == {'original_prefix', 'events'},
         'Unexpected full proposal schema')
    prefix = snapshot.prefix()
    need(proposal['original_prefix'] == prefix,
         'Full proposal does not pin the selected logical prefix')
    full = proposal['events']
    need(type(full) is list and full and type(compact_events) is list and
         len(full) == len(compact_events), 'Event count differs')
    opening_count = prefix['events']
    parents = set()
    checked_rows = 0
    ordinary = set()
    for i, (event, compact) in enumerate(zip(full, compact_events)):
        need(type(event) is dict and event.get('sequence') == opening_count+i+1,
             'New event sequence differs')
        need(compact == codec.compact_event(event, i, proposal_pin),
             'Lossless event representation differs')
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
    suffix = b''.join(codec.canonical(e)+b'\n' for e in compact_events)
    need(len(suffix) < CAP, 'Actual new physical segment reaches decimal100MB cap')
    snapshot.finish()
    return dict(status='PASS', original_prefix=prefix, full_proposal=proposal_pin,
                events=len(full), attempts=len(parents), checked_coverage_rows=checked_rows,
                original_ordinary_predicates=len(ordinary), full_expansion_equal=True,
                original_prefix_preserved=True, suffix_bytes=len(suffix),
                new_ledger_bytes=prefix['bytes']+len(suffix), physical_segment_cap=CAP,
                automatic_promotions=0), suffix

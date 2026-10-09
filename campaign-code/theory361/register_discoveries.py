"""Append advisory discoveries immediately; never promote their conclusions."""
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'theory361-discovery-events-v1.jsonl'
SCOPE = json.loads((ROOT / 'campaign-code/theory361/execution-scope.json').read_text())
IDS = {q['commitment_id'] for q in SCOPE['questions']}


def pin(name):
    p = ROOT / name
    raw = p.read_bytes()
    return {'path': name, 'sha256': sha256(raw).hexdigest(), 'bytes': len(raw)}


events = [
    dict(facet_id='t361-complete-root-pair-graph-products',
         parents=['affine-pochhammer-full-period-producer', 'poly-affine-period-compactification',
                  'poly-snc-integral-weight-comparison', 'compiler-global-retained-choice',
                  'hodge-cubic329-producer-growth', 'ricci-integral-period-heat-bridge'],
         hypothesis='All ten closed integral graph loops on the nine-sheet cubic root-pair curve, including meridians and infinity, give actual nested products into the original affine X; test their native integral lattice against the preceding index729.',
         first_origin='Fresh Theory361 period-frontier advisory construction following three frozen current-backend questions.',
         evidence=[pin('campaign-code/theory361/period-frontier/prospective-v1.json')],
         next_action='Compute every projective placement, reconstruct signed native pushforwards independently, and compare generated Smith lattice with the existing84-dimensional native lattice and pure-weight index3^73.',
         guards=['actual maps and seams, not formal saturated vectors', 'full graph boundary zero over Z',
                 'primitive lattice result undecided', 'affine cycle is not a standing Hodge cycle',
                 '729 and3^73 are distinct defects']),
    dict(facet_id='t361-actual-deck-crossed-carrier-seams',
         parents=['rdic-normalized-diffuse-gamma', 'gamma-native-finite-ancilla',
                  'poly-log-metric-cell-adapter', 'object-jacobian-metric-gamma-rdic',
                  'ricci-spectral-rdic-bridge', 'compiler-global-retained-choice',
                  'gamma-diffuse-torus-subordination', 'cosine-metric-gamma-native-adapter'],
         hypothesis='The three actual phase-torus branches carry a free C3^4 action preserving the full logarithmic metric measure. Its finite crossed product may supply an actual trace-preserving diffuse matrix map, while measurable fundamental-domain projectors fail the geometric H1 domain.',
         first_origin='Theory361 root prospective question, current-backend source retrieval, and actual torus-domain investigation.',
         evidence=[pin('campaign-code/theory361/root-search/question-freeze.json'),
                   pin('campaign-code/theory361/root-search/retrieval.json')],
         next_action='Derive actual matrix units, trace and deck Gamma transfer; prove geometric seam matching and the distinct finite/deck versus geometric form domains with a discontinuous-projector hostile.',
         guards=['all three branches required', 'normalized metric probability state',
                 'diffuse centre is retained; no factor claim', 'measurable selector is not a smooth trivialization',
                 'original-clock subordination is nonlinear in summed generators',
                 'no optimal entropy, global affine metric, or standing benchmark output']),
]
existing = set()
if OUT.exists():
    existing = {json.loads(line)['facet_id'] for line in OUT.read_text().splitlines()}
with OUT.open('a') as stream:
    for event in events:
        assert set(event['parents']) <= IDS, set(event['parents']) - IDS
        if event['facet_id'] in existing:
            continue
        event.update(schema='Theory361DiscoveryEvent-v1', authority='advisory-candidate',
                     status='pending-receiver-local-adjudication', automatic_promotions=0,
                     broad_parents_closed=False)
        stream.write(json.dumps(event, sort_keys=True) + '\n')
print('Persistent pending discovery events:', len(events))

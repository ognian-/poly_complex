"""Persist frozen advisory candidates and every affected full parent.

Only root adjudication can change authority. This recovery queue neither
installs ports nor closes a parent.
"""
import json
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / 'theory361-discovery-events-v1.jsonl'
IDS = {r['commitment_id'] for r in json.loads((ROOT / 'campaign-code/theory361/execution-scope.json').read_text())['questions']}


def read(name):
    return json.loads((ROOT / name).read_text())


def pin(name):
    raw = (ROOT / name).read_bytes()
    return dict(path=name, sha256=sha256(raw).hexdigest(), bytes=len(raw))


events = []
group = read('campaign-code/theory361/work2-frontier/advisory-packet.json')
for result in group['results']:
    events.append(dict(facet_id=result['id'], parents=result['parents'],
                       hypothesis=result['result'], guards=result['guards'],
                       evidence=result['evidence'], next_action=result['remaining'],
                       first_origin='Fresh Work2 frontier following frozen questions/current queries/source and exact probe.',
                       packet=pin('campaign-code/theory361/work2-frontier/manifest.json')))

period = read('campaign-code/theory361/period-frontier/advisory-packet.json')
attachments = [
    ['affine-pochhammer-full-period-producer', 'poly-affine-period-compactification',
     'hodge-cubic329-producer-growth', 'compiler-global-retained-choice', 'ricci-integral-period-heat-bridge'],
    ['poly-snc-integral-weight-comparison', 'retained-splitting-parallel-transfer',
     'compiler-global-retained-choice', 'poly-affine-period-compactification'],
    ['poly-affine-period-compactification', 'poly-snc-integral-weight-comparison',
     'compiler-global-retained-choice', 'hodge-kuga-satake-tensor', 'affine-pochhammer-full-period-producer'],
    ['affine-pochhammer-full-period-producer', 'poly-affine-period-compactification',
     'hodge-cubic329-producer-growth', 'compiler-gale-higher-target-cycle-producer'],
]
for result, parents in zip(period['discoveries'], attachments):
    events.append(dict(facet_id=result['facet_id'], parents=parents,
                       hypothesis=result['result'], guards=result.get('guards', [])+[result['nonclaim']],
                       evidence=[pin('campaign-code/theory361/period-frontier/'+path) for path in result['evidence']],
                       next_action=period['strongest_successor'],
                       first_origin='Fresh complete root-curve producer and retained lattice/compactification investigations.',
                       packet=pin('campaign-code/theory361/period-frontier/manifest.json')))

corpus = read('campaign-code/theory361/corpus/advisory-by-question.json')
controls = read('campaign-code/theory361/corpus/receiver-probes.json')['results']
for result in controls:
    slug = result.get('id', result.get('control_id'))
    assert slug, result.keys()
    parents = [r['commitment_id'] for r in corpus['rows'] if slug in r['exact_receiver_control_ids']]
    if not parents:
        continue
    events.append(dict(facet_id='t361-source-'+slug, parents=parents,
                       hypothesis='Fresh exact source-receiver control: '+slug,
                       guards=['selected source mechanism and explicit native receiver remain distinct',
                               'full parents and inherited facets remain pending'],
                       evidence=[pin('campaign-code/theory361/corpus/receiver-probes.json'),
                                 pin('campaign-code/theory361/corpus/receiver-probes-proof.md')],
                       next_action='Independently adjudicate this exact control and each full receiver question; bind a native adapter only when its actual producer and guards are supplied.',
                       first_origin='Fresh all63 corpus questions→retrieval→selected proof→prospective local probe.',
                       packet=pin('campaign-code/theory361/corpus/manifest.json')))

existing = {json.loads(line)['facet_id'] for line in QUEUE.read_text().splitlines()}
with QUEUE.open('a') as out:
    for event in events:
        assert event['parents'] and set(event['parents']) <= IDS
        if event['facet_id'] in existing:
            continue
        event.update(schema='Theory361DiscoveryEvent-v1', authority='advisory-candidate',
                     status='pending-receiver-local-adjudication', automatic_promotions=0,
                     broad_parents_closed=False)
        out.write(json.dumps(event, sort_keys=True)+'\n')
print('Collected sealed candidate facets:', len(events))

"""Append the separately reviewed four-colour constructor to frozen candidates."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory392/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    p = Path(p)
    p = p if p.is_absolute() else R/p
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())

old = read(D+'root/proposed-service-registry-v1.json')
s = read(D+'integral-history/service-proposals-v1.json')['services'][0]
row = dict(id=s['id'], name='Actual four-colour Conduche paths and the original cubical torus section',
           input_schema=s['input_schema'], output_schema=s['output_schema'],
           implementation=pin(s['script']['path']), arguments=['--input', '{input}'],
           environment='python', dependencies=[],
           evidence=[pin(D+'integral-history/'+p) for p in
                     ['integral-derivations-v1.md', 'service-proposals-v1.json', 'validation-v1.json']],
           guards=[s['guard'], 'The declared componentwise path construction supplies finite cubical cells and a chosen branch-zero section; the original globular map remains missing.',
                   'The higher-rank graph and phase components are retained. No global irreducibility, canonical metric contraction, native Source composition or physical-generator map follows.'],
           positive_example=pin(s['positive_input']['path']), changed_example=pin(s['changed_input']['path']),
           hostile_example=pin(s['hostile_input']['path']), max_input_bytes=4000,
           timeout_seconds=30, capability='checked-instance', native_source_port=False,
           native_composable=False, automatic_promotions=0, source_mechanisms=[],
           command='python3 apoly/checked_source_service_qualified.py execute '+s['id']+' --input PATH.json',
           authority='Candidate bounded exact constructor; geometric section argument has separate written authority. Root admission pending.')
if row['id'] in {r['id'] for r in old['services']}:
    raise ValueError('Duplicate candidate identity')
out = dict(old, previous_candidate=pin(D+'root/proposed-service-registry-v1.json'),
           new_services=4, services=old['services']+[row])
target = R/(D+'root/proposed-service-registry-v2.json')
raw = (json.dumps(out, sort_keys=True, indent=2)+'\n').encode()
if target.exists() and target.read_bytes() != raw:
    raise ValueError('Frozen v2 changed')
target.write_bytes(raw)
print(f'{len(out["services"])} total, four new bounded candidates, no admission')

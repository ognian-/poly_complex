"""Freeze bounded contract proposals; this performs no service admission."""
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
def freeze(p, value):
    raw = (json.dumps(value, indent=2, sort_keys=True)+'\n').encode()
    target = R/p
    if target.exists() and target.read_bytes() != raw:
        raise ValueError('Frozen proposal changed: '+p)
    target.write_bytes(raw)

rows = []
def add(sid, name, script, inschema, outschema, positive, changed, hostile, deps, evidence, guards):
    rows.append(dict(id=sid, name=name, input_schema=inschema, output_schema=outschema,
                     implementation=pin(script), arguments=['--input', '{input}'], environment='sage',
                     dependencies=[pin(p) for p in sorted(set(deps)) if p != script],
                     evidence=[pin(p) for p in evidence], guards=guards,
                     positive_example=pin(positive), changed_example=pin(changed), hostile_example=pin(hostile),
                     max_input_bytes=4000, timeout_seconds=120, capability='checked-instance',
                     native_source_port=False, native_composable=False, automatic_promotions=0,
                     source_mechanisms=[],
                     command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',
                     authority='Candidate exact finite checker; infinite analytic and geometric statements have separate written authority. Root admission pending.'))

closure = read('campaign-code/theory390/root/cube-dependency-closure-v1.json')
deps = ['campaign-code/theory361/run-python.sh',
        D+'root/periodic_scale_gluing_v1.py', D+'root/cylinder_jones_tower_v1.py',
        'campaign-code/theory391/root/adjacent_cube_gluing_v1.py']
deps += [p['path'] for p in closure['repository_modules']] + closure['explicit_data']
for proposal in read(D+'root/service-proposals-v1.json')['services']:
    periodic = proposal['service_id'] == 't392-periodic-cube-scale-gluing'
    add(proposal['service_id'],
        'Actual periodic Work2 cube scales and primitive integral repair' if periodic else
        'Retained Markov cylinder expectations and three basic-construction steps',
        proposal['implementation']['path'], proposal['input_schema'], proposal['output_schema'],
        proposal['positive_input']['path'], proposal['changed_input']['path'], proposal['hostile_input']['path'],
        deps, [D+'root/root-derivations-v1.md', proposal['validation']['path']],
        ['Actual finite addressed periodic subcomplex only; full85/95 attachment remains missing.',
         'Integral primitive section retains a basepoint and differs from Haar averaging.'] if periodic else
        ['Finite binary state with strictly positive rational transitions; cylinder and Jones towers remain distinct.',
         'Unequal state produces a nonfactor central first Watatani index and a nontracial dual matrix state.',
         'No connected-cube equivalence, physical-generator map or cup/Floer adapter.'])

s = read(D+'analytic/callable-contracts-v1.json')['services'][0]
add(s['id'], 'Exact quadratic-field canonical Pearson–Bellissard state and Haar spectrum',
    D+'root/quadratic_pb_service_v1.py', s['schema'], 'Theory392QuadraticPBResult-v1',
    s['valid_input']['path'], s['valid_changed_input']['path'], s['hostile_pairs'][0]['input']['path'],
    ['campaign-code/theory361/run-python.sh', D+'analytic/quadratic_pb_v1.py',
     'apoly/checked_source_service_qualified.py', 'apoly/checked_source_service.py'],
    [D+'analytic/primary-proofs-v1.md', D+'analytic/callable-contracts-v1.json',
     D+'root/experiments/quadratic-service-validation-v1.json'],
    [s['domain'], s['guards'], 'Exact bounded finite check; canonical infinite zeta state and closed form require the separate written proof.',
     'Two rational coefficient strings per quadratic field value, each at most128bits; no native physical-event or independent-stream cast.'])
oldpath = 'atlas-deltas/theory391/checked-source-services-v1.json'
old = read(oldpath)
freeze(D+'root/proposed-service-registry-v1.json',
       dict(schema='Theory392CandidateCheckedServiceRegistry-v1', previous_registry=pin(oldpath),
            inherited_services=len(old['services']), new_services=len(rows), services=old['services']+rows,
            receiver_qualifications=old['receiver_qualifications'],
            required_qualification_service_ids=old['required_qualification_service_ids'],
            root_adjudicated=False, automatic_promotions=0, native_ports=0))
print(f'Frozen {len(rows)} new candidate contracts; {len(old["services"])+len(rows)} total; none newly admitted.')

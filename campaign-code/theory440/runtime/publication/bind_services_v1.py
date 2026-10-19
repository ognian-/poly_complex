#!/usr/bin/env python3
"""Freeze supplied checker bindings and emit advisory contracts, never admission."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
from publish_admitted_v1 import ROOT, HERE, pin, contained, need, encode


def write_once(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists() or path.read_bytes() == raw, 'Binding already differs: choose a versioned implementation')
    if not path.exists():
        path.write_bytes(raw)


def bind(bindings_path):
    binding_raw = contained(bindings_path).read_bytes()
    bindings = json.loads(binding_raw)
    need(bindings['schema'] == 'Theory440ServiceBindings-v1' and type(bindings['automatic_promotions']) is int and bindings['automatic_promotions'] == 0,
         'Wrong advisory binding schema')
    rows = bindings['services']
    need(1 <= len(rows) <= 4 and len({r['id'] for r in rows}) == len(rows), 'One to four distinct bindings required')
    specs = {}
    for r in rows:
        need(r['id'].startswith('t440-') and all(type(x) is str for x in r['arguments']), 'Wrong literal child binding')
        need(not set(r['required_input_keys']) & set(r.get('optional_input_keys', [])), 'Required and optional fields must be disjoint')
        specs[r['id']] = dict(child=pin(r['child']), dependencies=[pin(p) for p in r['dependency_paths']],
            input_schema=r['input_schema'], child_output_schema=r['child_output_schema'],
            required_input_keys=r['required_input_keys'], optional_input_keys=r.get('optional_input_keys', []),
            arguments=r['arguments'], output_file=r['output_file'],
            child_success_status=r.get('child_success_status', 'PASS'),
            child_reject_status=r.get('child_reject_status', 'REJECT'),
            child_success_accepted=r.get('child_success_accepted', True),
            child_reject_accepted=r.get('child_reject_accepted', False),
            child_reject_output_schema=r.get('child_reject_output_schema', r['child_output_schema']),
            child_success_channel=r.get('child_success_channel', 'stdout'),
            child_reject_channel=r.get('child_reject_channel', 'stdout'))
    spec_raw = encode(dict(schema='Theory440ServiceSpecifications-v1', services=specs, automatic_promotions=0))
    spec_path = HERE / 'services/specifications-v1.json'
    write_once(spec_path, spec_raw)
    wrapper_path = HERE / 'services/checked_services_v1.py'
    wrapper = (HERE / 'services/checked_services_template_v1.py').read_text()
    unbound = "SPEC_SHA256 = 'UNBOUND-UNTIL-RECEIVER-SPECIFICATIONS-ARE-FROZEN'"
    bound = "SPEC_SHA256 = '" + sha256(spec_raw).hexdigest() + "'"
    need(unbound in wrapper, 'Immutable wrapper template must remain unbound')
    write_once(wrapper_path, wrapper.replace(unbound, bound).replace('specifications-v1.json', 'specifications-v1.json').encode())
    candidates = []
    for r in rows:
        specification = specs[r['id']]
        need(r['guards'] and r['authority'] and r['hostile_paths'], 'Actual guards, authority and hostiles required')
        dependencies = [pin(str(spec_path.relative_to(ROOT))), specification['child'], *specification['dependencies']]
        evidence = list(dict.fromkeys([r['positive_path'], r['changed_path'], *r.get('additional_valid_paths', []), *r['hostile_paths'], *r['evidence_paths']]))
        candidates.append(dict(id=r['id'], name=r['name'], capability='checked-instance', environment='python',
            implementation=pin(str(wrapper_path.relative_to(ROOT))), arguments=[r['id'], '{input}'],
            input_schema=r['input_schema'], output_schema='Theory440CheckedServiceResponse-v1',
            max_input_bytes=65536, timeout_seconds=260, dependencies=dependencies,
            evidence=[pin(p) for p in evidence], positive=pin(r['positive_path']), changed=pin(r['changed_path']),
            hostiles=[pin(p) for p in r['hostile_paths']],
            additional_valid=[pin(p) for p in r.get('additional_valid_paths', [])],
            guards=r['guards'], authority=r['authority'],
            root_adjudicated=False, native_composable=False, native_source_port=False, automatic_promotions=0))
    output = HERE / 'candidate-services-v1.json'
    write_once(output, encode(dict(schema='Theory440CandidateServices-v1', services=candidates,
        bindings=pin(bindings_path), root_adjudicated=False, automatic_promotions=0,
        authority='Advisory bindings only; root selection and actual runtime review required.')))
    need(contained(bindings_path).read_bytes() == binding_raw, 'Bindings changed during construction')
    return pin(str(output.relative_to(ROOT)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bindings', required=True)
    args = parser.parse_args()
    print(json.dumps(bind(args.bindings), indent=2))

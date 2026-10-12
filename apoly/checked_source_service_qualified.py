"""Versioned checked-source dispatch with mandatory current receiver qualifications.

Historical implementations and contracts remain exact evidence. A V2 registry
prevents the legacy dispatcher from silently ignoring a current correction.
No execution proves a missing receiver map or promotes an atlas record.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
try:
    from . import checked_source_service as core
except ImportError:
    import checked_source_service as core

ROOT = core.ROOT


def strict_input(data):
    """Preserve direct checker rejection of duplicate keys and non-JSON numbers."""
    def object_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Duplicate input key: ' + key)
            result[key] = value
        return result
    def invalid_constant(value):
        raise ValueError('Non-JSON numeric constant: ' + value)
    return json.loads(data, object_pairs_hook=object_pairs,
                      parse_constant=invalid_constant)


def load(config):
    raw = Path(config).read_bytes()
    configuration = json.loads(raw)
    spec = configuration['checked_source_services']
    manifest = json.loads(core.read_pin(spec['manifest']))
    admission = json.loads(core.read_pin(spec['admission']))
    if (manifest.get('schema') != 'CheckedSourceServiceRegistry-v2'
            or admission.get('schema') != 'CheckedSourceServiceAdmission-v1'
            or admission.get('adjudicated_by') != 'root'
            or admission.get('status') != 'ADMITTED-CHECKED-INSTANCES'
            or any(type(x.get('automatic_promotions')) is not int
                   or x['automatic_promotions'] != 0 for x in (spec, manifest, admission))):
        raise ValueError('Explicit root V2 checked-instance admission required')
    rows = manifest['services']
    decisions = {x['id']: x for x in admission['decisions']}
    if (len(decisions) != len(admission['decisions'])
            or len({r['id'] for r in rows}) != len(rows)
            or set(decisions) != {r['id'] for r in rows}):
        raise ValueError('Duplicate or mismatched service identity')
    for row in rows:
        if (sha256(core.canonical(row)).hexdigest() != decisions[row['id']]['record_sha256']
                or row.get('capability') != 'checked-instance'
                or row.get('native_source_port') is not False
                or type(row.get('automatic_promotions')) is not int
                or row['automatic_promotions'] != 0):
            raise ValueError('Service exceeds its admitted boundary')
        if (type(row.get('max_input_bytes')) is not int
                or not 1 <= row['max_input_bytes'] <= 10000000
                or type(row.get('timeout_seconds')) is not int
                or not 1 <= row['timeout_seconds'] <= 300
                or type(row.get('arguments')) is not list
                or any(type(x) is not str for x in row['arguments'])):
            raise ValueError('Invalid admitted execution budget')
        for evidence in [row['implementation'], *row['evidence'], *row['dependencies']]:
            core.read_pin(evidence)
    qdoc = json.loads(core.read_pin(manifest['receiver_qualifications']))
    if (qdoc.get('schema') != 'CheckedSourceReceiverQualifications-v1'
            or qdoc.get('adjudicated_by') != 'root'
            or qdoc.get('root_adjudicated') is not True
            or type(qdoc.get('automatic_promotions')) is not int
            or qdoc['automatic_promotions'] != 0):
        raise ValueError('Receiver qualifications lack root admission')
    quals = {q['service_id']: q for q in qdoc['qualifications']}
    required = manifest['required_qualification_service_ids']
    if (len(quals) != len(qdoc['qualifications']) or type(required) is not list
            or len(required) != len(set(required)) or set(required) != set(quals)
            or not set(quals) <= set(decisions)):
        raise ValueError('Missing, duplicate or unknown receiver qualification')
    for sid, q in quals.items():
        if (q['service_record_sha256'] != decisions[sid]['record_sha256']
                or type(q.get('current_receiver_scope')) is not str
                or not q['current_receiver_scope'].strip()
                or type(q.get('affected_output_fields')) is not list
                or not q['affected_output_fields']
                or any(type(k) is not str for k in q['affected_output_fields'])
                or q.get('historical_output_requires_qualification') is not True
                or q.get('original_cyclic_same_reference_claim_valid') is not False):
            raise ValueError('Invalid or stale receiver qualification: ' + sid)
        for evidence in q['evidence']:
            core.read_pin(evidence)
    return rows, dict(path=str(Path(config).resolve()), sha256=sha256(raw).hexdigest()), spec, quals


def qualify_result(result, qualification):
    """Expose corrected scope without rewriting historical checker arithmetic."""
    result = dict(result, schema='CheckedSourceServiceInvocation-v2')
    if qualification is None:
        result['current_receiver_qualification'] = None
        return result
    result['current_receiver_qualification'] = qualification
    raw = result.pop('output')
    result['historical_checker_output'] = raw
    if result['status'] in ('checked', 'checked-partial'):
        fields = set(qualification['affected_output_fields'])
        result['output'] = dict(
            schema='ReceiverQualifiedCheckedOutput-v1',
            current_receiver_scope=qualification['current_receiver_scope'],
            unchanged_scoped_fields={k: v for k, v in raw.items() if k not in fields and k != 'schema'},
            separately_scoped_receiver_fields={k: v for k, v in raw.items() if k in fields},
            original_cyclic_same_reference_claim_valid=False,
            historical_output_requires_qualification=True,
            automatic_promotions=0)
    else:
        result['output'] = raw
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', default=str(ROOT / 'search-current.json'))
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('list'); p.add_argument('--query', default='')
    p = sub.add_parser('execute'); p.add_argument('service'); p.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        rows, config, spec, quals = load(args.config)
        if args.command == 'list':
            tokens = set(args.query.casefold().split())
            matches = []
            for row in rows:
                current = dict(row) if row['id'] not in quals else dict(
                    id=row['id'], name=row['name'], capability=row['capability'],
                    current_receiver_qualification=quals[row['id']], historical_service_contract=row)
                if all(t in core.canonical(current).decode().casefold() for t in tokens):
                    matches.append(current)
            print(json.dumps(dict(schema='CheckedSourceServiceDiscovery-v2', configuration=config,
                                  matches=matches, automatic_promotions=0,
                                  execution_requires_literal_input=True), indent=2, sort_keys=True))
            return 0
        matches = [r for r in rows if r['id'] == args.service]
        if len(matches) != 1:
            raise ValueError('Unknown exact checked-service identity')
        data = Path(args.input).read_bytes()
        if len(data) > matches[0]['max_input_bytes']:
            raise ValueError('Input byte budget')
        result, code = core.execute(matches[0], strict_input(data))
        result = qualify_result(result, quals.get(args.service))
        if load(args.config) != (rows, config, spec, quals):
            raise ValueError('Service policy changed during execution')
        print(json.dumps(dict(result, configuration=config), indent=2, sort_keys=True))
        return code
    except subprocess.TimeoutExpired as error:
        print(json.dumps(dict(status='budget-stop', reason=str(error),
                              mathematical_obstruction_claimed=False, automatic_promotions=0)), file=sys.stderr)
        return 3
    except (OSError, ValueError, KeyError, TypeError, RecursionError,
            subprocess.SubprocessError) as error:
        print(json.dumps(dict(status='rejected', reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())

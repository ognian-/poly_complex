"""Expose admitted contract guards beside every checked-service execution.

Retains the qualified dispatcher's input checks, arithmetic, qualifications and
exit codes. Contract context is evidence, not an additional promotion boundary.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
try:
    from . import checked_source_service_qualified as previous
except ImportError:
    import checked_source_service_qualified as previous

core = previous.core
ROOT = previous.ROOT

def load(config):
    raw = Path(config).read_bytes()
    document = json.loads(raw)
    spec = document['checked_source_services']
    if spec.get('admitted_context_in_execute') is not True:
        raise ValueError('Explicit contract-context configuration required')
    expected = [Path(__file__).resolve(), Path(previous.__file__).resolve(),
                Path(core.__file__).resolve()]
    dependencies = [spec['dispatcher'], *spec['context_frontend_dependencies']]
    if [ROOT / p['path'] for p in dependencies] != expected:
        raise ValueError('Exact frontend, qualified loader and core pins required')
    for p in dependencies:
        core.read_pin(p)
    loaded = previous.load(config)
    if Path(config).read_bytes() != raw:
        raise ValueError('Configuration changed during load')
    return loaded

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',default=str(ROOT/'search-current.json'))
    sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('list');p.add_argument('--query',default='')
    p=sub.add_parser('execute');p.add_argument('service');p.add_argument('--input',required=True)
    args=parser.parse_args()
    try:
        rows,configuration,spec,quals=load(args.config)
        if args.command=='list':
            tokens=set(args.query.casefold().split());matches=[]
            for row in rows:
                current=dict(row) if row['id'] not in quals else dict(
                    id=row['id'],name=row['name'],capability=row['capability'],
                    current_receiver_qualification=quals[row['id']],historical_service_contract=row)
                if all(t in core.canonical(current).decode().casefold() for t in tokens):matches.append(current)
            print(json.dumps(dict(schema='CheckedSourceServiceDiscovery-v2',configuration=configuration,
                matches=matches,automatic_promotions=0,execution_requires_literal_input=True),indent=2,sort_keys=True))
            return 0
        matches=[r for r in rows if r['id']==args.service]
        if len(matches)!=1:raise ValueError('Unknown exact checked-service identity')
        row=matches[0];data=Path(args.input).read_bytes()
        if len(data)>row['max_input_bytes']:raise ValueError('Input byte budget')
        result,code=core.execute(row,previous.strict_input(data))
        result=previous.qualify_result(result,quals.get(args.service))
        result['admitted_service_context']=dict(service=row['id'],registry=spec['manifest'],
            admission=spec['admission'],service_record_sha256=sha256(core.canonical(row)).hexdigest(),
            guards=row.get('guards',[]),evidence=row['evidence'],authority=row.get('authority'),
            child_output_preserved=True,automatic_promotions=0)
        if load(args.config)!=(rows,configuration,spec,quals):
            raise ValueError('Service policy changed during execution')
        print(json.dumps(dict(result,configuration=configuration),indent=2,sort_keys=True))
        return code
    except subprocess.TimeoutExpired as error:
        print(json.dumps(dict(status='budget-stop',reason=str(error),
            mathematical_obstruction_claimed=False,automatic_promotions=0)),file=sys.stderr)
        return 3
    except (OSError,ValueError,KeyError,TypeError,RecursionError,subprocess.SubprocessError) as error:
        print(json.dumps(dict(status='rejected',reason=str(error),automatic_promotions=0)),file=sys.stderr)
        return 2

if __name__=='__main__':raise SystemExit(main())

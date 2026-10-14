"""Strict input-file/status adapter; supplied marking is a mathematical precondition."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[3]
MAX_BYTES = 32768

def strict_input(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Duplicate input key: ' + key)
            result[key] = value
        return result
    def constant(value):
        raise ValueError('Non-JSON numeric constant: ' + value)
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        with Path(args.input).open('rb') as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('Input byte budget exceeded')
        value = strict_input(raw)
        spec = importlib.util.spec_from_file_location(
            'theory403_geometry_core',
            ROOT / 'campaign-code/theory403/geometry/reconstruction_service_v1.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        output = module.run(value)
        if output['status'] == 'rejected':
            output['status'] = 'GUARD_REJECTED'
            print(json.dumps(output, sort_keys=True, allow_nan=False))
            return 2
        if output['status'] != 'checked':
            raise ValueError('Unexpected reconstruction status')
        if not output['projective_ideal_output_complete']:
            output['status'] = 'budget-stop-pending-projective-ideals'
            output['partial_reason'] = 'Exact class decomposition retained; projective equations for the listed anti-divisor products remain pending.'
        output['supplied_marking_claim_verified_by_code'] = False
        output['equation_portfolio_path'] = 'campaign-code/theory403/geometry/equation-portfolio-v1.json'
        output['native_composable'] = False
        print(json.dumps(output, sort_keys=True, allow_nan=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError, ZeroDivisionError, RecursionError) as error:
        print(json.dumps(dict(status='GUARD_REJECTED', reason=str(error), automatic_promotions=0)))
        return 2

if __name__ == '__main__':
    sys.exit(main())

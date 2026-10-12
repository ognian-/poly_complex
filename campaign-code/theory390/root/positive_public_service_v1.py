"""Expose bounded proposal exhaustion as a partial public checker result."""
import argparse
import json
from pathlib import Path
from positive_chain_service_v1 import execute as mathematical_check, no_duplicates


def execute(data):
    result = mathematical_check(data)
    if result['status'] == 'inconclusive':
        result = dict(result, mathematical_status='inconclusive',
                      status='budget-stop-no-exact-cone-certificate',
                      feasible_optimum_certified=False)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        out = execute(json.loads(Path(args.input).read_text(), object_pairs_hook=no_duplicates))
    except (ValueError, TypeError, KeyError, ZeroDivisionError) as exc:
        out = dict(status='guard-rejected', reason=str(exc), automatic_promotions=0)
    print(json.dumps(out, sort_keys=True))
    raise SystemExit(2 if out['status']=='guard-rejected' else 0)

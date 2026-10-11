"""Reviewed guard-order adapter; sealed v1 arithmetic remains an immutable input.

Validate every supplied proposal field before the normalizer's bounded early
return. A stop is an arithmetic partial result, never a bypass of input guards.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import runpy

ROOT = Path(__file__).resolve().parents[3]
DEPENDENCY = ROOT / 'campaign-code/theory382/analytic/unequal_gamma_v1.py'
EXPECTED = 'ff8455df4182a35d175c82c930eb2580a409fc923600c73a41df23a815a628a1'
if sha256(DEPENDENCY.read_bytes()).hexdigest() != EXPECTED:
    raise RuntimeError('pinned unequal Gamma arithmetic changed')
core = runpy.run_path(str(DEPENDENCY))
q, unique, OUT = core['q'], core['unique'], core['OUT']


def run(d):
    required = {'schema', 'shapes', 'rates', 'total', 'order',
                'proposal_intervals', 'uniform_interval'}
    if not isinstance(d, dict) or set(d) != required or d['schema'] != core['SCHEMA']:
        raise ValueError('schema')
    if not isinstance(d['shapes'], list) or not 2 <= len(d['shapes']) <= 4:
        raise ValueError('dimension')
    ps, us = d['proposal_intervals'], d['uniform_interval']
    if ps is not None or us is not None:
        if not isinstance(ps, list) or len(ps) != len(d['shapes']) or not isinstance(us, list) or len(us) != 2:
            raise ValueError('proposal and uniform intervals required together')
        pp = []
        for v in ps:
            if not isinstance(v, list) or len(v) != 2:
                raise ValueError('interval schema')
            lo, hi = map(q, v)
            if not 0 <= lo <= hi <= 1:
                raise ValueError('simplex interval bounds')
            pp.append((lo, hi))
        if not sum(v[0] for v in pp) <= 1 <= sum(v[1] for v in pp):
            raise ValueError('simplex enclosure')
        lo, hi = map(q, us)
        if not 0 <= lo <= hi <= 1:
            raise ValueError('uniform interval')
    return core['run'](d)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    args = ap.parse_args()
    try:
        path = Path(args.input)
        if path.stat().st_size > 100000:
            raise ValueError('input byte bound')
        result = run(json.loads(path.read_text(), object_pairs_hook=unique))
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OverflowError,
            UnicodeError, OSError, RecursionError) as error:
        print(json.dumps({'schema': OUT, 'status': 'guard-rejected',
                          'reason': str(error), 'automatic_promotions': 0}))
        raise SystemExit(2)
    print(json.dumps(result, indent=2))

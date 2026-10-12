"""Bounded public envelope for the exact quadratic-field PB checker."""
from pathlib import Path
from fractions import Fraction
import argparse
import json
import re
import sys

R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R/'apoly'))
from checked_source_service_qualified import strict_input
sys.path.insert(0, str(R/'campaign-code/theory392/analytic'))
from quadratic_pb_v1 import run

def execute(d):
    if type(d) is not dict:
        raise ValueError('JSON object required')
    initial = d.get('initial')
    transition = d.get('transition')
    if type(initial) is not list or len(initial) != 2 or type(transition) is not list or len(transition) != 2:
        raise ValueError('Binary initial and transition dimensions required')
    if any(type(row) is not list or len(row) != 2 for row in transition):
        raise ValueError('Binary transition rows required')
    for pair in initial + transition[0] + transition[1]:
        if type(pair) is not list or len(pair) != 2:
            raise ValueError('Two exact rational coefficients required')
        for value in pair:
            if type(value) is not str or len(value) > 82 or not re.fullmatch(r'-?[0-9]+(?:/[0-9]+)?', value):
                raise ValueError('Bounded literal rational strings required')
            rational = Fraction(value)
            if max(rational.numerator.bit_length(), rational.denominator.bit_length()) > 128:
                raise ValueError('128-bit rational coefficient budget')
    output = run(d)
    return dict(output, schema='Theory392QuadraticPBResult-v1', native_composable=False,
                native_source_port=False, automatic_promotions=0)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        data = Path(args.input).read_bytes()
        if len(data) > 4000:
            raise ValueError('Input byte budget')
        output = execute(strict_input(data))
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OSError) as error:
        print(json.dumps(dict(status='guard-rejected', reason=str(error), automatic_promotions=0)))
        raise SystemExit(2)
    print(json.dumps(output, sort_keys=True))

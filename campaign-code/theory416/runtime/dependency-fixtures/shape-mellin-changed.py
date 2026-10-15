"""Selected Mellin enclosure with a checked final absolute-error contract.

The sealed v1 output remains evidence of its weaker normalizer precision.
This wrapper refuses when the bounded underlying precision cannot certify
the requested final quotient radius.
"""
from pathlib import Path
import importlib.util
import json
import sys
from sage.all import QQ

SOURCE = Path('campaign-code/theory416/analytic/selected_shape_mellin_v1.py')
spec = importlib.util.spec_from_file_location('shape416_sealed_v1', SOURCE)
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)


def evaluate(request):
    # v1 validates strict keys, actual receiver, rational syntax and domain.
    original = dict(request) if type(request) is dict else request
    if type(request) is not dict:
        raise ValueError('request must be an object')
    target = source.clock.rat(request.get('absolute_error'))
    trial = target
    attempts = []
    while True:
        inner = dict(request, absolute_error=str(trial))
        result = source.evaluate(inner)
        lo, hi = map(QQ, result['value_interval'])
        radius = (hi - lo) / 2
        attempts.append({'normalizer_request_error': str(trial),
                         'final_radius_upper_bound': str(radius)})
        if radius <= target:
            return dict(result, schema='Theory416ShapeMellinOutput-v2',
                        request=original, precision_attempts=attempts,
                        final_radius_upper_bound=str(radius),
                        requested_final_absolute_error=str(target),
                        final_absolute_error_verified=True)
        floor = QQ(1) / 10**7
        if trial == floor:
            raise ValueError('bounded normalizer precision cannot certify '
                             'the requested final quotient error')
        trial = max(floor, trial / 32)


if __name__ == '__main__':
    sys.path.insert(0, str(SOURCE.parent.resolve()))
    from strict_request_v1 import read
    try:
        print(json.dumps(evaluate(read(sys.argv[1])), indent=2))
    except (ValueError, TypeError, KeyError, ArithmeticError, AssertionError) as exc:
        print(json.dumps({'status': 'REJECT', 'reason': str(exc),
                          'automatic_promotions': 0}))
        sys.exit(2)

# adversarial changed verified source

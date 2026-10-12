"""Typed result envelopes for six unchanged Theory390 analytic computations."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'campaign-code/theory390/analytic'))
import checks_v1 as checks

ROUTES = {
    'Theory390InfiniteHierarchy-v1': ('hierarchy','Theory390InfiniteHierarchyResult-v1'),
    'Theory390CriticalPsiTrace-v1': ('critical','Theory390CriticalPsiTraceResult-v1'),
    'Theory390CentralHermiteTransfer-v1': ('heisenberg','Theory390CentralHermiteTransferResult-v1'),
    'Theory390ThorinMellin-v1': ('thorin','Theory390ThorinMellinResult-v1'),
    'Theory390GeometricCylinder-v1': ('physical','Theory390GeometricCylinderResult-v1'),
    'Theory390BetaPrimeStein-v1': ('law','Theory390BetaPrimeSteinResult-v1')
}


def execute(data):
    if type(data) is not dict or data.get('schema') not in ROUTES:
        raise ValueError('Known exact analytic input schema required')
    route, schema = ROUTES[data['schema']]
    if route == 'thorin':
        # The common original/atomic tail proof requires the actual retained
        # [low,4] shape, not merely the total Thorin mass. Reject before the
        # implementation's mathematical assertion when that premise fails.
        u, low = checks.rat(data['clock']), checks.rat(data['low'])
        shape = checks.R(u)/2*((-checks.R(low)).exp()-(-checks.R(4)).exp())
        if any(checks.R(checks.rat(p)).upper() >= shape.lower() for p in data['mellin_p']):
            raise ValueError('Moment exceeds the certified retained [low,4] majorant shape')
    if route == 'physical':
        import physical_v1
        out = physical_v1.run(data)
    elif route == 'law':
        import law_v1
        out = law_v1.run(data)
    else:
        out = checks.RUN[route](data)
    return dict(out, schema=schema, automatic_promotions=0, native_composable=False,
                native_source_port=False,
                authority='Separately callable receiver-local exact or certified-interval computation; written infinite/geometric proofs remain separately scoped.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        out = execute(checks.load_json(args.input))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as exc:
        out = dict(status='guard-rejected', reason=str(exc), automatic_promotions=0)
    print(json.dumps(out, indent=2, default=str))
    raise SystemExit(2 if out['status']=='guard-rejected' else 0)

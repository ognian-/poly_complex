"""Exercise maintained CLI recipes on current347 data, with actual execution."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
from pathlib import Path
import theory347_search as search

ROOT = Path(__file__).resolve().parents[1]


def run():
    config = str(ROOT/'theory347-current-config.json')
    example = ROOT/'search-examples/t347-primary-integral-correction'
    recipes = [
        ('info', ['info']),
        ('query', ['query', 'Quantitative integral dual correction, retained choices and six guarded native source tests', '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', 'Theory347NativeCMSurfaceSwitchReceipt-v1', '--limit', '2']),
        ('coordinates', ['coordinates', '--id', 'coord-t347-dual-lifting-volume', '--limit', '2']),
        ('native', ['native', '--request', str(example)+'-request.json', '--given', str(example)+'-inputs.json',
                    '--execute', '--goal', str(example)+'-goal.json', '--reviewer', 'Theory347 root',
                    '--evidence', 'reviewed native receiver, exact guard and independent mathematical reconstruction',
                    '--checker-budget', '1']),
    ]
    receipts = []
    for name, args in recipes:
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = search.main(['--config', config]+args)
        if status != 0:
            raise AssertionError(name+': '+err.getvalue())
        data = json.loads(out.getvalue())
        assert data['backend'] == 'theory347_live_search_current'
        assert data['automatic_promotions'] == 0 and data['atlas_mutated'] is False
        if name in ('grammar', 'coordinates'):
            assert data['result']['matched_before_cap'] >= 1
        if name == 'query':
            assert data['result']['metadata']['portfolio']
        if name == 'native':
            assert data['result']['result']['status'] == 'constructed'
            assert data['result']['result']['checker_calls'] == 1
        path = ROOT/('theory347-cli-'+name+'.json')
        path.write_text(out.getvalue())
        receipts.append({'recipe': name, 'passed': True, 'path': path.name})
        print('PASS CLI '+name, flush=True)
    (ROOT/'theory347-cli-receipts.json').write_text(json.dumps(receipts, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__': run()

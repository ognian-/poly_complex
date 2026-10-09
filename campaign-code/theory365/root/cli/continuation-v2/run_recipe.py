"""One actual live CLI recipe; independently supplied literal goal, no dispatch substitute."""
from pathlib import Path
import argparse, contextlib, hashlib, io, json, sys

R = Path(__file__).resolve().parents[5]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(R / 'apoly'))
from theory365_search import main

p = argparse.ArgumentParser()
p.add_argument('label', choices=['sampling', 'metric', 'variational', 'mechanisms'])
label = p.parse_args().label
index = {'sampling': 7, 'metric': 8, 'variational': 9, 'mechanisms': 10}[label]
target = HERE / (str(index) + '.json')
assert not target.exists()
def pin(path):
    q = R / path; b = q.read_bytes()
    return dict(path=path, sha256=hashlib.sha256(b).hexdigest(), bytes=len(b))
if label == 'mechanisms':
    args = ['mechanisms', '--state', 'campaign-code/theory358/search/cli-state-pinned-v2.json', '--round-id', 'T365.documented-recipe', '--limit', '2']
else:
    prefix = 'campaign-code/theory365/runtime-prep/examples/t365-' + label
    goal = 'campaign-code/theory365/root/cli/operator-goals-v2/t365-' + label + '-live-goal.json'
    evidence = {'sampling': 'independent literal rational input and full expected arithmetic result',
                'metric': 'rational phases and retained angular addresses',
                'variational': 'literal affine deck marking and independent rational result'}[label]
    args = ['native', '--request', prefix + '-request.json', '--given', prefix + '-inputs.json', '--execute',
            '--goal', goal, '--reviewer', 'root finite arithmetic validation', '--evidence', evidence, '--checker-budget', '1']
assert (R / 'search-current.json').read_bytes() == (R / 'theory365-search-current-v3.json').read_bytes()
stdout, stderr = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
    code = main(args)
raw = dict(arguments=args, exit_code=code, stdout=stdout.getvalue(), stderr=stderr.getvalue(),
           runner=pin(str(Path(__file__).relative_to(R))), configuration=pin('theory365-search-current-v3.json'),
           actual_cli_main=True, substituted_dispatch=False)
target.write_text(json.dumps(raw, indent=2, sort_keys=True) + '\n')
assert code == 0, stderr.getvalue()
value = json.loads(stdout.getvalue())
assert value['automatic_promotions'] == 0
if label != 'mechanisms':
    assert value['backend'] == 'theory365_live_search_current'
    execution = value['result']['result']
    assert execution['status'] == 'constructed' and execution['checker_calls'] == 1
    arithmetic = execution['result']['analysis']['result']
    independent = json.loads((R / (prefix + '-inputs.json')).read_text())[0]['value']['expected_goal']
    assert arithmetic['arithmetic'] == independent
    assert arithmetic['analytic_proofs_executed'] is False and arithmetic['original_poly_cast'] is False
receipt = HERE / (str(index) + '.receipt.json')
assert not receipt.exists()
receipt.write_text(json.dumps(dict(status='PASS', recipe_index=index, label=label, arguments=args,
    raw=pin(str(target.relative_to(R))), automatic_promotions=0, actual_cli_main=True,
    substituted_dispatch=False, exact_arithmetic_verified=label != 'mechanisms'), indent=2, sort_keys=True) + '\n')
print('PASS actual CLI', index, label, flush=True)

"""Freeze blind questions and actual receiver pins before invoking retrieval."""
from pathlib import Path
import datetime, hashlib, json, subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def pin(p):
    raw = (ROOT / p).read_bytes()
    return dict(path=p, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def write(name, obj):
    p = OUT / name
    with p.open('x') as f:
        json.dump(obj, f, sort_keys=True, indent=2, ensure_ascii=False)
        f.write('\n')

questions = {
    'classical-hodge': 'Can a rational Chow cycle-class map realize algebraic cycles spanning the Hodge target while preserving the filtered period comparison on the same smooth projective variety, with effectivity and rational coefficients retained?',
    'categorical-kahler': 'Can off-diagonal response and nonlinear moment correspondence be realized by a native geometric arrow on the same categorical Kahler carrier, preserving naturality beyond a finite response jet?',
    'discrete-lie': 'Can an equivariant chain map on the named lattice action extend through measurable boundary and apartment globalization to a rigidity realization, retaining stabilizers, Cartan chamber and the local field?',
    'condensed-perfectoid': 'Can finite-free condensed comparison survive solid base change and tensor limit exchange on the specified perfectoid tower, preserving completed coefficients and effective descent?',
}
config = json.loads((ROOT / 'theory382-search-current-v1.json').read_text())
registry = json.loads((ROOT / 'benchmark-clients/manifest-v31.json').read_text())
paths = {
    'AGENTS.md', 'benchmark-halo-protocol.md', 'theory382-search-current-v1.json',
    'theory382-search-manual-v1.md', 'benchmark-clients/manifest-v31.json',
    'benchmark-clients/manifest.json', 'campaign-code/theory361/run-python.sh',
    'apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py',
    'apoly/theory368_search.py', 'theory368-search-revision-dependencies.json',
    'theory367-operational-contract-v2.json',
    'campaign-code/theory383/continuity-prep/predecessor-capture-v1.json',
}
for key in ['current_written_atlas', 'current_written_grammar', 'current_written_coordinates']:
    paths.add(config[key]['path'])
paths.update(config['data'].values())
frontier_path = config['reviewed_frontier']['manifest']['path']
paths.add(frontier_path)
paths.add(config['checked_source_services']['manifest']['path'])
paths.add(config['checked_source_services']['dispatcher']['path'])
manifest = json.loads((ROOT / frontier_path).read_text())
expected = list(config['reviewed_frontier']['operator_dependencies'])
for lib in manifest['libraries']:
    expected.extend([lib['admission'], lib['records']])
    for record in json.loads((ROOT / lib['records']['path']).read_text())['records']:
        expected.extend(record['evidence'])
for p in expected:
    actual = pin(p['path'])
    assert actual == {k:p[k] for k in ['path','bytes','sha256']}, p['path']
    paths.add(p['path'])
clients = []
for entry in registry['clients']:
    paths.add(entry['path'])
    spec = json.loads((ROOT / entry['path']).read_text())
    clients.append(dict(client_id=entry['client_id'], question=questions[entry['client_id']],
        spec=pin(entry['path']), semantic_spec_digest=spec['digest'],
        obligations=spec['hard_obligations'], normalized_residuals=spec['normalized_residuals'],
        type_guards=spec['type_guards'], forbidden_relaxations=spec['forbidden_relaxations'],
        hostile_controls=spec['hostile_controls']))
assert sum(len(c['obligations']) for c in clients)==15
assert all(o['status']=='open' for c in clients for o in c['obligations'])
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
assert commit=='520e1d881b154f6eb9346ecc8641a5f84261555d'
write('input-pins-v1.json', dict(schema='Theory383BlindInputPins-v1', files=[pin(p) for p in sorted(paths)]))
write('prospective-questions-v1.json', dict(schema='Theory383BlindQuestions-v1',
    frozen_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), repository_commit=commit,
    fresh_role='blind four-client sentinel', automatic_promotions=0,
    input_pins=pin(str((OUT/'input-pins-v1.json').relative_to(ROOT))),
    source_policy='Repository-pinned inherited evidence only; no corpus or external source browsing.',
    excluded_material=['next-campaign-after-theory382.md','successor-test portfolios',
        'Theory383 expected conclusions and root mathematical scope','future383 source suggestions',
        '../poly-assist','~/github/openai/math','prior blind scientific choices'],
    bounds=dict(queries_per_client=1,display_limit=6,reviewed_only=True, native_Source_instances=0,
        native_owner_preparation=False,mathematical_service_executions=0,deep_attacks=0),
    clients=clients,hard_gate_count=15,
    guard_plan=['negative degree cannot be an effective zero-cycle on P1',
        'positive Hessians with equal diagonals and distinct off-diagonal entries',
        'same orbit quotient with unequal stabilizer orders',
        'unbounded denominator obstruction to algebraic tensor commuting with product'],
    non_claims=['retrieval is not proof','display cap is not exhaustive search',
        'no mathematical service execution or native composition','no whole-client discharge',
        'no campaign frontier conclusions have been consumed']))
print(json.dumps(dict(questions=4, hard_gates=15,pinned_files=len(paths),
    prospective=pin(str((OUT/'prospective-questions-v1.json').relative_to(ROOT)))),indent=2))

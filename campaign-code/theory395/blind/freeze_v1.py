"""Freeze sentinel questions and budgets before observing probe outcomes."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASELINE = '85c642d686c19d411b3c3d464a3ed0ca7cc70ce0'
CONFIG = 'theory394-search-current-v1.json'
CLIENTS = ('classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid')

def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def pin(path):
    raw = (ROOT / path).read_bytes()
    baseline_raw = subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)
    assert raw == baseline_raw, path
    return dict(path=path, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), baseline_bytes_verified=True)

if __name__ == '__main__':
    assert not (OUT / 'question-frozen-v1.json').exists(), 'Append-only freeze already exists'
    cfg = json.loads((ROOT / CONFIG).read_text())
    specs = {c: json.loads((ROOT / f'benchmark-clients/{c}-v31.json').read_text()) for c in CLIENTS}
    paths = {'AGENTS.md', 'benchmark-halo-protocol.md', CONFIG, 'benchmark-clients/manifest.json', 'benchmark-clients/manifest-v31.json',
             'apoly/current_atlas_search_389.py', 'apoly/theory368_search.py', 'apoly/theory368_live_search_current.py',
             'apoly/theory389_interval_native.py', 'campaign-code/theory361/run-python.sh', 'campaign-code/theory358/run-python.sh',
             'campaign-code/theory394/blind-strict/probe_declarations.py'}
    paths.update(cfg['data'].values())
    for key in ('current_written_atlas', 'current_written_grammar', 'current_written_coordinates'):
        paths.add(cfg[key]['path'])
    paths.add(cfg['data_dependency']['path'])
    paths.add(cfg['native_composition_extension']['admission']['path'])
    paths.update(f'benchmark-clients/{c}-v31.json' for c in CLIENTS)
    def grammar_dependencies(path):
        paths.add(path)
        manifest = json.loads((ROOT / path).read_text())
        if 'parent_manifest' in manifest:
            grammar_dependencies(manifest['parent_manifest'])
        else:
            paths.add(manifest['parent'])
        paths.add(manifest['delta_path'])
    grammar_dependencies(cfg['data']['grammar'])
    pins = [pin(p) for p in sorted(paths)]
    probes = []
    for c, spec in specs.items():
        question = ' ; '.join(spec['initial_interfaces']) + ' -> ' + spec['target_interface'] + ' ; ' + ' ; '.join(o['expected_type'] for o in spec['hard_obligations'])
        command = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search_389.py', '--config', CONFIG, 'query', question, '--limit', '2']
        probes.append(dict(client=c, question=question, command=command, required_input_sorts=spec['initial_interfaces'],
                           literal_given=[], concrete_receiver_supplied=False, obligations=spec['hard_obligations'],
                           target=spec['target_interface'], guards=spec['type_guards'], hostile_controls=spec['hostile_controls'],
                           forbidden_relaxations=spec['forbidden_relaxations'], budget_seconds=30, result_limit=2))
    write('input-pins-v1.json', dict(repository_commit=BASELINE, pins=pins, automatic_promotions=0))
    write('question-frozen-v1.json', dict(schema='Theory395BlindSentinelFreeze-v1',
        frozen_at_utc=dt.datetime.now(dt.timezone.utc).isoformat(), repository_commit=BASELINE,
        configuration=CONFIG, native_data=cfg['data'], probes=probes,
        hypothesis='The pinned baseline may expose declarations or guarded candidate routes for literal standing obligations; only supplied receiver-local certificates could discharge them.',
        allowed_inputs=['Pinned baseline configuration, client specifications, implementation, declared atlas/grammar dependencies and existing source federation exposed by these frozen queries'],
        excluded_inputs=['Theory395 research, assignments, successor scope, synthesis, literature suggestions, corpus mirror, prior benchmark outcome packets'],
        preparation_exposure=['AGENTS.md', 'benchmark-halo-protocol.md', 'baseline configuration and portions of its manual', 'stable v31 client specs', 'current CLI implementation', 'prior declaration-probe implementation only', 'baseline filenames'],
        exact_declaration_probe='One recursive pass over the pinned native grammar for every literal initial/obligation/target sort; separately inspect the admitted Euler extension signature.',
        declaration_budget_seconds=15, max_native_constructor_calls=0, catalogue_enabled=False,
        reason_no_native_execution='Standing specs provide required type names, but no concrete id/type/value receiver objects. Do not fabricate values or substitute toy sorts.',
        success_criterion='Expose a receiver-compatible producer or strict residual reduction, retaining its guards and provenance for main-agent adjudication.',
        stopping_rule='One ordinary query per client, 30 seconds each; one exact declaration census; no retry or deep attack without a typed trigger.',
        outcome_classes=['candidate-exposure', 'bounded-runtime-stop', 'missing-supplied-receiver', 'declaration-absence-in-pinned-slice', 'proved-obstruction-only-if-independent-proof-is-supplied'],
        non_claims=['No global mathematical impossibility', 'No full Source completeness claim on timeout', 'No correspondence between a declared sort and an executable native binding', 'No automatic promotion', 'No benchmark discharge from written or separately callable local results alone'],
        automatic_promotions=0))
    print('Frozen four questions and literal input requirements before probe execution.')

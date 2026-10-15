"""Bounded blind sentinel using the immutable Theory415 public read-only routes."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import os
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = '9f8c45d7229060f8a5b2d83d32fb60437cc2e61a'

def stamp():
    return datetime.now(timezone.utc).isoformat()

def pin(path):
    path = Path(path)
    raw = (ROOT / path).read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'sha256': sha256(raw).hexdigest()}

def write(name, value):
    path = OUT / name
    if path.exists():
        raise ValueError('Append-only output already exists: ' + str(path))
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path.relative_to(ROOT))

def run(label, args, category):
    cmd = ['/usr/bin/python3.14', '-B', 'apoly/current_atlas_search_415.py',
           '--config', 'theory415-search-current-v1.json'] + args
    before = time.monotonic()
    start = stamp()
    process = subprocess.run(cmd, cwd=ROOT, capture_output=True, timeout=180,
                             env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    paths = {}
    for stream, raw in [('stdout', process.stdout), ('stderr', process.stderr)]:
        p = OUT / (label + '.' + stream + '.txt')
        if p.exists():
            raise ValueError('Refusing output overwrite')
        p.write_bytes(raw)
        paths[stream] = pin(p.relative_to(ROOT))
    receipt = {'label': label, 'category': category, 'argv': cmd, 'cwd': str(ROOT),
               'started_utc': start, 'ended_utc': stamp(),
               'elapsed_seconds': time.monotonic() - before,
               'exit_code': process.returncode, **paths,
               'corpus_reads': 0, 'automatic_promotions': 0,
               'native_execution_requested': False}
    write(label + '.receipt.json', receipt)
    print(json.dumps({'label': label, 'exit_code': process.returncode,
                      'stdout_bytes': len(process.stdout), 'stderr': process.stderr.decode()[:600]}), flush=True)
    return receipt

def freeze():
    if subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip() != BASELINE:
        raise ValueError('Baseline HEAD changed before freeze')
    config = json.loads((ROOT / 'theory415-search-current-v1.json').read_text())
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'search-current.json',
             'search-manual.md', 'theory415-search-current-v1.json', 'theory415-search-manual-v1.md',
             'benchmark-clients/manifest.json', 'apoly/current_atlas_search_415.py',
             'apoly/current_atlas_search_389.py', 'apoly/theory368_search.py',
             'apoly/reviewed_frontier_qualified.py', 'apoly/theory253_global_index.py',
             'atlas-deltas/theory415/grammar.jsonl', 'atlas-deltas/theory415/reviewed-records-v1.json',
             'campaign-code/theory415/actual-clean-closure-v1.json',
             'campaign-code/theory416/root/predecessor-final-readiness-v1.json']
    paths += list(config['data'].values())
    paths += [config[k]['path'] for k in ('current_written_atlas', 'current_written_grammar', 'current_written_coordinates')]
    paths += [config['reviewed_frontier'][k]['path'] for k in ('manifest', 'current_receiver_qualifications')]
    paths += [config['checked_source_services'][k]['path'] for k in ('manifest', 'admission')]
    paths += [config[k]['admission']['path'] for k in ('native_composition_extension', 'native_recorder_principal_extension')]
    clients = []
    registry = json.loads((ROOT / 'benchmark-clients/manifest.json').read_text())
    for entry in registry['clients']:
        paths.append(entry['path'])
        value = json.loads((ROOT / entry['path']).read_text())
        clients.append({k: value[k] for k in ('client_id', 'spec_version', 'hard_obligations',
                    'type_guards', 'hostile_controls', 'forbidden_relaxations', 'normalized_residuals')})
    freeze = {'schema': 'Theory416BlindQuestionFreeze-v1', 'baseline_commit': BASELINE,
              'created_utc': stamp(), 'inputs': [pin(p) for p in sorted(set(paths))],
              'standing_clients': clients,
              'budget': {'reviewed_queries': 8, 'query_limit': 2, 'exact_grammar_selectors': 15,
                         'grammar_limit': 2, 'native_checker_calls': 0, 'deep_attacks': 0},
              'questions': [
                  ['classical-hodge', 'Chow algebraic cycle rational Hodge filtered period'],
                  ['categorical-kahler', 'off diagonal response geometric same object nonlinear moment'],
                  ['discrete-lie', 'equivariant measurable boundary building globalization'],
                  ['condensed-perfectoid', 'solid completed tensor limit perfectoid descent'],
                  ['orthogonal-etp', 'equational theory countermodel congruence'],
                  ['orthogonal-subfactor', 'subfactor Jones positive trace planar algebra']],
              'adaptive_queries_reserved': 2,
              'scope': 'Advisory bounded public retrieval and exact grammar inspection; receiver-local guards decide trigger eligibility.',
              'blindness': {'unread': ['planning/after-theory415', 'Theory416 mathematical/frontier/conditioned packets', '../poly-assist'],
                            'allowed': ['Theory415 public configuration/manual/atlas/grammar/qualifications',
                                        'standing client specifications', 'governing protocol',
                                        'Theory416 predecessor-final-readiness pin'],
                            'collateral_public_metadata': 'The public config/manual contains historical corpus and successor path metadata. No linked corpus body, source suggestion packet, successor scope, or Theory416 conclusion is opened or used.'},
              'non_claims': ['No new theorem', 'No benchmark discharge', 'No native binding from a historical grammar flag',
                             'No global absence from a top-k miss', 'No exhaustive route search', 'No corpus reading'],
              'automatic_promotions': 0, 'corpus_reads': 0}
    write('question-freeze-v1.json', freeze)
    return freeze

if __name__ == '__main__':
    frozen = freeze()
    for label, question in frozen['questions']:
        run(label, ['query', question, '--reviewed-only', '--limit', '2'], 'reviewed-query')
    for client in frozen['standing_clients']:
        for obligation in client['hard_obligations']:
            run('grammar-' + obligation['id'].lower(),
                ['grammar', '--output-sort', obligation['expected_type'], '--limit', '2'], 'exact-grammar')

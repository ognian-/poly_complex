"""Permitted, explicitly partial checks after an environment transition.

Never substitutes for the frozen final validator or closes the active goal.
No Git writes, default-cache locks, mounts, or corpus mutations are attempted.
"""
import gzip
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory329_validation_run import run_command, passed_command


DEST = 'continuation-checkpoints/theory341/'
EXPECTED_HEAD = '4dd907df7a0533499fe0494b37d23b3ef08f810a'


def read(relative):
    return json.loads((ROOT / relative).read_text())


def git_read(*arguments):
    return subprocess.check_output(['git', *arguments], cwd=ROOT, text=True).strip()


def pin(relative):
    return dict(path=relative, sha256=file_sha(ROOT / relative))


def main():
    head = git_read('rev-parse', 'HEAD')
    assert head == EXPECTED_HEAD, 'Inspect changed HEAD before continuing.'
    paths = {str(p.relative_to(ROOT)) for pattern in
             ('theory341*.md', 'theory341*.json', 'theory341*.jsonl')
             for p in ROOT.glob(pattern)}
    for directory, pattern in (('apoly', 'theory341*.py'),
                               ('tests', 'test_theory341*.py'),
                               ('search-examples', 't341-*.json')):
        paths.update(str(p.relative_to(ROOT)) for p in (ROOT / directory).glob(pattern))
    paths.update(('search-current.json', 'search-manual.md',
                  'global-relation-complex-roadmap.md',
                  'env-lean/EnvLean/Theory341Core.lean'))
    before = [pin(p) for p in sorted(paths)]
    cfg = read('theory341-current-config.json')
    assert cfg == read('search-current.json')
    assert (ROOT / 'theory341-search-manual-snapshot.md').read_bytes() == \
           (ROOT / 'search-manual.md').read_bytes()
    closed = []
    for number in range(336, 341):
        prefix = f'theory{number}'
        closure = read(prefix + '-closure.json')
        validation = read(prefix + '-validation.json')
        assert closure['bounded_requested_scope_complete'] is True
        assert validation['status'] == 'passed'
        assert file_sha(ROOT / closure['validation']['path']) == closure['validation']['sha256']
        assert subprocess.check_output(
            ['git', 'show', closure['validated_commit'] + ':' + prefix + '-validation.json'],
            cwd=ROOT) == (ROOT / (prefix + '-validation.json')).read_bytes()
        closed.append(dict(theory=number, validated_commit=closure['validated_commit'],
                           work_range=closure['work_range'], closure=pin(prefix + '-closure.json'),
                           Python_tests=validation['Python_tests'],
                           Lean_kernels=len(validation['formal_kernels']),
                           CLI_recipes=validation['actual_CLI_recipes']))
    runs = []
    tests = run_command('host-fallback-Theory341-tests',
                        [sys.executable, '-m', 'unittest', 'discover',
                         '-s', str(ROOT / 'tests'), '-p', 'test_theory341*.py', '-v'])
    passed_command(tests)
    match = re.search(r'Ran (\d+) tests?\b', tests['output'])
    assert match and int(match[1]) == 40 and tests['output'].rstrip().endswith('OK')
    runs.append(tests)
    lean = run_command('selective-Theory341-Lean',
                       [str(ROOT / 'lean-env.sh'), 'lake', 'env', 'lean',
                        'EnvLean/Theory341Core.lean'])
    passed_command(lean)
    assert 'sorryAx' not in lean['output']
    kernels = re.findall(r'^theorem\s+(\w+)',
                         (ROOT / 'env-lean/EnvLean/Theory341Core.lean').read_text(), re.MULTILINE)
    reported = re.findall(r"(?:'|\b)Theory341\.(\w+)(?:'|\b) (?:depends on axioms:|does not depend on any axioms)", lean['output'])
    assert len(kernels) == 4 and reported == kernels
    runs.append(lean)
    audit = run_command('current-source-pin-audit',
                        [sys.executable, str(ROOT / 'apoly/autonomous_sequence_evidence_v4.py'), '341'])
    passed_command(audit)
    runs.append(audit)
    entry = str(ROOT / cfg['entrypoint'])
    config = str(ROOT / 'theory341-current-config.json')
    prefix = str(ROOT / 'search-examples/t341-uniform-cycle-obstruction')
    modes = [('info', ['info']),
             ('grammar', ['grammar', '--output-sort', 'NativeCoverProofChart', '--limit', '2']),
             ('native-cycle-obstruction', ['native', '--request', prefix + '-request.json',
              '--given', prefix + '-inputs.json', '--execute', '--goal', prefix + '-goal.json',
              '--reviewer', 'Theory341 main', '--evidence',
              'reviewed literal receiver; exact local proof with retained debt',
              '--checker-budget', '1'])]
    for name, arguments in modes:
        run = run_command(name, [sys.executable, entry, '--config', config, *arguments])
        passed_command(run)
        response = json.loads(run['stdout'])
        assert response['data'] == cfg['data'] and response['backend'] == cfg['backend']
        assert response['automatic_promotions'] == 0 and response['atlas_mutated'] is False
        if name == 'native-cycle-obstruction':
            expected = next(e for e in read('theory341-native-probes.json')['events']
                            if e['label'] == 'uniform-cycle-obstruction')['probe']
            assert response['result']['result']['status'] == expected['status'] == 'constructed'
            assert response['result']['result']['result'] == expected['result']
        runs.append(run)
    assert before == [pin(p) for p in sorted(paths)], 'Frozen files changed during partial checks.'
    import sympy
    import mpmath
    full = dict(schema='EnvironmentTransitionPartialCapture-v1', runs=runs,
                automatic_promotions=0, mathematical_scope_complete=False)
    raw = json_data(full)
    packed = gzip.compress(raw, compresslevel=9, mtime=0)
    capture_path = DEST + 'partial-host-capture.json.gz'
    install(capture_path, packed)
    receipt = dict(schema='EnvironmentTransitionCheckpoint-v1',
        status='partial-validation; full validation and committed closure blocked',
        goal_complete=False, campaign341_closed=False, head=head,
        closed_campaigns=closed,
        closed_execution_inventory=dict(Python_tests=sum(c['Python_tests'] for c in closed),
          Lean_kernels=sum(c['Lean_kernels'] for c in closed),
          CLI_recipes=sum(c['CLI_recipes'] for c in closed)),
        actual_partial_checks=dict(Python_tests=40, Lean_kernels=kernels,
          CLI_recipes=[name for name, _ in modes], source_audit='passed'),
        full_validation_not_substituted=True,
        default_cache_operations_not_attempted=True,
        git_writes_not_attempted=True,
        mounts={path: subprocess.check_output(['findmnt', '-J', '-T', path], text=True)
          for path in (str(ROOT / '.git'), '/home/ogi-agent/.cache/poly-complex/atlas-v2')},
        interpreter=dict(executable=sys.executable, version=sys.version,
          PYTHONPATH=os.environ.get('PYTHONPATH'), sympy_version=sympy.__version__,
          sympy_file=sympy.__file__, mpmath_version=mpmath.__version__),
        source_pins=before, capture=dict(path=capture_path,
          sha256=file_sha(ROOT / capture_path), uncompressed_sha256=sha256(raw).hexdigest(),
          uncompressed_bytes=len(raw), compressed_bytes=len(packed)),
        standing_hard_gates_open=15, automatic_promotions=0,
        remaining=['full unchanged 20-CLI validation and content audit',
                   'validated publication commit', 'Theory341 closure and closure commit',
                   'six-campaign delivery audit, synthesis and final commit'])
    install(DEST + 'checkpoint-receipt.json', json_data(receipt))
    print(json.dumps(dict(status=receipt['status'], closed_campaigns=len(closed),
      partial_Python_tests=40, partial_Lean_kernels=len(kernels), partial_CLI_recipes=len(modes),
      capture_bytes=len(packed), goal_complete=False, automatic_promotions=0)))


if __name__ == '__main__':
    main()

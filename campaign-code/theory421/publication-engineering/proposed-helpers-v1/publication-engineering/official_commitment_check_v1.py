"""Invoke the reviewed sealed official checker on an explicit current scope.

The original checker runs unchanged, with the reviewed memo plus its final
uncached unique-evidence sweep. This shim adds no mathematical authority.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import subprocess
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
CAPTURE = 'campaign-code/theory421/publication-engineering/predecessor-input-pins-v1.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('validate', 'closure'))
    parser.add_argument('--scope', required=True)
    args = parser.parse_args()
    path = Path(args.scope)
    if path.is_absolute() or '..' in path.parts or str(path) != args.scope:
        raise ValueError('Explicit literal repository-relative scope required')
    target = ROOT / path
    if target.resolve() != target or target.is_symlink() or not target.is_file():
        raise ValueError('Existing literal scope required')
    capture = json.loads((ROOT / CAPTURE).read_bytes())
    refs = capture['official_checker_implementations']
    def unchanged():
        for ref in refs.values():
            raw = (ROOT / ref['path']).read_bytes()
            if len(raw) != ref['bytes'] or sha256(raw).hexdigest() != ref['sha256']:
                raise ValueError('Reviewed official checker input changed: ' + ref['path'])
    unchanged()
    command = [sys.executable, '-B', refs['cached_canonical_wrapper']['path'],
               args.command, '--scope', args.scope]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    unchanged()
    sys.stderr.write(result.stderr)
    # The sealed wrapper withholds PASS until its own seals and full sweep pass.
    sys.stdout.write(result.stdout)
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()

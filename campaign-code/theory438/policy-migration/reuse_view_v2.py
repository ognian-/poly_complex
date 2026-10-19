"""Prepare a new438 view from a verified438 historical view without rewalking ROOT.

All existing evidence remains immutable. The new directory receives hardlinks;
its manifest and every declared overlay path are unlinked before copy.
Runtime verification and current-policy admission checks remain mandatory.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('policy438', HERE / 'policy_bound_search_438_v2.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True)
    parser.add_argument('--directory', required=True)
    parser.add_argument('--config', required=True)
    parser.add_argument('--extra-overlay-pins', help='JSON array of exact file pins outside the438 campaign roots')
    args = parser.parse_args()
    before = p.verify(args.source)
    source = p.location(args.source)
    target = p.location(args.directory)
    if target.exists():
        raise ValueError('Use a new view directory')
    config = Path(args.config).resolve()
    if not config.is_relative_to(p.ROOT):
        raise ValueError('Configuration must be a repository file')
    frontend, wrapper = p.configuration_binding(config)
    # Reuse only a438 view, then overlay the bounded438 namespace. Extra
    # changed files outside it must be provided as explicit checked file pins.
    # Runtime dependency checks reject any stale or missing execution input.
    if not before['configuration'].startswith('campaign-code/theory438/'):
        raise ValueError('Reuse requires a verified Theory438 source view')
    paths = set()
    for base in [p.ROOT / 'campaign-code/theory438', p.ROOT / 'atlas-deltas/theory438']:
        if base.exists():
            paths.update(str(x.relative_to(p.ROOT)) for x in base.rglob('*') if x.is_file() and '__pycache__' not in x.parts)
    paths.update(str(x.relative_to(p.ROOT)) for x in p.ROOT.glob('theory438-*') if x.is_file())
    if args.extra_overlay_pins:
        validator = p.migration_validator()
        pins = json.loads(Path(args.extra_overlay_pins).read_text())
        if type(pins) is not list:
            raise ValueError('Extra overlay manifest must be a list of file pins')
        for ref in pins:
            validator.checked(ref)
            paths.add(ref['path'])
    paths.update([str(config.relative_to(p.ROOT)), p.WRAPPER, p.MIGRATION_VALIDATOR])
    paths.discard('AGENTS.md')
    for name in paths:
        path = p.ROOT / name
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(p.ROOT):
            raise ValueError('Changed input must be a contained regular file: ' + name)
    subprocess.run(['cp', '-al', '--', str(source), str(target)], check=True)
    for name in sorted(paths):
        dst = target / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            dst.unlink()
        os.link(p.ROOT / name, dst)
    meta = dict(before)
    meta.update(directory=str(target), configuration=str(config.relative_to(p.ROOT)),
                configuration_sha256=p.digest(config), qualified_entrypoint=frontend,
                policy_wrapper=wrapper, native_entrypoint_sha256=frontend['sha256'],
                launcher_sha256=p.digest(p.ROOT / p.LAUNCHER),
                reuse_source=str(source), reuse_source_configuration_sha256=before['configuration_sha256'],
                reused_files=before['files'], overlaid_paths=len(paths),
                files=before['files'] + sum(not (source / name).exists() for name in paths))
    # Never write through the hardlinked old metadata file.
    (target / p.MANIFEST).unlink()
    (target / p.MANIFEST).write_text(json.dumps(meta, sort_keys=True, indent=2) + '\n')
    if p.verify(source) != before or p.verify(target) != meta:
        raise ValueError('Source or target view changed during preparation')
    print(json.dumps(meta, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

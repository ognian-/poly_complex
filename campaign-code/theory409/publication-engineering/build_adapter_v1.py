"""Materialize direct Theory409 helpers from exact final Theory408 sources.

This preparation writes only the two engineering directories. Historical data
is never copied or renumbered. Campaign symbols in code are migrated, and all
such edits are retained in the implementation manifest for review.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util
import io
import json
import re
import subprocess
import tokenize

ROOT = Path(__file__).resolve().parents[3]
BASELINE = '24bf27ac18db694a66bf528c7911f9c60059a505'
PREFIX = 'campaign-code/theory409/'
OLD = 'campaign-code/theory408/publication-engineering/inherited_logic_v1.py'
OLD_SHA = 'e2cfcad0e016e1a43604ad01a0a5bf338c25136349ce5f88aa69ab4d8254509f'
LATEST = [
    'publication-engineering/assemble_authorized_inputs_v3.py',
    'publication-engineering/finish_campaign_v4.py',
    'publication-engineering/review_count_view_v2.py',
    'publication-engineering/prepare_blind_namespace_v2.py',
    'publication-engineering/json_command_output_v1.py',
    'publication-prep/preflight_v2.py',
    'publication-prep/publish_scoped_math_v2.py',
    'publication-prep/assemble_records_v2.py',
    'publication-prep/finalize_continuity_v2.py',
    'publication-prep/run_publication_v4.py',
]
SUPERSEDED = {
    'publication-engineering/assemble_authorized_inputs_v1.py',
    'publication-engineering/assemble_authorized_inputs_v2.py',
    'publication-engineering/finish_campaign_v1.py',
    'publication-engineering/review_count_view_v1.py',
    'publication-engineering/prepare_blind_namespace_v1.py',
    'publication-prep/preflight_v1.py',
    'publication-prep/publish_scoped_math_v1.py',
    'publication-prep/assemble_records_v1.py',
    'publication-prep/finalize_continuity_v1.py',
    'publication-prep/run_publication_v1.py',
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def baseline_source(path):
    raw = (ROOT / path).read_bytes()
    committed = subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)
    need(raw == committed, 'Changed baseline implementation: ' + path)
    return raw


def freeze(path, raw):
    need(path.startswith((PREFIX + 'publication-engineering/', PREFIX + 'publication-prep/')),
         'Engineering output boundary')
    target = ROOT / path
    need(target.resolve() == target and not target.is_symlink(), 'Nonliteral output')
    target.parent.mkdir(parents=True, exist_ok=True)
    need(not target.exists() or target.read_bytes() == raw, 'Immutable output differs: ' + path)
    if not target.exists():
        target.write_bytes(raw)
    return pin(path)


def advance(text):
    """Only code campaign namespaces and exact numeric campaign constants."""
    mapping = {'407': '408', '408': '409', '409': '410'}
    kinds = {tokenize.STRING, tokenize.NAME, tokenize.COMMENT}
    if hasattr(tokenize, 'FSTRING_MIDDLE'):
        kinds.add(tokenize.FSTRING_MIDDLE)
    edits, tokens = [], []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        old = value = token.string
        if token.type == tokenize.NUMBER and value in mapping:
            value = mapping[value]
        elif token.type in kinds:
            value = re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(407|408|409)(?![0-9])',
                           lambda m: m[1] + mapping[m[2]], value)
            value = re.sub(r'(?<![A-Za-z0-9_])(407|408|409)(?![A-Za-z0-9_])',
                           lambda m: mapping[m[1]], value)
        if old != value:
            edits.append(dict(line=token.start[0], token_type=tokenize.tok_name[token.type],
                              before=old, after=value))
        tokens.append(token._replace(string=value))
    return tokenize.untokenize(tokens), edits


def replace_once(text, old, new):
    need(text.count(old) == 1, 'Reviewed migration site changed: ' + old[:90])
    return text.replace(old, new)


def adapt(role, text):
    text, edits = advance(text)
    if role in ('publication-engineering/finish_campaign_v4.py', 'publication-prep/run_publication_v4.py'):
        # Final408 used a late v2 qualification extension. Initial409 publishes
        # v1; its predecessor remains408v2 through the captured baseline.
        need('theory409-search-current-v2.json' in text, 'Expected final408 v2 closure/activation')
        text = text.replace('theory409-search-current-v2.json', 'theory409-search-current-v1.json')
        text = text.replace('theory409-search-manual-v2.md', 'theory409-search-manual-v1.md')
    if role == 'publication-engineering/finish_campaign_v4.py':
        text = replace_once(text,
            "refs.update(current_qualification_extension='campaign-code/theory409/root/current-qualification-extension-v1.json',current_qualified_record_manifest=",
            'refs.update(current_qualified_record_manifest=')
    if role == 'publication-engineering/assemble_authorized_inputs_v3.py':
        start = text.index(" extra_path=H+'historical-qualification-admission-v1.json'")
        end = text.index(" p.write(H+'reviewed-record-receiver-qualifications-v1.json',q)", start)
        block = text[start:end]
        body = block.splitlines()[1:]
        replacement = " extra_ref=d.get('historical_qualification_admission')\n if extra_ref is not None:\n"
        replacement += "  need(type(extra_ref)is dict and set(extra_ref)=={'path','bytes','sha256'} and re.fullmatch(re.escape(H+'historical-qualification-admission-v')+r'[1-9][0-9]*\\.json',extra_ref['path']),'Exact optional historical qualification admission required')\n"
        replacement += "  p.check(extra_ref);extra_path=extra_ref['path']\n"
        replacement += '\n'.join(' ' + line for line in body) + '\n'
        text = text[:start] + replacement + text[end:]
    if role == 'publication-prep/preflight_v2.py':
        text = replace_once(text,
            "ref['path']==D+'blind-halo/advisory-packet-v1.json'",
            "type(ref['path'])is str and re.fullmatch(re.escape(D)+r'blind(?:-halo)?/advisory-packet-v[1-9][0-9]*\\.json',ref['path'])is not None")
        text = replace_once(text, 'import json,gzip', 'import json,gzip,re')
    if role == 'publication-engineering/prepare_support_advisory_v1.py':
        text = replace_once(text,
            "    b=read('theory409-baseline.json');scope=read(scope_path);pointer_path=",
            "    from verify_predecessor_v1 import verify\n    verify()\n    b=read('theory409-baseline.json');scope=read(scope_path);pointer_path=")
    compile(text, PREFIX + role, 'exec')
    return text, edits


def main():
    need(sha256(baseline_source(OLD)).hexdigest() == OLD_SHA, 'Pinned408 adapter changed')
    spec = importlib.util.spec_from_file_location('verified_effective408', ROOT / OLD)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    inputs = [pin(OLD)]
    for ref in old.dependencies():
        baseline_source(ref['path'])
        inputs.append(pin(ref['path']))
    effective = {role: old.source_for(role) for role in old.SOURCES if role not in SUPERSEDED}
    origins = {role: dict(kind='effective-source', adapter=pin(OLD), effective_sha256=sha256(text.encode()).hexdigest())
               for role, text in effective.items()}
    for role in LATEST:
        source = 'campaign-code/theory408/' + role
        effective[role] = baseline_source(source).decode()
        origins[role] = dict(kind='final-direct-source', source=pin(source))
        inputs.append(pin(source))
    outputs = []
    for role, original in sorted(effective.items()):
        text, edits = adapt(role, original)
        outputs.append(dict(role=role, origin=origins[role], campaign_token_edits=edits,
                            output=freeze(PREFIX + role, text.encode())))
    manifest = dict(schema='Theory409DirectImplementationMigration-v1', repository_commit=BASELINE,
        automatic_promotions=0, mathematical_execution_credit=0, source_execution_credit=0,
        historical_evidence_rewritten=False, root_adjudicated=False,
        inputs=list({x['path']: x for x in inputs}.values()), outputs=outputs,
        explicit_migrations=['Initial409 snapshots are v1; captured predecessor408 snapshots remain v2.',
            'No409 late extension is fabricated;408 extension pointer becomes inherited408 provenance.',
            'Optional current qualification admission requires an explicit exact root decision pin.',
            'Root-pinned blind packet may use blind or blind-halo directory; no path fallback.',
            'Final408 closure v4 and independent count view v2 are preserved, including metadata compatibility.'])
    out = freeze(PREFIX + 'publication-engineering/implementation-manifest-v1.json',
                 (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode())
    print(json.dumps(dict(status='PASS-ENGINEERING-ONLY', implementation_count=len(outputs),
                          manifest=out, authority_destinations_written=[], automatic_promotions=0)))


if __name__ == '__main__':
    main()

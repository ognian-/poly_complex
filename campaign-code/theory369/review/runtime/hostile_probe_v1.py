"""Contained runtime audit; no live atlas, config, or proof mutation."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile
import types

ROOT = Path(__file__).resolve().parents[4]
CODE = ROOT / 'apoly/reviewed_frontier_search.py'


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def module():
    spec = importlib.util.spec_from_file_location('isolated_reviewed_frontier', CODE)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def fixture(path):
    def write(name, value):
        raw = canonical(value)
        (path / name).write_bytes(raw)
        return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())
    evidence = write('proof.json', {'scope': 'local fixture proof only'})
    row = dict(id='fixture-row', parents=['fixture-parent'], evidence=[evidence],
               guards=['No native binding'], authority='independently reconstructed fixture',
               automatic_promotions=0, semantic_executable=False,
               full_parent_closed=False, native_ports=0)
    records = write('records.json', {'schema': 'ReviewedFrontierRecords-v1', 'records': [row]})
    admission = write('admission.json', dict(schema='ReviewedFrontierAdmission-v1',
                      adjudicated_by='root', automatic_promotions=0,
                      status='ADMITTED-SCOPED-WITH-GUARDS',
                      decisions=[dict(id=row['id'], record_sha256=sha256(canonical(row)).hexdigest())]))
    manifest = write('manifest.json', dict(schema='ReviewedFrontierManifest-v1',
                     automatic_promotions=0, libraries=[dict(records=records, admission=admission)]))
    return dict(reviewed_frontier=dict(automatic_promotions=0, native_execution=False,
                                      entrypoint='apoly/reviewed_frontier_search.py', manifest=manifest))


def run_case(name, mutation):
    with tempfile.TemporaryDirectory(prefix='theory369-runtime-audit-') as directory:
        path = Path(directory)
        config = fixture(path)
        impl = module()
        owner = impl.ReviewedFrontier(config, root=path)
        mutation(impl, owner, config, path)
        first = second = None
        try:
            first = owner.query('fixture-parent')
        except Exception as error:
            first = dict(rejected=True, error=type(error).__name__, reason=str(error))
        try:
            second = owner.query('fixture-parent')
        except Exception as error:
            second = dict(rejected=True, error=type(error).__name__, reason=str(error))
        finally:
            owner.close()
        return dict(case=name, first=first, second=second,
                    permanent_rejection=first.get('rejected') is True and second.get('rejected') is True)


def constants_mutation(impl, owner, config, path):
    method = impl.ReviewedFrontier.query
    old = method.__code__
    changed = tuple(7 if type(value) is int and value == 0 else value for value in old.co_consts)
    method.__code__ = old.replace(co_consts=changed)
    assert method.__code__.co_code == old.co_code


def defaults_mutation(impl, owner, config, path):
    impl.ReviewedFrontier.query.__defaults__ = (5,)


def row_mutation(impl, owner, config, path):
    owner._records[0]['automatic_promotions'] = 1


def evidence_mutation(impl, owner, config, path):
    (path / 'proof.json').write_bytes(b'changed evidence')


def configuration_mutation(impl, owner, config, path):
    config['reviewed_frontier']['automatic_promotions'] = 1


def code_mutation(impl, owner, config, path):
    impl.ReviewedFrontier.query = lambda self, question, limit=4: {}


def main():
    cases = [run_case(name, mutation) for name, mutation in [
        ('changed-code-constants-same-opcodes', constants_mutation),
        ('changed-callable-default', defaults_mutation),
        ('changed-record-authority', row_mutation),
        ('changed-contained-evidence', evidence_mutation),
        ('changed-caller-configuration-policy', configuration_mutation),
        ('replaced-query-callable', code_mutation),
    ]]
    output = dict(schema='Theory369ContainedRuntimeHostiles-v1',
                  implementation=dict(path=str(CODE.relative_to(ROOT)), bytes=CODE.stat().st_size,
                                      sha256=sha256(CODE.read_bytes()).hexdigest()),
                  fixture_scope='Ephemeral contained files and isolated Python module instances only',
                  Source_instances=0, native_checker_calls=0, live_mutations=0, cases=cases)
    target = Path(__file__).with_name('hostile-receipt-v1.json')
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'receipt': str(target.relative_to(ROOT)),
                      'cases': [{'case': c['case'], 'permanent_rejection': c['permanent_rejection']}
                                for c in cases]}, indent=2))


if __name__ == '__main__':
    main()

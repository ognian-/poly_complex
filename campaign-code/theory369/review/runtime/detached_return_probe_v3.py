"""Contained reproduction of the reviewed info-result alias, without live mutation."""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[4]
CODE = ROOT / 'apoly/reviewed_frontier_search.py'


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def main():
    raw = CODE.read_bytes()
    with tempfile.TemporaryDirectory(prefix='theory369-info-alias-v3-') as directory:
        root = Path(directory)
        (root / 'apoly').mkdir()
        copy = root / 'apoly/reviewed_frontier_search.py'
        copy.write_bytes(raw)
        spec = importlib.util.spec_from_file_location('contained_info_alias_v3', copy)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        def write(name, value):
            data = canonical(value)
            (root / name).write_bytes(data)
            return dict(path=name, bytes=len(data), sha256=sha256(data).hexdigest())
        proof = write('proof.json', {'scope': 'contained fixture only'})
        row = dict(id='fixture-row', parents=['fixture-parent'], evidence=[proof],
                   automatic_promotions=0, semantic_executable=False,
                   full_parent_closed=False, native_ports=0, guards=['No native binding'])
        records = write('records.json', dict(schema='ReviewedFrontierRecords-v1', records=[row]))
        admission = write('admission.json', dict(schema='ReviewedFrontierAdmission-v1',
                          adjudicated_by='root', automatic_promotions=0,
                          status='ADMITTED-SCOPED-WITH-GUARDS',
                          decisions=[dict(id=row['id'], record_sha256=sha256(canonical(row)).hexdigest())]))
        manifest = write('manifest.json', dict(schema='ReviewedFrontierManifest-v1',
                         automatic_promotions=0, libraries=[dict(records=records, admission=admission)]))
        config = dict(reviewed_frontier=dict(automatic_promotions=0, native_execution=False,
                      entrypoint='apoly/reviewed_frontier_search.py', manifest=manifest))
        owner = module.ReviewedFrontier(config, root=root)
        baseline = owner.info()
        detached = baseline['manifest'] is not owner._manifest_ref
        baseline['manifest']['sha256'] = '0' * 64
        try:
            owner.verify()
        except ValueError as error:
            after_mutation = dict(rejected=True, reason=str(error), poisoned=owner.poisoned)
        else:
            after_mutation = dict(rejected=False, poisoned=owner.poisoned)
        owner.close()
    output = dict(schema='Theory369InfoDetachmentPrototype-v3',
                  status='PASS' if detached and not after_mutation['rejected'] else 'FAIL',
                  implementation=dict(path=str(CODE.relative_to(ROOT)), bytes=len(raw),
                                      sha256=sha256(raw).hexdigest()),
                  info_manifest_detached=detached, after_return_mutation=after_mutation,
                  recommended_fix='Copy the manifest ref in info(), for example json.loads(canonical(self._manifest_ref)).',
                  Source_instances=0, native_checker_calls=0, live_mutations=0,
                  fixture_scope='Copied service, synthetic admission/record/evidence in a TemporaryDirectory')
    target = Path(__file__).with_name('detached-return-receipt-v3.json')
    if target.exists():
        raise FileExistsError('Prototype evidence is append-only: ' + str(target))
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps(output, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

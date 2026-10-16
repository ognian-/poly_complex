from common_v1 import *
common = ['campaign-code/theory361/run-python.sh', 'campaign-code/theory358/run-python.sh']
local = {
    'c49-cycle': ['root/c49_marked_cycle_service_v1.py', 'root/ns-ribbon-homology-output-v2.json'],
    'octic-period': ['analytic/octic_period_service_v1.py'],
    'cubic-inverse': ['geometry/cubic_inverse_v1.py'],
}
rows = {}
for service, files in local.items():
    files = ['campaign-code/theory424/' + p for p in files]
    if service == 'cubic-inverse':
        files += ['campaign-code/theory421/geometry/cubic-coordinates-output-v1.json']
    prefix = ['python3', '-B'] if service == 'c49-cycle' else ['bash', common[0]]
    rows[service] = dict(command=prefix + [files[0]], dependencies=[pin(p) for p in files + ([] if service == 'c49-cycle' else common)])
put('dependency-lock-v1.json', dict(schema='Theory424CandidateDependencyLock-v1', services=rows, external_packages_atomic_snapshot=False, permanent_mutation_history=False, automatic_promotions=0))
p = D/'published_candidates_v1.py';p.write_text(p.read_text().replace("MANIFEST_SHA = 'PENDING'", "MANIFEST_SHA = '" + pin(D/'dependency-lock-v1.json')['sha256'] + "'"))
print(json.dumps({k:len(v['dependencies']) for k,v in rows.items()}))

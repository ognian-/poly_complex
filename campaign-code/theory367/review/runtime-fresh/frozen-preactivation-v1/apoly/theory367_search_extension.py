"""Separate nonzero successor verifier; predecessor zero-native verifier stays intact."""
from hashlib import sha256
import json
from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha

EXPECTED_PORTS=(
    ('marked-moment-poly-cellular-construction','MarkedMomentPolyInput367','MarkedMomentPolyConstruction367'),
    ('finite-projective-nygaard-cones','FiniteProjectiveNygaardInput367','FiniteProjectiveNygaardCones367'),
    ('original-weighted-angular-exact-arithmetic','OriginalWeightedAngularExactInput367','OriginalWeightedAngularExact367'),
    ('initialized-ready-history-reachability','InitializedReadyHistoryInput367','InitializedReadyHistoryReachability367'),
)


def verify_extension(path, expected, backend_path):
    verify_manifest(path, expected)
    manifest=json.loads((ROOT/path).read_text())
    for key, value in (('automatic_promotions',0),('new_native_rules',4),('new_native_interfaces',4),
                       ('native_rules',427),('native_interfaces',439)):
        if type(manifest.get(key)) is not int or manifest[key] != value:
            raise ValueError('reviewed nonzero four-port extension counts required')
    if (manifest.get('root_review_accepted') is not True or manifest.get('finite_arithmetic_only') is not True
            or tuple(tuple(row) for row in manifest.get('literal_ports', [])) != EXPECTED_PORTS):
        raise ValueError('reviewed exact four-port extension required')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT/ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: '+ref['path'])
    runtime=manifest['runtime_dependency']
    if runtime['path'] != 'theory367-runtime-dependencies-v2.json' or file_sha(ROOT/runtime['path']) != runtime['sha256']:
        raise ValueError('changed finite service dependency boundary')
    source=(ROOT/backend_path).read_text()
    active="EXTENSION_SHA='"+expected+"'"
    reviewed=manifest['reviewed_unactivated_backend']
    if source.count(active) != 1 or reviewed['path'] != backend_path:
        raise ValueError('sole declared backend activation required')
    if sha256(source.replace(active, "EXTENSION_SHA='PENDING'", 1).encode()).hexdigest() != reviewed['sha256']:
        raise ValueError('backend changed beyond reviewed digest activation')


def extension_pins(path, backend_path):
    manifest=json.loads((ROOT/path).read_text())
    result={}
    for ref in manifest['pins']+manifest['parent_manifests']+[manifest['runtime_dependency']]:
        if ref['path'] in result and result[ref['path']] != ref['sha256']:
            raise ValueError('conflicting extension source pin: '+ref['path'])
        result[ref['path']]=ref['sha256']
    for name in (path,backend_path):
        actual=file_sha(ROOT/name)
        if name in result and result[name] != actual:
            raise ValueError('conflicting extension runtime pin: '+name)
        result[name]=actual
    return result

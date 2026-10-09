"""Separate nonzero finite-port extension verifier; advisory predecessor intact."""
from hashlib import sha256
import json

from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha

EXPECTED_PORTS=(
    ('marked-gem-map-metric-arithmetic', 'MarkedSamplingArithmeticInput365', 'MarkedGEMMapMetricArithmetic365'),
    ('original-graph-local-metric-arithmetic', 'OriginalGraphLocalMetricArithmeticInput365', 'OriginalGraphLocalMetricArithmetic365'),
    ('original-clock-variational-arguments-arithmetic', 'OriginalClockVariationalArgumentsInput365', 'OriginalClockVariationalArguments365'),
)


def verify_extension(path, expected, backend_path):
    verify_manifest(path, expected)
    manifest=json.loads((ROOT/path).read_text())
    if (type(manifest.get('automatic_promotions')) is not int
            or manifest['automatic_promotions'] != 0
            or type(manifest.get('new_native_rules')) is not int
            or manifest['new_native_rules'] != 3
            or type(manifest.get('new_native_interfaces')) is not int
            or manifest['new_native_interfaces'] != 3
            or type(manifest.get('native_rules')) is not int or manifest['native_rules'] != 423
            or type(manifest.get('native_interfaces')) is not int or manifest['native_interfaces'] != 435
            or manifest.get('root_review_accepted') is not True
            or manifest.get('finite_arithmetic_only') is not True
            or tuple(tuple(row) for row in manifest.get('literal_ports', [])) != EXPECTED_PORTS):
        raise ValueError('reviewed nonzero three-port finite arithmetic extension required')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT/ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: '+ref['path'])
    runtime=manifest['runtime_dependency']
    if (runtime['path'] != 'theory365-runtime-dependencies.json'
            or file_sha(ROOT/runtime['path']) != runtime['sha256']):
        raise ValueError('changed finite arithmetic service dependency boundary')
    source=(ROOT/backend_path).read_text()
    active="EXTENSION_SHA='"+expected+"'"
    reviewed=manifest['reviewed_unactivated_backend']
    if source.count(active) != 1 or reviewed['path'] != backend_path:
        raise ValueError('sole declared backend activation required')
    normalized=source.replace(active, "EXTENSION_SHA='PENDING'", 1).encode()
    if sha256(normalized).hexdigest() != reviewed['sha256']:
        raise ValueError('backend changed beyond reviewed digest activation')


def extension_pins(path, backend_path):
    manifest=json.loads((ROOT/path).read_text())
    result={}
    for ref in manifest['pins']+manifest['parent_manifests']+[manifest['runtime_dependency']]:
        if ref['path'] in result and result[ref['path']] != ref['sha256']:
            raise ValueError('conflicting extension source pin: '+ref['path'])
        result[ref['path']]=ref['sha256']
    for name in (path, backend_path):
        actual=file_sha(ROOT/name)
        if name in result and result[name] != actual:
            raise ValueError('conflicting extension runtime pin: '+name)
        result[name]=actual
    return result

"""Prepared explicit Theory365 finite arithmetic services; not activated."""
from copy import deepcopy
from hashlib import sha256
import json
from types import MappingProxyType

from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal
from theory361_services import verify as verify_parent, pins as parent_pins
import theory365_ports as ports

DEPENDENCY_PATH='theory365-runtime-dependencies.json'
DEPENDENCY_SHA='2de63630598f3daa822edbc923efa663c154377c9631e472c34a734eb1d2e9ce'
SERVICE_PATH='apoly/theory365_services.py'
RECEIVERS=MappingProxyType({
    name: (getattr(ports, name), *sorts) for name, sorts in ports.PORTS.items()
})


def verify():
    # Fail before inherited work when this deliberately unactivated draft is called.
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    verify_parent()
    ports.verify_author()
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    if (type(manifest.get('automatic_promotions')) is not int
            or manifest['automatic_promotions'] != 0
            or type(manifest.get('new_native_rules')) is not int
            or manifest['new_native_rules'] != 3
            or manifest.get('native_rules') != 423
            or manifest.get('native_interfaces') != 435
            or manifest.get('root_review_accepted') is not True):
        raise ValueError('reviewed three-port finite arithmetic dependency boundary required')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT/ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: '+ref['path'])
    source=(ROOT/SERVICE_PATH).read_text()
    active="DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'"
    reviewed=manifest['reviewed_unactivated_service']
    if source.count(active) != 1 or reviewed['path'] != SERVICE_PATH:
        raise ValueError('sole declared service activation required')
    normalized=source.replace(active, "DEPENDENCY_SHA='PENDING'", 1).encode()
    if sha256(normalized).hexdigest() != reviewed['sha256']:
        raise ValueError('service changed beyond reviewed digest activation')
    if any(getattr(ports, name) is not row[0] for name, row in RECEIVERS.items()):
        raise ValueError('finite adapter callable identity changed')


def pins():
    verify()
    result=parent_pins()
    current=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    for ref in current['pins']+current['parent_manifests']:
        if ref['path'] in result and result[ref['path']] != ref['sha256']:
            raise ValueError('conflicting inherited source pin: '+ref['path'])
        result[ref['path']]=ref['sha256']
    for name in (DEPENDENCY_PATH, SERVICE_PATH, 'apoly/theory365_interfaces.py'):
        actual=file_sha(ROOT/name)
        if name in result and result[name] != actual:
            raise ValueError('conflicting runtime source pin: '+name)
        result[name]=actual
    return result


def _call(family, packet):
    verify()
    literal(packet)
    receiver, input_sort, output_sort=RECEIVERS[family]
    if type(packet) is not dict or packet.get('input_sort') != input_sort:
        raise ValueError('exact declared literal input required')
    out=deepcopy(receiver(deepcopy(packet)))
    if (type(out) is not dict or out.get('accepted') is not True
            or out.get('input_sort') != input_sort or out.get('output_sort') != output_sort):
        raise ValueError('exact declared literal output required')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('strict zero promotions')
    verify()
    return dict(accepted=True, automatic_promotions=0, analysis=dict(result=out))


def marked_sampling(packet): return _call('marked_sampling', packet)
def graph_metric(packet): return _call('graph_metric', packet)
def variational_arguments(packet): return _call('variational_arguments', packet)

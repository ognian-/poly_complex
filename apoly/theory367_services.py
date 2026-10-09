"""Advisory four-port service boundary; root alone activates its manifest."""
from copy import deepcopy
from hashlib import sha256
import json
from types import MappingProxyType

from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal
from theory365_services import verify as verify_parent, pins as parent_pins
import theory367_ports as ports

DEPENDENCY_PATH='theory367-runtime-dependencies-v2.json'
DEPENDENCY_SHA='0e4f05bcfb5422bca60daeaf6fd7895b05764626044805c079411052bcfb9e39'
SERVICE_PATH='apoly/theory367_services.py'
RECEIVERS=MappingProxyType({name: (getattr(ports, name), *sorts) for name, sorts in ports.PORTS.items()})
_PORT_CALLABLES=MappingProxyType({name:getattr(ports,name) for name in
    ('verify_author','_verify_author','author_invariants','_author_memory_check','_contract','_initialize','canonical','exact_equal','_constant',
     'integer','rational','_keys','_compute','receive','moment_poly','nygaard','clock','reachability')})
_PORT_CODES=MappingProxyType({name:fn.__code__ for name,fn in _PORT_CALLABLES.items()})
_SERVICE_FAILED=False
_SEALED_ACTIVATION=(DEPENDENCY_PATH,DEPENDENCY_SHA,SERVICE_PATH,ports.AUTHOR_CONTRACT_PATH,
                    ports.AUTHOR_CONTRACT_SHA,dict(ports.PORTS))


def _memory_check():
    if _SERVICE_FAILED: raise ValueError('failed finite service runtime; fresh initialization required')
    if (DEPENDENCY_PATH,DEPENDENCY_SHA,SERVICE_PATH,ports.AUTHOR_CONTRACT_PATH,
            ports.AUTHOR_CONTRACT_SHA,dict(ports.PORTS)) != _SEALED_ACTIVATION:
        raise ValueError('finite service activation or sort identity changed')
    if any(getattr(ports,name) is not fn for name,fn in _PORT_CALLABLES.items()):
        raise ValueError('finite parser/guard/adapter callable identity changed')
    if any(getattr(ports,name).__code__ is not code for name,code in _PORT_CODES.items()):
        raise ValueError('finite parser/guard/adapter callable code changed')
    if any(getattr(ports,name) is not row[0] for name,row in RECEIVERS.items()):
        raise ValueError('finite adapter callable identity changed')
    for name,(fn,code) in _SERVICE_FUNCTIONS.items():
        if globals().get(name) is not fn or fn.__code__ is not code:
            raise ValueError('finite service callable identity or code changed: '+name)
    ports.author_invariants()


def runtime_invariants():
    global _SERVICE_FAILED
    try:_memory_check()
    except BaseException:
        _SERVICE_FAILED=True
        raise


def _verify():
    if _SERVICE_FAILED: raise ValueError('failed finite service runtime; fresh initialization required')
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    verify_parent()
    ports.verify_author()
    runtime_invariants()
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    for key, expected in (('automatic_promotions',0), ('new_native_rules',4),
                          ('new_native_interfaces',4), ('native_rules',427), ('native_interfaces',439)):
        if type(manifest.get(key)) is not int or manifest[key] != expected:
            raise ValueError('reviewed four-port finite dependency counts required')
    if manifest.get('root_review_accepted') is not True or manifest.get('finite_arithmetic_only') is not True:
        raise ValueError('root-reviewed bounded computation boundary required')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT/ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: '+ref['path'])
    source=(ROOT/SERVICE_PATH).read_text()
    active="DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'"
    reviewed=manifest['reviewed_unactivated_service']
    if source.count(active) != 1 or reviewed['path'] != SERVICE_PATH:
        raise ValueError('sole declared service activation required')
    if sha256(source.replace(active, "DEPENDENCY_SHA='PENDING'", 1).encode()).hexdigest() != reviewed['sha256']:
        raise ValueError('service changed beyond reviewed digest activation')
    runtime_invariants()


def verify():
    global _SERVICE_FAILED
    try:_verify()
    except BaseException:
        _SERVICE_FAILED=True
        raise


def pins():
    verify()
    result=parent_pins()
    current=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    for ref in current['pins']+current['parent_manifests']:
        if ref['path'] in result and result[ref['path']] != ref['sha256']:
            raise ValueError('conflicting inherited source pin: '+ref['path'])
        result[ref['path']]=ref['sha256']
    for name in (DEPENDENCY_PATH, SERVICE_PATH, 'apoly/theory367_interfaces.py'):
        actual=file_sha(ROOT/name)
        if name in result and result[name] != actual:
            raise ValueError('conflicting runtime source pin: '+name)
        result[name]=actual
    return result


def _call(family, packet):
    verify()
    literal(packet)
    receiver, input_sort, output_sort=RECEIVERS[family]
    if type(packet) is not dict or type(packet.get('input_sort')) is not str or packet['input_sort'] != input_sort:
        raise ValueError('exact declared literal input required')
    out=deepcopy(receiver(deepcopy(packet)))
    if (type(out) is not dict or set(out) != {'accepted','status','input_sort','output_sort','computation',
                                           'authority','automatic_promotions','analytic_proofs_executed','source_card_cast'}
            or out['accepted'] is not True or out['status'] != 'constructed'
            or out['input_sort'] != input_sort or out['output_sort'] != output_sort
            or out['analytic_proofs_executed'] is not False or out['source_card_cast'] is not False
            or type(out['automatic_promotions']) is not int or out['automatic_promotions'] != 0
            or not ports.exact_equal(out['computation'], packet['expected_goal'])):
        raise ValueError('complete exact independently supplied output required')
    verify()
    return dict(accepted=True, automatic_promotions=0, analysis=dict(result=out))


def moment_poly(packet): return _call('moment_poly', packet)
def nygaard(packet): return _call('nygaard', packet)
def clock(packet): return _call('clock', packet)
def reachability(packet): return _call('reachability', packet)


_SERVICE_FUNCTIONS=MappingProxyType({name:(globals()[name],globals()[name].__code__) for name in
    ('verify','_verify','runtime_invariants','_memory_check','pins','_call','moment_poly','nygaard','clock','reachability')})

"""Root-reviewed literal Theory361 services; one declared activation digest."""
from copy import deepcopy
from hashlib import sha256
import json

from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal
from theory360_services import verify as verify_parent, pins as parent_pins
from theory360_live_search_current_v2 import verify_revision
import theory361_period as period
import theory361_group_higher as group
import theory361_crossed_carrier as crossed
import theory361_clock_cells as clock
import theory361_eml_stein as eml_stein

DEPENDENCY_PATH='theory361-runtime-dependencies.json'
DEPENDENCY_SHA='bb1c801ee012aca4c8fc912648feacb4f774f2cea64499e289f308f566807743'

RECEIVERS={
    'graph': (period.graph, period.GRAPH_INPUT, period.GRAPH_OUTPUT),
    'complement': (period.complement, period.CHOICE_INPUT, period.CHOICE_OUTPUT),
    'changed_work2': (group.changed_work2, group.WORK2_INPUT, group.WORK2_OUTPUT),
    'heisenberg': (group.heisenberg, group.HEIS_INPUT, group.HEIS_OUTPUT),
    'crossed': (crossed.construct, crossed.INPUT, crossed.OUTPUT),
    'clock_cells': (clock.construct, clock.INPUT, clock.OUTPUT),
    'algebraic_eml': (eml_stein.eml, eml_stein.EML_INPUT, eml_stein.EML_OUTPUT),
    'schwartz_stein': (eml_stein.stein, eml_stein.STEIN_INPUT, eml_stein.STEIN_OUTPUT),
}


def verify():
    verify_parent()
    verify_revision()
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    if type(manifest.get('automatic_promotions')) is not int or manifest['automatic_promotions'] != 0:
        raise ValueError('strict zero-promotion dependency boundary')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT/ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: '+ref['path'])
    text=(ROOT/'apoly/theory361_services.py').read_text()
    active="DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'"
    reviewed=manifest['reviewed_unactivated_service']
    if text.count(active) != 1 or reviewed['path'] != 'apoly/theory361_services.py':
        raise ValueError('sole declared service activation required')
    normalized=text.replace(active, "DEPENDENCY_SHA='PENDING'", 1).encode()
    if sha256(normalized).hexdigest() != reviewed['sha256']:
        raise ValueError('service changed beyond reviewed digest activation')


def pins():
    verify()
    result=parent_pins()
    revision=json.loads((ROOT/'theory360-search-revision-dependencies.json').read_text())
    current=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    for ref in revision['pins']+current['pins']+current['parent_manifests']:
        if ref['path'] in result and result[ref['path']] != ref['sha256']:
            raise ValueError('conflicting inherited source pin: '+ref['path'])
        result[ref['path']]=ref['sha256']
    for name in (DEPENDENCY_PATH, 'apoly/theory361_services.py',
                 'apoly/theory361_interfaces.py', 'apoly/theory360_live_search_current_v2.py'):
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
    if type(out) is not dict or out.get('accepted') is not True or out.get('input_sort') != input_sort or out.get('output_sort') != output_sort:
        raise ValueError('exact declared literal output required')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('strict zero promotions')
    verify()
    return dict(accepted=True, automatic_promotions=0, analysis=dict(result=out))


def graph(packet): return _call('graph', packet)
def complement(packet): return _call('complement', packet)
def changed_work2(packet): return _call('changed_work2', packet)
def heisenberg(packet): return _call('heisenberg', packet)
def crossed(packet): return _call('crossed', packet)
def clock_cells(packet): return _call('clock_cells', packet)
def algebraic_eml(packet): return _call('algebraic_eml', packet)
def schwartz_stein(packet): return _call('schwartz_stein', packet)

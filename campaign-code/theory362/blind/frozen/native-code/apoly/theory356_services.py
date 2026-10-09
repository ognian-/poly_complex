"""Reviewed receiver-local literal ports; authority remains scoped."""
from hashlib import sha256
import importlib
import json
from autonomous_runtime import invoke, verify_manifest
from theory257_adjudication import ROOT

DEPENDENCY_PATH = 'theory356-runtime-dependencies.json'
DEPENDENCY_SHA = '4037fde2f470775c73a020819db83dde6740347c2a34db61bc04d30c05ac9baf'


def verify():
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    manifest = json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source = (ROOT/'apoly/theory356_services.py').read_text()
    active = "DEPENDENCY_SHA = '"+DEPENDENCY_SHA+"'"
    if source.count(active) != 1:
        raise ValueError('sole reviewed activation literal required')
    draft = source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1)
    reviewed = manifest['reviewed_unactivated_service']
    if reviewed['path'] != 'apoly/theory356_services.py' or sha256(draft.encode()).hexdigest() != reviewed['sha256']:
        raise ValueError('service changed beyond reviewed activation')


def _call(family, packet):
    verify()
    if type(packet) is not dict: raise ValueError('supplied literal receiver packet')
    out = invoke(356, family, packet, DEPENDENCY_PATH, DEPENDENCY_SHA)
    expected = importlib.import_module('theory356_'+family).OUTPUT_SORT
    if type(out) is not dict or out.get('accepted') is not True or type(out.get('analysis')) is not dict:
        raise ValueError('receiver-local analysis required')
    result = out['analysis'].get('result')
    if type(result) is not dict or result.get('output_sort') != expected:
        raise ValueError('actual receiver output; no source metadata cast')
    if type(result.get('automatic_promotions')) is not int or result['automatic_promotions'] != 0:
        raise ValueError('receiver automatic promotions forbidden')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('automatic promotions forbidden')
    verify()
    return out


def geometry(packet): return _call('geometry', packet)
def computation(packet): return _call('computation', packet)

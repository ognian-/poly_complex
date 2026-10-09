"""Root-reviewed Work2 and noncentral Gamma receivers, retaining all inherited authority guards."""
from hashlib import sha256
import importlib
import json
from autonomous_runtime import invoke, verify_manifest
from theory257_adjudication import ROOT

DEPENDENCY_PATH = 'theory348-runtime-dependencies.json'
DEPENDENCY_SHA = 'f49e06d29281414728f374ab2d43a39dafbb321f7dde362b1e80f8de3987abde'


def verify():
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    manifest = json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source = (ROOT/'apoly/theory348_services.py').read_text()
    active = "DEPENDENCY_SHA = '"+DEPENDENCY_SHA+"'"
    if source.count(active) != 1:
        raise ValueError('sole reviewed activation literal required')
    draft = source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1)
    reviewed = manifest['reviewed_unactivated_service']
    if reviewed['path'] != 'apoly/theory348_services.py' or sha256(draft.encode()).hexdigest() != reviewed['sha256']:
        raise ValueError('service changed beyond reviewed activation')


def _call(family, packet):
    verify()
    if type(packet) is not dict:
        raise ValueError('supplied literal receiver packet')
    out = invoke(348, family, packet, DEPENDENCY_PATH, DEPENDENCY_SHA)
    expected = importlib.import_module('theory348_'+family).OUTPUT_SORT
    if type(out) is not dict or out.get('accepted') is not True or type(out.get('analysis')) is not dict:
        raise ValueError('receiver-local analysis required')
    result = out['analysis'].get('result')
    if type(result) is not dict or result.get('output_sort') != expected:
        raise ValueError('exact receiver output; no source metadata cast')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('automatic promotions forbidden')
    verify()
    return out


def integral(packet): return _call('integral', packet)
def metric(packet): return _call('metric', packet)
def semantics(packet): return _call('semantics', packet)
def diffuse(packet): return _call('diffuse', packet)

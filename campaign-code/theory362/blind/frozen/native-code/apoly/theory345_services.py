"""Reviewed six-family literal services; PENDING is never executable authority."""
from hashlib import sha256
import importlib
import json

from autonomous_runtime import invoke, verify_manifest
from theory257_adjudication import ROOT

DEPENDENCY_PATH = 'theory345-runtime-dependencies.json'
DEPENDENCY_SHA = '11e9a426539a58689c0290ccdb4b9d5a9908ad4ce34ba60bcd3962f3d571573f'


def verify():
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    manifest = json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source = (ROOT/'apoly/theory345_services.py').read_text()
    active = "DEPENDENCY_SHA = '"+DEPENDENCY_SHA+"'"
    if source.count(active) != 1:
        raise ValueError('sole reviewed service digest literal required')
    draft = source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1)
    reviewed = manifest['reviewed_unactivated_service']
    if reviewed['path'] != 'apoly/theory345_services.py' or sha256(draft.encode()).hexdigest() != reviewed['sha256']:
        raise ValueError('service source changed beyond reviewed PENDING-only transition')


def _call(family, packet):
    verify()
    if type(packet) is not dict:
        raise ValueError('literal typed native345 packet required')
    out = invoke(345, family, packet, DEPENDENCY_PATH, DEPENDENCY_SHA)
    module = importlib.import_module('theory345_'+family)
    expected = module.OUTPUT_INTERFACE if family == 'overlap' else module.OUTPUT_SORT
    if type(out) is not dict or out.get('accepted') is not True or type(out.get('analysis')) is not dict:
        raise ValueError('accepted receiver-local native analysis required')
    result = out['analysis'].get('result')
    if type(result) is not dict or out.get('output_sort', result.get('output_sort')) != expected:
        raise ValueError('exact native345 output sort required; no metadata cast')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('native345 automatic promotion is forbidden')
    verify()
    return out


def overlap(packet): return _call('overlap', packet)
def normalization(packet): return _call('normalization', packet)
def uniform(packet): return _call('uniform', packet)
def pole(packet): return _call('pole', packet)
def geometric(packet): return _call('geometric', packet)
def cross(packet): return _call('cross', packet)

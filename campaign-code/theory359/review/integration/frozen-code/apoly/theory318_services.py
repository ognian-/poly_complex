"""Reviewed literal receivers; obstruction outputs are not positive fillers."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

DEPENDENCY_PATH = 'theory318-runtime-dependencies.json'
DEPENDENCY_SHA = '73af1d2227522be0e358111c20243092cec4ce433aab3773647ab3a3bd2ba3f0'

def verify():
    raw = (ROOT / DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA == 'PENDING' or sha256(raw).hexdigest() != DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory318 runtime closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT / row['path']) != row['sha256']:
            raise ValueError('changed runtime dependency: ' + row['path'])

def guarded(fn):
    @wraps(fn)
    def call(value):
        verify(); literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call

@guarded
def rdic(value):
    from theory318_rdic import receive_packet
    return receive_packet(value)

@guarded
def ruler(value):
    from theory318_ruler import receive_packet
    return receive_packet(value)

@guarded
def hodge(value):
    from theory318_hodge import receive_packet
    return receive_packet(value)

@guarded
def geometry(value):
    from theory318_geometry import receive_packet
    return receive_packet(value)

@guarded
def transfer(value):
    from theory318_transfer import receive_packet
    return receive_packet(value)

@guarded
def metric(value):
    from theory318_metric import receive_packet
    return receive_packet(value)

@guarded
def overlap(value):
    from theory318_overlap import receive_packet
    return receive_packet(value)

@guarded
def corner(value):
    from theory318_corner import receive_packet
    return receive_packet(value)

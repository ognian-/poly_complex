"""Main-reviewed literal receivers; an analysis output is not always a filler."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal

DEPENDENCY_PATH='theory320-runtime-dependencies.json'
DEPENDENCY_SHA='37cd090efcdc10ac44a7177b6fef241dc689d128abb9c11a244f961c462bcc04'

def verify():
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory320 runtime closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:raise ValueError('changed runtime dependency: '+row['path'])

def guarded(fn):
    @wraps(fn)
    def call(value):
        verify();literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call

@guarded
def joint(p):
    from theory320_joint import receive_packet
    return receive_packet(p)
@guarded
def rdic(p):
    from theory320_rdic import receive_packet
    return receive_packet(p)
@guarded
def fold(p):
    from theory320_fold import receive_packet
    return receive_packet(p)
@guarded
def hodge(p):
    from theory320_hodge import receive_packet
    return receive_packet(p)
@guarded
def transfer(p):
    from theory320_transfer import receive_packet
    return receive_packet(p)
@guarded
def metric(p):
    from theory320_metric import receive_packet
    return receive_packet(p)

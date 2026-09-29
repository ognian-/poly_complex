"""Main-reviewed literal receivers; an analysis output is not always a filler."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal

DEPENDENCY_PATH='theory321-runtime-dependencies.json'
DEPENDENCY_SHA='b4ebd08d43ee96dfb871e0c5c58e339391a980268c58031e96166aeb89e97a35'

def verify():
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory321 runtime closure')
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
    from theory321_joint import receive_packet
    return receive_packet(p)
@guarded
def rdic(p):
    from theory321_rdic import receive_packet
    return receive_packet(p)
@guarded
def fold(p):
    from theory321_fold import receive_packet
    return receive_packet(p)
@guarded
def hodge(p):
    from theory321_hodge import receive_packet
    return receive_packet(p)
@guarded
def atomic(p):
    from theory321_atomic import receive_packet
    return receive_packet(p)
@guarded
def metric(p):
    from theory321_metric import receive_packet
    return receive_packet(p)

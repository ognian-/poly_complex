"""Main-reviewed literal receivers; an analysis output is not always a filler."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal

DEPENDENCY_PATH='theory319-runtime-dependencies.json'
DEPENDENCY_SHA='16b4f93075568b6605f98d56a136b6fe125812beb0ac4700e7f76711de3628bd'

def verify():
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory319 runtime closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:raise ValueError('changed runtime dependency: '+row['path'])

def guarded(fn):
    @wraps(fn)
    def call(value):
        verify();literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call

@guarded
def rdic(p):
    from theory319_rdic import receive_packet
    return receive_packet(p)
@guarded
def fold(p):
    from theory319_fold import receive_packet
    return receive_packet(p)
@guarded
def geometry(p):
    from theory319_geometry import receive_packet
    return receive_packet(p)
@guarded
def hodge(p):
    from theory319_hodge import receive_packet
    return receive_packet(p)
@guarded
def transfer(p):
    from theory319_transfer import receive_packet
    return receive_packet(p)
@guarded
def metric(p):
    from theory319_metric import receive_packet
    return receive_packet(p)
@guarded
def hyperkahler(p):
    from theory319_hyperkahler import receive_packet
    return receive_packet(p)
@guarded
def producer(p):
    from theory319_producer import receive_packet
    return receive_packet(p)

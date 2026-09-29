"""Reviewed literal analyses; execution does not discharge every inner debt."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory325-runtime-dependencies.json'
DEPENDENCY_SHA='9986fa61ad998200c812585001fba06a2f56740ac1e7afb07859b85599e333f5'

def verify():
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory325 runtime closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:
            raise ValueError('changed runtime dependency: '+row['path'])

def guarded(fn):
    @wraps(fn)
    def call(value):
        verify(); literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call

@guarded
def specialization(p):
    from theory325_specialization import receive_packet
    return receive_packet(p)

@guarded
def rdic(p):
    from theory325_rdic import analysis
    return analysis(p)

@guarded
def fold(p):
    from theory325_fold import receive_packet
    return receive_packet(p)

@guarded
def hodge(p):
    from theory325_hodge import analysis
    return analysis(p)

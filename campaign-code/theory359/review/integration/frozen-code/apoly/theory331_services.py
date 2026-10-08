"""Supplied local analyses, with main-reviewed flattened dependency guards."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory331-runtime-dependencies-v1.json'
DEPENDENCY_SHA='8e22eb9cfb676794ea069cb902a5f670d1bb6ae432f6c13cd967b3938fe8fd4f'

def verify():
    if DEPENDENCY_SHA=='PENDING':raise ValueError('unreviewed331 dependency boundary')
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('changed331 manifest')
    for r in json.loads(raw)['pins']:
        if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed dependency '+r['path'])

def guarded(f):
    @wraps(f)
    def call(p):
        verify();literal(p);out=deepcopy(f(deepcopy(p)))
        if type(out)==dict and out.get('accepted') is False:
            raise ValueError(out.get('error','receiver rejected supplied packet'))
        verify();return out
    return call

@guarded
def geometry(p):
    from theory331_geometry import receive_packet
    return receive_packet(p)
@guarded
def work2(p):
    from theory331_work2 import receive_packet
    return receive_packet(p)
@guarded
def hodge(p):
    from theory331_hodge import receive_packet
    return receive_packet(p)
@guarded
def metric(p):
    from theory331_metric import receive_packet
    return receive_packet(p)
@guarded
def completion(p):
    from theory331_completion import receive_packet
    return receive_packet(p)


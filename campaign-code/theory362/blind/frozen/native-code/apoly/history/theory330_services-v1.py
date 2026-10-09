"""Supplied local analyses, with main-reviewed flattened dependency guards."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory330-runtime-dependencies-v1.json'
DEPENDENCY_SHA='5afe76767b57e78eeda44b7e1801af04de8454f2fa6e3e94c043b1488eb025bb'

def verify():
    if DEPENDENCY_SHA=='PENDING':raise ValueError('unreviewed330 dependency boundary')
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('changed330 manifest')
    for r in json.loads(raw)['pins']:
        if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed dependency '+r['path'])

def guarded(f):
    @wraps(f)
    def call(p):
        verify();literal(p);out=deepcopy(f(deepcopy(p)));verify();return out
    return call

@guarded
def geometry(p):
    from theory330_geometry import receive_packet
    return receive_packet(p)
@guarded
def work2(p):
    from theory330_work2 import receive_packet
    return receive_packet(p)
@guarded
def hodge(p):
    from theory330_hodge import receive_packet
    return receive_packet(p)
@guarded
def metric(p):
    from theory330_metric import receive_packet
    return receive_packet(p)
@guarded
def completion(p):
    from theory330_completion import receive_packet
    return receive_packet(p)

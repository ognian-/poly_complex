"""Reviewed supplied operations; guarded mathematical dependency closure."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal

DEPENDENCY_PATH='theory329-runtime-dependencies.json'
DEPENDENCY_SHA='2ad3bbfdaceec04fa2d19ff0e85f2d8e8435b514e1db68bb2d6815d3f87908ba'
def verify():
    if DEPENDENCY_SHA=='PENDING':raise ValueError('unreviewed Theory329 closure')
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('changed Theory329 closure')
    for r in json.loads(raw)['pins']:
        if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed dependency '+r['path'])
def guarded(f):
    @wraps(f)
    def call(p):
        verify();literal(p)
        return deepcopy(f(deepcopy(p)))
    return call
@guarded
def scroll(p):
    from theory329_scroll import receive_packet
    return receive_packet(p)
@guarded
def work2(p):
    from theory329_work2 import receive_packet
    if p.get('receiver')!='FermatProperSectionTrace':raise ValueError('proper trace required')
    return receive_packet(p)
@guarded
def marked(p):
    from theory329_work2 import receive_packet
    if p.get('receiver')!='MarkedGraphChainCapPush':raise ValueError('marked native chain required')
    return receive_packet(p)
@guarded
def hodge(p):
    from theory329_hodge import analysis
    return analysis(p)
@guarded
def metric(p):
    from theory329_metric import receive_packet
    return receive_packet(p)
@guarded
def completion(p):
    from theory329_completion import receive_packet
    return receive_packet(p)

"""Explicit supplied constructions; main review and immutable dependencies."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal

DEPENDENCY_PATH='theory328-runtime-dependencies-v2.json'
DEPENDENCY_SHA='febd88b25a77fc0aa409d92fd4e189a8cb1022de790c766985b5c04d284ba10c'


def verify():
    if DEPENDENCY_SHA=='PENDING':raise ValueError('unreviewed Theory328 closure')
    raw=(ROOT/DEPENDENCY_PATH).read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed Theory328 closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:raise ValueError('changed dependency '+row['path'])


def guarded(fn):
    @wraps(fn)
    def call(value):
        verify();literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call


@guarded
def cubic(p):
    from theory328_compiler import receive_packet
    if p.get('receiver')!='Fermat405GeometricCompiler':raise ValueError('cubic receiver required')
    return receive_packet(p)


@guarded
def quadric(p):
    from theory328_compiler import receive_packet
    if p.get('receiver')!='CellularQuadricCycleCompiler':raise ValueError('quadric receiver required')
    return receive_packet(p)


@guarded
def incident(p):
    from theory328_incident import receive_packet
    return receive_packet(p)


@guarded
def marked(p):
    from theory328_marked import receive_packet
    return receive_packet(p)


@guarded
def spectral(p):
    from theory328_spectral import receive_packet
    return receive_packet(p)


@guarded
def trace(p):
    from theory328_trace import receive_packet
    return receive_packet(p)


@guarded
def artin(p):
    from theory328_artin import receive_packet
    return receive_packet(p)


@guarded
def hodge(p):
    from theory328_hodge import analysis
    return analysis(p)


@guarded
def geometric(p):
    from theory328_geometric import receive_packet
    return receive_packet(p)

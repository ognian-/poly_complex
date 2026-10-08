"""Frozen native Theory316 receivers; literal inputs, no record-to-port casts."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json

from theory257_adjudication import ROOT, file_sha


DEPENDENCY_SHA = 'abd2a925a7c2907196df8e40c3be013153bf3b6759f0a7f50139ed933611ad7e'
DEPENDENCY_PATH = 'theory316-runtime-dependencies.json'


def verify():
    """Rehash the pinned native closure on every call; no cached trust result."""
    raw = (ROOT / DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA == 'PENDING' or sha256(raw).hexdigest() != DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory316 runtime closure')
    for entry in json.loads(raw)['pins']:
        if file_sha(ROOT / entry['path']) != entry['sha256']:
            raise ValueError('changed runtime dependency: ' + entry['path'])


def literal(value):
    """Operational envelope only; mathematical/domain guards remain native."""
    count = [0]
    def walk(v, depth):
        count[0] += 1
        if depth > 24 or count[0] > 100000:
            raise ValueError('literal packet depth/node budget exceeded')
        if type(v) is dict:
            if len(v) > 128 or any(type(k) is not str or len(k) > 256 for k in v):
                raise ValueError('bounded literal string dictionary keys required')
            for item in v.values():
                walk(item, depth + 1)
        elif type(v) is list:
            if len(v) > 5000:
                raise ValueError('literal list budget exceeded')
            for item in v:
                walk(item, depth + 1)
        elif type(v) is str:
            if len(v) > 4096:
                raise ValueError('literal string budget exceeded')
        elif type(v) is int:
            if abs(v).bit_length() > 512:
                raise ValueError('literal integer budget exceeded')
        elif v is None or type(v) is bool:
            pass
        else:
            raise ValueError('JSON literals only; no floats, tuples, symbolic objects or aliases')
    walk(value, 0)
    if len(json.dumps(value, sort_keys=True, separators=(',', ':'))) > 1000000:
        raise ValueError('literal packet serialization budget exceeded')


def guarded(fn):
    @wraps(fn)
    def call(value):
        verify()
        literal(value)
        # Native cached constructors must never share mutable caller-owned data.
        return deepcopy(fn(deepcopy(value)))
    return call


@guarded
def hodge(value):
    from theory316_hodge import receive_packet
    return receive_packet(value)


@guarded
def geometry(value):
    from theory316_geometry import receive_packet
    return receive_packet(value)


@guarded
def transfer(value):
    from theory316_transfer import receive_packet
    return receive_packet(value)


@guarded
def hom(value):
    from theory316_hom import receive_packet
    return receive_packet(value)


@guarded
def metric_transport(value):
    from theory316_metric import transport
    return transport(value)


@guarded
def metric_schur(value):
    from theory316_metric import schur
    return schur(value)


@guarded
def rdic_fold(value):
    from theory316_rdic import fold
    return fold(value)


@guarded
def rdic_repair(value):
    from theory316_rdic import repair
    return repair(value)


@guarded
def rdic_spectrum(value):
    from theory316_rdic import spectrum
    return spectrum(value)


@guarded
def rdic_mellin(value):
    from theory316_rdic import mellin
    return mellin(value)


@guarded
def quotient(value):
    from theory316_quotient import receive_packet
    return receive_packet(value)

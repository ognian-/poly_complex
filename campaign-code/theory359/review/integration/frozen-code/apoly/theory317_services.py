"""Literal Theory317 receivers; analysis flags are not positive realizations."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json

from theory257_adjudication import ROOT, file_sha
from theory316_services import literal


DEPENDENCY_PATH = 'theory317-runtime-dependencies.json'
DEPENDENCY_SHA = '2519b739aaedc15e2b831f036d9a6d07e3765793532ca37a50327e76d461997e'


def verify():
    """Every call rechecks the reviewed closure; a warm result grants no trust."""
    raw = (ROOT / DEPENDENCY_PATH).read_bytes()
    if DEPENDENCY_SHA == 'PENDING' or sha256(raw).hexdigest() != DEPENDENCY_SHA:
        raise ValueError('unreviewed Theory317 runtime closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT / row['path']) != row['sha256']:
            raise ValueError('changed runtime dependency: ' + row['path'])


def guarded(fn):
    @wraps(fn)
    def call(value):
        verify()
        literal(value)
        return deepcopy(fn(deepcopy(value)))
    return call


@guarded
def hodge(value):
    from theory317_hodge import receive_packet
    return receive_packet(value)


@guarded
def geometry(value):
    from theory317_geometry import receive_packet
    return receive_packet(value)


@guarded
def transfer(value):
    from theory317_transfer import receive_packet
    return receive_packet(value)


@guarded
def hom(value):
    from theory317_transfer import receive_hom_packet
    return receive_hom_packet(value)


@guarded
def charts(value):
    from theory317_charts import receive_packet
    return receive_packet(value)


@guarded
def metric(value):
    from theory317_metric import receive_packet
    return receive_packet(value)


@guarded
def spectral(value):
    from theory317_spectral import receive_packet
    return receive_packet(value)


@guarded
def quotient(value):
    from theory317_quotient import receive_packet
    return receive_packet(value)


@guarded
def corner(value):
    from theory317_corner import receive_packet
    return receive_packet(value)

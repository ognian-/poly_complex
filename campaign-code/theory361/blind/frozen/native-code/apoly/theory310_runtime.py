"""Default native services include the frozen transitive proof-code closure."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha
from theory310_minimum import certificate as minimum_core
from theory310_metric import integer_port_certificate as ports_core

def verify_proof_dependencies():
    raw=(ROOT/'theory310-proof-dependencies.json').read_bytes()
    digest='d7293efd46a54af3c1eb7dd6538cb1e347d73becb53f0c07dd27a4384de2dd35'
    if sha256(raw).hexdigest()!=digest:raise ValueError('changed frozen proof-dependency closure')
    for path,wanted in json.loads(raw)['pins'].items():
        if file_sha(ROOT/path)!=wanted:raise ValueError('changed native proof helper: '+path)
    return digest

def minimum(value):
    pin=verify_proof_dependencies()
    return {**minimum_core(value),'proof_dependency_closure_sha256':pin}

def ports(value):
    pin=verify_proof_dependencies()
    return {**ports_core(value),'proof_dependency_closure_sha256':pin}

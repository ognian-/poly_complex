"""Strict supplied receivers, immutable reviewed closure, no promotion."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory326-runtime-dependencies.json'
DEPENDENCY_SHA='0a901669ed72d36dc6cb061f2911ffc77743c5c7159e35ddd662b9c9a15ea687'
def verify():
 raw=(ROOT/DEPENDENCY_PATH).read_bytes()
 if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed Theory326 closure')
 for r in json.loads(raw)['pins']:
  if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed dependency '+r['path'])
def guarded(fn):
 @wraps(fn)
 def call(value):
  verify();literal(value);return deepcopy(fn(deepcopy(value)))
 return call
@guarded
def tropical(p):
 from theory326_tropical import receive_packet
 return receive_packet(p)
@guarded
def artin(p):
 from theory326_artin import receive_packet
 return receive_packet(p)
@guarded
def hodge(p):
 from theory326_hodge import analysis
 return analysis(p)
@guarded
def spectral(p):
 from theory326_spectral import analysis
 return analysis(p)
@guarded
def trace(p):
 from theory326_spectral import trace_analysis
 return trace_analysis(p)
@guarded
def correction(p):
 from theory326_spectral import contraction_analysis
 return contraction_analysis(p)
@guarded
def wave41(p):
 from theory326_wave41 import receive_packet
 return receive_packet(p)

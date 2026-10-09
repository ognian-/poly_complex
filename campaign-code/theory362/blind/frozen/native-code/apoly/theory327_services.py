"""Strict supplied receivers, reviewed immutable mathematics, no promotion."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory327-runtime-dependencies.json'
DEPENDENCY_SHA='8d80e5488f150ee70b6b60d9f5e2aaad36ef115070d685a9b236800065846d95'
def verify():
 if DEPENDENCY_SHA=='PENDING':raise ValueError('unreviewed Theory327 closure')
 raw=(ROOT/DEPENDENCY_PATH).read_bytes()
 if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed Theory327 closure')
 for r in json.loads(raw)['pins']:
  if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed dependency '+r['path'])
def guarded(fn):
 @wraps(fn)
 def call(value):
  verify();literal(value);return deepcopy(fn(deepcopy(value)))
 return call
@guarded
def filling(p):
 from theory327_tropical import receive_packet
 if type(p) is not dict or p.get('mode')!='segment-synthesis':raise ValueError('segment synthesis mode required')
 return receive_packet(p)
@guarded
def theta(p):
 from theory327_tropical import receive_packet
 if type(p) is not dict or p.get('mode')!='theta-isogeny':raise ValueError('theta isogeny mode required')
 return receive_packet(p)
@guarded
def hodge(p):
 from theory327_hodge import analysis
 return analysis(p)
@guarded
def spectral(p):
 from theory327_spectral import analysis
 return analysis(p)
@guarded
def trace(p):
 from theory327_spectral import trace_analysis
 return trace_analysis(p)
@guarded
def correction(p):
 from theory327_spectral import contraction_analysis
 return contraction_analysis(p)
@guarded
def artin(p):
 from theory327_artin import receive_packet
 return receive_packet(p)
@guarded
def geometric(p):
 from theory327_geometric import receive_packet
 return receive_packet(p)

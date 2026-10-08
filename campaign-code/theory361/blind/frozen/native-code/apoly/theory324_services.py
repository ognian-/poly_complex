"""Reviewed literal services; constructed analysis need not produce a requested filler."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory324-runtime-dependencies.json'
DEPENDENCY_SHA='155de51fbd1b2dd09081ae9897f9fa45b974f4e0527144acf30d5e8642ca56ef'
def verify():
 raw=(ROOT/DEPENDENCY_PATH).read_bytes()
 if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed Theory324 runtime closure')
 for row in json.loads(raw)['pins']:
  if file_sha(ROOT/row['path'])!=row['sha256']:raise ValueError('changed runtime dependency: '+row['path'])
def guarded(fn):
 @wraps(fn)
 def call(value):
  verify();literal(value)
  return deepcopy(fn(deepcopy(value)))
 return call
@guarded
def specialization(p):
 from theory324_specialization import receive_packet
 return receive_packet(p)
@guarded
def rdic(p):
 from theory324_rdic import analysis
 return analysis(p)
@guarded
def fold(p):
 from theory324_fold import receive_packet
 return receive_packet(p)
@guarded
def hodge(p):
 from theory324_hodge import receive_packet
 return receive_packet(p)

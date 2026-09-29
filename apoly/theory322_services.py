"""Reviewed literal services; constructed analysis need not produce a requested filler."""
from copy import deepcopy
from functools import wraps
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
DEPENDENCY_PATH='theory322-runtime-dependencies.json'
DEPENDENCY_SHA='a703d059afedaced2d96605a2aafabd7ba589b829cb50437b8daa6dee26c6a6f'
def verify():
 raw=(ROOT/DEPENDENCY_PATH).read_bytes()
 if DEPENDENCY_SHA=='PENDING' or sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed Theory322 runtime closure')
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
 from theory322_specialization import receive_packet
 return receive_packet(p)
@guarded
def rdic(p):
 from theory322_rdic import receive_packet
 return receive_packet(p)
@guarded
def fold(p):
 from theory322_fold import receive_packet
 return receive_packet(p)
@guarded
def hodge(p):
 from theory322_hodge import receive_packet
 return receive_packet(p)

"""Validate actual420 branching trajectories without rewriting their raw receipts."""
import json,posixpath,copy,re
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter
D='campaign-code/theory422/'
def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(path):
 need(type(path)is str and path,'Literal evidence path required')
 if PurePosixPath(path).is_absolute():
  need(path=='/home/ogi-agent/github/poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex','Unreviewed absolute source pin');return path
 need(posixpath.normpath(path)==path and '..'not in PurePosixPath(path).parts,'Noncanonical/escaped repository pin');return path
def canonical_pin(ref):return dict(path=canonical_path(ref['path']),bytes=ref['bytes'],sha256=ref['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def compared_output(response,pin):return copy.deepcopy(response.get('output',response))
def validate(t,read,pin):
    raise ValueError('PENDING422: actual typed trajectory experiment and independent review; predecessor outcomes are not current evidence.')

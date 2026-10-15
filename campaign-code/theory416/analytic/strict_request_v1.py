"""Bounded JSON decoding shared by candidate analytic services."""
import json
from pathlib import Path
def read(path,limit=2097152):
 raw=Path(path).read_bytes()
 if len(raw)>limit:raise ValueError('request byte budget')
 def pairs(rows):
  d={}
  for k,v in rows:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs)

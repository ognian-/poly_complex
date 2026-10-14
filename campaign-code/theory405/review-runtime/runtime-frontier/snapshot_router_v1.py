"""Closed declared byte-vector acquisition and guarded finite routing, advisory only."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
from types import MappingProxyType
import json, gzip, marshal, os, stat

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def need(ok,msg):
 if not ok:raise ValueError(msg)
def no_symlink_read(root,name):
 p=PurePosixPath(name);need(not p.is_absolute()and p.parts and all(x not in ('..','.')for x in p.parts),'contained path required')
 fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
 try:
  for component in p.parts[:-1]:
   nfd=os.open(component,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd);os.close(fd);fd=nfd
  f=os.open(p.parts[-1],os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd)
  try:
   need(stat.S_ISREG(os.fstat(f).st_mode),'regular file required');chunks=[]
   while True:
    b=os.read(f,1024*1024)
    if not b:break
    chunks.append(b)
   return b''.join(chunks)
  finally:os.close(f)
 finally:os.close(fd)
def acquire(root,manifest,expected_manifest_sha256,after_read=None):
 need(sha256(canonical(manifest)).hexdigest()==expected_manifest_sha256,'declared closure changed')
 refs=manifest['dependencies'];need(type(refs)is list and len({r['path']for r in refs})==len(refs),'duplicate or conflicting closure path')
 blobs={};read_bytes=0
 for i,r in enumerate(refs):
  b=no_symlink_read(root,r['path']);need(type(r['bytes'])is int and len(b)==r['bytes']and sha256(b).hexdigest()==r['sha256'],'changed dependency '+r['path']);blobs[r['path']]=bytes(b);read_bytes+=len(b)
  if after_read:after_read(i,r)
 vector=sha256(canonical([[r['path'],r['bytes'],r['sha256']]for r in refs])).hexdigest()
 return MappingProxyType(blobs),dict(files=len(refs),bytes_read=read_bytes,sha256_byte_vector=vector,semantics='Each stored byte string equals its declared digest; no claim that all live files coexisted at one instant or no intervening mutation occurred.')
def route_request(rows,policy,request):
 keys={'receiver','operand','coefficient','requested_capability','missing_producer'}
 need(type(request)is dict and set(request)==keys and all(type(v)is str and len(v)<=512 for v in request.values()),'exact bounded intent keys required')
 byid={r['id']:r for r in rows};need(len(byid)==len(rows),'duplicate row')
 matches=[];visits=0
 for c in policy['contracts']:
  visits+=1
  if all(request[k]==c[k]for k in keys):
   row=byid.get(c['record_id'])
   if row is None:continue
   need(sha256(canonical(row)).hexdigest()==c['record_sha256'],'changed qualified row/policy binding')
   need(row['automatic_promotions']==0 and row['semantic_executable']is False and row['native_ports']==0 and row['guards'],'row authority changed')
   matches.append(dict(record=row,contract=c,guards_unchanged=True,capability='written-receiver-local-result',missing_producer=c['missing_producer']))
 return dict(status='candidate-route'if matches else'bounded-no-route',matches=matches,record_field_visits=0,contract_key_comparisons=visits*5,contract_visits=visits,checker_calls=0,automatic_promotions=0,native_execution=False,receiver_inferred=False,closure_claim=False)
class SnapshotConsumer:
 def __init__(self,blobs,rows_path,policy_path):
  need(type(blobs)is MappingProxyType,'immutable byte mapping required');self.blobs=blobs;self.rows_path=rows_path;self.policy_path=policy_path;self.function=route_request;self.code=marshal.dumps(route_request.__code__);self.rows_digest=sha256(blobs[rows_path]).hexdigest();self.policy_digest=sha256(blobs[policy_path]).hexdigest()
 def query(self,request):
  need(route_request is self.function and marshal.dumps(route_request.__code__)==self.code,'consumer callable changed')
  need(sha256(self.blobs[self.rows_path]).hexdigest()==self.rows_digest and sha256(self.blobs[self.policy_path]).hexdigest()==self.policy_digest,'snapshot row/policy changed')
  rows=json.loads(gzip.decompress(self.blobs[self.rows_path]));policy=json.loads(self.blobs[self.policy_path]);return self.function(rows,policy,request)

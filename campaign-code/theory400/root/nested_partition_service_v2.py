"""Guarded exact nested-memory or full-conditional partition instance."""
import argparse,json,sys,hashlib
from pathlib import Path
from sage.all import QQ
from nested_partition_probe_v2 import load,nested,dpp,groups,ROOT
SCHEMA='Theory400NestedPartitionRequest-v1'

def duplicate(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d

def clusters(gs):
 if type(gs) is not list or not 1<=len(gs)<=6:raise ValueError('one to six merged clusters required')
 seen=set();h=0
 for g in gs:
  if type(g) is not list or not 2<=len(g)<=7:raise ValueError('cluster size2..7 required')
  if any(type(i) is not int or not 0<=i<81 for i in g):raise ValueError('literal integer vertex0..80 required')
  if sorted(g)!=g or len(set(g))!=len(g) or seen.intersection(g):raise ValueError('strict sorted disjoint clusters required')
  seen.update(g);h+=len(g)-1
 if h>6:raise ValueError('bounded total hidden dimension6 exceeded')
 return gs

def run(o):
 if type(o) is not dict or o.get('schema')!=SCHEMA:raise ValueError('exact schema required')
 if o.get('operation')=='nested':
  if set(o)!={'schema','operation','fine_clusters','coarse_clusters','resolvent_parameters'}:raise ValueError('exact nested fields required')
  f,c=clusters(o['fine_clusters']),clusters(o['coarse_clusters']);zs=o['resolvent_parameters']
  if type(zs) is not list or not 1<=len(zs)<=3 or any(type(z) is not int or not 1<=z<=9 for z in zs) or len(set(zs))!=len(zs):raise ValueError('distinct integer resolvents1..9 required')
  if sum(len(g)-1 for g in c)<=sum(len(g)-1 for g in f):raise ValueError('strict two-stage elimination required')
 elif o.get('operation')=='dpp-join':
  if set(o)!={'schema','operation','merged_clusters','selected_sites'}:raise ValueError('exact DPP fields required')
  gs=clusters(o['merged_clusters']);ss=o['selected_sites']
  if type(ss) is not list or not 1<=len(ss)<=6 or any(type(i) is not int or not 0<=i<81 for i in ss) or len(set(ss))!=len(ss):raise ValueError('one to six distinct literal selected sites required')
 else:raise ValueError('unknown operation')
 pins=json.loads((Path(__file__).parent/'nested-partition-output-v2.json').read_bytes())['inputs']
 for p in pins:
  raw=(ROOT/p['path']).read_bytes()
  if len(raw)!=p['bytes'] or hashlib.sha256(raw).hexdigest()!=p['sha256']:raise ValueError('actual frozen receiver changed')
 L,B,actual=load();assert actual==pins
 if o['operation']=='nested':out=nested(L,groups(f),groups(c),tuple(QQ(z) for z in zs))
 else:out=dpp(L,B,gs,ss)
 return dict(schema='Theory400NestedPartitionResponse-v1',status='checked-instance',automatic_promotions=0,native_composable=False,inputs=pins,result=out,guards=['Literal finite scalar81-vertex Work2 graph','Original Gram, initial RHS and chosen integral splitting retained','No original RDIC physical-clock or stochastic-lumpability identification','DPP join changes receiver; all85marks require retained detail and separate ambient coordinates','No whole parent closed'])

def main():
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 try:
  if a.input:
   with Path(a.input).open('rb') as f:raw=f.read(65537)
  else:raw=sys.stdin.buffer.read(65537)
  if len(raw)>65536:raise ValueError('request exceeds64KiB')
  o=json.loads(raw,object_pairs_hook=duplicate,parse_constant=lambda s:(_ for _ in ()).throw(ValueError('nonfinite number')))
  out=run(o)
 except (ValueError,TypeError,KeyError,UnicodeError,OSError,RecursionError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

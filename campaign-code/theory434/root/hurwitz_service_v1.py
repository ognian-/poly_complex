#!/usr/bin/env python3
"""Bounded exact pure-Hurwitz path constructor; no marked/Hodge comparison."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
RECEIVER='actual-C49-ordered-inertia-type-3-3-2-6'
CAP=1000000

def strict_pairs(rows):
 out={}
 for k,v in rows:
  if k in out:raise ValueError('duplicate JSON key')
  out[k]=v
 return out

def load(path):
 b=path.read_bytes()
 if len(b)>CAP:raise ValueError('file cap')
 return json.loads(b,object_pairs_hook=strict_pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))

def deps():
 pins=load(D/'hurwitz-service-inputs-v1.json')['dependencies']
 for p in pins:
  path=ROOT/p['path'];b=path.read_bytes()
  if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('dependency changed: '+p['path'])
 src=ROOT/'campaign-code/theory433/root/branch_nielsen_v1.py';ns={'__file__':str(src)};text=src.read_text();exec(text[:text.index('assert len(G)')],ns)
 model=load(D/'c49-hurwitz-output-v1.json');return ns,model

def execute(req):
 keys={'receiver','start','target','max_moves','goal','coefficient_ring'}
 if type(req)is not dict or set(req)!=keys:raise ValueError('exact request schema required')
 if req['receiver']!=RECEIVER or req['coefficient_ring']!='Z':raise ValueError('actual inertia receiver and integral topological lattice required')
 for k,lo,hi in [('start',0,5),('target',0,5),('max_moves',0,6)]:
  if type(req[k])is not int or not lo<=req[k]<=hi:raise ValueError('bounded exact integer '+k)
 if req['goal'] not in ['abstract-oriented-G-lattice','original98-marking','Hodge-comparison']:raise ValueError('unknown goal')
 ns,model=deps();G,mul,inv,conj=[ns[k]for k in ['G','mul','inv','conj']]
 reps=[tuple(tuple(a)for a in t)for t in model['inner_representatives']];indices={t:i for i,t in enumerate(reps)}
 def step(t,i):
  t=list(t);a,b=t[i:i+2];t[i:i+2]=[mul(mul(a,b),inv[a]),a];return tuple(t)
 def canonical(t):
  return min((tuple(conj(g,a)for a in t),g)for g in G)
 # Exact graph construction, with conjugator witness for each new state.
 start=req['start'];target=req['target'];queue=[(start,[])];seen={start};found=None;expanded=0
 while queue:
  a,path=queue.pop(0)
  if a==target:found=path;break
  if len(path)>=req['max_moves']:continue
  expanded+=1
  for i in range(3):
   raw=step(step(reps[a],i),i);canon,g=canonical(raw);b=indices[canon]
   assert b==model['adjacent_squares'][i][a]
   action=dict(action='pure-adjacent-Hurwitz-square',position=i,start=a,end=b,raw_tuple=raw,inner_conjugator=g,canonical_tuple=canon)
   if b not in seen:seen.add(b);queue.append((b,path+[action]))
 missing=[]
 if req['goal']=='original98-marking':missing=['actual basedtuple identification','explicit chain comparison with original98ribboncycles']
 elif req['goal']=='Hodge-comparison':missing=['actual deRham/period comparison; orientedhomeomorphism does not preserve Hodgefiltration']
 status='NO-PATH-WITHIN-BOUND' if found is None else ('PARTIAL'if missing else'PASS')
 return dict(schema='Theory434CheckedPureHurwitzPath-v1',status=status,receiver=RECEIVER,start=start,target=target,actions=found or[],moves=None if found is None else len(found),states_expanded=expanded,max_moves=req['max_moves'],goal=req['goal'],coefficient_ring='Z',missing=missing,abstract_topological_type_only=True,actual_original98_matrix=False,Hodge_comparison=False,automatic_promotions=0,native_composable=False,reopening='Increase frozen graph movebudget if bounded no-path; supply actualbasedtuple and originalchainmap or periodproducer for deeper goals.',dependencies=load(D/'hurwitz-service-inputs-v1.json')['dependencies'])

if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request JSON path required')
  out=execute(load(Path(sys.argv[1])));print(json.dumps(out,indent=2));sys.exit(0)
 except (ValueError,TypeError,KeyError,IndexError,OSError)as e:
  print(json.dumps({'status':'REFUSED','reason':str(e),'automatic_promotions':0}));sys.exit(2)

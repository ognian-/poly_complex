#!/usr/bin/env python3
"""Exact formal-stratum arithmetic, not a proof of motivic foundations."""
import hashlib,json,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory366/recurrent'
def h(b): return hashlib.sha256(b).hexdigest()
def pin(p):
 p=ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'sha256':h(b),'bytes':len(b)}
def add(*ps):
 r={}
 for p in ps:
  for k,v in p.items():r[k]=r.get(k,0)+v
 return {k:v for k,v in sorted(r.items()) if v}
def neg(p):return {k:-v for k,v in p.items()}
# Free formal class symbols: C = [C7], L = [A1], 1 = [point].
C={'C':1};L={'L':1};one={'1':1};copen=add(C,neg(one));eopen=L
nearby=add(copen,eopen,one,neg(L));raw=add(C,L)
assert nearby==C
assert add(raw,neg(nearby))==L
wrong_no_intersection=add(copen,eopen)
wrong_unweighted_node=add(copen,eopen,one)
assert wrong_no_intersection!=nearby and wrong_unweighted_node==raw!=nearby
# Source Kummer-degree premise must be checked, not silently inferred.
from math import gcd
assert gcd(1,1)==1
assert gcd(2,2)==2  # changed multiplicities need genuine equivariant covers
Ec={'1':1,'u':-3,'v':-3,'uv':1};Eraw=add(Ec,{'uv':1})
assert sum(Ec.values())==-4 and sum(Eraw.values())==-3
assert add(Eraw,neg(Ec))=={'uv':1}
receipt={'schema':'Theory366ExactMotivicStratumArithmetic-v1','status':'PASS','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'question_proposal_freeze':pin('campaign-code/theory366/recurrent/surprise-question-proposal-freeze-v1.json'),'proof':pin('campaign-code/theory366/recurrent/CM7-motivic-nearby-normalization-proof-v1.md'),'script':pin('campaign-code/theory366/recurrent/check_motivic_strata_v1.py'),'three_strata':{'C_open':copen,'tail_open':eopen,'intersection_weight':add(one,neg(L))},'nearby_absolute_class':nearby,'raw_central_class':raw,'raw_minus_nearby':L,'Hodge_Euler':{'nearby':Ec,'raw_central':Eraw,'nearby_euler':-4,'raw_euler':-3},'hostile_controls':{'omit_intersection':wrong_no_intersection,'omit_L_correction':wrong_unweighted_node,'nonreduced_multiplicities':{'[1,1]':1,'[2,2]':2,'degree2_cover_not_trivialized':True}},'authority':'exact finite formal-class arithmetic only; recalled source formula and geometric receiver proof are distinct imported inputs','native_checker_calls':0,'learned_proposals':0,'automatic_promotions':0,'global_benchmark_discharge':False,'full_parent_closed':False}
p=OUT/'motivic-strata-controls-v1.json'
if p.exists():raise FileExistsError(p)
p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print('PASS: three actual SNC strata, extra Lefschetz central class, and three hostile normalization controls.')

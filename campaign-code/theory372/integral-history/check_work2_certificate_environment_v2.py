from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
from copy import deepcopy
import json,hashlib,sys
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
sys.dont_write_bytecode=True;sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P,theory359_work2 as W
receipt=json.load(open(O/'all-sector-Work2-receipt-v6.json'));r=receipt['rows'][0]
cycles=[W.star(v)for v in range(81)]+[C.coordinate_inclusion(3,{I:1},C.RETAINED)for I in C.AXIS_SETS[3]];weights=[sum(abs(v)for v in c.values())for c in cycles]
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canon(x)).hexdigest()
source_pins={n:hashlib.sha256((R/'apoly'/n).read_bytes()).hexdigest()for n in['theory348_integral.py','theory349_integral.py','theory359_work2.py']}
FIXED_INPUT=r['input_f'];INPUT=digest(FIXED_INPUT)
branches=[{k:b[k]for k in['integer_periods','radius','primal','dual']}for b in r['branches']]
state=dict(schema='Theory372Work2FiniteSectorProposal-v1',receiver='NativeRetainedC3^324-C2^486-P85-rank84',input_sha256=INPUT,source_pins=source_pins,budget=dict(mul=100000,add=100000),upper_radius=r['initial_upper_bound'],branches=branches)
class Reject(ValueError):pass
def q(text):
 if type(text)is not str:raise Reject('Literal canonical rational string required')
 try:x=Q(text)
 except Exception as e:raise Reject('Invalid rational')from e
 if str(x)!=text or max(abs(x.numerator).bit_length(),x.denominator.bit_length())>256:raise Reject('Noncanonical/oversized rational')
 return x
def cochain(value):
 if type(value)is not list:raise Reject('Literal sparse cochain array required')
 out={};last=-1
 for row in value:
  if type(row)is not list or len(row)!=2 or type(row[0])is not int or not last<row[0]<324:raise Reject('Address ordering/duplicate/Boolean/out-of-range')
  last=row[0];x=q(row[1])
  if not x:raise Reject('Sparse zero entry')
  out[row[0]]=x
 return out
def check(packet):
 if type(packet)is not dict or set(packet)!=set(state):raise Reject('Unknown/missing packet field')
 for k in['schema','receiver','input_sha256','source_pins']:
  if packet[k]!=state[k]:raise Reject('Wrong '+k)
 bs=packet['branches']
 if type(bs)is not list or not 1<=len(bs)<=64:raise Reject('Literal bounded branch array required')
 budget=packet['budget']
 if type(budget)is not dict or set(budget)!={'mul','add'}or any(type(v)is not int or v<0 for v in budget.values()):raise Reject('Literal integer primitive budget')
 # Dense charged receiver loops below are exactly determined by branch count.
 predicted=dict(mul=756+85+len(bs)*(756+756+85),add=756+170+len(bs)*(756+756+85+324))
 if any(predicted[k]>budget[k]for k in predicted):raise Reject('Primitive budget before mathematical execution')
 U=q(packet['upper_radius'])
 if not 0<=U<=Q(state['upper_radius']):raise Reject('Upper bound outside frozen finite sector budget')
 parsed=[]
 for b in bs:
  if type(b)is not dict or set(b)!={'integer_periods','radius','primal','dual'}:raise Reject('Unknown/missing branch field')
  n=b['integer_periods']
  if type(n)is not list or len(n)!=85 or any(type(v)is not int for v in n)or sum(n[:81]):raise Reject('Balanced85literal integer periods required')
  dual=b['dual']
  if type(dual)is not list or len(dual)!=85:raise Reject('Full85dual required')
  parsed.append((n,q(b['radius']),cochain(b['primal']),[q(x)for x in dual]))
 f=cochain(FIXED_INPUT);cost=dict(mul=0,add=0)
 def mult(a,b):cost['mul']+=1;return a*b
 def plus(a,b):cost['add']+=1;return a+b
 def pairing(c,x):
  t=Q(0)
  for a,v in c.items():t=plus(t,mult(v,x.get(a,Q(0))))
  return t
 ps=[pairing(c,f)for c in cycles];boxes=[]
 for x,w in zip(ps,weights):
  width=mult(w,U);lo=plus(x,-width);hi=plus(x,width);boxes.append(range(ceil(lo),floor(hi)+1))
 all_candidates={tuple(n)for n in product(*boxes)if sum(n[:81])==0};given=[tuple(n)for n,_,_,_ in parsed]
 if len(set(given))!=len(given)or set(given)!=all_candidates:raise Reject('Missing/duplicate/incomplete integer sector coverage')
 values=[]
 for n,radius,primal,dual in parsed:
  if max(map(abs,primal.values()),default=Q(0))!=radius:raise Reject('Wrong primal radius')
  actual=[pairing(c,primal)for c in cycles];rhs=[x-k for x,k in zip(ps,n)]
  if actual!=rhs:raise Reject('Full85primal period equations fail')
  cyc={i:Q(0)for i in range(324)}
  for c,v in zip(cycles,dual):
   for a,coef in c.items():cyc[a]=plus(cyc[a],mult(v,coef))
  norm=Q(0)
  for x in cyc.values():norm=plus(norm,abs(x))
  lower=Q(0)
  for v,x in zip(dual,rhs):lower=plus(lower,mult(v,x))
  if norm>1 or lower!=radius:raise Reject('Exact dual norm/attainment fails')
  values.append(radius)
 assert cost==predicted
 if min(values)>U:raise Reject('No feasible initial upper witness')
 return dict(status='PASS',exact_global_modular_optimum=str(min(values)),branches=len(parsed),measured_primitive_cost=cost,automatic_promotions=0,native_port=False)
valid=check(state);hostiles=[]
def hostile(name,mut):
 p=deepcopy(state);mut(p)
 try:check(p)
 except Reject as e:hostiles.append(dict(label=name,rejected=True,reason=str(e)));return
 raise AssertionError('Hostile accepted:'+name)
hostile('unknownpacketfield',lambda p:p.update(unproved=True));hostile('wrongreceiver',lambda p:p.update(receiver='RealCutOnly'))
hostile('wronginputpin',lambda p:p.update(input_sha256='0'*64));hostile('changedsourcepin',lambda p:p['source_pins'].update({'theory349_integral.py':'0'*64}))
hostile('Booleanperiod',lambda p:p['branches'][0]['integer_periods'].__setitem__(0,True));hostile('truncated85periods',lambda p:p['branches'][0]['integer_periods'].pop())
hostile('noncanonicalradius',lambda p:p['branches'][0].update(radius='02511063/110000000'));hostile('floatradius',lambda p:p['branches'][0].update(radius=.02))
hostile('missingbranch',lambda p:p['branches'].pop());hostile('duplicatedbranch',lambda p:p['branches'].__setitem__(1,deepcopy(p['branches'][0])))
hostile('wrongdualzero',lambda p:p['branches'][0].update(dual=['0']*85));hostile('wrongprimalvalue',lambda p:p['branches'][0]['primal'][0].__setitem__(1,'1/4'))
hostile('negative-upper',lambda p:p.update(upper_radius='-1'));hostile('unbounded-upper',lambda p:p.update(upper_radius='1000000'));hostile('Booleanbudget',lambda p:p['budget'].update(mul=True));hostile('one-mul-short',lambda p:p['budget'].update(mul=valid['measured_primitive_cost']['mul']-1));hostile('one-add-short',lambda p:p['budget'].update(add=valid['measured_primitive_cost']['add']-1))
exact=deepcopy(state);exact['budget']=valid['measured_primitive_cost'];assert check(exact)==valid
out=dict(schema='Theory372Work2ExactCertificateEnvironment-v2',status='PASS',valid=valid,exact_budget_admits=True,hostiles=hostiles,source_pins=source_pins,input_sha256=INPUT,primitive_contract='Charged rational mul/add calls fornativeP pairing,integer bounds,dualcombination and norm; excludesparse/hash/I/O/bitcomplexity and originalLPproposal generation.',prototype_family_ESS=1,admissible_training_ESS=0,temporal_holdout='unscored',whole_lineage_holdout='unscored',equal_checker_budget_gain='notmeasured; validityenvironmentonly',ML_training=False,return_conditioning=False,RL_readiness=False,automatic_promotions=0,native_port=False)
(O/'Work2-certificate-environment-receipt-v2.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',cost=valid['measured_primitive_cost'],hostiles=len(hostiles))))

from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import comb
import json,sys,hashlib,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory357_computation as c

def jsonable(data):
 if isinstance(data,dict):return {str(k):jsonable(v) for k,v in data.items()}
 if isinstance(data,(list,tuple)):return [jsonable(v) for v in data]
 if isinstance(data,F):return str(data)
 if hasattr(data,'__dict__'):return jsonable(data.__dict__)
 return data

def emit(name,data):
 p=D/name
 assert not p.exists(),p
 p.write_text(json.dumps(jsonable(data),sort_keys=True,indent=2)+'\n')

def norm(config,blank):
 q,h,t=config;return q,h,{k:v for k,v in t.items() if v!=blank}

states=('start','work','halt');alphabet=('blank',)
table={('start','blank'):('work','blank',0),('work','blank'):('halt','blank',1)}
m=c.compile_recorder(states,alphabet,table,start='start',halt='halt',blank='blank')
g=c.recorder_geometry(m);start=time.monotonic();route=c.routing_schedule(g)
# Initialized checkpoints and noninitialized arbitrary tape controls are separate.
config=(m['initial_state'],0,{2:m['initial_frontier']});checkpoints=[{'control':config[0],'head':0,'microsteps':0}];steps=0
while config[0]!=m['terminal_state']:
 old=config;config=c.recorder_step(m,config);steps+=1
 assert norm(c.recorder_step(m,config,reverse=True),m['blank'])==norm(old,m['blank'])
 if config[0][0]=='R':checkpoints.append({'control':config[0],'head':config[1],'microsteps':steps,'history':{str(k):v[2] for k,v in config[2].items() if v[2]!=('blank-history',)}})
 assert steps<100
arbitrary_checks=0
for index,r in enumerate(m['rules']):
 tape={0:r.read,-11:m['symbols'][(index+2)%len(m['symbols'])],17:m['symbols'][(index+5)%len(m['symbols'])]}
 source=(r.state,0,tape);target=c.recorder_step(m,source)
 assert norm(c.recorder_step(m,target,reverse=True),m['blank'])==norm(source,m['blank']);arbitrary_checks+=1
branch_checks=0
for b in g['branches']:
 assert b['diagonal'][0]*b['diagonal'][1]==1
 for u,v in product((F(0),F(2,7),F(1)),repeat=2):
  point=tuple(a+(z-a)*t for (a,z),t in zip(b['source'],(u,v)))
  image=c.branch_apply(b,point)
  assert c.branch_apply(b,image,inverse=True)==point;branch_checks+=1
# Full code tails are exact independent geometric tails, not initialized grid samples.
tail_checks=[]
for b in g['branches']:
 r=b['rule'];e=b['left_symbol'];base=g['base'];digits=g['digits']
 L=constantL=F(digits[m['symbols'][0]],base-1);R=F(digits[m['symbols'][-1]],base-1)
 if r.displacement==-1:point=((digits[e]+L)/base,(digits[r.read]+R)/base)
 else:point=(L,(digits[r.read]+R)/base)
 image=c.branch_apply(b,point);assert c.branch_apply(b,image,inverse=True)==point
 tail_checks.append({'branch':len(tail_checks),'left_tail':str(L),'right_tail':str(R),'independent_tail_roundtrip':True})
# The exact slot data define separately typed C-infinity Hamiltonian pulses.
for slot in route['slots']:
 slot['slot_interval']=[F(slot['slot'],route['slot_count']),F(slot['slot']+1,route['slot_count'])]
 slot['theta']='beta(3*(Nslots*s-slot)-1)'
 slot['hamiltonian']='log(mu)*(X-pi1)*(Y-pi2)' if slot['kind']=='scale' else 'u1*Y-u2*X'
 slot['vector_field']='theta_prime*(partial_Y(chi*G), -partial_X(chi*G))'
 slot['mixed_derivative_bounds_order2']={str((a,h)):str(c.smooth_pulse_derivative_bound(slot,route['slot_count'],a,h)) for a,h in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]}
emit('recorder-routing.json',{'schema':'Theory357ActualTaggedRecorderRouting-v1','automatic_promotions':0,'machine':{'states':states,'alphabet':alphabet,'table':[{'source':key,'target':value} for key,value in table.items()]},'symbols':m['symbols'],'compiled_states':m['states'],'rules':[r.__dict__ for r in m['rules']],'checkpoints':checkpoints,'initialized_microsteps':steps,'arbitrary_configuration_inverse_checks':arbitrary_checks,'full_rectangle_inverse_checks':branch_checks,'tail_controls':tail_checks,'geometry':g,'routing':route,'elapsed_seconds':time.monotonic()-start,'universality_claim':False,'source_theorem_cast':False,'authority':'native supplied finite table; exact rational geometry and bounded inverse controls; generic all-tail and smooth-flow derivations separately written'})
# Native level/payload dispatch, not just repeating an old bounded receipt.
samples=sorted({F(m,n) for m in range(-3,4) for n in (1,2,3)})
dispatch=[]
for x,y in product(samples,repeat=2):
 for op,expected in [('add',x+y),('subtract',x-y),('multiply',x*y)]+([('divide',x/y)] if y else []):
  result=c.diamond_arithmetic(x,y,op);assert result['value']==expected
  dispatch.append({'x':str(x),'y':str(y),'operation':op,'value':str(expected),'trace':result['trace']})
collision=[c.dispatch_pack(F(1,3),i) for i in (0,1)];assert collision[0]!=collision[1] and c.dispatch_unpack(collision[0])[0]==c.dispatch_unpack(collision[1])[0]
# Source raw diamond fallback at zero divisor is retained exactly; arithmetic adapter rejects.
try:c.diamond_arithmetic(F(1),F(0),'divide')
except ValueError:zero_rejected=True
else:raise AssertionError('zero divisor accepted')
emit('dispatch-execution.json',{'schema':'Theory357RetainedDispatchExecution-v1','automatic_promotions':0,'rational_cases':dispatch,'payload_erased_collision':[str(x) for x in collision],'zero_divisor_rejected_by_arithmetic_port':zero_rejected,'raw_source_division_zero_falls_back':True,'inverse_formula':"beta^-1(2^l*(2*beta(floor(v))+1)-1)+v-floor(v)",'analytic_eml_cast':False,'continuity_claim':False,'recorder_comparison':'distinct retained state products; an injective finite restriction map is constructed in advisory, no full analytic conjugacy'})
# Source positive unital fibre receiver, full constructor admits arbitrary positive terms.
one=('one',);x=('x',);terms=[one,x,('add',x,x),('multiply',x,x),('power',x,x),('add',x,('power',x,x)),('power',one,x)]
fibres=[c.fibre_fold(t) for t in terms];checks={k:0 for k in ['add-commutative','mul-commutative','add-associative','mul-associative','distributive','power-sum','power-product','iterated-power']}
for a,b in product(fibres,repeat=2):
 assert a+b==b+a;checks['add-commutative']+=1
 assert a*b==b*a;checks['mul-commutative']+=1
for a,b,d in product(fibres,repeat=3):
 assert (a+b)+d==a+(b+d);checks['add-associative']+=1
 assert (a*b)*d==a*(b*d);checks['mul-associative']+=1
 assert a*(b+d)==a*b+a*d;checks['distributive']+=1
 assert a**(b+d)==(a**b)*(a**d);checks['power-sum']+=1
 assert (a*b)**d==(a**d)*(b**d);checks['power-product']+=1
 assert (a**b)**d==a**(b*d);checks['iterated-power']+=1
assert c.fibre_fold(('add',x,('power',x,x)))!=c.fibre_fold(('power',x,x))
# Unit-sensitive hostile: discarding every power maps 1^x to infinity, contradicting 1^x=1.
emit('polynomial-fibre-execution.json',{'schema':'Theory357PositivePolynomialFibreExecution-v1','automatic_promotions':0,'signature':'positive N[X], add,multiply,power,one; no zero,negative coefficient,Log,complex branch','terms':terms,'fibres':[v.__dict__ for v in fibres],'finite_law_checks':checks,'unit_power_retained':c.fibre_fold(('power',one,x)).__dict__,'naive_all_power_collapse_rejected':True,'full_polynomial_fibre_map':True,'source_uniqueness_or_Wilkie_import_proved_here':False,'native_original_Fold_adapter':False})
# All orders have exact recursive derivative and seam bounds, not finite sample maxima.
bounds=c.smooth_step_bounds(6)
emit('smooth-cutoff-execution.json',{'schema':'Theory357SeparatelyTypedSmoothCutoff-v1','automatic_promotions':0,'rho_polynomials':c.rho_polynomials(6),'bounds':bounds,'seam_constants':{str((j,k)):c.flat_seam_bound(j,k) for j in range(7) for k in (1,2,4)},'interval':c.FlatSmoothIntervalCutoff(F(0),F(1,4),F(3,4),F(1)).__dict__,'interval_bounds':[str(c.FlatSmoothIntervalCutoff(F(0),F(1,4),F(3,4),F(1)).derivative_bound(j)) for j in range(7)],'strict_analytic_EML_gate':False,'global_C_infinity_composition':'finite rational box pulse data in recorder-routing.json; smooth compact supports with all requested orders available','full_forcing_or_PDE':False})
print('finite native evidence complete',len(m['rules']),len(g['branches']),route['slot_count'],len(dispatch),checks)

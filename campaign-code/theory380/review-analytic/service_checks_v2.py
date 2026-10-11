"""New deterministic hostile prefixes, independent of the primary seeded cases."""
from pathlib import Path
from fractions import Fraction as Q
import json, runpy, random
from sage.all import RealIntervalField

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]
primary=HERE
gamma=runpy.run_path(str(primary/'gamma_fixed_bits_v2.py'))['run']
bridge=runpy.run_path(str(primary/'integer_gamma_bridge_v2.py'))['run']
original_rng=random.Random
def forced(fn,data,prefixes):
    class Bits:
        def __init__(self,seed):self.values=iter(prefixes)
        def getrandbits(self,bits):
            x=next(self.values); assert 0<=x<2**bits; return x
    random.Random=Bits
    try:return fn(data)
    finally:random.Random=original_rng

B=96; N=2**B
d={'schema':'Theory380FixedBitGammaInput-v1','components':[{'label':'changed-half','shape':'1/2','rate':'3/2'}],'bits':B,'cutoff_bits':32,'max_attempts':1,'absolute_error':'1/1099511627776','seed':731}
R=RealIntervalField(300)
threshold=1/(1+R(1)/2*(-R(1)).exp())
branch_cell=int((threshold*N).lower().floor())
acc=(-((R(N//2)+R(1)/2)/N)**2).exp()
accept_cell=int((acc*N).lower().floor())
cases=[('first-envelope-success',[0,N//2,0],'checked-enclosed-sample',None),('second-envelope-success',[N-1,N//2,0],'checked-enclosed-sample',None),('cutoff',[0,0,0],'budget-stop','uniform below certified cutoff'),('branch-ambiguity',[branch_cell,N//2,0],'budget-stop','branch comparison ambiguity'),('acceptance-ambiguity',[0,N//2,accept_cell],'budget-stop','acceptance comparison ambiguity'),('rejection-exhaustion',[0,N//2,N-1],'budget-stop','rejection attempt budget')]
results=[]
for label,bits,status,reason in cases:
    z=forced(gamma,d,bits);assert z['status']==status and z['reason']==reason
    if status=='checked-enclosed-sample':
        low,high=map(Q,z['sample_interval']);assert high-low<=Q(z['certified_max_total_width'])
        # Direct independent midpoint evaluation lies in the service enclosure.
        u=(R(N//2)+R(1)/2)/N
        val=(u**2 if label.startswith('first') else 1-u.log())/(R(3)/2)
        assert R(low.numerator)/low.denominator<=val and val<=R(high.numerator)/high.denominator
    results.append({'case':label,'status':z['status'],'reason':z['reason'],'cost':z['cost'],'failure_bound':z['fair_bit_failure_union_bound'],'output':z})

changed={**d,'components':[{'label':'mixed-a','shape':'7/5','rate':'9/4'},{'label':'mixed-b','shape':'11/3','rate':'5/2'}],'max_attempts':128}
z=gamma(changed);assert z['status']=='checked-enclosed-sample'
results.append({'case':'new-two-component-seeded-execution','output':z})
# Boolean shapes, duplicate labels, and a dyadic-near-integer shape whose
# L_f output requirement exceeds the budget must be rejected before sampling.
guards=[]
for label,change in [('shape-bool',{'components':[{'label':'x','shape':True,'rate':1}]}),('duplicate-labels',{'components':[{'label':'x','shape':1,'rate':1},{'label':'x','shape':2,'rate':1}]}),('near-integer-insufficient-bits',{'components':[{'label':'x','shape':str(Q(1)+Q(1,2**128)),'rate':1}]})]:
    try:gamma({**d,**change})
    except ValueError as e:guards.append({'case':label,'rejected':True,'reason':str(e)})
    else:raise AssertionError(label)

bd={'schema':'Theory380IntegerGammaBridgeInput-v1','total':'17/9','shapes':[1,2,1],'labels':['left','middle','right'],'bits':8,'seed':912}
br=forced(bridge,bd,[128,128,128]); masses=list(map(Q,br['masses']))
assert masses[1]==0 and sum(masses)==Q(bd['total'])
# Continuous suffixes deliberately reorder the original labels and break ties.
ideal=sorted([Q(128,256)+Q(1,1024),Q(128,256)+Q(3,1024),Q(128,256)+Q(2,1024)])
cuts=[Q(0),ideal[0],ideal[2],Q(1)]; exact=[Q(bd['total'])*(cuts[i+1]-cuts[i]) for i in range(3)]
errors=[abs(a-b) for a,b in zip(masses,exact)]
assert max(errors)<=Q(br['coordinate_absolute_error_bound']) and sum(errors)<=Q(br['l1_error_bound'])
bridge_guards=[]
for label,change in [('noninteger-shape',{'shapes':[1,'3/2',1]}),('extra-unequal-rate-field',{'rates':[1,2,1]}),('zero-total',{'total':0}),('noninteger-bits',{'bits':True})]:
    try:bridge({**bd,**change})
    except ValueError as e:bridge_guards.append({'case':label,'rejected':True,'reason':str(e)})
    else:raise AssertionError(label)
parser_cases=[]
for filename in ['gamma_fixed_bits_v2.py','integer_gamma_bridge_v2.py']:
 parser=runpy.run_path(str(primary/filename))['q']
 for name,bad in [('huge-positive-exponent','1e999999999'),('huge-negative-exponent','1e-999999999'),('decimal','0.5'),('oversized-integer',1<<512),('oversized-numerator',str(1<<512)),('oversized-denominator','1/'+str(1<<512)),('overlong-before-conversion','1'*201),('zero-denominator','1/0')]:
  try:parser(bad)
  except ValueError as e:parser_cases.append({'service':filename,'case':name,'guard_rejected':True,'reason':str(e)})
  else:raise AssertionError((filename,name))
 for good,expected in [('3/4',Q(3,4)),('+7',Q(7)),('-3/4',Q(-3,4)),((1<<512)-1,Q((1<<512)-1))]:
  assert parser(good)==expected
out={'schema':'Theory380IndependentAnalyticServiceChecks-v2','bounded_parser_cases':parser_cases,'v1_runtime_admission':False,'gamma_changed_input':changed,'gamma_prefix_hostiles_input':d,'gamma_cases':results,'gamma_guard_cases':guards,'bridge_tie_input':bd,'bridge_tie_output':br,'bridge_continuous_suffix_masses':list(map(str,exact)),'bridge_coupling_errors':list(map(str,errors)),'bridge_guards':bridge_guards,'probability_assertion':'No statistical certification of PRNG; forced deterministic prefixes test arithmetic and stopping semantics','status':'PASS','native_ports':0,'automatic_promotions':0}
(HERE/'service-checks-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: two envelope branches, cutoff, branch/acceptance ambiguities, rejection, changed mixed shape law, guards, retained tied bridge and suffix error')

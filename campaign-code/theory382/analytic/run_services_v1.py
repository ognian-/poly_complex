from pathlib import Path
import json,subprocess,copy,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def dump(n,x):(P/n).write_text(json.dumps(x,indent=2)+'\n')
base={'schema':'Theory382UnequalGammaInput-v1','shapes':['1/2','3/2','2'],'rates':['1','3/2','2'],'total':'1','order':20,'proposal_intervals':[['1/4','1/4'],['1/4','1/4'],['1/2','1/2']],'uniform_interval':['1/8','1/8']}
rad={'schema':'Theory382RadialCorrelationInput-v1','shape':'3/2','rate':'1','time':'1/2','terms':256}
stein={'schema':'Theory382TwoLegSteinInput-v1','clock':'2','observers':['1','2'],'left_samples':['0','1/8'],'right_samples':['2','3'],'subdivisions':32,'cutoff_bits':20}
cases=[]
def add(kind,name,d,status):cases.append((kind,name,d,status))
add('unequal','positive',base,'checked');z=copy.deepcopy(base);z.update(rates=['1','5','9'],order=4);add('unequal','normalizer-stop',z,'budget-stop-normalizer-unresolved');z=copy.deepcopy(base);z['rates']=['1','1','1'];add('unequal','equal-rate-tie',z,'checked');z=copy.deepcopy(base);z.update(shapes=['1','2'],rates=['1','2'],total='2',proposal_intervals=[['1/2','1/2'],['1/2','1/2']],uniform_interval=['3/4','3/4']);add('unequal','changed',z,'checked')
z=copy.deepcopy(base);z['rates']=['2','5/2','3'];add('unequal','common-shift',z,'checked')
z=copy.deepcopy(base);z['proposal_intervals']=[['0','1'],['0','1'],['0','1']];z['uniform_interval']=['0','1'];add('unequal','refine',z,'checked')
z=copy.deepcopy(base);z['shapes'][0]='0';add('unequal','hostile',z,'guard-rejected')
z=copy.deepcopy(base);z['total']='1e999999';add('unequal','exponent',z,'guard-rejected')
z=copy.deepcopy(base);z['proposal_intervals']=[['0','0']]*3;add('unequal','bad-simplex',z,'guard-rejected')
for shape in ['1/2','1','3/2','2','3']:
 z=copy.deepcopy(rad);z['shape']=shape;add('radial','shape-'+shape.replace('/','-'),z,'checked')
z=copy.deepcopy(rad);z.update(rate='2',time='1/4');add('radial','changed',z,'checked')
z=copy.deepcopy(rad);z['time']='0';add('radial','zero',z,'checked')
z=copy.deepcopy(rad);z['shape']='0';add('radial','hostile',z,'guard-rejected')
z=copy.deepcopy(rad);z['terms']=True;add('radial','bool',z,'guard-rejected')
add('stein','positive',stein,'checked');z=copy.deepcopy(stein);z.update(clock='3/2',observers=['1/2','3/2'],left_samples=['1/4','1/2'],right_samples=['2','4','6']);add('stein','changed',z,'checked')
z=copy.deepcopy(stein);z['observers']=['0'];add('stein','hostile',z,'guard-rejected')
z=copy.deepcopy(stein);z['left_samples']=['-1'];add('stein','negative',z,'guard-rejected')
impl={'unequal':'unequal_gamma_v1.py','radial':'radial_correlation_v1.py','stein':'two_leg_stein_v1.py'};receipts=[]
for kind,name,d,status in cases:
 inp=f'{kind}-{name}-input-v1.json';out=f'{kind}-{name}-output-v1.json';dump(inp,d);cmd=['./campaign-code/theory361/run-python.sh',str(P/impl[kind]),'--input',str(P/inp)];r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=300)
 try:j=json.loads(r.stdout)
 except Exception:raise RuntimeError((name,r.returncode,r.stdout,r.stderr))
 assert j['status']==status,(name,j,r.stderr);dump(out,j);receipts.append({'case':kind+'-'+name,'command':cmd,'exit_code':r.returncode,'status':j['status'],'input':inp,'output':out})
a=json.loads((P/'unequal-positive-output-v1.json').read_text());b=json.loads((P/'unequal-common-shift-output-v1.json').read_text());assert a==b
assert json.loads((P/'unequal-refine-output-v1.json').read_text())['proposal_decision']=='refine'
assert json.loads((P/'unequal-equal-rate-tie-output-v1.json').read_text())['normalizer']==['1','1']
a=json.loads((P/'radial-shape-3-2-output-v1.json').read_text());b=json.loads((P/'radial-changed-output-v1.json').read_text());assert a['normalized_correlation']==b['normalized_correlation']
from fractions import Fraction as Q
neg=json.loads((P/'stein-positive-output-v1.json').read_text());assert Q(neg['two_leg_cross_statistic'][1])<0;assert Q(neg['same_sample_diagonal_average'][0])>0
# Independent high precision integration of the new radial integral.
import mpmath as mp
mp.mp.dps=70
radial=[]
for shape in ['1/2','1','3/2','2','3']:
 A=mp.mpf(str(Q(shape).numerator))/Q(shape).denominator;eps=mp.expm1(mp.mpf('.5'));val=A*mp.quad(lambda v:v**A/(v+eps),[0,1]);d=json.loads((P/('radial-shape-'+shape.replace('/','-')+'-output-v1.json')).read_text());lo,hi=map(Q,d['normalized_correlation']);assert mp.mpf(lo.numerator)/lo.denominator<=val<=mp.mpf(hi.numerator)/hi.denominator;radial.append({'shape':shape,'independent_integral':str(val),'enclosed':True})
dump('implementation-checks-v1.json',{'status':'PASS','invocations':receipts,'independent_radial_integrals':radial,'rate_shift_invariance':True,'radial_clock_scaling':True,'negative_finite_two_leg_statistic':True,'positive_diagonal_control':True,'automatic_promotions':0});print('PASS',len(receipts),'public-shaped direct CLI invocations')

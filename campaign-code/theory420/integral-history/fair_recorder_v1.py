"""One fixed finite one-head controller realizes the unbounded triangular schedule."""
from pathlib import Path
from itertools import product
import json,copy,sys
D=Path(__file__).parent
ALPH=['_','L','a','P','0','1','x0','x1'];STATES=['start','scan','return','find','advance','back','reset','mark'];HALT={'halt','error'}
TABLE={(s,a):('error',a,0)for s in STATES for a in ALPH}
TABLE['start','L']=('scan','L',1)
for a in ['x0','x1']:TABLE['scan',a]=('scan',a,1)
for a in ['0','1']:TABLE['scan',a]=('return','x'+a,-1)
TABLE['scan','_']=('halt','_',0)
for a in ['x0','x1']:TABLE['return',a]=('return',a,-1)
TABLE['return','L']=('find','L',-1);TABLE['find','a']=('find','a',-1);TABLE['find','P']=('advance','a',-1)
TABLE['advance','a']=('back','P',1);TABLE['advance','_']=('reset','a',1)
for a in ['a','P']:TABLE['back',a]=('back',a,1)
TABLE['back','L']=('scan','L',1);TABLE['reset','a']=('reset','a',1);TABLE['reset','L']=('mark','L',-1);TABLE['mark','a']=('back','P',1)
def initial(bits,cap):
 if type(bits)is not list or not 1<=len(bits)<=128 or any(type(b)is not int or b not in[0,1]for b in bits):raise ValueError('actual finite1..128binary prefix')
 if cap!='triangular':raise ValueError('triangular exact schedule guard')
 return {-1:'P',0:'L',**{i+1:str(b)for i,b in enumerate(bits)}},{i+1:i for i in range(len(bits))}
s=Path('campaign-code/theory417/integral/adaptive_source_recorder_v1.py').read_text();s=s[s.index('def execute('):s.index("if __name__=='__main__'")];s=s[:s.index(" if out['status']=='PASS':")]+" return out\n"
exec(s);raw_execute=execute
def execute(bits,budget=1000000,checkpoint=None):
 out=raw_execute(bits,'triangular',budget,checkpoint);w,_=initial(bits,'triangular');state='start';head=0;events=[]
 for step,rec in enumerate(out['checkpoint']['history']):
  assert rec==[state,w.get(head,'_')]
  if state=='scan'and rec[1]in['0','1']:
   ptr=[i for i,a in w.items()if a=='P'];assert len(ptr)==1
   events.append(dict(source_index=head-1,target=-ptr[0]-1,bit=int(rec[1]),source_step=step,marked_pointer=ptr[0]))
  state,a,mv=TABLE[state,w.get(head,'_')];w[head]=a;head+=mv
 out['events']=events;out['streams']={str(i):[e['bit']for e in events if e['target']==i]for i in sorted({e['target']for e in events})};return out
def validate():
 rows=[]
 for N in [1,3,6,10,15,21]:
  bits=[(i*i+3*i+1)%2 for i in range(N)];z=execute(bits);assert z['status']=='PASS'
  expect=[j for k in range(1,20)for j in range(k)][:N];assert[e['target']for e in z['events']]==expect and[e['source_index']for e in z['events']]==list(range(N))
  rows.append(dict(bits=N,targets=expect,source_steps=z['checkpoint']['source_steps'],recorder_steps=z['checkpoint']['recorder_steps']))
 # Actualfinitecylinder law: deterministic source-coordinate permutation.
 for N in [3,6]:
  seen=set()
  for bits in product([0,1],repeat=N):
   z=execute(list(bits));seen.add(tuple(tuple(v)for _,v in sorted(z['streams'].items())))
  assert len(seen)==2**N
 bits=[0,1,1,0,1,0,0,1,1,0];full=execute(bits);part=execute(bits,100);resume=execute(bits,1000000,part['checkpoint']);assert resume['checkpoint']==full['checkpoint']and resume['events']==full['events'];assert all(full['rule_counts'])
 bad=copy.deepcopy(part['checkpoint']);bad['head']+=1;hostiles=0
 for f in [lambda:execute([True]),lambda:execute([2]),lambda:execute([]),lambda:execute(bits,1000000,bad)]:
  try:f()
  except(ValueError,AssertionError):hostiles+=1
  else:raise AssertionError('hostile accepted')
 out=dict(schema='Theory420FixedTriangularFairRecorder-v1',status='PASS-FINITE-TABLE-AND-UNBOUNDED-SCHEDULER-PROOF',automatic_promotions=0,states=len(STATES),instructions=len(TABLE),table=[[s,a,*v]for(s,a),v in sorted(TABLE.items())],fixed_table_independent_of_prefix_length=True,cases=rows,actual_events=full['events'],seven_rule_counts=full['rule_counts'],hostile_rejections=hostiles,resume_equals_full=True,proof='At phasek the negativeworkblockhaslengthk withoneP at-(i+1). Eachfreshbit isassignedtostreami, thenpointermovesleft. Atleftblankappendonea, resetPat-1, beginningphasek+1. Thus schedule0;0,1;0,1,2;... isgeneratedbythefixedtable, notprecomputedontape. Streamjreceivesonebitineveryphasek>j. Eachscanfinite. Recordersevenrules simulateeveryinstructionwithretainedhistory andexacttransitioncount.',law='Underexternaliidfairinfiniteworktape, allfinitefamiliesofoutputbitsare distinctfixedinputcoordinates, hencejointiid. Infiniteinitialtape extension ofsourceproof usesonlyfiniteheadspeed/checkpointinvariant; noactualphysicaliidproducer.',remaining='Actual physicaliid source, singlephysicalclock and12endpointconditions, universalnativeASTcompiler; selectedGamma/GEMport handoff mustretain sourceindex andprefixprecision. Noexactatomlessrealfromfinitehalt.')
 (D/'fair-recorder-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fixedfairTM',len(TABLE),rows)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:
   q=json.load(open(sys.argv[1]));assert set(q)<= {'bits','budget','checkpoint'};print(json.dumps(execute(**q),indent=2))
  except(ValueError,TypeError,KeyError,AssertionError)as e:print(json.dumps(dict(status='REJECT',reason=str(e))));raise SystemExit(2)
 else:validate()

from pathlib import Path
from itertools import product
from collections import Counter
import json,copy
D=Path(__file__).parent
ALPH=['_','L','a','b','x','|','C','0','1','A0','A1','B0','B1'];STATES=['start','scanA','scanB','fallbackA','seekA','seekB','returnA','returnB','fallbackReturn'];HALT={'halt','error'}
TABLE={(s,a):('error',a,0)for s in STATES for a in ALPH}
TABLE['start','L']=('scanA','L',1)
for state in ['scanA','fallbackA']:
 TABLE[state,'x']=(state,'x',1);TABLE[state,'a']=('seekA','x',1);TABLE[state,'|']=('scanB'if state=='scanA'else'halt','|',1 if state=='scanA'else 0)
for a in ['a','x','|']:TABLE['scanB',a]=('scanB',a,1)
TABLE['scanB','b']=('seekB','x',1);TABLE['scanB','C']=('fallbackReturn','C',-1)
for target in ['A','B']:
 for a in ['a','b','x','|','C','A0','A1','B0','B1']:TABLE['seek'+target,a]=('seek'+target,a,1)
 for bit in ['0','1']:
  nxt=target if bit=='0'else('B'if target=='A'else'A');TABLE['seek'+target,bit]=('return'+nxt,target+bit,-1)
 for a in ALPH:
  if a!='L':TABLE['return'+target,a]=('return'+target,a,-1)
 TABLE['return'+target,'L']=('scan'+target,'L',1)
for a in ALPH:
 if a!='L':TABLE['fallbackReturn',a]=('fallbackReturn',a,-1)
TABLE['fallbackReturn','L']=('fallbackA','L',1)
def initial(bits,quota):
 if type(quota)is not list or len(quota)!=2 or any(type(q)is not int or not 1<=q<=16 for q in quota):raise ValueError('two genuine positive quotas<=16')
 if type(bits)is not list or not sum(quota)<=len(bits)<=64 or any(type(b)is not int or b not in[0,1]for b in bits):raise ValueError('enough genuinebits<=64')
 a,b=quota;w={0:'L'}
 for j,c in enumerate(['a']*a+['|']+['b']*b+['C']+list(map(str,bits)),1):w[j]=c
 return w,{a+b+3+j:j for j in range(len(bits))}
s=Path('campaign-code/theory417/integral/adaptive_source_recorder_v1.py').read_text();s=s[s.index('def execute('):s.index("if __name__=='__main__'")].replace("assert len(aa)==len(bb)==1;out['allocated']=[aa[0],bb[0]]","assert [len(aa),len(bb)]==cap;out['allocated']={'A':sorted(aa),'B':sorted(bb)}")
exec(s)
def validate():
 rows=[]
 for quota in [[1,1],[1,4],[3,2],[4,3]]:
  counts=Counter()
  for bits in product([0,1],repeat=sum(quota)):
   z=execute(list(bits),quota);assert z['status']=='PASS';out=tuple(tuple(v for _,v in z['allocated'][s])for s in ['A','B']);counts[out]+=1
   assert sorted(i for s in ['A','B']for i,v in z['allocated'][s])==list(range(sum(quota)))
  assert len(counts)==2**sum(quota) and set(counts.values())=={1};rows.append(dict(quota=quota,inputs=len(counts),joint_product_bijection=True))
 bits=[0,1,0,0,1,1,0];q=[4,3];full=execute(bits,q);part=execute(bits,q,100);res=execute(bits,q,1000000,part['checkpoint']);assert res['checkpoint']==full['checkpoint'] and all(full['rule_counts'])
 bad=copy.deepcopy(part['checkpoint']);bad['head']+=1
 hostile=0
 for args in [(bits,[True,3]),(bits,[0,3]),([0],[2,3]),([0,1,2,0],[2,2])]:
  try:execute(*args)
  except ValueError:hostile+=1
  else:raise AssertionError('guard failed')
 try:execute(bits,q,1000000,bad)
 except ValueError:hostile+=1
 else:raise AssertionError('forgedcheckpoint accepted')
 out=dict(schema='Theory419QuotaTapeRecorder-v1',status='PASS',automatic_promotions=0,states=len(STATES),instructions=len(TABLE),table=[[s,a,*v]for(s,a),v in sorted(TABLE.items())],quota_is_tape_input=True,fixed_table_independent_of_quotas=True,cases=rows,resume_equals_full=True,seven_rule_counts=full['rule_counts'],hostile_rejections=hostile,no_starvation_proof='Eachselection consumes oneunspentunaryquotatoken andthenonefreshchronologicalbit. Allscanscrossafiniteusedprefix; totalremainingquota decreasesby1 andfallback alwaysfindsremainingtokenorhalts. Henceexactlyqa+qb selectionsandtermination. Repeatingfiniteequalquota phases gives infinitelymanybitsineachstream; externalstreamlawandphysicalclockremainpremises.',law='Predictabletargetdepends onlypastselectedbitsandquota. ReconstructchronologicalbitsfromorderedA/Boutputs bysamefinitecontrol; bijection givesjointuniformprefixlaw underexternaliidfairinput. Quotasandcheckpoint areactualtapemachine data, notrecompiledstatecounts.',source='OAI376 literal sevenrecorder transitions; source theorem implemented onchangedfixedfinitecontroller.',remaining='Actual selectedGamma quantileintervalcomposition, countablephysicaliidlaw/clock/12endpoints andnativegeneralASTcompiler remain.')
 (D/'quota-recorder-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fixedquotaTM',len(TABLE),rows)
if __name__=='__main__':
 import sys
 if len(sys.argv)==2:
  try:
   q=json.load(open(sys.argv[1]));assert set(q)<= {'bits','quota','budget','checkpoint'};print(json.dumps(execute(q['bits'],q['quota'],q.get('budget',1000000),q.get('checkpoint')),indent=2))
  except(ValueError,AssertionError,KeyError,TypeError)as e:print(json.dumps({'status':'REJECT','reason':str(e)}));raise SystemExit(2)
 else:validate()

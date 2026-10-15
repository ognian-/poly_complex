from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction
import json,hashlib,copy
D=Path(__file__).parent
# Preserve source seven-rule recorder; change actual finite-machine table only.
s=Path('campaign-code/theory417/integral/adaptive_source_recorder_v1.py').read_text();part=s[s.index('def initial'):s.index("if __name__=='__main__'")];part=part.replace('cap+2<=len(bits)','cap+6<=len(bits)').replace("assert len(aa)==len(bb)==1;out['allocated']=[aa[0],bb[0]]","assert len(aa)==len(bb)==3;out['allocated']={'A':aa,'B':bb}")
ALPH=['_','L','0','1','C','x0','x1','A0','A1','B0','B1'];HALT={'halt','error'}
def st(a,b,s,k):return f'{a}:{b}:{s}:{k}'
STATES=['start','seek']+[st(a,b,s,k)for a in range(4)for b in range(4)for s in ['A','B']for k in [1,2]if a+b<6 and (a<3 if s=='A'else b<3)]
TABLE={(s,a):('error',a,0)for s in STATES for a in ALPH};TABLE['start','L']=('seek','L',1);TABLE['seek','0']=('seek','x0',1);TABLE['seek','1']=(st(0,0,'A',1),'x1',1);TABLE['seek','C']=(st(0,0,'A',1),'C',1)
for state in STATES[2:]:
 aa,bb,stream,run=state.split(':');a,b,k=int(aa),int(bb),int(run);TABLE[state,'C']=(state,'C',1)
 for bit in ['0','1']:
  ap,bp=a+(stream=='A'),b+(stream=='B')
  if ap==bp==3:nxt='halt';mv=0
  else:
   other='B'if stream=='A'else'A';target=stream if bit=='0'and k==1 else other
   if ap==3:target='B'
   if bp==3:target='A'
   nxt=st(ap,bp,target,k+1 if target==stream else 1);mv=1
  TABLE[state,bit]=(nxt,stream+bit,mv)
ns=dict(TABLE=TABLE,ALPH=ALPH,STATES=STATES,HALT=HALT);exec(part,ns);execute=ns['execute'];rows=[]
for cap in [1,2,3,4]:
 histories={};counts=Counter()
 for bits in product([0,1],repeat=cap+6):
  z=execute(list(bits),cap);assert z['status']=='PASS';tau=next((j+1 for j in range(cap)if bits[j]),cap);hist=bits[:tau];out=tuple(tuple(v for _,v in z['allocated'][k])for k in ['A','B']);histories.setdefault(hist,Counter())[out]+=1;counts[out]+=1
  assert sorted(j for k in ['A','B']for j,_ in z['allocated'][k])==list(range(tau,tau+6))
 assert all(len(c)==64 and len(set(c.values()))==1 for c in histories.values())
 rows.append(dict(cap=cap,all_source_prefixes=2**(cap+6),stopping_histories=len(histories),conditional_product_law=True,all64_joint_outputs=True))
# Joint allocation invertibility: output labels determine chronological reconstruction because assignment is predictable.
bits=[0,0,1,0,1,1,0,0,1];z=execute(bits,3);short=execute(bits,3,50);resume=execute(bits,3,1000000,short['checkpoint']);assert resume['checkpoint']==z['checkpoint'];assert all(z['rule_counts'])
# Hostile lookahead routing: send a current bit to A iff0 yields P(A=1)=0, not1/2.
source=Path('../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex')
out=dict(schema='Theory418ActualPredictableMultistreamRecorder-v1',status='PASS',automatic_promotions=0,source=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),lines=[145,285]),states=len(STATES),instructions=len(TABLE),table=[[s,a,*v]for(s,a),v in sorted(TABLE.items())],policy='Actual finite table seeks first1orcap, then allocates3bits each toA/B. The nextdestination depends on previouslyreadbit, quota andrunlength, nevercurrentunreadbit. All6selectedindices distinct.',cases=rows,law_proof='For each stoppedprefix h, future6bits have probability2^-6 under suppliediidfairlaw. The deterministicpredictable scheduler gives a bijection from6chronologicalbits to(A3,B3): invert bysimulating destinationsandreading nextbitfromspecifiedstream. Thereforeeachjointprefix probability2^-6 conditionallyonh; AandBindependentfair3prefixes. Thisproof extends countable predictablefair allocation onlywith explicit no-starvation and externaliid premise.',hostile_lookahead='AssigncurrentbittoAiff0 makes Aidenticallyzero; predictableguard isnecessary.',seven_rule_counts=z['rule_counts'],resume_equals_full=True,retained_history=True,semantic_layer='Actualsourcefinitecontroller+literal7rulerecorder; no native atlas admission or physicaliidproducer',uniform_interval_outputs={k:[str(sum(Fraction(v,2**(i+1))for i,(_,v)in enumerate(z['allocated'][k]))),str(sum(Fraction(v,2**(i+1))for i,(_,v)in enumerate(z['allocated'][k]))+Fraction(1,8))]for k in ['A','B']},remaining='SelectedGamma quantilecertificates require refineablefullstreams, not3bit samples. Actual physicaliidlaw, clockmap, endpointdata andnativegeneralcompiler remain.')
(D/'adaptive-multistream-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSactualcontroller',len(TABLE),'instructions with4caps fullconditionalproductlaws',flush=True)

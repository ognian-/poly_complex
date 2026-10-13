from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,hashlib
D=Path(__file__).parent;s=Path('campaign-code/theory396/integral-history/shared_stream_scheduler_v2.py').read_text().replace('200000','4000000');ns={'__file__':str(D/'native_stopping_v1.py')};exec(s[:s.index('for i,j,k,b in product')],ns);execute=ns['execute'];old=ns['old'];rows=[]
for m in[4,6,8]:
 for seed in range(6):
  digits=[(seed+2*i+i*i)%3 for i in range(m)];graphs=[seed%6,(seed+1)%6,(seed+3)%6];tau=2+int(digits[0]==0);word=''.join(old['rows'][i]['word']for i in graphs)+''.join(format(k,'02b')for k in digits);z=execute(word,tau);assert z['status']=='accepted'and z['full_inverse'];idx=0
  for i in graphs:idx=6*idx+i
  for i in digits:idx=3*idx+i
  N=216*3**m;rows.append(dict(graphs=graphs,ternary_digits=digits,retained_word=word,stopping_macro=tau,conditional_H_interval=[str(Q(idx,N)),str(Q(idx+1,N))],native=z,unspent_diffuse_tail='R=N*H-floor(N*H), explicitly retained external coordinate'))
out=dict(schema='Theory398ActualNativeStoppedTernaryInputs-v1',rows=rows,exact_family_law='Foranyfinite m, partitionHinto216*3^m equalhalfcylinders. Threebase6graphdigitsandmternarydigitsarejointlyindependentuniform; theaffineresidualR isuniformandindependent. Theliteralnativewordretains51+2m bits. tau=2+1{firstternarydigit=0} isastoppingtimeforfiltrationrevealingtheinitialnativeinputdigitandthenthemacrotrace; all3graphwordswereincludedbeforeexecution.',full_observer_square='Decode(H)=(word,R). Applyliteralnativeexecutionuntiltheinput-measurabletauandcarryRidentically. Recoverwordbytheactualinverse; recombineH=(index(word)+R)/N. Thismeasurableinitializedsource/nativestop/inversesquareisexactona.e.H,withallhalfcylinderboundariesdeclared.',conditional_tail_guard='Stoppingusesonlythefirstternarydigit, so disjointlaterdigitblocksandRstayindependentconditionalontau. Astopdependingontheirsumwouldbiasthoselaws andisnotcovered.',physical_guard='Theclockisliteralprimitivestepsandmacrocuts; R isexternalstate. Nooriginalsmoothforce/hittingtimeconjugacyorfinitemachinecontainmentofa diffusecoordinateisasserted.',automatic_promotions=0)
(D/'native-stopped-ternary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('native stopped ternary cases',len(rows),'maxsteps',max(r['native']['steps']for r in rows),flush=True)

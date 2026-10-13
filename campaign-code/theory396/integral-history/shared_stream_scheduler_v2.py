from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent
s=Path('campaign-code/theory394/integral-history/crossed_tail_v1.py').read_text();ns={'__file__':str(D/'shared_stream_scheduler_v1.py')};exec(s[:s.index('rows=[]')],ns);execute=ns['execute'];old=json.load(open('campaign-code/theory393/integral-history/six-vertex-conditional-native-law-v1.json'));rows=[]
# Changed implementation removes per-step whole-tape hashing; literal transition and independently decoded inverse remain unchanged.
invsrc=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();vns={'TABLE':ns['TABLE'],'EMPTY':ns['EMPTY']};exec(invsrc[invsrc.index('def invert('):invsrc.index('canon=lambda')].replace('tape=dict(tape);',''),vns);inverse=vns['invert'];EMPTY=ns['EMPTY'];transition=ns['S']['transition']
def execute(word,m):
 tape={i:(a,'E',0)for i,a in enumerate(word)};tape[len(word)+2]=('_','P',0);init=dict(tape);pos=0;control='S:read';trace=[];cuts=[]
 try:
  while len(cuts)<m:
   old=(pos,control,tape.get(pos,EMPTY));rule,nc,w,d=transition(control,old[2]);trace.append(old);tape[pos]=w;pos+=d;control=nc
   if rule==7 and control=='S:read':cuts.append(len(trace))
   if len(trace)>200000:raise ValueError('stagebudget200000')
 except ValueError as e:return dict(status='bounded-stop',steps=len(trace),cuts=cuts,reason=str(e),control=control,head=pos)
 final=ns['digest'](tape,pos,control)
 for old in reversed(trace):
  tape,pos,control=inverse(tape,pos,control);assert (pos,control,tape.get(pos,EMPTY))==old
 assert ns['canon'](tape)==init and pos==0 and control=='S:read'
 return dict(status='accepted',steps=len(trace),cuts=cuts,final_hash=final,full_inverse=True,inverse_verification='Each inverse changes only the decoded priorhead cell, checked against its exact former control/head/symbol; complete initialtape checked afterallsteps.')
for i,j,k,b in product(range(6),range(6),range(6),range(2)):
 index=(((i*6+j)*6+k)*2+b);lo=Q(index,432);hi=Q(index+1,432);word=old['rows'][i]['word']+old['rows'][j]['word']+old['rows'][k]['word']+str(b);z=execute(word,2+b);rows.append(dict(source_bin=index,h_interval=[str(2*lo-1),str(2*hi-1)],graphs=[i,j,k],stopping_macro=2+b,conditional_mass='1/432',native=z))
print('native results',len(rows),sum(z['native']['status']=='accepted' for z in rows),flush=True)
# Actual retainedschedule provides a deterministictimed lift. Its historyispartofthe state.
def schedule(w):
 state=(0,0,'');trace=[state]
 for choice in w:
  i,j,h=state;state=(i+(choice=='A'),j+(choice=='B'),h+choice);trace.append(state)
 return trace
squares=[]
for m in[1,2,3,4]:
 a=schedule('AB'*m);b=schedule('BA'*m);assert a[-1][:2]==b[-1][:2]and a[-1][2]!=b[-1][2];squares.append(dict(m=m,AB=a,BA=b,coarse_terminal_equal=True,full_terminal_equal=False,attaching_degree=m))
out=dict(schema='Theory396SharedStreamStoppingScheduler-v1',tests=[6,40,44,53],source='SameoriginaldensityeventEdependingonlyz,u; H=(h+1)/2 uniformconditionalonE.',changed_encoder='Take firstthreebase6digits(i,j,k), thenonebinarydigitbfromtheresidualstream. Encodeallthree17bitgraphwords plusb inactualnativeworktape. Stoppingmacrolabel2+b istherefore partoftheretainedinputandisrecoveredbythefullinverse.',rows=rows,accepted_count=sum(r['native']['status']=='accepted' for r in rows),rejected_count=sum(r['native']['status']!='accepted' for r in rows),exact_law='Everydeclared432halfopenbinhasconditionalmass1/432. Conditionalonfirsttwographs, thirdgraphandstoppingbitareindependentuniform6and2; theunusedtailisuniformandindependent. Finiteconditionalobserveristhesame-stream pushforward.',timed_native='Theactualprimitivestepsandall2or3macrocutpositionsarecomputedforeachbin. Theseareactualmachineclocks withsavedstoppinglabels, notphysicalflowhittingtimes.',scheduler_square=squares,scheduler_guard='Addingaretainedscheduleword givesadeterministicserializationofeachconcurrentpath. TheABandBApaths haveequalcoarseendstatebutdistinctfullhistory; identifyingthem asanoriginaltwo-cellwouldlose thehistoryobserver. Timedstutteringdoesnotbyitselfsupplya fullstate-preserving2functor orerase thew^mattachingdegree.',primitive_guard='Thisexperimentusestheunchangedactualtaginstructiontable forchangedthreewordinputs. Itdoesnotcompilethenewreciprocal/exp/Logregisterlanguageintoit; thecanonicalreciprocallengthobstructionpersists.',physical_guard='Thephysicalrho/forceobserverstillneedsasuppliedsemiconjugacy: measurableh-binlabelsarenotfirstpassagetimesoftheprescribedflow. Zeroentropywrapped-shearobstruction remains.',automatic_promotions=0)
(D/'shared-stream-stopping-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('432actualnative3word/stopinputs; inspectadmittedimageandguardrejections;4timedschedulerhistoryhostiles')

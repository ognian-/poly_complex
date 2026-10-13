"""Changed post-producer event, conditional joint law, and stopping restart."""
from pathlib import Path
from sage.all import QQ,RealIntervalField
import json,hashlib,itertools,math
D=Path(__file__).parent;src=Path('campaign-code/theory394/integral-history/positive-volume-baker-coding-v1.json');p=json.load(open(src));R=RealIntervalField(160)
p1=QQ(4)/9;p0=QQ(5)/9;cut=QQ(2)/3
# Actualproducer bit1 has lowerinterval, bit0 upperinterval.
def interval(word):
 lo=QQ(0);hi=QQ(1)
 for b in word:
  mid=lo+p1*(hi-lo)
  if b:hi=mid
  else:lo=mid
 return lo,hi
j={}
for w in itertools.product([0,1],repeat=4):
 lo,hi=interval(w);mass=max(QQ(0),min(hi,cut)-lo)/cut;u=2*w[0]+w[2];v=2*w[1]+w[3];j[u,v]=mass
assert sum(j.values())==1
A=[sum(j[u,v]for v in range(4))for u in range(4)];B=[sum(j[u,v]for u in range(4))for v in range(4)]
H=lambda masses:-sum(R(x)*R(x).log()for x in masses if x)
MI=H(A)+H(B)-H(j.values());assert MI.lower()>0
AC=[sum(z for(u,v),z in j.items()if u==a and(u+v)//4==c)for a in range(4)for c in[0,1]]
restart=[]
for n in[2,4,8,16,32]:
 # Exactlyoneunresolvedprefix is enough; descendthe intervalcontainingcut.
 lo=QQ(0);hi=QQ(1);word=[]
 for k in range(n):
  mid=lo+p1*(hi-lo)
  if cut<mid:hi=mid;word.append(1)
  else:lo=mid;word.append(0)
 unresolved=(cut-lo)/cut
 assert 0<=unresolved<=(QQ(3)/2)*(QQ(5)/9)**n
 restart.append({'depth':n,'unresolved_word':word,'conditional_unresolved_mass':str(unresolved),'geometric_upper':str(QQ(3)/2*(QQ(5)/9)**n)})
future=list(map(QQ,p['future_interval']));past=list(map(QQ,p['past_interval']));assert(future[1]-future[0])*(past[1]-past[0])==QQ(p['exact_mass'])
assert QQ(p['new_asymmetric_child']['mass'])==cut*QQ(p['exact_mass'])
enc=lambda x:[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory394BakerStoppedStreamConsumer-v1','tests':[8,49,65],'producer_pin':{'path':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'bytes':src.stat().st_size},'actual_changed_receiver':'Actualsourcecube density and density-conjugated generalizedbaker, conditioned onnewasymmetric childFzresidual<2/3','conditional_nextbit1':'2/3, not4/9','entire_first4_joint':[{'u':u,'v':v,'carry':(u+v)//4,'mass':str(z)}for(u,v),z in j.items()],'mutual_information':enc(MI),'conditional_entropy_B_given_A':enc(H(j.values())-H(A)),'conditional_entropy_B_given_A_carry':enc(H(j.values())-H(AC)),'stopping_restart':'Readbitsuntilthecurrentweightedcylinderis whollybeloworwhollyabovecut2/3. OnacceptedchildthedecisiontimeTisfinitealmostsurely; tailafterT is iidBernoulli4/9 independentofstoppedprefix bysumoverstoppingcylinders.','restart_checks':restart,'expected_decision_length_upper':'27/8 underacceptedchild','Gamma_stream_adapter':'AfterT partitionfuturebits into3disjointprimitive streams; exactGamma constructors mayuseA,B,C,withAsharedbetweenA/BandA/C. Thisadapts theactualchangedbaker measure, notoriginalsmoothforceflow.','original_minus12_force_clock_intertwiner':False,'native_random_port':False,'source_primary_credit':'Integral-history ownspositivevolume density/baker construction. Analyticcredit onlythisnewconditionaljointandstoppingrestart.','automatic_promotions':0}
(D/'baker-consumer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('baker actualchild joint+stoppingrestart verified')

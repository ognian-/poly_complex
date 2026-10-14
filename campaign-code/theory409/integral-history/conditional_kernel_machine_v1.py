"""Finite literal source machine for four actual conditional projection-DPP kernels."""
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
PARTS=[r['partition']for r in json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics']]
def execute(z):
 if type(z)is not dict or set(z)!={'schema','partition_index','conditioned_vertices'} or z['schema']!='Theory409ConditionalDPPMachineRequest-v1':raise ValueError('exact conditional DPP schema')
 p=z['partition_index'];S=z['conditioned_vertices']
 if type(p)is not int or not 0<=p<4:raise ValueError('partition_index strict integer0..3')
 if type(S)is not list or any(type(v)is not int or not 0<=v<81 for v in S)or S!=sorted(set(S)):raise ValueError('conditioned vertices sorted distinct strict integers0..80')
 groups=PARTS[p];lookup={v:i for i,g in enumerate(groups)for v in g}
 if len({lookup[v]for v in S})!=len(S):raise ValueError('source full-row-rank guard: two conditioned vertices in one block')
 N=83+162;blank=('_',)*N;inputword=tuple(str((p>>b)&1)for b in range(2))+tuple(str(int(v in S))for v in range(81))+('_',)*162
 def decode(sym):
  pp=sum((sym[b]=='1')<<b for b in range(2));mask=sum((sym[2+v]=='1')<<v for v in range(81));return pp,mask
 def pairs(pp,mask):
  gs=PARTS[pp];out=[None]*81
  for g in gs:
   hits=sum((mask>>v)&1 for v in g)
   if hits>1:raise ValueError('source full-row-rank guard')
   for v in g:out[v]=(0,1)if hits else(1,len(g))
  return out
 initial=('read',0,0)
 def step(state,sym):
  phase,pp,mask=state
  if phase=='read':pp,mask=decode(sym);b=0
  elif phase=='high':b=1
  elif phase=='halt':return None
  else:raise ValueError('finite state')
  vals=pairs(pp,mask);a=list(sym)
  for v,(n,d)in enumerate(vals):a[83+2*v]=str((n>>b)&1);a[84+2*v]=str((d>>b)&1)
  return(('high'if phase=='read'else'halt',pp,mask),tuple(a),1 if phase=='read'else 0)
 def es(state):return {'read':0,'high':1,'halt':2}[state[0]]+3*(state[1]+4*state[2])
 digits={'_':0,'0':1,'1':2}
 def ew(sym):return sum(digits[v]*3**i for i,v in enumerate(sym))
 tape={0:inputword};saved=dict(tape);st=initial;head=0;trace=[]
 while True:
  sym=tape.get(head,blank);r=step(st,sym)
  if r is None:break
  ns,wr,mv=r;trace.append((st,head,sym,ns,wr,mv));tape[head]=wr;head+=mv;st=ns
 vals=[(sum((tape[b][83+2*v]=='1')<<b for b in [0,1]),sum((tape[b][84+2*v]=='1')<<b for b in [0,1]))for v in range(81)];assert vals==pairs(p,sum(1<<v for v in S));assert tape[0][:83]==inputword[:83]
 kernel=[[f'{vals[i][0]}/{vals[i][1]}'if lookup[i]==lookup[j]else'0'for j in range(81)]for i in range(81)]
 globals()['_machine']={'step':step,'blank':blank,'initial':saved,'state':initial,'trace':trace,'encode_state':es,'encode_symbol':ew}
 return {'schema':'Theory409ConditionalDPPMachineResponse-v1','status':'PASS','canonical_row_constants':[list(v)for v in vals],'full_fine_kernel':kernel,'rank':len(groups)-len(S),'execution':{'steps':len(trace),'tracks':N,'host_tape_mutations_after_initialization':0,'source_initialization':{'head':0,'all_negative_cells_blank':True,'alphabet_cardinality':str(3**N),'finite_state_count':str(3*4*2**81),'input_symbols':[str(ew(inputword))],'initial_state_code':'0'}},'receiver':'Actual four81vertex blockprojectionDPPs, conditionedonS; distinctfromoriginalMarkovposterior','authority':'Boundedfiniteinputkernel compiler withactualtape read/write; no generalDPP arithmetic or native composition','automatic_promotions':0}

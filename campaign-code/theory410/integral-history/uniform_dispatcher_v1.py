"""One bounded source FiniteMachine, independent of request; all data on input tape."""
from pathlib import Path
from fractions import Fraction
from math import gcd
import json,hashlib,importlib.util,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
D=Path(__file__).parent
p=Path('campaign-code/theory403/root-cantor/integer_filter_v1.py');sp=importlib.util.spec_from_file_location('receiver410',p);R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)
TRANSITION,Q,H=R.transition();PARTS=[r['partition']for r in json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics']]
MAXCOUNT=10**6;M=81*MAXCOUNT*Q**8;BOUND=M*M;B=BOUND.bit_length()+1;NOUT=164
# Inputcode: mode, partition, length,8historylabels,81counts,81-bit conditioningmask.
RADICES=[2,4,9]+[81]*8+[MAXCOUNT+1]*81+[2**81]
ICARD=1
for r in RADICES:ICARD*=r
BLANK=(0,0);BCARD=2**(2*NOUT);ALPHABET=(ICARD+1)*BCARD
PHASES=['read','filter','next','pairs','euclid','write','halt','reject']
ZERO=(0,)*81;ZPAIR=((0,1),)*NOUT
# State: phase,inputcode,stage,current81,next81,pairs164,euclid164pairs,bitindex
INITIAL=('read',0,0,ZERO,ZERO,ZPAIR,ZPAIR,0)
def encode_values(values,radices):
 out=0;mul=1
 for v,r in zip(values,radices):
  if type(v)is not int or not 0<=v<r:raise ValueError('finite coordinate bound')
  out+=mul*v;mul*=r
 return out

def unpack(code):
 vals=[]
 for r in RADICES:vals.append(code%r);code//=r
 assert code==0
 return vals[0],vals[1],vals[2],tuple(vals[3:11]),tuple(vals[11:92]),vals[92]
def es(st):
 ph,code,j,v,n,p,e,b=st
 vals=[PHASES.index(ph),code,j,*v,*n,*[x for pair in p for x in pair],*[x for pair in e for x in pair],b]
 return encode_values(vals,[8,ICARD+1,9]+[BOUND+1]*(162+4*NOUT)+[B+1])
STATECARD=8*(ICARD+1)*9*(BOUND+1)**(162+4*NOUT)*(B+1)
def ew(sym):
 code,bits=sym;assert 0<=code<=ICARD and 0<=bits<BCARD;return code+(ICARD+1)*bits

def step(st,sym):
 ph,code,j,v,n,p,e,b=st
 if ph in ['halt','reject']:return None
 if ph=='read':
  if sym[0]==0:return(('reject',0,0,ZERO,ZERO,ZPAIR,ZPAIR,0),sym,0)
  code=sym[0];mode,pi,ln,h,counts,mask=unpack(code-1);groups=PARTS[pi]
  valid=(sum(counts)>0 and 1<=ln<=8 and all(x<len(groups)for x in h[:ln]))if mode==0 else all(sum((mask>>x)&1 for x in g)<=1 for g in groups)
  if not valid:return(('reject',code,0,ZERO,ZERO,ZPAIR,ZPAIR,0),sym,0)
  if mode==0:v=tuple(counts[i]if i in groups[h[0]]else 0 for i in range(81));return(('filter',code,1,v,ZERO,ZPAIR,ZPAIR,0),sym,0)
  pairs=[]
  for i in range(81):
   g=next(g for g in groups if i in g);pairs.append((0,1)if any((mask>>x)&1 for x in g)else(1,len(g)))
  p=tuple(pairs)+((0,1),)*(NOUT-81);return(('euclid',code,0,ZERO,ZERO,p,p,0),sym,0)
 mode,pi,ln,h,counts,mask=unpack(code-1);groups=PARTS[pi]
 if ph=='filter':
  if j==ln:return(('next',code,j,v,ZERO,p,e,0),sym,0)
  dest=groups[h[j]];vv=tuple(sum(TRANSITION[i][k]*v[k]for k in range(81))if i in dest else 0 for i in range(81));return(('filter',code,j+1,vv,ZERO,p,e,0),sym,0)
 if ph=='next':
  n=tuple(sum(TRANSITION[i][k]*v[k]for k in range(81))for i in range(81));return(('pairs',code,j,v,n,p,e,0),sym,0)
 if ph=='pairs':
  mass=sum(v)
  if mass==0:return(('reject',code,j,v,n,p,e,0),sym,0)
  coarse=[sum(n[i]for i in g)for g in groups]+[0]*(81-len(groups))
  p=((mass,sum(counts)*Q**(ln-1)),)+tuple((x,mass)for x in v)+tuple((x,Q*mass)for x in coarse)+((sum(x*x for x in v),mass*mass),)
  assert len(p)==NOUT and max(x for pair in p for x in pair)<=BOUND
  return(('euclid',code,j,v,n,p,p,0),sym,0)
 if ph=='euclid':
  if any(y for x,y in e):return(('euclid',code,j,v,n,p,tuple((y,x%y)if y else(x,0)for x,y in e),0),sym,0)
  p=tuple((x//g,y//g)for (x,y),(g,_)in zip(p,e));return(('write',code,j,v,n,p,e,0),sym,1)
 if ph=='write':
  if b==B:return(('halt',code,j,v,n,p,e,b),sym,0)
  bits=sum((((x>>b)&1)<<(2*i))+(((y>>b)&1)<<(2*i+1))for i,(x,y)in enumerate(p))
  return(('write',code,j,v,n,p,e,b+1),(sym[0],bits),1)
 raise AssertionError(ph)

def execute(z):
 required={'schema','mode','partition_index','counts','history','conditioned_vertices'}
 if type(z)is not dict or set(z)!=required or z['schema']!='Theory410UniformRecorderRequest-v1':raise ValueError('exact schema')
 mode=z['mode'];pi=z['partition_index'];counts=z['counts'];hist=z['history'];S=z['conditioned_vertices']
 if mode not in ['history','conditional-dpp']or type(pi)is not int or not 0<=pi<4:raise ValueError('mode/partition')
 if type(counts)is not list or len(counts)!=81 or any(type(x)is not int or not 0<=x<=MAXCOUNT for x in counts):raise ValueError('counts')
 if type(hist)is not list or not 1<=len(hist)<=8 or any(type(x)is not int or not 0<=x<len(PARTS[pi])for x in hist):raise ValueError('history')
 if type(S)is not list or S!=sorted(set(S))or any(type(x)is not int or not 0<=x<81 for x in S):raise ValueError('conditioned vertices')
 vals=[int(mode=='conditional-dpp'),pi,len(hist),*(hist+[0]*(8-len(hist))),*counts,sum(1<<i for i in S)];code=1+encode_values(vals,RADICES);initial={0:(code,0)};tape=dict(initial);st=INITIAL;head=0;trace=[]
 while True:
  sym=tape.get(head,BLANK);tr=step(st,sym)
  if tr is None:break
  ns,wr,mv=tr;es(ns);ew(wr);trace.append((st,head,sym,ns,wr,mv));tape[head]=wr;head+=mv;st=ns;assert len(trace)<5000
 if st[0]=='reject':raise ValueError('source machine rejected exact guard')
 pairs=[(sum(((tape.get(b+1,BLANK)[1]>>(2*i))&1)<<b for b in range(B)),sum(((tape.get(b+1,BLANK)[1]>>(2*i+1))&1)<<b for b in range(B)))for i in range(NOUT)]
 assert all(gcd(x,y)==1 and y>0 for x,y in pairs)and tape[0]==(code,0)
 if mode=='history':
  ref=R.execute({'schema':'Theory403IntegerFilterRequest-v1','partition':PARTS[pi],'counts':counts,'history':hist});assert [str(Fraction(*v))for v in pairs[1:82]]==ref['posterior'];assert Fraction(*pairs[-1])==sum(Fraction(v)**2 for v in ref['posterior'])
 globals()['_machine']={'step':step,'blank':BLANK,'initial':initial,'state':INITIAL,'trace':trace,'encode_state':es,'encode_symbol':ew}
 return {'schema':'Theory410UniformRecorderResponse-v1','status':'PASS','mode':mode,'canonical_pairs':[list(map(str,p))for p in pairs],'collision_probability':str(Fraction(*pairs[-1]))if mode=='history'else None,'execution':{'steps':len(trace),'tracks':2,'source_initialization':{'alphabet_cardinality':str(ALPHABET),'finite_state_count':str(STATECARD),'input_symbols':[str(ew(initial[0]))],'initial_state_code':str(es(INITIAL)),'blank_code':'0','head':0,'all_negative_cells_blank':True},'host_tape_mutations_after_initialization':0,'input_on_tape':True,'program_request_independent':True,'trace_sha256':hashlib.sha256(repr(trace).encode()).hexdigest()},'bounds':{'count':MAXCOUNT,'history':8,'partitions':4,'state_register_bound':str(BOUND),'output_bits':B},'automatic_promotions':0}
if __name__=='__main__':
 rows=[]
 for pi,hi in[(0,[0,1]),(1,[1,0,1]),(3,[0])]:
  z={'schema':'Theory410UniformRecorderRequest-v1','mode':'history','partition_index':pi,'counts':[2+i%11 for i in range(81)],'history':hi,'conditioned_vertices':[]};r=execute(z);rows.append({'request':z,'result':r})
 z=dict(z,mode='conditional-dpp',partition_index=2,conditioned_vertices=[PARTS[2][0][0]],history=[0]);rows.append({'request':z,'result':execute(z)})
 assert len({r['result']['execution']['source_initialization']['finite_state_count']for r in rows})==1
 assert len({r['result']['execution']['source_initialization']['alphabet_cardinality']for r in rows})==1
 (D/'uniform-dispatcher-v1.json').write_text(json.dumps({'schema':'Theory410UniformDispatcherValidation-v1','rows':rows,'fixed_program_digest':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'automatic_promotions':0},indent=2)+'\n');print('PASS oneprogram',[(r['result']['mode'],r['result']['execution']['steps'])for r in rows])

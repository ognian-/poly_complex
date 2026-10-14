"""Finite multitrack single-head compilation of a fixed nonnegative arithmetic DAG.
Each transition reads/writes one finite alphabet symbol and moves at most one cell.
No tape is rewritten by the host after initialization; shared inputs remain immutable.
"""
from pathlib import Path
import importlib.util,json,hashlib
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('old',Path('campaign-code/theory403/integral-history/finite_machine_arithmetic_v1.py'));old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
def run(initial,program,bound=2000000):
 names=list(initial)+[r[0]for r in program];assert len(set(names))==len(names)
 ids={n:i for i,n in enumerate(names)};N=len(names);work=N;mark=N+1;K=N+2;blank=tuple('_'for _ in range(K));left=tuple('L'for _ in range(K));tape={}
 for n,v in initial.items():
  assert type(v)is int and v>=0
  for i in range(v):z=list(tape.get(i,blank));z[ids[n]]='1';tape[i]=tuple(z)
 head=0;q=('install',0);steps=0;hist=hashlib.sha256();opcounts=[]
 def read():return tape.get(head,blank)
 def step(q,z):
  state,j=q;z=list(z)
  if state=='install':return(('leftput',j),tuple(z),-1)
  if state=='leftput':assert tuple(z)==blank;return(('copyA',j),left,1)
  if state=='halt':return None
  dest,op,an,bn=program[j];ai,bi,di=ids[an],ids[bn],ids[dest]
  if state=='copyA':
   if z[ai]=='1':z[work]='1';return((state,j),tuple(z),1)
   z[work]='#';return(('rewindB',j),tuple(z),-1)
  if state.startswith('rewind'):
   if tuple(z)==left:return(({'rewindB':'copyB','rewindBnext':'copyB','rewindArith':'arith:scanA','rewindResult':'seekFirst','rewindNext':'copyA'}[state],j),tuple(z),1)
   return(q,tuple(z),-1)
  if state=='copyB':
   if z[bi]=='1':
    if z[mark]=='X':return(q,tuple(z),1)
    z[mark]='X';return(('appendB',j),tuple(z),1)
   return(('finishB',j),tuple(z),1)
  if state in['appendB','finishB']:
   # Start can lie right of current workend when B is longer than A; go left first.
   return(('seekBend1'if state=='appendB'else'seekBend2',j),tuple(z),-1)
  if state in['seekBend1','seekBend2']:
   if tuple(z)==left:return(('seekEnd1'if state=='seekBend1'else'seekEnd2',j),tuple(z),1)
   return(q,tuple(z),-1)
  if state in['seekEnd1','seekEnd2']:
   if z[work]!='_':return(q,tuple(z),1)
   z[work]='1'if state=='seekEnd1'else'#';return(('rewindBnext'if state=='seekEnd1'else'rewindArith',j),tuple(z),-1)
  if state.startswith('arith:'):
   aq=state[6:];symbol='_'if tuple(z)==left else z[work];v=old.unary_step(op,aq,symbol)
   if v is None:return(('seekFirst',j),tuple(z),1) if tuple(z)==left else (('rewindResult',j),tuple(z),-1)
   nq,ns,m=v
   if tuple(z)!=left:z[work]=ns
   return(('arith:'+nq,j),tuple(z),m)
  if state=='seekFirst':return(('seekSecond'if z[work]=='#'else state,j),tuple(z),1)
  if state=='seekSecond':return(('resultScan'if z[work]=='#'else state,j),tuple(z),1)
  if state=='resultScan':
   if z[work]=='Z':return(q,tuple(z),1)
   if z[work]=='1':z[work]='Z';return(('outputRewind',j),tuple(z),-1)
   return(('clearRewind',j),tuple(z),-1)
  if state=='outputRewind':
   if tuple(z)==left:return(('outputAppend',j),tuple(z),1)
   return(q,tuple(z),-1)
  if state=='outputAppend':
   if z[di]=='1':return(q,tuple(z),1)
   z[di]='1';return(('rewindResult',j),tuple(z),-1)
  if state=='clearRewind':
   if tuple(z)==left:return(('clear',j),tuple(z),1)
   return(q,tuple(z),-1)
  if state=='clear':
   finished=z[work]=='_';z[work]=z[mark]='_'
   if finished:
    if j+1==len(program):return(('halt',j),tuple(z),0)
    opcounts.append(steps);return(('rewindNext',j+1),tuple(z),-1)
   return(q,tuple(z),1)
  raise AssertionError(q)
 while True:
  z=read();v=step(q,z);hist.update(repr((q,head,z,v)).encode())
  if v is None:break
  q,y,m=v;assert m in[-1,0,1];tape[head]=y;head+=m;steps+=1
  assert steps<=bound,(q,steps)
 result={n:sum(z[ids[n]]=='1'for z in tape.values())for n in names}
 for n,v in initial.items():assert result[n]==v
 for dest,op,a,b in program:assert result[dest]==(result[a]+result[b]if op=='add'else result[a]*result[b])
 return {'registers':result,'steps':steps,'trace_sha256':hist.hexdigest(),'tracks':K,'operation_boundaries':opcounts,'input_preserved':True,'host_tape_mutations_after_initialization':0}
PROGRAM=[('pp','mul','xp','yp'),('nn','mul','xn','yn'),('pn','mul','xp','yn'),('np','mul','xn','yp'),('p','add','pp','nn'),('n','add','pn','np'),('d','mul','xd','yd'),('pdx','mul','p','xd'),('ndx','mul','n','xd'),('xpd','mul','xp','d'),('xnd','mul','xn','d'),('outp','add','pdx','xpd'),('outn','add','ndx','xnd'),('outd','mul','d','xd')]

def execute(z):
 if type(z)is not dict or set(z)!={'schema','x','y'} or z['schema']!='SharedSignedRationalInput-v1':raise ValueError('exact schema and x,y fields')
 for key in ['x','y']:
  a=z[key]
  if type(a)is not list or len(a)!=3 or any(type(v)is not int or not 0<=v<=3 for v in a) or a[2]==0:raise ValueError('each rational is [positive,negative,denominator], literal integers0..3 and denominator positive')
 vals=z['x']+z['y'];inp=dict(zip(['xp','xn','xd','yp','yn','yd'],vals));r=run(inp,PROGRAM)
 from fractions import Fraction as F
 q=r['registers'];value=F(q['outp']-q['outn'],q['outd']);x=F(z['x'][0]-z['x'][1],z['x'][2]);y=F(z['y'][0]-z['y'][1],z['y'][2]);assert value==x*y+x
 return {'schema':'SharedSignedRationalResult-v1','status':'checked','value':str(value),'execution':r,'language':'source FiniteMachine, separate from original seven-rule recorder','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
 import argparse,sys
 p=argparse.ArgumentParser();p.add_argument('--input');args=p.parse_args()
 if args.input:
  try:
   raw=Path(args.input).read_bytes()
   if len(raw)>4096:raise ValueError('input over4096bytes')
   def pairs(kv):
    out={}
    for k,v in kv:
     if k in out:raise ValueError('duplicate JSON key')
     out[k]=v
    return out
   print(json.dumps(execute(json.loads(raw,object_pairs_hook=pairs))));sys.exit(0)
  except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));sys.exit(2)
 program=PROGRAM
 cases=[]
 for vals in[(0,1,2,1,0,2),(1,0,2,0,1,1),(0,0,1,2,0,1)]:
  inp=dict(zip(['xp','xn','xd','yp','yn','yd'],vals));r=run(inp,program);from fractions import Fraction as F
  z=r['registers'];x=F(inp['xp']-inp['xn'],inp['xd']);y=F(inp['yp']-inp['yn'],inp['yd']);assert F(z['outp']-z['outn'],z['outd'])==x*y+x;r['exact_signed_result']=str(x*y+x);cases.append(r)
 out={'schema':'Theory404SingleTapeSharedSignedRationalDAG-v1','program':program,'cases':cases,'semantics':'Fixed finite DAG compiled to finite control and finite multitrack alphabet on one tape; each actual step reads/writes one symbol and moves−1,0,1. Immutable shared registers copied by tape transitions. Signed rationals use(p−n)/d with d>0; no gcd normalization claimed.','hostile':'Zero denominator rejected by rational input contract; interpreting numerator pairs as independent random variables changes the law.','original_language_guard':'This is the OAI FiniteMachine language. Original seven-rule recorder primitive admission, EML analytic semantics, initial law and physical clock remain pending.','complexity':'Unary resource size retained; no polynomial binary-time bound.','automatic_promotions':0}
 (D/'shared-machine-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['exact_signed_result'],x['steps'])for x in cases])

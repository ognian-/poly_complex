"""Explicit one-tape transition systems, using the pinned FiniteMachine step semantics."""
from pathlib import Path
from itertools import product
import hashlib,json
D=Path(__file__).parent
# A product alphabet is still finite. Symbols encode immutable binary input,
# mutable copy, unary output, and a left boundary; all tracks share one head.
B=('_','_','_');LEFT=('L','L','L')
def encode_step(q,s):
 a,b,c=s
 if q=='install':return ('putleft',s,-1)
 if q=='putleft':return ('copy',LEFT,1) if s==B else ('reject',s,0)
 if q=='copy':
  if a in '01':return ('copy',(a,a,c),1)
  if a=='_':return ('left',s,-1)
 if q=='left':return ('borrow',s,1)if s==LEFT else ('left',s,-1)
 if q=='borrow':
  if b=='0':return ('borrow',(a,'1',c),1)
  if b=='1':return ('append_left',(a,'0',c),-1)
  if b=='_':return ('restore_zero',s,-1)
 if q=='restore_zero':
  if s==LEFT:return ('halt',s,0)
  return ('restore_zero',(a,'0',c),-1)
 if q=='append_left':return ('append',s,1)if s==LEFT else ('append_left',s,-1)
 if q=='append':return ('left',(a,b,'1'),-1)if c=='_' else ('append',s,1)
 if q=='halt':return None
 return ('reject',s,0)
def simulate(step,word,q='copy',bound=200000):
 tape=dict(enumerate(word));head=0;count=0;hist=hashlib.sha256()
 while True:
  s=tape.get(head,B if step is encode_step else '_');z=step(q,s);hist.update(repr((q,head,s,z)).encode())
  if z is None:break
  if q=='reject':raise ValueError('rejected')
  q,s,m=z;assert m in[-1,0,1];tape[head]=s;head+=m;count+=1
  assert count<=bound,(q,count)
 return tape,count,hist.hexdigest()
def encode(n):
 bits=bin(n)[2:][::-1];word=[(a,'_','_')for a in bits];tape=dict(enumerate(word))
 # The initialization is an ordinary finite tape; immutable input track is the only binary data supplied.
 q='install';head=0;count=0;hist=hashlib.sha256()
 while True:
  s=tape.get(head,B);z=encode_step(q,s);hist.update(repr((q,head,s,z)).encode())
  if z is None:break
  q,y,m=z;tape[head]=y;head+=m;count+=1;assert count<20*(n+1)*(n+len(bits)+2)
 out=sum(s[2]=='1'for s in tape.values());assert out==n and ''.join(tape[i][0]for i in range(len(bits)))==bits
 return {'n':n,'unary_length':out,'steps':count,'trace_sha256':hist.hexdigest(),'input_preserved':True}
# Unary arithmetic on the single tape A#B#R. Input markers are restored after each operation.
def unary_step(op,q,s):
 if q=='halt':return None
 if q=='scanA':
  if s in ['X','Z']:return(q,s,1)
  if s=='1':return ('seekB'if op=='mul' else 'append_end', 'X',1)
  if s=='#':return ('scanB'if op=='add' else 'restore',s,1 if op=='add'else -1)
 if q=='scanB':
  if s=='Y':return(q,s,1)
  if s=='1':return('append_end','Y',1)
  if s=='#':return('restore',s,-1)
 if q=='append_end':
  if s!='_':return(q,s,1)
  return('return0','1',-1)
 if q=='return0':
  if s=='_':return('scanA',s,1)
  return(q,s,-1)
 if q=='seekB':
  if s=='#':return('inner',s,1)
  return(q,s,1)
 if q=='inner':
  if s=='Y':return(q,s,1)
  if s=='1':return('mul_append','Y',1)
  if s=='#':return('resetB',s,-1)
 if q=='mul_append':
  if s!='_':return(q,s,1)
  return('findSecond','1',-1)
 if q=='findSecond':
  if s=='#':return('findFirst',s,-1)
  return(q,s,-1)
 if q=='findFirst':
  if s=='#':return('inner',s,1)
  return(q,s,-1)
 if q=='resetB':
  if s=='#':return('return0',s,-1)
  return(q,'1'if s=='Y'else s,-1)
 if q=='restore':
  if s=='_':return('halt',s,0)
  return(q,'1'if s in ['X','Y','Z']else s,-1)
 return('reject',s,0)
def unary(op,a,b):
 word='1'*a+'#'+'1'*b+'#';step=lambda q,s:unary_step(op,q,s);tape,count,h=simulate(step,list(word),'scanA',1000000);out=''.join(tape.get(i,'_')for i in range(len(word),max(tape)+1)).strip('_');assert out=='1'*(a+b if op=='add'else a*b);assert ''.join(tape[i]for i in range(len(word)))==word
 return {'op':op,'a':a,'b':b,'value':len(out),'steps':count,'trace_sha256':h,'input_preserved':True}
if __name__=='__main__':
 enc=[encode(n)for n in range(65)];arith=[unary(op,a,b)for op in['add','mul']for a,b in product(range(11),repeat=2)]
 # Feed actual generated unary lengths into the prior source comparator transition system, not host '<'.
 s=Path('campaign-code/theory402/root/source_machine_comparator_v1.py').read_text();ns={};exec(s[s.index('states='):s.index('rows=[]')],{'sha256':hashlib.sha256},ns)
 # Function global scope is reconstructed explicitly.
 g={'sha256':hashlib.sha256};exec(s[s.index('states='):s.index('rows=[]')],g);tests=[]
 for a,b in[(9,4),(27,32),(0,0),(64,63)]:
  aa=encode(a)['unary_length'];bb=encode(b)['unary_length'];z=g['run'](aa,bb);tests.append(z);assert z['decision']==('lt'if a<b else'eq'if a==b else'gt')
 p=Path('/home/ogi-agent/github/openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean');raw=p.read_bytes()
 out={'schema':'Theory403SourceMachineArithmetic-v1','source':{'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'window':'FiniteMachine/TapeConfiguration/machineStep definitions'},'single_tape':True,'finite_product_alphabet':True,'binary_to_unary_cases':enc,'unary_add_mul_cases':arith,'encoded_comparator_cases':tests,'encoder_proof':'A copy pass preserves immutable binary bits. Each borrow decrements the nonnegative work number once and appends one unary symbol. Reaching the first blank through all-zero work bits means zero; reset flipped bits and halt. Induction gives output+work=input.','arithmetic_proof':'Add marks every A and B input symbol once and appends one output symbol. Multiply marks each A once; for that A, marks all B symbols once, appending one each, then restores B before the next A. Final restoration preserves both input registers.','guards':['This is a construction in the literal finite-machine read/write/head semantics; it does not compile the atlas seven-rule recorder or certify its physical flow theorem.','Binary values supplied on a tape now have a real unary encoder; signed arithmetic still needs a sign wrapper and rational DAG layout sharing/initialization.','No runtime polynomial bound in binary input length: unary output requires exponential size in bit length.','Halting/counters are not original physical time, force or diffuse random-stream semantics.'],'automatic_promotions':0}
 (D/'finite-machine-arithmetic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(enc),len(arith),len(tests))

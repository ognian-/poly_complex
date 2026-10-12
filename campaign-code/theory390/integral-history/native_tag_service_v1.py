"""Specified tag machine and literal seven-rule recorder, with exact stack checks.

Separately callable checked instance. Enlarges the predecessor finite machine
bound explicitly; does not register a native atlas construction.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from hashlib import sha256
import json,argparse,sys
PROD={'0':'101001','1':'0111'}
ALPHABET=['_','0','1']

def machine():
 states=['read','delete0','delete1','scan0','scan1']+[f'write{a}_{j}'for a in '01'for j in range(1,len(PROD[a]))]+['back','halt']
 table={}
 for q,a in product(states[:-1],ALPHABET):
  if q=='read':t=('halt',a,0)if a=='_'else('delete'+a,'_',1)
  elif q.startswith('delete'):t=('halt',a,0)if a=='_'else('scan'+q[-1],'_',1)
  elif q.startswith('scan'):
   bit=q[-1];t=(q,a,1)if a!='_'else(f'write{bit}_1',PROD[bit][0],1)
  elif q.startswith('write'):
   bit,j=q[5:].split('_');j=int(j);t=(f'write{bit}_{j+1}',PROD[bit][j],1)if j+1<len(PROD[bit])else('back',PROD[bit][j],-1)
  elif q=='back':t=('read','_',1)if a=='_'else('back',a,-1)
  table[q,a]=t
 return states,table

STATES,TABLE=machine();RECORDS=[q+'|'+a for q,a in TABLE];HISTORY=['E','P']+RECORDS
SYMBOLS=list(product(ALPHABET,HISTORY,[0,1]));DIGITS={t:2*i+1 for i,t in enumerate(SYMBOLS)}
B=2*len(SYMBOLS)+1;EMPTY=('_','E',0)

def transition(control,symbol):
 c,h,m=symbol;t,q=control.split(':',1)
 if t=='S' and q!='halt'and h!='P'and m==0:
  qn,b,d=TABLE[q,c];return 1,'A:'+q+'|'+c,(b,h,0),d
 if t=='A'and h!='P'and m==0:return 2,'R:'+q,(c,h,1),1
 if t=='R'and h!='P'and m==0:return 3,control,symbol,1
 if t=='R'and h=='P'and m==0:
  old,a=q.split('|');return 4,'F:'+TABLE[old,a][0],(c,q,0),1
 if t=='F'and h=='E'and m==0:return 5,'L:'+q,(c,'P',0),-1
 if t=='L'and h!='P'and m==0:return 6,control,symbol,-1
 if t=='L'and h!='P'and m==1:return 7,'S:'+q,(c,h,0),0
 raise ValueError('Forbidden complete recorder control/symbol')

def stack(tape,head,direction):
 indices=list(tape)+[head];length=max(abs(i-head)for i in indices)+2
 vals=[DIGITS[tape.get(head+direction*j,EMPTY)]for j in range(length)]
 return sum((Q(v,B**(j+1))for j,v in enumerate(vals)),Q(DIGITS[EMPTY],B**length*(B-1)))

def encoded(word):return 2**len(word)+sum(int(c)*2**i for i,c in enumerate(word))

def execute(z):
 if type(z)is not dict or set(z)!={'schema','word'}or z['schema']!='Theory390TagRecorderInput-v1':raise ValueError('Exact input schema and word required')
 word=z['word']
 if type(word)is not str or not 2<=len(word)<=12 or any(c not in '01'for c in word):raise ValueError('Binary word length 2..12 required')
 tape={i:(a,'E',0)for i,a in enumerate(word)};tape[len(word)+2]=('_','P',0)
 pos=0;control='S:read';traces=[];macros=[];calls=0;digest=sha256()
 for step in range(120):
  oldq=control.split(':')[1];oldpos=pos;olda=tape.get(pos,EMPTY)[0];oldwork={i:s[0]for i,s in tape.items()if s[0]!='_'}
  qn,b,d=TABLE[oldq,olda]
  while True:
   before=tape.get(pos,EMPTY);rule,nextcontrol,written,move=transition(control,before)
   L=stack(tape,pos-1,-1);R=stack(tape,pos,1);leftdigit=DIGITS[tape.get(pos-1,EMPTY)];a=DIGITS[before];bb=DIGITS[written]
   assert Q(a,B)<=R<=Q(a+1,B)and Q(leftdigit,B)<=L<=Q(leftdigit+1,B)
   if move==1:Lp,Rp=(bb+L)/B,B*R-a
   elif move==0:Lp,Rp=L,R+Q(bb-a,B)
   else:Lp,Rp=B*L-leftdigit,(leftdigit+R+Q(bb-a,B))/B
   tape[pos]=written;pos+=move;control=nextcontrol
   assert stack(tape,pos-1,-1)==Lp and stack(tape,pos,1)==Rp
   item=dict(step=calls,rule=rule,control=control,position=pos,old_symbol=before,written=written,direction=move)
   digest.update((json.dumps(item,sort_keys=True)+'\n').encode());traces.append(item);calls+=1
   if rule==7:break
  assert control=='S:'+qn and pos==oldpos+d
  work={i:s[0]for i,s in tape.items()if s[0]!='_'};wanted=dict(oldwork)
  if b=='_':wanted.pop(oldpos,None)
  else:wanted[oldpos]=b
  assert work==wanted
  # The retained q|a record recovers the deleted bit and previous work tape.
  restored=dict(work)
  if olda=='_':restored.pop(oldpos,None)
  else:restored[oldpos]=olda
  assert restored==oldwork
  macros.append(dict(q=oldq,read=olda,qnext=qn,written=b,direction=d,old_position=oldpos,new_position=pos,native_steps=calls-(macros[-1]['native_total']if macros else 0),native_total=calls))
  if qn=='read':break
  if qn=='halt':raise ValueError('Unexpected halt during declared full tag update')
 else:raise ValueError('Finite TM step budget exhausted')
 outword=''.join(tape.get(pos+i,EMPTY)[0]for i in range(len(word)-2+len(PROD[word[0]])))
 expected=word[2:]+PROD[word[0]];assert outword==expected
 s=encoded(word);N=s.bit_length()-1;alpha,beta=encoded(PROD['0']),encoded(PROD['1'])
 scalar=s//4+2**(N-2)*((s%2)*(beta-alpha)+alpha-1)
 assert scalar==encoded(outword)
 return dict(schema='Theory390TagRecorderResult-v1',status='checked',input_word=word,output_word=outword,source44_codes=dict(input=s,output=scalar,alpha=alpha,beta=beta,marker=N),machine=dict(states=STATES,halting=['halt'],alphabet=ALPHABET,instructions=[[q,a,*t]for(q,a),t in TABLE.items()]),public_bound_change=dict(old_states=6,new_states=len(STATES),old_radix=99,new_radix=B,explicit_changed_guard=True),macros=macros,native_trace=traces,native_trace_sha256=digest.hexdigest(),native_steps=calls,all_exact_stack_branches_checked=True,retained_inverse_checked=True,source376_generic_rules_instantiated=True,source44_exact_update_checked=True,full_original_physical_force_or_seam=False,native_composable=False,automatic_promotions=0)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  out=execute(json.loads(Path(a.input).read_text()))
 except(ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
 print(json.dumps(out,sort_keys=True))

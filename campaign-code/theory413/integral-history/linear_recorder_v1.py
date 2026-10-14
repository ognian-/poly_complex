"""Bounded public compiler for a fixed finite-table nonnegative linear form.
Every fixed coefficient vector yields one table valid at all finite bit lengths.
"""
from pathlib import Path
import json,argparse,hashlib

def step(state,sym,coeff):
 if state=='halt':return None
 ar=len(coeff)
 if type(state)is not int or state not in range(max(1,sum(coeff))) or type(sym)is not tuple or len(sym)!=ar+1:raise ValueError('source state/alphabet')
 if any(c not in '01#'for c in sym[:-1])or sym[-1]not in ['_','0','1']:raise ValueError('source alphabet')
 if sym[-1]!='_':return('halt',sym,0)
 if all(c=='#'for c in sym[:-1]):
  return ('halt'if state<=1 else state//2,tuple(sym[:-1])+(str(state%2),),0 if state<=1 else 1)
 if any(c=='#'for c in sym[:-1]):return('halt',sym,0)
 total=state+sum(c*int(a)for c,a in zip(coeff,sym[:-1]));return(total//2,tuple(sym[:-1])+(str(total%2),),1)

def execute(z):
 if type(z)is not dict or set(z)!={'schema','coefficients','operands'}or z['schema']!='Theory413LinearRecorderRequest-v1':raise ValueError('exactrequestschema')
 coeff,aa=z['coefficients'],z['operands']
 if type(coeff)is not list or not 1<=len(coeff)<=8 or any(type(c)is not int or not 0<=c<=15 for c in coeff):raise ValueError('1..8 integer coefficients in0..15')
 if type(aa)is not list or len(aa)!=len(coeff)or any(type(a)is not str or not a or len(a)>1024 or any(c not in '01'for c in a)for a in aa):raise ValueError('matching binaryoperands1..1024bits')
 n=max(map(len,aa));words=[a.zfill(n)[::-1]for a in aa];blank=tuple('#'for _ in coeff)+('_',);work={i:tuple(a[i]for a in words)+('_',)for i in range(n)};
 hist={2:'P'};mark={};control=('S',0);head=0;local=0;counts=[0]*7;tr=hashlib.sha256();macro=[]
 def symbol(h):return(work.get(h,blank),hist.get(h,'E'),mark.get(h,0))
 def apply(rule,new,write,move):
  nonlocal head,control,local
  old=control;read=symbol(head);wc,wl,wm=write;t,k=new
  if t=='A':inverse=(('S',k[0]),(k[1],wl,0))
  elif t=='R':inverse=(('A',k)if wm==1 else('R',k),(wc,wl,0))
  elif t=='F':inverse=(('R',wl),(wc,'P',0))
  elif t=='L':inverse=(('F',k)if wl=='P'else('L',k),(wc,'E'if wl=='P'else wl,0))
  elif t=='S':inverse=(('L',k),(wc,wl,1))
  assert inverse==(old,read)
  tr.update(repr((rule,head,old,read,new,write,move)).encode());work[head]=wc;hist[head]=wl;mark[head]=wm;head+=move;control=new;local+=1;counts[rule-1]+=1
 state=0;ns=0
 while state!='halt':
  read=symbol(head);qn,wr,mv=step(state,read[0],coeff);r=(state,read[0]);hp=head+mv;front=2+ns;start=local
  apply(1,('A',r),(wr,read[1],0),mv);read=symbol(head);apply(2,('R',r),(read[0],read[1],1),1)
  while symbol(head)[1]!='P':read=symbol(head);apply(3,('R',r),read,1)
  read=symbol(head);apply(4,('F',qn),(read[0],r,0),1);read=symbol(head);apply(5,('L',qn),(read[0],'P',0),-1)
  while symbol(head)[2]==0:read=symbol(head);apply(6,('L',qn),read,-1)
  read=symbol(head);apply(7,('S',qn),(read[0],read[1],0),0)
  assert head==hp and local-start==2*(front-hp)+4
  assert hist[front]==r and hist[front+1]=='P' and all(v==0 for v in mark.values());ns+=1;state=qn
  if ns<=3 or qn=='halt':macro.append({'step':ns,'head':head,'frontier':front+1,'local_steps':local})
 out=''.join(work[i][-1]for i in range(ns))[::-1].lstrip('0')or'0'
 target=sum(c*int(a,2)for c,a in zip(coeff,aa));assert int(out,2)==target
 assert ns==n+max(1,(target>>n).bit_length()) and local==6*ns+2
 return {'schema':'Theory413LinearRecorderResponse-v1','status':'PASS','value':out,'compiled_coefficients':coeff,'source_steps':ns,'recorder_steps':local,'rule_counts':counts,'checkpoints':macro,'trace_sha256':tr.hexdigest(),'fixed_source_carry_states':list(range(max(1,sum(coeff)))),'fixed_work_alphabet_size':3**(len(coeff)+1),'request_independent_of_operand_length':True,'all_literal_inverse_rows_checked':True,'native_composable':False,'physical_clock_identified':False,'automatic_promotions':0}

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  def obj(items):
   out={}
   for k,v in items:
    if k in out:raise ValueError('duplicatekey')
    out[k]=v
   return out
  raw=Path(args.input).read_bytes()
  if len(raw)>12000:raise ValueError('inputbytebudget')
  z=json.loads(raw,object_pairs_hook=obj);print(json.dumps(execute(z)));return 0
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())

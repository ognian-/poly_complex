"""Source376 literal seven-rule finite control validator and projective branch composition."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,argparse,sys,runpy
Bsvc=runpy.run_path('campaign-code/theory383/integral-history/source376_projective_branch_v1.py')['execute']
def machine(z):
 if type(z)is not dict or set(z)!={'states','halting','alphabet','instructions'}:raise ValueError('Exact machine fields')
 S,H,A=z['states'],z['halting'],z['alphabet']
 if any(type(x)is not list or len(x)!=len(set(x))or not x for x in(S,A))or type(H)is not list or not set(H)<=set(S):raise ValueError('Finite distinct states/alphabet and halting subset')
 if any(type(x)is not str or not x or ':'in x or '|'in x for x in S+A):raise ValueError('Literal nonempty string names without colon or bar')
 expected=set(product(set(S)-set(H),A));ins={}
 for row in z['instructions']:
  if type(row)is not list or len(row)!=5:raise ValueError('Instruction[q,a,qnext,b,d]')
  q,a,qn,b,d=row
  if(q,a)not in expected or(q,a)in ins or qn not in S or b not in A or type(d)is not int or d not in(-1,0,1):raise ValueError('Normalized deterministic instruction table')
  ins[q,a]=(qn,b,d)
 if set(ins)!=expected:raise ValueError('Every nonhalting pair must have an instruction')
 if len(S)>6 or len(A)>4:raise ValueError('Public finite bound states6 alphabet4')
 records=[q+'|'+a for q,a in product(S,A)if(q,a)in ins];hist=['E','P']+records;symbols=list(product(A,hist,[0,1]));digits={a:2*i+1 for i,a in enumerate(symbols)}
 if 2*len(symbols)+1>99:raise ValueError('Composed public radix bound99')
 controls=['S:'+q for q in S]+['F:'+q for q in S]+['L:'+q for q in S]+['A:'+r for r in records]+['R:'+r for r in records]
 return S,H,A,ins,records,hist,symbols,digits,controls
def transition(M,control,symbol):
 S,H,A,ins,records,hist,symbols,digits,controls=machine(M)
 if control not in controls or type(symbol)is not list or tuple(symbol)not in symbols:raise ValueError('Unknown complete control/work/history/mark tuple')
 c,l,m=symbol;t,k=control.split(':',1)
 if t=='S' and k not in H and l!='P' and m==0:
  qn,b,d=ins[k,c];return dict(rule=1,control='A:'+k+'|'+c,symbol=[b,l,0],direction=d)
 if t=='A' and l!='P' and m==0:return dict(rule=2,control='R:'+k,symbol=[c,l,1],direction=1)
 if t=='R' and l!='P' and m==0:return dict(rule=3,control=control,symbol=symbol,direction=1)
 if t=='R' and l=='P' and m==0:
  q,a=k.split('|');return dict(rule=4,control='F:'+ins[q,a][0],symbol=[c,k,0],direction=1)
 if t=='F' and l=='E' and m==0:return dict(rule=5,control='L:'+k,symbol=[c,'P',0],direction=-1)
 if t=='L' and l!='P' and m==0:return dict(rule=6,control=control,symbol=symbol,direction=-1)
 if t=='L' and l!='P' and m==1:return dict(rule=7,control='S:'+k,symbol=[c,l,0],direction=0)
 raise ValueError('Forbidden source376 table tuple')
def execute(z):
 keys={'schema','machine','control','symbol','left_symbol','left','right','expected_direction'}
 if type(z)is not dict or set(z)!=keys or z['schema']!='Source376ValidatedInput-v1':raise ValueError('Exact Source376ValidatedInput-v1 schema')
 M=z['machine'];*_,symbols,digits,controls=machine(M);t=transition(M,z['control'],z['symbol'])
 if type(z['expected_direction'])is not int or z['expected_direction']!=t['direction']:raise ValueError('Requested direction disagrees with literal instruction')
 if type(z['left_symbol'])is not list or tuple(z['left_symbol'])not in symbols:raise ValueError('Invalid complete left symbol')
 B=2*len(symbols)+1
 req=dict(schema='Source376ProjectiveBranchInput-v1',radix=B,left_digit=digits[tuple(z['left_symbol'])],read_digit=digits[tuple(z['symbol'])],write_digit=digits[tuple(t['symbol'])],direction=t['direction'],left=z['left'],right=z['right']);out=Bsvc(req)
 return dict(schema='Source376ValidatedResult-v1',status='checked',rule=t['rule'],control=z['control'],symbol=z['symbol'],next_control=t['control'],written_symbol=t['symbol'],direction=t['direction'],alphabet=[list(s)for s in symbols],radix=B,branch_input=req,numeric=out,source_table_membership_validated=True,source_generic_table_instantiated=True,chosen_original_machine_separately_declared=True,full_trajectory=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>50000:raise ValueError('Input byte limit50000')
  out=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

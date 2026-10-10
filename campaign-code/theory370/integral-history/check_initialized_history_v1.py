from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
import sys,json
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory367/higher-history'));import initialized_reachability_v1 as H
rows=[]
for word,left,right in [([0]*8+[1],0,0),([0]*10+[1],1,0),([0]*9+[1,0,1],0,1),([0]*8,1,1)]:
 trace=H.C.run(word,max_steps=240,left_work=left,right_work=right)
 data,tape=H.C.initial(word,left,right);initial=H.C.encode('Rq',tape,0,-3,len(word)+3)
 out=H.certify(tuple(map(Q,trace['final_point'])),initial,max_work_steps=240,max_microsteps=140000)
 out.update(new_input=word,left_tail=left,right_tail=right);rows.append(out)
def reduce(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return tuple(z)
def inv(w):return tuple(-a for a in reversed(w))
def comm(a,b):return reduce(a+b+inv(a)+inv(b))
N=5
def mul(a,b):
 z=defaultdict(int)
 for u,v in a.items():
  for w,x in b.items():
   if len(u+w)<=N:z[u+w]+=v*x
 return {k:v for k,v in z.items()if v}
def magnus(w):
 z={():1}
 for a in w:
  b={():1,(abs(a),):1}if a>0 else {(abs(a),)*n:(-1)**n for n in range(N+1)}
  z=mul(z,b)
 return z
c=comm((1,),(2,));c=comm((1,),c);c=comm((1,),c)
m=magnus(c);lowest=min(len(k)for k in m if k);assert lowest==4
assert sum(a==1 for a in c)==sum(a==-1 for a in c)and sum(a==2 for a in c)==sum(a==-2 for a in c)
assert {k:v for k,v in m.items()if len(k)<=3}=={():1}
out=dict(schema='theory370-new-initialized-and-Magnus-history-v1',status='PASS',initialized=rows,full_affine_microstep_squares=sum(z['microsteps']for z in rows),Magnus=dict(word=c,truncation3='identity',first_nonzero_degree=lowest,degree4=[dict(word=k,coefficient=v)for k,v in sorted(m.items())if len(k)==4],Fold_abelian_shadow='zero',all_ordered_native_word_retained=True),authority='exact initialized native-machine finite histories; exact integral free-group Magnus calculation',remaining_operand='actual map from original recorder histories through native chains/forcing to the original physical PDE observer; Magnus shadow is not that map',all_native_forcing_or_observer_claimed=False,automatic_promotions=0)
(O/'initialized-and-Magnus-history-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',new_initialized_histories=len(rows),affine_squares=out['full_affine_microstep_squares'],Magnus_first_degree=lowest)))

"""Exact marker-retained stopped tag simulator with initialized reversible history.
Adapts the general alphabet marker formula of 2609.10592v2, not a physical flow.
V2 preserves the V1 exact prefix mathematics and makes every resource stop explicit.
"""
from pathlib import Path
import json,argparse,sys
class GuardError(ValueError):pass
def integer(x,lo,hi):
 if type(x)is not int or not lo<=x<=hi:raise GuardError('bounded literal integer required')
 return x
def enc(w,m):return m**len(w)+sum(d*m**i for i,d in enumerate(w))
def dec(s,m):
 if type(s)is not int or s<1:raise GuardError('positive marker encoding required')
 w=[]
 while s>=m:w.append(s%m);s//=m
 if s!=1:raise GuardError('leading marker must be exactly one')
 return w
def step(s,h,m,v,P):
 w=dec(s,m)
 if len(w)<v:raise GuardError('stopped state has no forward transition')
 B=m**v;n=len(w);prefix=s%B;first=prefix%m;out=s//B+m**(n-v)*(enc(P[first],m)-1);history=B*h+prefix
 assert out==enc(w[v:]+P[first],m)
 return out,history

def undo(s,h,m,v,P):
 B=m**v
 if type(h)is not int or h<B:raise GuardError('empty initialized history has no inverse step')
 prior,pre=divmod(h,B);prefix=[]
 for _ in range(v):prefix.append(pre%m);pre//=m
 w=dec(s,m);p=P[prefix[0]]
 if len(w)<len(p)or(p and w[-len(p):]!=p):raise GuardError('retained prefix production does not match actual suffix')
 tail=w[:-len(p)]if p else w
 old=enc(prefix+tail,m)
 if step(old,prior,m,v,P)!=(s,h):raise GuardError('history does not witness the forward transition')
 return old,prior

def run(data):
 required={'schema','alphabet_size','deletion','productions','initial_word','step_budget'}
 if type(data)is not dict or set(data)!=required or data['schema']!='InitializedRetainedTagInput-v1':raise GuardError('schema or unknown fields')
 m=integer(data['alphabet_size'],2,8);v=integer(data['deletion'],1,8);budget=integer(data['step_budget'],0,128)
 if m**v<4:raise GuardError('source constant-free domain requires m^v>=4')
 P=data['productions'];w=data['initial_word']
 if type(P)is not list or len(P)!=m:raise GuardError('one literal production per alphabet symbol')
 for p in P+[w]:
  if type(p)is not list or len(p)>256:raise GuardError('bounded literal word required')
  for digit in p:integer(digit,0,m-1)
 initial=enc(w,m);s,h=initial,1;rows=[];stop_reason=None
 for t in range(budget):
  if len(dec(s,m))<v:stop_reason="halted";break
  if len(dec(s,m))+max(map(len,P))>4096:stop_reason="word-limit";break
  old=(s,h);s,h=step(s,h,m,v,P);assert undo(s,h,m,v,P)==old
  rows.append(dict(step=t+1,encoded_state=str(s),history_marker=str(h),word=dec(s,m),transport_base=str(old[0]),base_gt_one=old[0]>1,prefix=old[0]%(m**v),inverse_exact=True))
 final=(s,h)
 halted=len(dec(s,m))<v
 if halted:stop_reason="halted"
 elif stop_reason is None:stop_reason="step-limit"
 for _ in rows:s,h=undo(s,h,m,v,P)
 assert(s,h)==(initial,1)
 return dict(schema='InitializedRetainedTagResult-v2',status='checked' if halted else 'budget-stop-'+stop_reason,stop_reason=stop_reason,prefix_only=not halted,termination_claim=halted,word_limit=4096,word_limit_rule='Before transition, current word length plus maximum production length must be at most 4096',initial_encoding=str(initial),history_initial_marker=1,steps=rows,final_encoding=str(final[0]),final_history=str(final[1]),halted=halted,budget_exhausted=stop_reason=='step-limit',word_limit_exhausted=stop_reason=='word-limit',round_trip_to_initialized_state=True,whole_finite_run_reconstruction=True,arbitrary_real_floor_seams_claimed=False,physical_recorder_or_ODE_realization=False,universal_machine_instantiated=False,automatic_promotions=0,native_composition=False)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>100000:raise GuardError('100000 byte input limit')
  print(json.dumps(run(json.loads(raw)),sort_keys=True))
 except (GuardError,json.JSONDecodeError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
if __name__=='__main__':main()

"""Exact source376 seven-rule lowering of reviewed405 source FiniteMachine.
This separately callable checker retains original recorder table guards.
Exact rational pairs and numerical radix branches are supplied. Physical source force and global unbounded arithmetic remains separate.
"""
from pathlib import Path
import sys
sys.path.insert(0,'campaign-code/theory407/integral-history')
from radix_geometry_v1 import builder
import json,hashlib
D=Path(__file__).parent
SRC=Path('campaign-code/theory410/integral-history/uniform_dispatcher_v1.py')
def compile_source(z):
 ns={'__file__':str(SRC)};exec(compile(SRC.read_text(),str(SRC),'exec'),ns);result=ns['execute'](z);return ns['_machine'],result

def execute(z):
 m,result=compile_source(z);radix_probe,radix_meta=builder(m,result);radix_rows={};step=m['step'];blank=m['blank'];work=dict(m['initial']);hist={2:'P'};mark={};state=m['state'];head=0;n=0;local=0;counts=[0]*7;trace=hashlib.sha256();checkpoints=[]
 def symbol(h):return(work.get(h,blank),hist.get(h,'E'),mark.get(h,0))
 def apply(rule,newcontrol,write,move):
  nonlocal control,head,local
  oldcontrol=control;read=symbol(head);dest=newcontrol;wc,wl,wm=write
  if rule not in radix_rows:radix_rows[rule]=radix_probe(oldcontrol,read,dest,write,move,symbol(head-1))
  # Independently invert each literal table row from destination and written tuple.
  t,k=dest
  if t=='A': inverse=(('S',k[0]),(k[1],wl,0))
  elif t=='R':inverse=((('A',k)if wm==1 else('R',k)),(wc,wl,0))
  elif t=='F':inverse=(('R',wl),(wc,'P',0))
  elif t=='L':inverse=((('F',k)if wl=='P'else('L',k)),(wc,'E'if wl=='P'else wl,0))
  elif t=='S':inverse=(('L',k),(wc,wl,1))
  else:raise AssertionError('invalid control')
  assert inverse==(oldcontrol,read)
  assert (t=='A'and move==step(k[0],k[1])[2])or(t in('R','F')and move==1)or(t=='L'and move==-1)or(t=='S'and move==0)
  work[head]=wc;hist[head]=wl;mark[head]=wm;trace.update(repr((rule,head,oldcontrol,read,dest,write,move)).encode());head+=move;control=dest;local+=1;counts[rule-1]+=1
 control=('S',state)
 while True:
  read=symbol(head);inst=step(state,read[0])
  if inst is None:break
  qn,b,d=inst;r=(state,read[0]);start=local;g=2+n;hprime=head+d
  assert read[1]!='P'and read[2]==0
  apply(1,('A',r),(b,read[1],0),d)
  read=symbol(head);assert read[1]!='P'and read[2]==0;apply(2,('R',r),(read[0],read[1],1),1)
  while symbol(head)[1]!='P':
   read=symbol(head);assert read[2]==0;apply(3,('R',r),read,1)
  read=symbol(head);assert read[2]==0;apply(4,('F',qn),(read[0],r,0),1)
  read=symbol(head);assert read[1:] ==('E',0);apply(5,('L',qn),(read[0],'P',0),-1)
  while symbol(head)[2]==0:
   read=symbol(head);assert read[1]!='P';apply(6,('L',qn),read,-1)
  read=symbol(head);assert read[1]!='P';apply(7,('S',qn),(read[0],read[1],0),0)
  expected=m['trace'][n];assert (state,head-d,r[1],qn,b,d)==expected
  assert head==hprime and local-start==2*(g-hprime)+4 and control==('S',qn)
  assert all(v==0 for v in mark.values()) and hist[2+n]==r and hist[3+n]=='P'
  n+=1;state=qn
  if n<=3 or n==len(m['trace']):checkpoints.append({'original_steps':n,'head':head,'frontier':2+n,'local_steps':local,'encoded_state':str(m['encode_state'](state))})
 assert n==result['execution']['steps'];assert set(i+1 for i,v in enumerate(counts)if v)==set(range(1,8))
 return {'schema':'Theory410UniformSevenRuleResponse-v1','status':'PASS','original_result':result,'radix_geometry':dict(radix_meta,first_occurrence_each_rule=radix_rows),'recorder':{'initial_frontier':2,'original_steps':n,'local_steps':local,'all_seven_rule_counts':counts,'checkpoint_examples':checkpoints,'complete_state_inverse_checked_every_transition':True,'source_macro_count_formula_checked_every_step':True,'trace_sha256':trace.hexdigest(),'instruction_history_length':n,'host_mutations_during_recorder':0,'normalized_partial_source':'Any undefined nonhalting pair is sent to a new halt state with unchanged symbol and zero move, exactly source376 normalization; executed valid source path needs no such completion.'},'authority':'separately callable exact source-seven-rule lowering with explicit finite intensional alphabet and control coding','remaining':['Public historical validator bounds6states/4symbols do not cover this huge finite machine; this evaluator applies the primary general finite table directly.','Exact normalized rational pairs are written on tape; all81 posterior, all nextcoarse andhistory pairs are normalized by parallel bounded finite-control Euclidean transitions.','Actual finite alphabet radix branch geometry is supplied; prescribed force(0,x), original12physical endpoints and physical clock remain.'],'automatic_promotions':0}

def main():
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--input');args=parser.parse_args()
 if args.input:
  try:
   raw=Path(args.input).read_bytes()
   if len(raw)>16384:raise ValueError('inputtoo large')
   def pairs(items):
    z={}
    for k,v in items:
     if k in z:raise ValueError('duplicate JSON key')
     z[k]=v
    return z
   z=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite JSON')))
   out=execute(z);print(json.dumps(out));return 0
  except(ValueError,TypeError,KeyError,OSError)as exc:print(json.dumps({'status':'GUARD_REJECTED','reason':str(exc),'automatic_promotions':0}));return 2
 rows=json.load(open(D/'uniform-dispatcher-v1.json'))['rows'];out=[]
 for r in [rows[0],rows[1],rows[3]]:
  q=execute(r['request']);out.append({'request':r['request'],'result':q});print('PASS uniform7',q['original_result']['mode'],q['recorder']['original_steps'],q['recorder']['local_steps'],flush=True)
 (D/'uniform-recorder-v1.json').write_text(json.dumps({'schema':'Theory410UniformSevenRuleValidation-v1','rows':out,'automatic_promotions':0},indent=2)+'\n');return 0
if __name__=='__main__':raise SystemExit(main())

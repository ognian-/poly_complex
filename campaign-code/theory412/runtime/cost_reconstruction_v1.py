from pathlib import Path
import gzip,json,itertools
D=Path(__file__).resolve().parent
# Independent arithmetic of the seven recorder phases, using only retained
# source motion and the history frontier. No primary implementation is imported.
def reconstruct(left,right,wrong_halt_move=False):
 n=max(len(left),len(right));a=left.zfill(n)[::-1];b=right.zfill(n)[::-1];carry=0;bits=[];counts=[0]*7;head=0;front=2
 for j in range(n+1):
  if j<n:
   x=int(a[j])+int(b[j])+carry;bits.append(str(x%2));carry=x//2;move=1
  else:bits.append(str(carry));move=1 if wrong_halt_move else 0
  newhead=head+move;gap=front-newhead;assert gap>=1
  local=[1,1,gap-1,1,1,gap,1]
  counts=[x+y for x,y in zip(counts,local)];head=newhead;front+=1
 return (''.join(bits[::-1]).lstrip('0')or'0'),counts
comparisons=0
for n in range(1,7):
 for a in range(2**n):
  for b in range(2**min(n,3)):
   l=bin(a)[2:].zfill(n);r=bin(b)[2:];out,c=reconstruct(l,r);assert int(out,2)==a+b and c==[n+1,n+1,1,n+1,n+1,n+2,n+1]and sum(c)==6*n+8;comparisons+=1
actual=json.loads((D/'adder-cost-output-v1.json').read_text());joins=[]
for row in actual['rows']:
 req=json.loads(Path(row['input']['path']).read_text());o=json.loads(gzip.decompress(Path(row['output']['path']).read_bytes()));out,c=reconstruct(req['left'],req['right']);assert out==o['sum']and c==o['rule_counts'];wrong,wc=reconstruct(req['left'],req['right'],True);assert wc!=o['rule_counts']and sum(wc)==o['recorder_steps']-2
 joins.append(dict(n=row['n'],independent_rule_counts=c,actual_literal_counts=o['rule_counts'],wrong_halting_move_counts=wc,wrong_rule_count_rejected=True,wrong_total_cost_rejected=True))
(D/'independent-cost-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory412IndependentRecorderCostReconstruction-v1',status='PASS',automatic_promotions=0,independent_source_additions=comparisons,primary_implementation_imported=False,actual_public_joins=joins,hostile='Incorrectly moving right on the final blank/carry step loses exactly two literal history transitions. Incorrect6n+6 and rule counts both fail; correct cost6n+8.'),indent=2)+'\n')
print('PASS',comparisons,'arithmetic cases',len(joins),'actual joins')

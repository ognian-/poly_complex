"""Fresh mismatch-cut vertices. LP proposes; full rational equations decide."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import work2_probe as proposal
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
OUT=Path(__file__).resolve().parent
B0,B1,L,R=proposal.B0,proposal.B1,proposal.L,proposal.R

def base(a,b):return n.add(({i:B0[i]*v for i,v in a.items()},1),({j:-B1[j]*v for j,v in b.items()},1))
def solve(a,b,name):
 f=base(a,b);row=proposal.solve(f,name,Q(1))
 g={i:Q(v) for i,v in row['g']}
 h=p.arithmetic_dual_contraction(3,n.add((g,1),(f,-1)))
 assert p.arithmetic_delta(2,h)==n.add((g,1),(f,-1))
 T=sum(a.values(),Q(0));D=a.get(0,Q(0))-b.get(8,Q(0));target=max(T/8,(T+abs(D))/14)
 row.update(a=proposal.enc(a),b=proposal.enc(b),T=str(T),D=str(D),unmodded_target=str(target),formula_upper_verified=n.inf_norm(g)==target,h=proposal.enc(h),scope='unit unmodded upper only; modular optimality requires centered scaled dual')
 return row

if __name__=='__main__':
 rows=[]
 # Product-simplex edges meeting D=+3/4: six vary b,36 vary a.
 for j in R:
  if j==8:continue
  rows.append(solve({0:Q(1)},{8:Q(1,4),j:Q(3,4)},f'plus-b-{j}'))
  for i in L:
   if i!=0:rows.append(solve({0:Q(3,4),i:Q(1,4)},{j:Q(1)},f'plus-a-{i}-{j}'))
 # D=-3/4: reflected42.
 for i in L:
  if i==0:continue
  rows.append(solve({0:Q(1,4),i:Q(3,4)},{8:Q(1)},f'minus-a-{i}'))
  for j in R:
   if j!=8:rows.append(solve({i:Q(1)},{8:Q(3,4),j:Q(1,4)},f'minus-b-{i}-{j}'))
 for row in rows:
  print(row['name'],row['exact_upper'],row['unmodded_target'],row['formula_upper_verified'],flush=True)
 (OUT/'mismatch-cut-vertices-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('new vertices',len(rows),'formula passes',sum(r['formula_upper_verified'] for r in rows),flush=True)

"""Changed unequal mass native phase probes; old balanced proof is an input."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import work2_probe as P
import theory348_integral as n
OUT=Path(__file__).resolve().parent
rows=[]
for k in range(14):
 a={i:Q(((i+3)*(k+5))%17+1) for i in P.L};b={j:Q(((j+7)*(k+3))%19+1) for j in P.R}
 den=sum(a.values())+sum(b.values());a={i:v/den for i,v in a.items()};b={j:v/den for j,v in b.items()}
 if k==0:a={0:Q(4,5)};b={8:Q(1,5)}
 if k==1:a={0:Q(1,5)};b={5:Q(4,5)}
 if k==2:a={1:Q(1,5)};b={8:Q(4,5)}
 if k==3:a={1:Q(4,5)};b={8:Q(1,5)}
 A=sum(a.values());B=sum(b.values());D=a.get(0,Q(0))-b.get(8,Q(0))
 base=n.add(({i:P.B0[i]*v for i,v in a.items()},1),({j:-P.B1[j]*v for j,v in b.items()},1))
 r=P.solve(base,'new-unequal-'+str(k),Q(1,4));target=max(A/8,B/8,(A-D)/14,(B+D)/14)/4
 r.update(A=str(A),B=str(B),D=str(D),proposed_formula=str(target),formula_matches=target==Q(r['exact_upper']))
 rows.append(r);print(k,A,B,D,r['exact_upper'],target,r['formula_matches'],r['dual_l1'],flush=True)
(OUT/'unbalanced-probes-v1.json').write_text(json.dumps(rows,indent=2)+'\n')

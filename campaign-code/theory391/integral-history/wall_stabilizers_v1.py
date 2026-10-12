from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json,sys,subprocess,gzip
from sage.all import matrix,vector,QQ
D=Path(__file__).parent
s=(D/'double_wall_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index("print('double wall'")],ns)
C,M,var,choices,fixed,rhs,tau,rho=[ns[k]for k in('C','M','var','choices','fixed','rhs','tau','rho')];aug=M.augment(vector(QQ,[rhs.get(i,0)for i in range(324)]));subprocess.run(['g++','-O3','-std=c++20',str(D/'boolean_count_v1.cpp'),'-o',str(D/'boolean-counter-v1')],check=True)
def exact(actions,label):
 rows=[]
 for ta,ro in actions:
  for a in range(486):
   im={a:1}
   for _ in range(ta):im=tau(2,im)
   for _ in range(ro):im=rho(2,im)
   b=next(iter(im));rows.append([QQ(int(var[j]==a)-int(var[j]==b))for j in range(len(var))]+[QQ(fixed.get(b,0)-fixed.get(a,0))])
 E=aug.stack(matrix(QQ,rows)).echelon_form();EE=E[:,:len(var)];piv=list(EE.pivots());free=[i for i in range(len(var))if i not in piv];constraints=[]
 for r,j in enumerate(piv):
  cs=[(k,E[r,k])for k in free if E[r,k]];base=E[r,len(var)]-sum(a*choices[var[k]][0]for k,a in cs);co={free.index(k):int(-a)for k,a in cs};assert all(a in[-1,1]for a in co.values());lo=QQ(choices[var[j]][0])-base;hi=QQ(choices[var[j]][-1])-base;assert lo.denominator()==hi.denominator()==1
  constraints.append([sum(1<<k for k,a in co.items()if a==1),sum(1<<k for k,a in co.items()if a==-1),int(lo),int(hi)])
 text=str(len(free))+' '+str(len(constraints))+'\n'+'\n'.join(' '.join(map(str,c))for c in constraints)+'\n';p=subprocess.run([str(D/'boolean-counter-v1')],input=text,text=True,capture_output=True,check=True);count=int(p.stdout.split()[0]);print(label,'free',len(free),'count',count,flush=True)
 (D/('wall-fixed-'+label+'-v1.json')).write_text(json.dumps(dict(actions=actions,free=free,constraints=constraints,count=count,counter_stdout=p.stdout),sort_keys=True)+'\n');return count
counts={str(a)+str(b):exact([(a,b)],str(a)+str(b))for a,b in[(1,0),(0,1),(1,1),(1,2)]};fixedall=exact([(1,0),(0,1)],'all');total=json.load(open(D/'double-wall-count-v1.json'))['count'];exactlines={k:v-fixedall for k,v in counts.items()};trivial=total-sum(counts.values())+3*fixedall;assert trivial>=0 and trivial%9==0 and all(v%3==0 for v in exactlines.values());out=dict(schema='Theory391DoubleWallStabilizers-v1',tests=[54],total=total,subgroup_fixed_counts=counts,whole_C3_squared_fixed=fixedall,exact_line_stabilizers=exactlines,trivial_stabilizer_count=trivial,orbits={'size1':fixedall,'size3':sum(exactlines.values())//3,'size9':trivial//9},automatic_promotions=0);(D/'double-wall-stabilizers-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out)

"""Integral cubical power pullback and explicit multiplicative chain homotopy.
Separately callable bounded original 3-skeleton receiver, not a full A-infinity map.
"""
from itertools import product,combinations
from pathlib import Path
import argparse,json,sys
N=4;L=3
CELLS={k:[(a,I)for a in product(range(L),repeat=N)for I in combinations(range(N),k)]for k in range(4)}
IDX={k:{c:i for i,c in enumerate(cs)}for k,cs in CELLS.items()}
def add(*ps):
 r={}
 for p,c in ps:
  for i,v in p.items():r[i]=r.get(i,0)+c*v
 return{i:v for i,v in r.items()if v}
def value(f,a,I,ch):return (-1)**sum((a[i]//L)*((ch>>i)&1)for i in range(N))*f.get(IDX[len(I)][tuple(x%L for x in a),I],0)
def shift(a,J):return tuple(x+int(i in J)for i,x in enumerate(a))
def delta(f,p,ch):
 if p>=3:return{}
 return{z:v for z,(a,I)in enumerate(CELLS[p+1])if(v:=sum((-1)**j*(value(f,shift(a,(i,)),I[:j]+I[j+1:],ch)-value(f,a,I[:j]+I[j+1:],ch))for j,i in enumerate(I)))}
def cup(f,p,ch,g,q,dh):
 if p+q>3:return{}
 return{z:v for z,(a,I)in enumerate(CELLS[p+q])if(v:=sum((-1)**sum(j>k for j in J for k in I if k not in J)*value(f,a,J,ch)*value(g,shift(a,J),tuple(k for k in I if k not in J),dh)for J in combinations(I,p)))}
def pull(f,p,ch,m):
 if p>3:return{}
 out={}
 for z,(a,I)in enumerate(CELLS[p]):
  v=sum(value(f,tuple(m*x+sum(e for j,e in zip(I,eps)if i==j)for i,x in enumerate(a)),I,ch)for eps in product(range(m),repeat=p))
  if v:out[z]=v
 return out
# A=Delta F and B=(F tensor F)Delta on one interval factor.
# Term (left base,left degree,right base,right degree,coefficient).
def local(t,edge,m,kind):
 b=m*t
 if not edge:return[(b,0,b,0,1)]if kind!='H'else[]
 if kind=='A':return[(b+i,0,b+i,1,1)for i in range(m)]+[(b+i,1,b+i+1,0,1)for i in range(m)]
 if kind=='B':return[(b,0,b+i,1,1)for i in range(m)]+[(b+i,1,b+m,0,1)for i in range(m)]
 return[(b+j,1,b+i,1,1)for j in range(m)for i in range(j+1,m)]
def homotopy(f,p,ch,g,q,dh,m):
 degree=p+q-1
 if degree<0 or degree>3:return{}
 out={}
 for z,(a,I)in enumerate(CELLS[degree]):
  total=0
  for pivot in I:
   choices=[local(a[i],i in I,m,'B'if i<pivot else'H'if i==pivot else'A')for i in range(N)]
   for term in product(*choices):
    J=tuple(i for i,t in enumerate(term)if t[1]);K=tuple(i for i,t in enumerate(term)if t[3])
    if len(J)!=p or len(K)!=q:continue
    sign=(-1)**(sum(i<pivot for i in I)+sum(term[i][3]*term[j][1]for i in range(N)for j in range(i+1,N)))
    total+=sign*value(f,tuple(t[0]for t in term),J,ch)*value(g,tuple(t[2]for t in term),K,dh)
  if total:out[z]=total
 return out

def integer(x,name,lo,hi):
 if type(x)is not int or not lo<=x<=hi:raise ValueError(name+' must be a literal bounded integer')
 return x
def cochain(x,p,name):
 if type(x)is not list or len(x)>len(CELLS[p]):raise ValueError(name+' must be a bounded sparse pair array')
 out={}
 for row in x:
  if type(row)is not list or len(row)!=2:raise ValueError('Each cochain row must have two entries')
  i=integer(row[0],'cell address',0,len(CELLS[p])-1);v=integer(row[1],'coefficient',-10**9,10**9)
  if i in out:raise ValueError('Duplicate cell address')
  out[i]=v
 return{i:v for i,v in out.items()if v}
def enc(x):return[[i,v]for i,v in sorted(x.items())]
def execute(d):
 if type(d)is not dict or d.get('schema')!='CubicalPowerHomotopyInput-v1':raise ValueError('Unknown input schema')
 if set(d)!={'schema','power','left_degree','right_degree','left_character','right_character','left','right'}:raise ValueError('Unexpected or missing input fields')
 m=integer(d['power'],'power',1,4);p=integer(d['left_degree'],'left degree',0,3);q=integer(d['right_degree'],'right degree',0,3)
 if p+q>3:raise ValueError('Only original 3-skeleton product degrees <=3')
 ch=integer(d['left_character'],'left character',0,15);dh=integer(d['right_character'],'right character',0,15);f=cochain(d['left'],p,'left');g=cochain(d['right'],q,'right')
 targetch=ch if m%2 else 0;targetdh=dh if m%2 else 0
 K=homotopy(f,p,ch,g,q,dh,m)
 lhs=add((pull(cup(f,p,ch,g,q,dh),p+q,ch^dh,m),1),(cup(pull(f,p,ch,m),p,targetch,pull(g,q,dh,m),q,targetdh),-1))
 rhs=add((delta(K,p+q-1,targetch^targetdh)if p+q else{},1),(homotopy(delta(f,p,ch),p+1,ch,g,q,dh,m),1),(homotopy(f,p,ch,delta(g,q,dh),q+1,dh,m),(-1)**p))
 if lhs!=rhs:raise ArithmeticError('Exact multiplicative homotopy identity failed')
 return dict(schema='CubicalPowerHomotopyResult-v1',status='checked',power=m,left_character=ch,right_character=dh,target_characters=[targetch,targetdh],homotopy_degree=p+q-1,homotopy=enc(K),multiplicative_defect=enc(lhs),verified_rhs=enc(rhs),identity='F*(f cup g)-F*f cup F*g = dK(f,g)+K(df,g)+(-1)^p K(f,dg)',coefficient_ring='Z',original_cell_counts={k:len(v)for k,v in CELLS.items()},strict_multiplicativity=not lhs,full_A_infinity_comparison=False,all_character_cone_higher_operations=False,native_composable=False,automatic_promotions=0)
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);a=parser.parse_args()
 try:
  p=Path(a.input)
  if p.stat().st_size>200000:raise ValueError('Input byte limit')
  result=execute(json.loads(p.read_text()))
 except (ValueError,TypeError,KeyError,IndexError)as e:result=dict(schema='CubicalPowerHomotopyResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);print(json.dumps(result));return 2
 print(json.dumps(result,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

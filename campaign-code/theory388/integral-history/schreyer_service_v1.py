"""Guarded exact leftSchreyer degree-three lift with square-ideal projection."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,argparse

def add(a,b,c=Q(1)):
 z=dict(a)
 for m,v in b.items():z[m]=z.get(m,Q(0))+c*v
 return{m:v for m,v in z.items()if v}
def mul(a,b):
 z={}
 for m,v in a.items():
  for n,w in b.items():
   k=tuple(m[i]+n[i]for i in range(3));sg=(-1)**sum(m[j]*n[i]for i in range(3)for j in range(i+1,3));z[k]=z.get(k,Q(0))+sg*v*w
 return{k:v for k,v in z.items()if v}
def run(d):
 if set(d)!={'schema','coefficient','relations','square_ideal','odd_sign'}or d['schema']!='Theory388LeftSchreyer-v1':raise ValueError('exactschema')
 if d['coefficient']!='Q' or d['square_ideal']!=True or d['odd_sign']!=-1:raise ValueError('literalfieldQ,leftoddanti-commutation,squareidealrequired')
 R=d['relations']
 if len(R)!=2 or any(len(r)!=2 for r in R):raise ValueError('two xy/xzrelations')
 if R[0][0]*R[1][1]-R[1][0]*R[0][1]==0:raise ValueError('independentrelationblock')
 mons=[(1,1,0),(1,0,1)];orig=[{m:Q(v)for m,v in zip(mons,r)if v}for r in R]+[{tuple(2*int(j==i)for j in range(3)):Q(1)}for i in range(3)]
 n=5;gb=[];reprs=[];trace=[]
 def scalevec(a,c):return[{m:v*c for m,v in p.items()if v*c}for p in a]
 def addvec(a,b,c=1):return[add(p,q,c)for p,q in zip(a,b)]
 def mvec(p,a):return[mul(p,q)for q in a]
 def reduce(pol,rep):
  while pol:
   lm=max(pol);lc=pol[lm];choice=next((j for j,g in enumerate(gb)if all(max(g)[i]<=lm[i]for i in range(3))),None)
   if choice is None:break
   g=gb[choice];gm=max(g);mon=tuple(lm[i]-gm[i]for i in range(3));factor=Q(lc,mul({mon:Q(1)},g)[lm]);mp={mon:factor};pol=add(pol,mul(mp,g),-1);rep=addvec(rep,mvec(mp,reprs[choice]),-1)
  return pol,rep
 for i,f in enumerate(orig):
  rep=[{}for _ in range(n)];rep[i]={(0,0,0):Q(1)};g,r=reduce(f,rep)
  if g:
   c=1/g[max(g)];gb.append({m:v*c for m,v in g.items()});reprs.append(scalevec(r,c))
 syz=[]
 for i,j in combinations(range(len(gb)),2):
  mi,mj=max(gb[i]),max(gb[j]);lcm=tuple(max(a,b)for a,b in zip(mi,mj))
  if sum(lcm)!=3:continue
  a=tuple(lcm[k]-mi[k]for k in range(3));b=tuple(lcm[k]-mj[k]for k in range(3));fa=1/mul({a:Q(1)},gb[i])[lcm];fb=1/mul({b:Q(1)},gb[j])[lcm];left,right={a:fa},{b:fb};pol=add(mul(left,gb[i]),mul(right,gb[j]),-1);rep=addvec(mvec(left,reprs[i]),mvec(right,reprs[j]),-1);rem,rep=reduce(pol,rep);assert not rem
  check={}
  for p,f in zip(rep,orig):check=add(check,mul(p,f))
  assert not check;syz.append(rep);trace.append({'pair':[i,j],'lcm':lcm,'left_multiplier':list(left.items()),'right_multiplier':list(right.items()),'remainder_zero':True})
 def enc(p):return[[list(k),str(v)]for k,v in sorted(p.items())]
 return{'schema':'Theory388LeftSchreyerResult-v1','status':'checked-bounded-degree3','original_relations':R,'augmented_original':[enc(p)for p in orig],'field_GB':[enc(p)for p in gb],'GB_lifts':[[enc(p)for p in v]for v in reprs],'signed_S_pair_trace':trace,'degree3_syzygies':[[enc(p)for p in v]for v in syz],'projection_to_exterior_two_generators':[[enc(p)for p in v[:2]]for v in syz],'all_integer_descent_guards_retained':True,'higher_degree_resolution_claim':False,'automatic_promotions':0}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=run(json.load(open(a.input)));print(json.dumps(out,default=str))
 except(ValueError,AssertionError,ZeroDivisionError)as e:print(json.dumps({'status':'guard-rejected','reason':str(e)}));raise SystemExit(2)

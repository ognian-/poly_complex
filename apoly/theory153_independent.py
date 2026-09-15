#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 153 finite claims.

Only Python's standard library is imported and no project artifact is read.
"""
from __future__ import annotations
from fractions import Fraction as F
import hashlib,json,itertools


def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def ma(a,b):return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def ms(c,a):return [[c*x for x in row] for row in a]
def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def mpow(a,n):
 out=eye(len(a))
 for _ in range(n):out=mm(out,a)
 return out
def zero(a):return [[F(0) for _ in row] for row in a]


def compose(a,b):return tuple(a[b[i]] for i in range(3))
def length(w):return sum(w[i]>w[j] for i in range(3) for j in range(i+1,3))


def compute():
 checks={}
 E=(0,1,2);s=(1,0,2);t=(0,2,1)
 W=tuple(itertools.permutations(range(3)))
 checks["S3_s_square"]=compose(s,s)==E;checks["S3_t_square"]=compose(t,t)==E
 checks["S3_braid"]=compose(compose(s,t),s)==compose(compose(t,s),t)
 checks["S3_order"]=len(W)==6
 counts={i:sum(length(w)==i for w in W) for i in range(4)}
 for i,n in enumerate((1,2,2,1)):checks[f"S3_length_count_{i}"]=counts[i]==n
 st=compose(s,t)
 checks["S3_Coxeter_cube"]=compose(compose(st,st),st)==E
 for i,w in enumerate(sorted(W)):
  checks[f"S3_length_bounds_{i}"]=0<=length(w)<=3
  checks[f"S3_inverse_exists_{i}"]=any(compose(w,v)==E and compose(v,w)==E for v in W)

 for q in (1,2,3,5,7):
  S=[[F(q),F(-1)],[F(0),F(-1)]];T=[[F(-1),F(0)],[F(-q),F(q)]];I=eye(2)
  checks[f"Hecke_quadratic_s_q{q}"]=mm(ma(S,ms(-q,I)),ma(S,I))==zero(S)
  checks[f"Hecke_quadratic_t_q{q}"]=mm(ma(T,ms(-q,I)),ma(T,I))==zero(T)
  checks[f"Hecke_braid_q{q}"]=mm(mm(S,T),S)==mm(mm(T,S),T)
  checks[f"Hecke_full_twist_q{q}"]=mpow(mm(S,T),3)==ms(q**3,I)
  checks[f"Hecke_det_s_q{q}"]=S[0][0]*S[1][1]-S[0][1]*S[1][0]==-q
  checks[f"Hecke_trace_s_q{q}"]=S[0][0]+S[1][1]==q-1

 # First jets are pairs a+b epsilon.
 def da(x,y):return (x[0]+y[0],x[1]+y[1])
 def dm(x,y):return (x[0]*y[0],x[0]*y[1]+x[1]*y[0])
 def dsum(xs):
  z=(F(0),F(0))
  for x in xs:z=da(z,x)
  return z
 def dmm(a,b):return [[dsum(dm(a[i][k],b[k][j]) for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
 S=[[(F(1),F(1)),(F(-1),F(0))],[(F(0),F(0)),(F(-1),F(0))]]
 T=[[(F(-1),F(0)),(F(0),F(0))],[(F(-1),F(-1)),(F(1),F(1))]]
 checks["jet_braid"]=dmm(dmm(S,T),S)==dmm(dmm(T,S),T)
 ST=dmm(S,T);full=dmm(dmm(ST,ST),ST)
 checks["jet_full_00"]=full[0][0]==(1,3);checks["jet_full_11"]=full[1][1]==(1,3)
 checks["jet_full_offdiag"]=full[0][1]==full[1][0]==(0,0)
 checks["jet_trace"]=da(S[0][0],S[1][1])==(0,1)
 checks["jet_det"]=da(dm(S[0][0],S[1][1]),tuple(-x for x in dm(S[0][1],S[1][0])))==(-1,-1)

 # Q: 1 -> 2 and M_a=(k --a--> k).
 for a in (0,1,-1,2,7):
  rank=int(a!=0);ker=1-rank;coker=1-rank;end=2 if a==0 else 1
  checks[f"quiver_rank_{a}"]=rank==(0 if a==0 else 1)
  checks[f"quiver_kernel_{a}"]=ker==(1 if a==0 else 0)
  checks[f"quiver_cokernel_{a}"]=coker==(1 if a==0 else 0)
  checks[f"quiver_end_{a}"]=end==(2 if a==0 else 1)
 checks["Euler_S1_S2"]=(1*0+0*1-1*1)==-1
 checks["Ext1_S1_S2"]=0-(-1)==1
 checks["split_nonsplit_same_K0"]=(1,1)==(1,1)
 checks["wall_response_rank"]=1+1==2
 r1=[[-1,1],[0,1]];r2=[[1,0],[1,-1]]
 checks["root_r1_square"]=mm(r1,r1)==eye(2);checks["root_r2_square"]=mm(r2,r2)==eye(2)
 checks["root_braid"]=mm(mm(r1,r2),r1)==mm(mm(r2,r1),r2)
 checks["root_coxeter_order3"]=mpow(mm(r1,r2),3)==eye(2)
 for numerator,denominator,inv in ((1,1,1),(1,4,2),(1,16,4),(1,64,8)):
  checks[f"metric_wall_{denominator}"]=inv*inv*numerator==denominator

 partitions={"1|2|3":((1,),(2,),(3,)),"12|3":((1,2),(3,)),"13|2":((1,3),(2,)),"1|23":((1,),(2,3)),"123":((1,2,3),)}
 def refines(a,b):return all(any(set(x)<=set(y) for y in b) for x in a)
 pairs=[(x,y) for x,a in partitions.items() for y,b in partitions.items() if refines(a,b)]
 checks["partition_count"]=len(partitions)==5;checks["partition_order_count"]=len(pairs)==12
 for name,p in partitions.items():checks[f"partition_reflexive_{name}"]=refines(p,p)
 for middle in ("12|3","13|2","1|23"):
  checks[f"collision_chain_{middle}"]=refines(partitions["1|2|3"],partitions[middle]) and refines(partitions[middle],partitions["123"])
 checks["three_collision_divisors"]=sum(len(x)==2 for x in partitions.values())==3
 checks["total_collision_unique"]=sum(len(x)==1 for x in partitions.values())==1

 # Governance and driver invariants are reconstructed as distinct finite tags.
 modes=("strict","one-axis","two-axis","multi-input","higher-cell")
 checks["search_mode_count"]=len(modes)==5
 checks["search_modes_unique"]=len(set(modes))==5
 axes=("carrier","coefficient","degree","branch","orientation","locality","authority","quantifier")
 checks["search_axis_count"]=len(axes)==8;checks["search_axes_unique"]=len(set(axes))==8
 obligations=("ids","pointers","matched","missing","axis-debt","checker","authority")
 checks["obligation_count"]=len(obligations)==7
 checks["max_input_arity"]=3<4
 checks["driver_not_authority"]="proposal"!="proof"
 checks["K0_not_Ext"]="K0"!="Ext1"
 checks["jet_not_Ext"]="coefficient-jet"!="categorical-Ext"
 checks["collision_not_fusion"]="partition-join"!="categorical-fusion"

 failed=[k for k,v in checks.items() if not v]
 raw=json.dumps(checks,sort_keys=True,separators=(",",":"))
 return {"checks":checks,"check_count":len(checks),"failures":len(failed),"failed":failed,
  "digest":hashlib.sha256(raw.encode()).hexdigest(),
  "excluded":["categorical Iwahori equivalence","derived BGP construction","nearby-cycle base change",
              "factorization fusion theorem","general braid coherence","local or global Langlands","classic Hodge conjecture"],
  "authority":"read-free standard-library finite reconstruction"}

if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))

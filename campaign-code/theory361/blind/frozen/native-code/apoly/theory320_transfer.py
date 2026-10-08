"""Finite universal Koszul-sign certificate for a relative filtered homotopy."""
from fractions import Fraction as Q
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
NAMES=('w','e','delta','k','B0','B1','B2','Xi0','Xi1','t','dt')
DEG=(2,2,2,1,3,3,3,2,2,0,1); FIL=(1,1,1,1,2,2,2,2,2,0,0)
ZERO=(0,)*len(NAMES)
def clean(p):return {m:Q(c) for m,c in p.items() if c}
def add(*ps):
 out={}
 for p in ps:
  for m,c in p.items():out[m]=out.get(m,0)+c
 return clean(out)
def scale(p,c):return clean({m:c*v for m,v in p.items()})
def mul(p,q):
 out={}
 for a,c in p.items():
  for b,d in q.items():
   m=tuple(x+y for x,y in zip(a,b))
   if any(v>1 and DEG[i]%2 for i,v in enumerate(m)):continue
   sign=(-1)**sum(a[i]*b[j]*DEG[i]*DEG[j] for i in range(len(a)) for j in range(i))
   out[m]=out.get(m,0)+sign*c*d
 return clean(out)
def gen(i):return {tuple(int(j==i) for j in range(len(NAMES))):Q(1)}
w,e,delta,k,B0,B1,B2,Xi0,Xi1,t,dt=[gen(i) for i in range(len(NAMES))]
ONE={ZERO:Q(1)}
D=[{}, {}, {},delta,add(mul(e,e),scale(mul(w,e),-1)),mul(add(scale(e,2),scale(w,-1)),delta),mul(delta,delta),add(mul(add(w,scale(e,-2)),k),B1),add(scale(mul(delta,k),-2),scale(B2,2)),dt,{}]
def diff(p):
 out={}
 for mon,c in p.items():
  factors=[i for i,n in enumerate(mon) for _ in range(n)];prefix=ONE;degree=0
  for j,i in enumerate(factors):
   tail=ONE
   for h in factors[j+1:]:tail=mul(tail,gen(h))
   out=add(out,scale(mul(mul(prefix,D[i]),tail),c*(-1)**degree))
   prefix=mul(prefix,gen(i));degree+=DEG[i]
 return out
def certificate():
 assert all(not diff(d) for d in D)
 eta=add(e,mul(t,delta));beta=add(B0,mul(t,B1),mul(mul(t,t),B2));xi=add(Xi0,mul(t,Xi1))
 C=add(eta,scale(mul(k,dt),-1));b=add(beta,mul(xi,dt));target=add(mul(C,C),scale(mul(w,C),-1))
 assert not diff(C) and diff(b)==target
 assert all(sum(FIL[i]*n for i,n in enumerate(m))>=1 for m in C)
 assert all(sum(FIL[i]*n for i,n in enumerate(m))>=2 for m in b)
 def relative(p):return {m:c for m,c in p.items() if not any(m[i] for i in range(1,9))}
 assert not relative(C) and not relative(b)
 assert diff(eta) and diff(add(beta,scale(mul(xi,dt),-1)))!=target
 return {'d_square_generators':len(D),'C_closed':True,'b_relation_exact':True,'relative_restriction_fixed':True,
  'filtration_preserved':True,'omitted_dt_hostile_fails':True,'wrong_b_dt_sign_fails':True}
def fixture():return {'receiver':'relative-F-curvature-homotopy','coefficient':'C','variety':'P_CP2(O+O(1))',
 'relative_section':'quotient-O','metrics_trivial_near_D':True,'dt_filtration':0,'primitive_authority':'written-relative-existence-not-runtime-solver'}
def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact relative homotopy fields')
 for key,val in fixture().items():
  if type(p[key])is not type(val) or p[key]!=val:raise ValueError('fixed relative geometric premises required')
 return {'schema':'NativeRelativeFilteredHomotopy-v1','input':deepcopy(p),**certificate(),
  'base_cubic_relation_authority':'omega is pulled back from CP2; omega^3=0 by dimension, not this free-algebra checker',
  'actual_geometric_primitives_computed':False,'rational_W_F_DB_inverse':False,'automatic_promotions':0}
if __name__=='__main__':
 install('theory320-transfer.json',json_data({'schema':'Theory320Transfer-v1','case':receive_packet(fixture()),
  'proof':{'path':'theory320-transfer.md','sha256':file_sha(ROOT/'theory320-transfer.md')},'automatic_promotions':0}))
 print('PASS relative filtered universal cochain certificate')

"""Certified radical continuation on the actual C49 degree36 v-cover."""
from sage.all import *
import json,pathlib,time,itertools,hashlib
D=pathlib.Path(__file__).resolve().parent
C=ComplexIntervalField(192);R=C.real_field();A=QQbar
I=A.gen();base=A(4)+5*I;r=QQ(1)/256
roots=(polygen(QQ)**4+6*polygen(QQ)**2-3).roots(A,multiplicities=False)
bs=[A(0),I,-I,3*I,-3*I]+roots
bs=sorted(bs,key=lambda b:float((C(b-base)).argument().center()))
# Algebraic distance from each other branch point to each literal straight stem.
def dist2seg(z,a,b):
 v=b-a;u=((z-a)*v.conjugate()).real()/(v*v.conjugate()).real();u=max(A(0),min(A(1),u));q=z-a-u*v;return(q*q.conjugate()).real()
assert all(dist2seg(c,base,b)>4*r*r for b in bs for c in bs if b!=c)
assert all(abs(b-c)>4*r for b in bs for c in bs if b!=c)
def finite(z):return all(not t.is_NaN() and not t.is_infinity() for x in [z.real(),z.imag()] for t in [x.lower(),x.upper()])
def nozero(z):return finite(z) and not(0 in z.real() and 0 in z.imag())
def overlap(a,b):return a.real().overlaps(b.real()) and a.imag().overlaps(b.imag())
def roots_interval(z,n):
 assert nozero(z)
 for unit in [A(1),A(-1),I,-I]:
  rot=C(unit)
  if (rot*z).real().lower()>0:
   # rot is exact fourth root; take all nth roots of rot^-1 independently.
   a=((rot*z).log()/n).exp()
   poly=polygen(A)**n-1/unit
   out=[a*C(u) for u in poly.roots(multiplicities=False)]
   return sorted(out,key=lambda u:(float(u.real().center()),float(u.imag().center())))
 raise ArithmeticError('radicand interval too wide')
def f(v):return(v*v+1)*(v*v+9)
def rad(v,w):
 if not nozero(v):raise ArithmeticError('v contains zero or nonfinite')
 aa=(v*v+1)*w;qm=v**4+6*v*v-3
 minus=aa-8*v;plus=aa+8*v
 # Equivalent exact rationalizations avoid lost cancellation at t=0 or t=-1.
 if abs(minus).lower()>abs(plus).upper():
  t=minus/(16*v);u=qm*qm/(16*v*minus)
 elif abs(plus).lower()>abs(minus).upper():
  t=qm*qm/(16*v*plus);u=plus/(16*v)
 else:t=minus/(16*v);u=plus/(16*v)
 if not nozero(t):raise ArithmeticError('t contains zero or nonfinite')
 out=[u/v,1/t,aa/(8*v*t)]
 if not all(nozero(x) for x in out):raise ArithmeticError('radicand zero or nonfinite')
 return out
def rootstep(z0,f0,farc,f1,n):
 if not nozero(f0):raise ArithmeticError('zero initial radicand')
 rat=farc/f0
 if not finite(rat) or not rat.real().lower()>0:raise ArithmeticError('ratio not in right half-plane')
 zarc=z0*(rat.log()/n).exp()
 pred=z0*((f1/f0).log()/n).exp()
 candidates=roots_interval(f1,n)
 matches=[z for z in candidates if overlap(z,pred)]
 if len(matches)!=1:raise ArithmeticError('endpoint root not isolated')
 return matches[0],zarc
V=C(base);wroots=roots_interval(f(V),2)
refs=[]
for w in wroots:
 refs.append([w]+[roots_interval(z,n)[0] for z,n in zip(rad(V,w),[2,3,3])])
STEPS=[]
def advance(state,v0,va,v1):
 w,wa=rootstep(state[0],f(v0),f(va),f(v1),2)
 f0=rad(v0,state[0]);fa=rad(va,wa);f1=rad(v1,w)
 zs=[rootstep(z,a,b,c,n)[0] for z,a,b,c,n in zip(state[1:],f0,fa,f1,[2,3,3])]
 return[w]+zs
def run_piece(state,fun,a,b,depth=0):
 v0=fun(R(a));v1=fun(R(b));va=fun(R(a,b))
 try:
  out=advance(state,v0,va,v1);STEPS.append(depth);return out
 except ArithmeticError:
  assert depth<26,(a,b,depth)
  m=(a+b)/2;return run_piece(run_piece(state,fun,a,m,depth+1),fun,m,b,depth+1)
zeta=C(A.zeta(3));labels=list(itertools.product(range(2),range(2),range(3),range(3)))
def atlabel(l):
 w,h,s,p=refs[l[0]];return[w,(-1)**l[1]*h,zeta**l[2]*s,zeta**l[3]*p]
basepoints=[atlabel(l) for l in labels]
records=[]
for bi,b in enumerate(bs):
 u=(base-b)/abs(base-b);end=b+r*u
 line=lambda t:C(base)+(C(end)-C(base))*t
 circle=lambda t:C(b)+C(r*u)*(2*C.gen()*R.pi()*t).exp()
 transforms=[];count0=len(STEPS)
 for wi in range(2):
  state=run_piece(refs[wi],line,QQ(0),QQ(1))
  state=run_piece(state,circle,QQ(0),QQ(1))
  state=run_piece(state,line,QQ(1),QQ(0))
  matches=[j for j,x in enumerate(basepoints) if all(overlap(a,c) for a,c in zip(state,x))]
  assert len(matches)==1,matches
  transforms.append(labels[matches[0]])
 perm=[]
 for wi,h,s,p in labels:
  v,a,b0,c=transforms[wi];perm.append(labels.index((v,(a+h)%2,(b0+s)%3,(c+p)%3)))
 assert sorted(perm)==list(range(36))
 unseen=set(range(36));cycles=[]
 while unseen:
  c=[];j=min(unseen)
  while j not in c:c.append(j);unseen.remove(j);j=perm[j]
  assert j==c[0];cycles.append(c)
 records.append(dict(branch_index=bi,branch_algebraic=str(b),branch_box=str(C(b)),stem_endpoint_box=str(C(end)),permutation=perm,cycles=cycles,cycle_lengths=sorted(map(len,cycles)),reference_lifts=transforms,certified_segments=len(STEPS)-count0))
 print('branch',bi,str(C(b)),records[-1]['cycle_lengths'],'segments',len(STEPS)-count0,flush=True)
prod=list(range(36))
for row in records:prod=[row['permutation'][j] for j in prod]
rev=list(range(36))
for row in reversed(records):rev=[row['permutation'][j] for j in rev]
assert prod==list(range(36)) or rev==list(range(36)),(prod,rev)
seen={0}
while True:
 new=seen|{p['permutation'][j] for p in records for j in seen}
 if new==seen:break
 seen=new
assert len(seen)==36
ram=sum(36-len(p['cycles']) for p in records);assert ram==168
out=dict(schema='Theory424C49SphereMonodromy-v4',automatic_promotions=0,authority='Certified interval continuation and exact permutation checks; root review pending',precision_bits=192,degree=36,genus=49,ramification_defect=ram,base='4+5i',radius='1/256',branch_order='Counterclockwise arguments of b-base, all in lower-left half-plane',labels=[list(l) for l in labels],branch_records=records,ordered_product_identity=prod==list(range(36)),reverse_product_identity=rev==list(range(36)),connected_orbit=len(seen),total_certified_segments=len(STEPS),max_bisection_depth=max(STEPS),all_stems_clear_disks=True,infinity_unramified='Verified separately by actual valuation table; ordered monodromy product identity agrees',nonclaims=['No integral homology basis until actual ribbon-cell construction and intersection proof.','No original18/84/134 marking or full144 action comparison.'])
(D/'ns-sphere-monodromy-output-v4.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',ram,len(STEPS),flush=True)

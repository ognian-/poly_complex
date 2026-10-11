"""Independent exact free-associative reconstruction of root's Lie proposal."""
from pathlib import Path
from collections import defaultdict
import json,hashlib,itertools
O=Path(__file__).resolve().parent

def tidy(p): return {w:a for w,a in p.items()if a}
def add(p,q,factor=1):
 r=defaultdict(int,p)
 for w,a in q.items():r[w]+=factor*a
 return tidy(r)
def mul(p,q):
 r=defaultdict(int)
 for u,a in p.items():
  for v,b in q.items():r[u+v]+=a*b
 return tidy(r)
def bracket(p,q):return add(mul(p,q),mul(q,p),-1)
def var(x):return {(x,):1}
def subst(p,m):
 out={}
 for w,a in p.items():
  t={():a}
  for x in w:t=mul(t,m[x])
  out=add(out,t)
 return out

gens={0:['x','y'],1:['x','y','R','S'],2:['x','y','A','B','C','D','T']}
x,y=var('x'),var('y');c=bracket(x,y);r=bracket(x,c);s=bracket(y,c);Z=add(bracket(y,var('R')),bracket(x,var('S')),-1)
d={1:[{'x':x,'y':y,'R':r,'S':s},{'x':x,'y':y,'R':{},'S':{}}],2:[{'x':x,'y':y,'A':var('R'),'B':r,'C':var('S'),'D':s,'T':Z},{'x':x,'y':y,'A':var('R'),'B':var('R'),'C':var('S'),'D':var('S'),'T':{}},{'x':x,'y':y,'A':{},'B':var('R'),'C':{},'D':var('S'),'T':{}}]}
sig={0:[{'x':x,'y':y}],1:[{'x':x,'y':y,'R':var('A'),'S':var('C')},{'x':x,'y':y,'R':var('B'),'S':var('D')}]}
rows=[]
def check(label,p,q):
 assert p==q,(label,p,q)
 rows.append({'identity':label,'equal':True})
check('Jacobi d0 Z',subst(Z,d[1][0]),{})
check('d1 Z',subst(Z,d[1][1]),{})
for g in gens[2]:
 for i,j in itertools.combinations(range(3),2):
  check(f'd{i}d{j}=d{j-1}d{i} on {g}',subst(d[2][j][g],d[1][i]),subst(d[2][i][g],d[1][j-1]))
for n in [0,1]:
 for j in range(n+1):
  for i in range(n+2):
   for g in gens[n]:
    lhs=subst(sig[n][j][g],d[n+1][i])
    if i==j or i==j+1:rhs=var(g)
    elif i<j:rhs=subst(d[n][i][g],sig[n-1][j-1])
    else:rhs=subst(d[n][i-1][g],sig[n-1][j])
    check(f'd{i}s{j} n{n} on {g}',lhs,rhs)
for g in gens[0]:check('s0s0=s1s0 on '+g,subst(sig[0][0][g],sig[1][0]),subst(sig[0][0][g],sig[1][1]))
# Both augmentation faces agree after class-two quotient, on every generator.
for g in gens[1]:check('augmentation d0=d1 on '+g,{w:a for w,a in d[1][0][g].items()if len(w)<=2},{w:a for w,a in d[1][1][g].items()if len(w)<=2})
# Weight preservation makes each free homomorphism continuous for completion.
wts={0:{'x':1,'y':1},1:{'x':1,'y':1,'R':3,'S':3},2:{'x':1,'y':1,'A':3,'B':3,'C':3,'D':3,'T':4}}
weightchecks=0
for n,maps,target in [(1,d[1],0),(2,d[2],1),(0,sig[0],1),(1,sig[1],2)]:
 for m in maps:
  for g,p in m.items():
   assert all(sum(wts[target][t]for t in word)==wts[n][g]for word in p);weightchecks+=1
# Tensor cylinder: literal coproduct copies indexed by ALL monotone interval maps.
labels={n:[tuple([0]*k+[1]*(n+1-k))for k in range(n+2)]for n in range(3)}
def name(label,g):return ''.join(map(str,label))+':'+g
def rename(p,label):return {tuple(name(label,t)for t in w):a for w,a in p.items()}
cgens={n:[name(label,g)for label in labels[n]for g in gens[n]]for n in gens}
cd={n:[]for n in [1,2]};cs={n:[]for n in [0,1]}
for n in [1,2]:
 for i in range(n+1):cd[n].append({name(label,g):rename(d[n][i][g],label[:i]+label[i+1:])for label in labels[n]for g in gens[n]})
for n in [0,1]:
 for i in range(n+1):cs[n].append({name(label,g):rename(sig[n][i][g],label[:i]+(label[i],)+label[i:])for label in labels[n]for g in gens[n]})
cylinder_before=len(rows)
for g in cgens[2]:
 for i,j in itertools.combinations(range(3),2):check(f'cylinder d{i}d{j}=d{j-1}d{i} on {g}',subst(cd[2][j][g],cd[1][i]),subst(cd[2][i][g],cd[1][j-1]))
for n in [0,1]:
 for j in range(n+1):
  for i in range(n+2):
   for g in cgens[n]:
    lhs=subst(cs[n][j][g],cd[n+1][i]);rhs=var(g)if i in[j,j+1]else subst(cd[n][i if i<j else i-1][g],cs[n-1][j-1 if i<j else j])
    check(f'cylinder d{i}s{j} n{n} on {g}',lhs,rhs)
for g in cgens[0]:check('cylinder s0s0=s1s0 on '+g,subst(cs[0][0][g],cs[1][0]),subst(cs[0][0][g],cs[1][1]))
for endpoint in [0,1]:
 label=(endpoint,)*3;t=name(label,'T');check('endpoint T d0 '+str(endpoint),cd[2][0][t],rename(Z,(endpoint,)*2));check('endpoint T d1 '+str(endpoint),cd[2][1][t],{});check('endpoint T d2 '+str(endpoint),cd[2][2][t],{})
def enc(p):return [{'word':list(w),'coefficient':a}for w,a in sorted(p.items())]
result={'schema':'Theory378IndependentHeisenbergDegree012-v1','proposal_origin':'Root-authored hypothesis; reviewer independently reconstructed every homomorphism in free associative algebras over Q.','status':'PASS','automatic_promotions':0,'coefficient':'Q','completion':'Product of positive weight-homogeneous pieces; all images homogeneous of generator weight.','generators':gens,'faces':{n:[{g:enc(p)for g,p in m.items()}for m in maps]for n,maps in d.items()},'degeneracies':{n:[{g:enc(p)for g,p in m.items()}for m in maps]for n,maps in sig.items()},'Z':enc(Z),'base_identity_checks':cylinder_before,'cylinder_identity_checks':len(rows)-cylinder_before,'weight_homogeneity_checks':weightchecks,'cylinder_labels':labels,'identities':rows,'authority_boundary':['Actual2-truncated augmented simplicial complete free Lie object.','H0 is the rational Heisenberg Lie algebra via the closed ideal generated by [x,[x,y]],[y,[x,y]].','T is an explicit normalized degree2 element whose d0 is the named normalized degree1 cycle Z.','All horns/matching maps, all higher homology vanishing and a full prounipotent resolution are NOT certified.','Cylinder has constant endpoint copies and their explicit T lifts, not all endpoint matching lifts.','No integral/nativeX3/solid/metric/history realization.']}
(O/'receipt-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({k:result[k]for k in ['status','base_identity_checks','cylinder_identity_checks','weight_homogeneity_checks']}))

from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,time
D=Path(__file__).parent
old=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));G=sorted({r['left'] for r in old['actual_Q8_pair_words']});mul=old['quotient_multiplication'];e=next(g for g in G if all(mul[g][h]==h and mul[h][g]==h for h in G));N=[g for g in G if g!=e];B3=list(product(N,repeat=3));B4=list(product(N,repeat=4));idx={g:i for i,g in enumerate(B3)}
def faces(t):
 yield 1,t[1:]
 for j in range(len(t)-1):yield (-1)**(j+1),t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:]
 yield (-1)**len(t),t[:-1]
entries={}
for i,t in enumerate(B4):
 for c,z in faces(t):
  if e not in z:entries[i,idx[z]]=entries.get((i,idx[z]),0)+c
A=matrix(ZZ,len(B4),len(B3),entries,sparse=True)
print('matrix',A.dimensions(),flush=True)
# SNF supplies a primitive finite-order rational 3-cochain, whose differential is integral.
S,U,V=A.dense_matrix().smith_form();tors=[(i,abs(a)) for i,a in enumerate(S.diagonal()) if abs(a)>1];print('torsion',tors,flush=True);i,d=next((i,d)for i,d in tors if d==8);q=V.column(i)/S[i,i];c=A*q;assert all(x in ZZ for x in c);c=vector(ZZ,c)
def cv(t):return 0 if e in t else c[B4.index(t)]
# Avoid quadratic lookups for complete normalized cocycle check.
C=dict(zip(B4,c));bad=0
for t in product(N,repeat=5):
 r=sum(s*C.get(z,0)for s,z in faces(t));assert r==0
assert A*(8*q)==8*c and all(x in ZZ for x in 8*q)
# Restriction to all three actual order4 cyclic subgroups. Integral order via solving A_H x=c_H.
restrictions=[]
for g in G:
 H=[e,g,mul[g][g],mul[mul[g][g]][g]]
 if len(set(H))!=4 or sorted(H) in [r['elements']for r in restrictions]:continue
 HH=[h for h in H if h!=e];h3=list(product(HH,repeat=3));h4=list(product(HH,repeat=4));ix={t:i for i,t in enumerate(h3)};E={}
 for j,t in enumerate(h4):
  for s,z in faces(t):
   if e not in z:E[j,ix[z]]=E.get((j,ix[z]),0)+s
 AH=matrix(ZZ,len(h4),len(h3),E);SH,UH,VH=AH.smith_form();v=UH*vector(ZZ,[C[t]for t in h4]);order=lcm([ZZ(abs(SH[j,j]))//gcd(ZZ(abs(SH[j,j])),ZZ(v[j])) for j in range(SH.rank())]);assert order==4
 restrictions.append({'elements':sorted(H),'restriction_order':int(order)})
# Compare actual Bockstein cups in Z/8 using the exact transformed coordinate.
chars=json.load(open('campaign-code/theory410/integral-history/q8-cup-lifts-v1.json'))['degree2_rows'];betas=[]
for row in chars:
 ch=dict(zip(G,row['character']));betas.append(lambda g,h,ch=ch:(ch[g]+ch[h]-ch[mul[g][h]])//2)
cups=[]
for a,b in product(range(2),repeat=2):
 z=vector(ZZ,[betas[a](g,h)*betas[b](k,l)for g,h,k,l in B4]);zz=U*z;co=int(zz[i]%8);assert all(zz[j]==0 for j in range(A.rank(),len(B4)));cups.append({'characters':[a,b],'coefficient_mod8_of_u':co})
out={'schema':'Theory411ActualQ8PeriodicityCocycle-v1','actual_elements':G,'identity':e,'normalized_bar_degree4_sparse':[[*t,int(x)]for t,x in zip(B4,c)if x],'normalized_rational_degree3_primitive':[[*t,str(x)]for t,x in zip(B3,q)if x],'smith_nonunit_invariants':[[int(i),int(a)]for i,a in tors],'all_normalized_degree5_cocycle_checks':7**5,'eight_times_explicit_boundary':True,'order_exactly':8,'order8_separator_on_degree4_cochains':[[*B4[j],int(a%8)]for j,a in enumerate(U.row(i))if a%8],'separator_pairing_on_u':int(U.row(i)*c),'separator_d3_divisible_by8':all(a%8==0 for a in U.row(i)*A),'cyclic_order4_restrictions':restrictions,'actual_Bockstein_cups':cups,'orientation_guard':'The SNF chooses a primitive generator u up to a unit of Z/8; identifying it with a prior oriented periodic-resolution generator requires that comparison. This is an actual normalized integral table, not an asserted original quotient-row lift.','hostile':'The zero cocycle fails order8 and order4 restriction tests; changing one nonzero entry fails d(c)=0.','remaining':'Original filtered quotient-C2 lifts and kernel-valued doubles, periodic-to-original section/cell orientation, full120 and weight11 maps remain.','automatic_promotions':0}
# Hostile mutation is checked rather than merely named.
ct=dict(C);first=next(t for t in B4 if C[t]);ct[first]+=1;w=next((t for t in product(N,repeat=5)if sum(s*ct.get(z,0)for s,z in faces(t))),None);assert w;out['hostile_mutation_witness']=list(w)
(D/'q8-periodicity-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0));print('PASS order8 periodic cocycle and actual cup coefficients',cups,flush=True)

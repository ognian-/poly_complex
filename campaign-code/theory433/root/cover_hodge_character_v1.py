"""Actual inertia classes -> exact canonical representation, using CW Thm3.1."""
from sage.all import *
from pathlib import Path
import json
# Reuse only normal-form definitions, without replaying the exhaustive Nielsen search.
D=Path(__file__).resolve().parent
src=(D/'branch_nielsen_v1.py').read_text();exec(src[:src.index('assert len(G)==')])
K=CyclotomicField(12);ii=K.gen()**3;zz=K.gen()**4;I=identity_matrix(K,2)
gm=[matrix(K,[[ii,0],[0,-ii]]),matrix(K,[[0,1],[-1,0]])];gm.append(-gm[0]*gm[1]);H=(-I+sum(gm,zero_matrix(K,2)))/2
assert H**3==I and all(H*gm[j]*H.inverse()==gm[(j+1)%3]for j in range(3))
def qmtrx(q):return q[0]*(I if q[1]==-1 else gm[q[1]])
reps=[]
for b in range(3):
 for eps in (1,-1):
  for a in range(3):
   reps.append((f'linear-a{a}-b{b}-phi{eps}',1,lambda g,a=a,b=b,eps=eps:zz**(a*g[2]+b*g[3])*eps**g[4]))
   reps.append((f'spin-a{a}-b{b}-phi{eps}i',2,lambda g,a=a,b=b,eps=eps:zz**(a*g[2]+b*g[3])*(eps*ii)**g[4]*(qmtrx(g[:2])*H**g[2]).trace()))
  reps.append((f'tetra-b{b}-phi{eps}',3,lambda g,b=b,eps=eps:zz**(b*g[3])*eps**g[4]*(0 if g[2] else(3 if g[1]==-1 else -1))))
chars=[[K(c(g))for g in G]for _,_,c in reps]
assert len(reps)==42 and sum(d*d for _,d,_ in reps)==144
assert all(sum(x*y.conjugate()for x,y in zip(chars[i],chars[j]))/144==(i==j)for i in range(42)for j in range(42))
branches=(a0,b0,c0,d0);rows=[];cwchar=[K(0)]*144
for i,(name,dim,c)in enumerate(reps):
 spectra=[];cw=QQ(name=='linear-a0-b0-phi1')-dim
 for b in branches:
  m=order(b);z=K.gen()**(12//m)
  counts=[ZZ(sum(c(power(b,l))*z**(-k*l)for l in range(m))/m)for k in range(m)]
  assert min(counts)>=0 and sum(counts)==dim
  cw+=sum(QQ(m-k)/m*counts[k]for k in range(1,m));spectra.append(counts)
 assert cw in ZZ and cw>=0
 for j,x in enumerate(chars[i]):cwchar[j]+=cw*x
 rows.append(dict(id=name,dimension=dim,canonical_multiplicity=int(cw),inertia_spectra=[[int(n)for n in r]for r in spectra]))
assert cwchar[G.index(one)]==49
# Independent topological Euler character from inertia cosets.
topo=[];fixedcounts=[]
for g in G:
 fixed=[]
 for b in branches:
  C={power(b,k)for k in range(order(b))}
  fixed.append(sum(conj(inv[x],g)in C for x in G)//len(C))
 trace=2+(288 if g==one else 0)-sum(fixed);topo.append(trace);fixedcounts.append(fixed)
assert all(cwchar[j]+cwchar[j].conjugate()==topo[j]for j in range(144))
for i,row in enumerate(rows):
 row['H1_complex_multiplicity']=int(sum(K(t)*x.conjugate()for t,x in zip(topo,chars[i]))/144)
# All central and named quotient invariant dimensions; actual subgroup genera.
subgroups={'Q8':{(s,j,0,0,0)for s,j in Q},'eta':generate([eta]),'kappa':generate([kap]),'phi':generate([phi]),'central_z':generate([mul(eta,kap)]),'central_involution':generate([power(phi,2)])}
quot=[]
for name,sub in subgroups.items():
 invdim=sum(topo[G.index(g)]for g in sub)//len(sub);hol=sum(cwchar[G.index(g)]for g in sub)/len(sub)
 assert invdim==2*hol and hol in ZZ
 quot.append(dict(subgroup=name,order=len(sub),quotient_genus=int(hol),invariant_H1_dimension=invdim))
classes=[];unseen=set(G)
while unseen:
 g=min(unseen);C=cl(g);j=G.index(g);classes.append(dict(representative=g,order=order(g),size=len(C),canonical_trace=str(cwchar[j]),H1_trace=topo[j],branch_fixed_cosets=fixedcounts[j]));unseen-=C
out=dict(schema='Theory433ActualC49CanonicalRepresentation-v1',status='PASS-EXACT-CHARACTER-AND-TOPOLOGICAL-CROSSCHECK',group_order=144,genus=49,irreducibles=rows,character_classes=classes,quotients=quot,holomorphic_source='Candelori1712.02437 Theorem3.1 with n=0,gY=0; positive tangent inertia and pullback convention',original98_integral_matrices=False,actual_local_inertia_classes_require_written_proof=True,automatic_promotions=0)
(D/'cover-hodge-character-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(quotients=quot,nonzero=[r for r in rows if r['canonical_multiplicity']],status=out['status'])))

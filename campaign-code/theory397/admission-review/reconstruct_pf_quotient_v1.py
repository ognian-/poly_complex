"""Independent prime-five finite receiver reconstruction, without primary helpers."""
from pathlib import Path
import json,itertools
from hashlib import sha256
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory397';O=D/'admission-review'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def mul(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%5 for i in range(2)for j in range(2))
def inv(a):return (a[3],-a[1]%5,-a[2]%5,a[0])
def sub(a,b):return [[(x-y)%5 for x,y in zip(u,v)]for u,v in zip(a,b)]
def mm(a,b):return [[sum(x*y for x,y in zip(u,v))%5 for v in zip(*b)]for u in a]
def rank(a):
 a=[r[:] for r in a];i=0
 for j in range(len(a[0])):
  k=next((k for k in range(i,len(a))if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i];v=pow(a[i][j],-1,5);a[i]=[v*x%5 for x in a[i]]
  for k in range(len(a)):
   if k!=i:
    v=a[k][j];a[k]=[(x-v*y)%5 for x,y in zip(a[k],a[i])]
  i+=1
  if i==len(a):break
 return i
basis=[(1,0,0,4),(0,1,0,0),(0,0,1,0)]
def coord(x):assert(x[0]+x[3])%5==0;return [x[0],x[1],x[2]]
def adj(g):return [list(x) for x in zip(*(coord(mul(mul(g,b),inv(g)))for b in basis))]
group=[a for a in itertools.product(range(5),repeat=4)if(a[0]*a[3]-a[1]*a[2])%5==1];idx={g:i for i,g in enumerate(group)}
A=(1,2,0,1);B=(1,0,2,1);I=[[1,0,0],[0,1,0],[0,0,1]]
p=D/'root/faithful-af-action-v1.json';block=next(x for x in json.loads(p.read_bytes())['finite_receipts']if x['prime']==5)
for g,k in [(A,'leftA_permutation'),(B,'leftB_permutation')]:
 assert [idx[mul(g,h)]for h in group]+list(range(120,216))==block[k]
q=[list(x)+[0]*96 for x in zip(*(coord(mul(mul(g,basis[0]),inv(g)))for g in group))]
s=D/'continuity-review/sl2-pf-modular-quotient-v1.json';saved=json.loads(s.read_bytes());assert q==saved['quotient_matrix'];assert rank(q)==3
for g in group:
 perm=[idx[mul(g,h)]for h in group]+list(range(120,216))
 assert [[row[j]for j in perm]for row in q]==mm(adj(g),q)
n=sub(adj(A),I);ranks=[rank(n),rank(mm(n,n)),rank(mm(mm(n,n),n))];assert ranks==[2,1,0]
perm=block['leftA_permutation'];seen=set();cycles=[]
for i in range(216):
 if i in seen:continue
 j=i;c=[]
 while j not in seen:seen.add(j);c.append(j);j=perm[j]
 assert j==i;cycles.append(len(c))
assert cycles.count(5)==24 and cycles.count(1)==96
section=saved['positive_nonequivariant_section']['matrix'];assert mm(q,section)==I
# A section intertwiner would exhibit a J3 direct summand absent in 24 J5 + 96 J1.
out={'schema':'Theory397AdmissionIndependentPFQuotient-v1','status':'PASS','input_pins':[pin(p),pin(s)],'literal_permutations_checked':2,'all_group_equivariance_identities':120,'quotient_rank':3,'kernel_rank':213,'source_C5_Jordan_blocks':{'5':24,'1':96},'target_nilpotent_power_ranks':ranks,'target_C5_Jordan_blocks':{'3':1},'nonequivariant_section_checked':True,'no_equivariant_section_proof':'A direct summand adds its Jordan blocks to those of its complement. No J3 occurs in the source restriction to C5, so no equivariant section exists.','guards':['F5 coefficient reduction of an actual integral permutation lattice, not the ordered complex PF algebra.','Arithmetic dual/pullback marking remains to be compared explicitly.','No native admission, no global or whole-parent claim.'],'automatic_promotions':0}
f=O/'independent-pf-quotient-v1.json';b=(json.dumps(out,indent=2)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b);print(json.dumps(pin(f)))

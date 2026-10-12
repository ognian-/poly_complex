"""Literal normalized path-groupoid bar differential and cubical shuffle, with characters."""
from itertools import permutations,product,combinations
from collections import defaultdict
from pathlib import Path
import json,gzip,hashlib,time
P=Path(__file__).parent;t=time.time();chars=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1)]
def acc(d,k,v):
 d[k]+=v
 if d[k]==0:del d[k]
def endpoint(v,w):return tuple((a+b)%3 for a,b in zip(v,w))
def hol(v,w,c):return (-1)**sum((a+b)//3 for a,b,s in zip(v,w,c)if s==-1)
def barbd(b,c):
 v,ws=b;d=defaultdict(int);n=len(ws)
 if not n:return d
 acc(d,(endpoint(v,ws[0]),ws[1:]),hol(v,ws[0],c))
 for i in range(n-1):acc(d,(v,ws[:i]+(tuple(a+b for a,b in zip(ws[i],ws[i+1])),)+ws[i+2:]),(-1)**(i+1))
 acc(d,(v,ws[:-1]),(-1)**n);return d
def shuffle(cell):
 v,I=cell;d={}
 for q in permutations(I):
  sign=(-1)**sum(a>b for j,a in enumerate(q)for b in q[j+1:]);d[(v,tuple(tuple(int(i==j)for j in range(4))for i in q))]=sign
 return d
def cb(cell,c):
 v,I=cell;d=defaultdict(int)
 for j,a in enumerate(I):
  w=tuple(int(k==a)for k in range(4));J=I[:j]+I[j+1:];acc(d,(endpoint(v,w),J),(-1)**j*hol(v,w,c));acc(d,(v,J),-(-1)**j)
 return d
checks=0
for c in chars:
 for k in range(1,4):
  for v in product(range(3),repeat=4):
   for I in combinations(range(4),k):
    cell=(v,I);lhs=defaultdict(int);rhs=defaultdict(int)
    for b,z in shuffle(cell).items():
     for b1,z1 in barbd(b,c).items():acc(lhs,b1,z*z1)
    for cell1,z in cb(cell,c).items():
     for b,z1 in shuffle(cell1).items():acc(rhs,b,z*z1)
    assert lhs==rhs;checks+=1
# Apply the actual map to every saved signed geometric operand, not just one address.
d=json.load(gzip.open('campaign-code/theory388/geometry/bar-operand-probe-v1.json.gz'))
def lift(rows):
 out=defaultdict(int)
 for row in rows:
  ops=[list(shuffle((tuple(cell[0]),tuple(cell[1]))).items())for cell in row['cells']]
  for rr in product(*ops):
   coeff=row['coefficient'];key=[]
   for b,z in rr:key.append(b);coeff*=z
   acc(out,tuple(key),coeff)
 return out
def tensorbd(rows):
 out=defaultdict(int)
 for ts,z in rows.items():
  deg=0
  for i,b in enumerate(ts):
   for b1,z1 in barbd(b,chars[i]).items():acc(out,ts[:i]+(b1,)+ts[i+1:],z*z1*(-1)**deg)
   deg+=len(b[1])
 return out
F=lift(d['signed_geometric_F3']);Fd=lift(d['signed_geometric_F3d']);lower=lift(d['signed_geometric_lower_terms']);lhs=tensorbd(F)
for k,v in Fd.items():acc(lhs,k,-v)
assert lhs==lower
encode=lambda d:[{'bars':k,'coefficient':v}for k,v in sorted(d.items())]
pack={'F3':encode(F),'F3d':encode(Fd),'lower':encode(lower)}
b=json.dumps(pack,separators=(',',':')).encode();(P/'signed-bar-full-operands-v1.json.gz').write_bytes(gzip.compress(b,mtime=0))
addr=shuffle(((2,2,1,0),(0,1)));cube=shuffle(((2,2,1,0),(0,1,3)))
out={'schema':'Theory389SignedBarComparison-v1','automatic_promotions':0,'receiver':'3-subdivided original4torus3skeleton into normalized directed path-groupoid bar chains truncated through the required degree, with rank-one sign coefficients','differential':'chi(g1)[g2|g3]-[g1g2|g3]+[g1|g2g3]-[g1|g2] at length3; vertices and winding retained','characters':chars,'merged_character':[chars[0][i]*chars[1][i]*chars[2][i]for i in range(4)],'all_cube_chain_map_checks':checks,'address450_two_bar_terms':encode({(k,):v for k,v in addr.items()}),'address301_six_bar_terms':encode({(k,):v for k,v in cube.items()}),'actual_F3_term_count':len(F),'actual_F3d_term_count':len(Fd),'actual_lower_term_count':len(lower),'all_saved_operand_chain_identity':True,'coefficient_preserving':True,'ordinary_78_term_K3_comparison':{'integral_rankone_intertwiner_must_be_zero':True,'proof':'A local-system map scalar a must obey a=(-1)a around any axis with nontrivial output holonomy, so2a=0. OverZ,Q this forcesa=0. Mod2 removes the sign and the obstruction, not a faithful integral comparison.','nonzero_primitive_projection_from_signed_to_ordinary':False},'full_operand_uncompressed_sha256':hashlib.sha256(b).hexdigest(),'nonclaims':['This explicit cubical-to-bar chain comparison is not a chain equivalence to the entire classifying-space bar complex','No ordinary primitiveK3 becomes the signed coefficient construction','No original missing highercell realization follows from normalization'], 'seconds':time.time()-t}
(P/'signed-bar-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',checks,len(F),len(Fd),len(lower),time.time()-t)

import sys,itertools,json,gzip
from pathlib import Path
sys.path.insert(0,'apoly');import theory348_integral as C
P=Path(__file__).parent

def accum(d,k,v):
 d[k]=d.get(k,0)+v
 if not d[k]:del d[k]
def carry(ch,x):return (-1)**sum((x[i]//3) for i in range(4) if ch[i]==-1)
def pwr(k,a,m,ch):
 v,I=C.decode_cell(k,a);d={}
 for ts in itertools.product(range(m),repeat=k):
  x=[m*t for t in v]
  for i,t in zip(I,ts):x[i]+=t
  accum(d,(k,C.cell_address(tuple(t%3 for t in x),I)),carry(ch,x))
 return d
def bd(k,a,ch):
 if k==0:return{}
 v,I=C.decode_cell(k,a);d={}
 for r,i in enumerate(I):
  w=list(v);w[i]+=1;J=tuple(j for j in I if j!=i)
  accum(d,(k-1,C.cell_address(tuple(x%3 for x in w),J)),(-1)**r*carry(ch,w));accum(d,(k-1,C.cell_address(v,J)),-(-1)**r)
 return d
def diag(k,a,ch,psi):
 v,I=C.decode_cell(k,a);d={}
 for n in range(k+1):
  for L in itertools.combinations(I,n):
   R=tuple(i for i in I if i not in L);w=[v[i]+int(i in L) for i in range(4)]
   accum(d,((n,C.cell_address(v,L)),(k-n,C.cell_address(tuple(x%3 for x in w),R))),(-1)**sum(i>j for i in L for j in R)*carry(psi,w))
 return d
def tbd(T,chars):
 out={}
 for cells,v in T.items():
  sign=1
  for i,(k,a) in enumerate(cells):
   for ca,w in bd(k,a,chars[i]).items():accum(out,cells[:i]+(ca,)+cells[i+1:],v*sign*w)
   sign*=(-1)**k
 return out
def path(a,m):
 v,(axis,)=C.decode_cell(1,a);out=[]
 for r in range(m):
  x=[m*t for t in v];x[axis]+=r;out.append((x,(1,C.cell_address(tuple(t%3 for t in x),(axis,)))))
 return out
def prism(a,m,chars):
 paths=path(a,m);out={}
 for inds in itertools.combinations(range(m),len(chars)):
  cells=tuple(paths[i][1] for i in inds);coeff=1
  for ch,i in zip(chars,inds):coeff*=carry(ch,paths[i][0])
  accum(out,cells,coeff)
 return out
unit=(1,1,1,1);cases=[]
for chi,psi in [((-1,1,1,1),(-1,1,1,1)),((-1,-1,1,1),(1,-1,1,1)),(unit,unit)]:
 prod=tuple(a*b for a,b in zip(chi,psi))
 for m in (2,3,4,5):
  residual=0
  for a in range(324):
   rhs={}
   for (k,b),v in pwr(1,a,m,prod).items():
    for key,w in diag(k,b,chi,psi).items():accum(rhs,key,v*w)
   for (c,d),v in diag(1,a,tuple(x**m for x in chi),tuple(x**m for x in psi)).items():
    for cc,w in pwr(*c,m,chi).items():
     for dd,z in pwr(*d,m,psi).items():accum(rhs,(cc,dd),-v*w*z)
   assert tbd(prism(a,m,[chi,psi]),[chi,psi])==rhs
  cases.append(dict(chi=chi,psi=psi,power=m,edges=324,chain_prism_exact=True))
# Ordinary third ordered subdivision, actual coherence including all endpoint pieces.
tr=[]
for m in (2,3,4,5):
 counts=[]
 for a in range(324):
  S=prism(a,m,[unit,unit]);terms=[{},{},{},{}]
  for (c,d),v in S.items():
   for (c1,c2),w in diag(*c,unit,unit).items():accum(terms[0],(c1,c2,d),v*w)
   for (d1,d2),w in diag(*d,unit,unit).items():accum(terms[1],(c,d1,d2),v*w)
  for (c,d),v in diag(1,a,unit,unit).items():
   if c[0]==1:
    for cc,w in prism(c[1],m,[unit,unit]).items():
     for dd,z in pwr(*d,m,unit).items():accum(terms[2],cc+(dd,),v*w*z)
   if d[0]==1:
    for cc,w in pwr(*c,m,unit).items():
     for dd,z in prism(d[1],m,[unit,unit]).items():accum(terms[3],(cc,)+dd,v*w*z)
  lhs=tbd(prism(a,m,[unit]*3),[unit]*3)
  valid=[]
  for signs in itertools.product((-1,1),repeat=4):
   rhs={}
   for term,sg in zip(terms,signs):
    for key,val in term.items():accum(rhs,key,sg*val)
   if rhs==lhs:valid.append(signs)
  assert valid
  counts.append(valid)
 common=set(map(tuple,counts[0]))
 for x in counts[1:]:common&=set(map(tuple,x))
 assert common
 tr.append(dict(power=m,edges=324,common_coherence_signs=sorted(common),ordered_terms_per_unwrapped_edge=m*(m-1)*(m-2)//6))
(P/'signed-prism-result-v1.json').write_text(json.dumps(dict(signed_bilinear=cases,ordinary_trilinear=tr,equation_bilinear='dS=Delta F-(Fchi tensorFpsi)Delta_merged_pulled_characters',full_bar_H3_constructed=False,compact_signed_H3_torsion_retained=True,automatic_promotions=0),indent=2));print('PASS',len(cases),tr)

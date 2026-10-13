"""Exact signed bar recursion on two actual adjacent concurrent squares."""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json,sys,hashlib,gzip,re
R=Path(__file__).resolve().parents[3]
FIXTURE='campaign-code/theory392/integral-history/native-three-connector-v1.json.gz'
FIXTURE_SHA='984613c8a8de4b61045332553612e5326db65e41157b1ee3803eccf8dc32d438'

def need(x,s):
 if not x:raise ValueError(s)
def sg(k):return -1 if k%2 else 1
def ratio(x):
 need(type(x)is str and len(x)<=40 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x),'bounded exact rational string required')
 return Q(x)

def interval_cup(a,i,b,j):
 if a+b>1:return None
 if a==b==0:return (0,i)if i==j else None
 if a==0:return (1,j)if i==j else None
 return (1,i)if j==i+1 else None

class Rectangle:
 def __init__(self,weights):
  self.w=weights;self.basis={k:[]for k in range(3)}
  for a,b in product(range(2),repeat=2):
   for i,j in product(range(3-a),range(2-b)):self.basis[a+b].append((a,i,b,j))
  self.forms=[];self.lookup={}
 def form(self,k,values):
  values=tuple(Q(x)for x in values);need(len(values)==len(self.basis.get(k,[])),'form degree/shape mismatch')
  key=k,values
  if key not in self.lookup:self.lookup[key]=len(self.forms);self.forms.append(key)
  return self.lookup[key]
 def zero(self,k):return self.form(k,[0]*len(self.basis.get(k,[])))
 def deg(self,a):return self.forms[a][0]
 def combine(self,k,terms):
  out=[Q(0)]*len(self.basis.get(k,[]))
  for a,c in terms:
   need(self.deg(a)==k,'homogeneous degree mismatch')
   for j,x in enumerate(self.forms[a][1]):out[j]+=c*x
  return self.form(k,out)
 @lru_cache(None)
 def d(self,a):
  k,values=self.forms[a];out={v:Q(0)for v in self.basis.get(k+1,[])}
  for (xd,i,yd,j),v in zip(self.basis.get(k,[]),values):
   if not v:continue
   if xd==0:
    if i<2:out[1,i,yd,j]-=v
    if i>0:out[1,i-1,yd,j]+=v
   if yd==0:
    if j<1:out[xd,i,1,j]-=sg(xd)*v
    if j>0:out[xd,i,1,j-1]+=sg(xd)*v
  return self.form(k+1,[out[b]for b in self.basis.get(k+1,[])])
 @lru_cache(None)
 def cup(self,a,b):
  k,x=self.forms[a];l,y=self.forms[b];out={v:Q(0)for v in self.basis.get(k+l,[])}
  for (xd,i,yd,j),v in zip(self.basis.get(k,[]),x):
   if not v:continue
   for (xe,u,ye,t),w in zip(self.basis.get(l,[]),y):
    if not w:continue
    px=interval_cup(xd,i,xe,u);py=interval_cup(yd,j,ye,t)
    if px is not None and py is not None:out[px[0],px[1],py[0],py[1]]+=sg(yd*xe)*v*w
  return self.form(k+l,[out[b]for b in self.basis.get(k+l,[])])
 @lru_cache(None)
 def P(self,a):
  k,x=self.forms[a];coeff={}
  for (xd,i,yd,j),v in zip(self.basis.get(k,[]),x):
   if xd==0:coeff[yd,j]=coeff.get((yd,j),Q(0))+self.w[i]*v
  return self.form(k,[coeff.get((yd,j),Q(0))if xd==0 else Q(0)for xd,i,yd,j in self.basis.get(k,[])])
 @lru_cache(None)
 def h(self,a):
  k,x=self.forms[a];xdict=dict(zip(self.basis.get(k,[]),x));out={}
  for yd in range(2):
   if yd!=k-1:continue
   for j in range(2-yd):
    vals=[Q(0),xdict.get((1,0,yd,j),Q(0)),xdict.get((1,0,yd,j),Q(0))+xdict.get((1,1,yd,j),Q(0))]
    c=sum(w*v for w,v in zip(self.w,vals))
    for i,v in enumerate(vals):out[0,i,yd,j]=v-c
  return self.form(k-1,[out.get(b,Q(0))for b in self.basis.get(k-1,[])])
 @lru_cache(None)
 def obstruction(self,aa):
  n=len(aa);k=sum(self.deg(a)for a in aa)-n+2;terms=[]
  for i in range(n-1):
   eps=sg(sum(self.deg(a)-1 for a in aa[:i])+self.deg(aa[i]))
   terms.append((self.F(aa[:i]+(self.cup(aa[i],aa[i+1]),)+aa[i+2:]),eps))
  for r in range(1,n):
   left,right=self.F(aa[:r]),self.F(aa[r:]);terms.append((self.cup(left,right),-sg(self.deg(left))))
  return self.combine(k,terms)
 @lru_cache(None)
 def F(self,aa):
  if len(aa)==1:return self.P(aa[0])
  k=sum(self.deg(a)for a in aa)-len(aa)+1;terms=[]
  for i in range(len(aa)):
   eps=sg(sum(self.deg(a)-1 for a in aa[:i]))
   terms.append((self.obstruction(tuple(self.P(a)for a in aa[:i])+(self.h(aa[i]),)+aa[i+1:]),eps))
  return self.combine(k,terms)
 def equation(self,aa):
  k=sum(self.deg(a)for a in aa)-len(aa)+2
  terms=[(self.d(self.F(aa)),-1)]
  for i in range(len(aa)):
   terms.append((self.F(aa[:i]+(self.d(aa[i]),)+aa[i+1:]),sg(sum(self.deg(a)-1 for a in aa[:i]))))
  lhs=self.combine(k,terms);rhs=self.obstruction(aa)
  return lhs==rhs,lhs,rhs
 def basis_form(self,k,i):return self.form(k,[int(j==i)for j in range(len(self.basis[k]))])
 def encoded(self,a):
  k,v=self.forms[a];return dict(degree=k,values=[str(x)for x in v])

def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','weights','word','state','sign_convention'},'exact input fields required')
 need(z['schema']=='Theory396ConcurrentBarRequest-v1' and z['receiver']=='actual-recorder-two-adjacent-squares-2-by-1','named actual concurrent receiver required')
 need(z['state']=='declared-faithful-first-path-state' and z['sign_convention']=='suspension-degree-minus-one','declared state and suspended Koszul convention required')
 ww=z['weights'];need(type(ww)is list and len(ww)==3,'three exact weights required');w=[ratio(x)for x in ww];need(min(w)>0 and sum(w)==1,'strictly positive normalized weights required')
 word=z['word'];need(type(word)is list and 2<=len(word)<=4,'word length2..4 required')
 A=Rectangle(w);aa=[]
 for t in word:
  need(type(t)is dict and set(t)=={'degree','basis_index'},'exact basis selector required')
  k,i=t['degree'],t['basis_index'];need(type(k)is int and k in A.basis and type(i)is int and 0<=i<len(A.basis[k]),'basis selector out of range');aa.append(A.basis_form(k,i))
 aa=tuple(aa);ok,lhs,rhs=A.equation(aa);need(ok,'signed bar morphism equation failure')
 raw=(R/FIXTURE).read_bytes();need(hashlib.sha256(raw).hexdigest()==FIXTURE_SHA,'actual recorder fixture digest mismatch');p=json.loads(gzip.decompress(raw))['full_first_macro_paths'];need([len(x)-1 for x in p]==[788,500],'original recorder paths required')
 states=[dict(address=[i,j],complete_state_pair=[p[0][i],p[1][j]])for i in range(3)for j in range(2)]
 return dict(schema='Theory396ConcurrentBarWitness-v2',automatic_promotions=0,native_composable=False,arity=len(aa),weights=list(map(str,w)),basis_by_degree={str(k):[list(b)for b in v]for k,v in A.basis.items()},word=word,F_n=A.encoded(A.F(aa)),suspended_Hom_differential_F_n=A.encoded(lhs),d_F_n=A.encoded(A.d(A.F(aa))),obstruction=A.encoded(rhs),equation_exact=True,actual_states=states,fixture=dict(path=FIXTURE,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),guards=['The original two concurrent product faces are used; this does not supply a primitive physical single-recorder2cell.','The positive three-vertex weights are retained choices. PF/physical state equality is not supplied.','The separate written induction supplies all finite arities on the conilpotent direct sum; this service evaluates only the declared arity2..4.','No analytic infinite-bar convergence, Floer descent or native atlas composition is claimed.'])

def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'duplicate JSON key');d[k]=v
 return d

def main():
 try:
  raw=sys.stdin.read(65537);need(len(raw)<=65536,'input exceeds65536characters')
  print(json.dumps(execute(json.loads(raw,object_pairs_hook=unique)),sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError)as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())

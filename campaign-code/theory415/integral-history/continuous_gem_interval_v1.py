"""Retained rational observations of the alpha=1 continuous common GEM source.
No finite prefix is asserted to be random. Enclosures are exact Fractions.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json,sys
sys.set_int_max_str_digits(0)

def log_interval(x,M):
 if x<=0:raise ValueError('strict positive log argument')
 k=0;y=x
 while y<1:y*=2;k-=1
 while y>=2:y/=2;k+=1
 def atanh_series(z):
  s=sum((2*z**(2*j+1)/Q(2*j+1)for j in range(M)),Q(0));e=2*z**(2*M+1)/(Q(2*M+1)*(1-z*z));return s,s+e
 a,b=atanh_series((y-1)/(y+1));c,d=atanh_series(Q(1,3))
 return (a+k*c,b+k*d)if k>=0 else(a+k*d,b+k*c)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
 assert min(a+b)>=0
 return a[0]*b[0],a[1]*b[1]
def neglog(a,M):
 lo=log_interval(a[0],M)[0];hi=log_interval(a[1],M)[1];return -hi,-lo
def execute(z):
 if type(z)is not dict or set(z)!={'schema','uniform_bit_prefixes','precision_bits'}or z['schema']!='Theory415ContinuousGEMIntervalRequest-v1':raise ValueError('exact request schema')
 bits=z['uniform_bit_prefixes'];p=z['precision_bits']
 if type(bits)is not list or len(bits)<3 or len(bits)>9 or len(bits)%2!=1:raise ValueError('1+2n prefixes,1<=n<=4')
 if any(type(b)is not str or not 1<=len(b)<=64 or any(c not in '01'for c in b)for b in bits):raise ValueError('nonempty binary prefixes <=64')
 if type(p)is not int or not 1<=p<=16:raise ValueError('precision bits1..16')
 n=(len(bits)-1)//2;history=[];last=None
 for m in range(4,min(map(len,bits))+1,4):
  U=[(Q(int(b[:m],2),2**m),Q(int(b[:m],2)+1,2**m))for b in bits]
  if any(a==0 or b==1 for a,b in U):history.append({'bits_per_source':m,'status':'BOUNDARY_PREFIX'});continue
  M=m//2+8;G=neglog((1-U[0][1],1-U[0][0]),M);tail=(Q(1),Q(1));S=(Q(0),Q(0))
  for j in range(n):
   V=U[1+2*j];W=U[2+2*j];X=neglog(W,M)
   if X[0]<=0:raise AssertionError('log positive interval')
   Y=(Q(3,4)/X[1]**2,Q(3,4)/X[0]**2);P=mul(tail,V);S=plus(S,mul(P,Y));tail=mul(tail,(1-V[1],1-V[0]))
  Z=mul(G,S)
  if last is not None:Z=max(last[0],Z[0]),min(last[1],Z[1]);assert Z[0]<=Z[1]
  last=Z;history.append({'bits_per_source':m,'log_series_terms':M,'interval':list(map(str,Z)),'width':str(Z[1]-Z[0])})
  if Z[1]-Z[0]<=Q(1,2**p):return {'schema':'Theory415ContinuousGEMIntervalResponse-v1','status':'PASS','alpha':'1','finite_truncation_n':n,'interval':list(map(str,Z)),'width':str(Z[1]-Z[0]),'precision_bits':p,'consumed_bits_per_source':m,'unused_prefixes':[b[m:]for b in bits],'refinement_history':history,'infinite_source_randomness_certified':False,'infinite_tail_included':False,'automatic_promotions':0}
 return {'schema':'Theory415ContinuousGEMIntervalResponse-v1','status':'NEEDS_MORE_BITS','alpha':'1','finite_truncation_n':n,'last_interval':None if last is None else list(map(str,last)),'refinement_history':history,'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  def obj(items):
   z={}
   for k,v in items:
    if k in z:raise ValueError('duplicate key')
    z[k]=v
   return z
  raw=Path(args.input).read_bytes()
  if len(raw)>8192:raise ValueError('input byte budget')
  out=execute(json.loads(raw,object_pairs_hook=obj));print(json.dumps(out));return 0 if out['status']=='PASS'else 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())

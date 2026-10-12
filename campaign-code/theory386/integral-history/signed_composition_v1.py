"""Full wrapped-power composition on actual subdivided sign-local X3."""
from itertools import product
from pathlib import Path
import sys,json,gzip
from sage.all import matrix,ZZ
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
def dat(k):return C.COMPLETED if k==4 else C.RETAINED
def cells(k):return 81*len(C.AXIS_SETS[k])
def bdy(k,ch):
 M=matrix(ZZ,cells(k-1),cells(k),sparse=True)
 for a in range(cells(k)):
  v,I=C.decode_cell(k,a,dat(k))
  for pos,i in enumerate(I):
   J=tuple(j for j in I if j!=i);w=list(v);w[i]=(w[i]+1)%3
   M[C.cell_address(tuple(w),J,dat(k-1)),a]+=(-1)**pos*(ch[i]if v[i]==2 else 1);M[C.cell_address(v,J,dat(k-1)),a]-=(-1)**pos
 return M
def pwr(k,m,ch):
 M=matrix(ZZ,cells(k),cells(k),sparse=True)
 for a in range(cells(k)):
  v,I=C.decode_cell(k,a,dat(k))
  for steps in product(range(m),repeat=k):
   w=[m*x for x in v]
   for i,s in zip(I,steps):w[i]+=s
   coeff=1
   for i in range(4):coeff*=ch[i]**(w[i]//3)
   M[C.cell_address(tuple(t%3 for t in w),I,dat(k)),a]+=coeff
 return M
def enc(M):return dict(shape=list(M.dimensions()),entries=[[int(i),int(j),int(v)]for(i,j),v in sorted(M.dict().items())])
def execute(z):
 if type(z)is not dict or set(z)!={'schema','m','n','character'}or z['schema']!='SignedCompositionInput-v1':raise ValueError('Exact SignedCompositionInput-v1')
 m,n,ch=z['m'],z['n'],z['character']
 if any(type(x)is not int or not 1<=x<=3 for x in(m,n))or type(ch)is not list or len(ch)!=4 or any(type(v)is not int or v not in(-1,1)for v in ch):raise ValueError('m,n literal1..3 andfour signs')
 mid=[c**m for c in ch];src=[c**(m*n)for c in ch];a=[pwr(k,m,ch)for k in range(5)];b=[pwr(k,n,mid)for k in range(5)];c=[pwr(k,m*n,ch)for k in range(5)]
 for k in range(5):assert a[k]*b[k]==c[k]
 for k in range(1,5):assert bdy(k,ch)*c[k]==c[k-1]*bdy(k,src)
 # Expanded Fox row of [g0^m,g1^n] retains attaching and character.
 S=lambda q,h:sum(h**r for r in range(q))
 fox=[(1-ch[1]**n)*S(m,ch[0]),(ch[0]**m-1)*S(n,ch[1]),0,0]
 geometric=[S(m*n,h)for h in ch];assert all(S(m,h)*S(n,h**m)==S(m*n,h)for h in ch)
 return dict(schema='SignedCompositionResult-v1',status='checked',parameters=[m,n],source_character=src,intermediate_character=mid,target_character=ch,all5_composition_squares=True,all4_boundary_squares=True,all81_puncture_addresses_retained=True,relative_map=enc(c[4]),degree3_map=enc(c[3]),Fox_changed_commutator=fox,same_incidence_trivial_word_Fox=[0,0,0,0],one_cell_series=geometric,compact_quotient_map_for_single_sign=('Z/2 identity'if m*n%2 else'Z^4 toZ/2 zero')if ch==[-1,1,1,1]else'computeunderdeclaredcharacter',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 import argparse,signal
 p=argparse.ArgumentParser();p.add_argument('--input');args=p.parse_args();signal.signal(signal.SIGALRM,lambda *a:(_ for _ in()).throw(TimeoutError('180secondbound')));signal.alarm(180)
 try:
  if args.input:
   p=Path(args.input)
   if p.stat().st_size>5000:raise ValueError('5000bytebound')
   print(json.dumps(execute(json.loads(p.read_text()))));sys.exit(0)
  out=[execute(dict(schema='SignedCompositionInput-v1',m=m,n=n,character=[-1,1,1,1]))for m,n in[(2,3),(3,3)]];(D/'signed-composition-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('both composition checks passed')
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));sys.exit(2)

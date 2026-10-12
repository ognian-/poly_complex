"""Actual 3-subdivision T4 skeleton with rank-one sign coefficients."""
from pathlib import Path
from itertools import product
import json,sys,argparse
from sage.all import matrix,ZZ,QQ
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent

def execute(z):
 if type(z)is not dict or set(z)!={'schema','power','character'}or z['schema']!='X3LocalInput-v1':raise ValueError('Exact X3LocalInput-v1 object')
 m,chi=z['power'],z['character']
 if type(m)is not int or not 1<=m<=4 or type(chi)is not list or len(chi)!=4 or any(type(v)is not int or v not in(-1,1)for v in chi):raise ValueError('power1..4 and four literal signs')
 src=[v**m for v in chi]
 def dat(k):return C.COMPLETED if k==4 else C.RETAINED
 def cells(k):return 81*len(C.AXIS_SETS[k])
 def bdy(k,ch):
  M=matrix(ZZ,cells(k-1),cells(k),sparse=True)
  for a in range(cells(k)):
   v,I=C.decode_cell(k,a,dat(k))
   for pos,i in enumerate(I):
    J=tuple(j for j in I if j!=i);w=list(v);w[i]=(w[i]+1)%3
    M[C.cell_address(tuple(w),J,dat(k-1)),a]+=(-1)**pos*(ch[i]if v[i]==2 else 1)
    M[C.cell_address(v,J,dat(k-1)),a]-=(-1)**pos
  return M
 def pwr(k):
  M=matrix(ZZ,cells(k),cells(k),sparse=True)
  for a in range(cells(k)):
   v,I=C.decode_cell(k,a,dat(k))
   for steps in product(range(m),repeat=k):
    w=[m*x for x in v]
    for i,s in zip(I,steps):w[i]+=s
    coeff=1
    for i in range(4):coeff*=chi[i]**(w[i]//3)
    M[C.cell_address(tuple(t%3 for t in w),I,dat(k)),a]+=coeff
  return M
 dt=[None]+[bdy(k,chi)for k in range(1,5)];ds=[None]+[bdy(k,src)for k in range(1,5)];fs=[pwr(k)for k in range(5)]
 squares=[]
 for k in range(1,5):assert dt[k]*fs[k]==fs[k-1]*ds[k];squares.append(k)
 for k in range(2,5):assert dt[k-1]*dt[k]==0
 rk=[int(dt[k].rank())for k in range(1,5)]
 K=dt[3].right_kernel_matrix().transpose();X=K.solve_right(dt[4]);assert all(v in ZZ for v in X.list());sm=[abs(int(v))for v in matrix(ZZ,X).smith_form()[0].diagonal()if v]
 # Actual coordinate square wrapping axes0,1 at (2,2,0,0) has Laurent boundary.
 # Fox derivatives [g0,g1] are 1-g1 and g0-1 after abelianization.
 fox=[1-chi[1],chi[0]-1,0,0]
 # geometric-series correction on universal one-cell model
 series=[sum(chi[i]**j for j in range(m))for i in range(4)]
 assert all((chi[i]-1)*series[i]==src[i]-1 for i in range(4))
 return dict(schema='X3LocalResult-v1',status='checked',character=chi,pulledback_character=src,power=m,boundary_ranks=rk,X3_H3_rank=324-rk[2],relative_four_cells=81,relative_boundary_smith=sm,compact_H3_torsion=[v for v in sm if v!=1],ordinary_sequence_preserved=all(v==1 for v in chi),all_chain_squares=squares,Fox_commutator_abelianized=fox,same_incidence_trivial_word_Fox=[0,0,0,0],power_geometric_series=series,first_chain_variance_identity='(chi_i-1) S_m(chi_i)=chi_i^m-1',coefficient_local_contraction='After inverting chi_0-1, h=(chi_0-1)^-1 e0 wedge is contraction of one-cell Koszul model; over Z for sign character the unavailable coefficient is-1/2.',relative_power_matrix=[list(r)for r in fs[4].rows()],automatic_promotions=0,native_composable=False)
def main():
 import signal
 signal.signal(signal.SIGALRM,lambda *args:(_ for _ in()).throw(TimeoutError("120second public bound")));signal.alarm(120)
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000byte input bound')
  out=execute(json.loads(f.read_text()))
 except TimeoutError as e:print(json.dumps(dict(status="bounded-resource-stop",reason=str(e))));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,default=int));return 0
if __name__=='__main__':sys.exit(main())

"""Seven-coset Q2 chain transport and genuinely integral induced coefficient cocycle."""
from pathlib import Path
from collections import deque
from itertools import product
import json,argparse,sys
from sage.all import matrix,vector,ZZ,QQ,identity_matrix
I=identity_matrix(ZZ,3);g=matrix(QQ,[[2,0,0],[0,1,0],[0,0,1]]);gi=g.inverse()
def key(A):return tuple(int(x)%2 for x in A.row(0))
def reps():
 rs={key(I):I};q=deque([I]);gen=[]
 for i,j in product(range(3),repeat=2):
  if i!=j:E=matrix(ZZ,I);E[i,j]=1;gen.append(E)
 while q:
  A=q.popleft()
  for E in gen:
   B=A*E;k=key(B)
   if k not in rs:rs[k]=B;q.append(B)
 assert len(rs)==7;return dict(sorted(rs.items()))
RS=reps();KS=list(RS)
def readmatrix(x):
 if type(x)is not list or len(x)!=3 or any(type(r)is not list or len(r)!=3 for r in x)or any(type(t)is not int or abs(t)>20 for r in x for t in r):raise ValueError('Literal3x3 integers bounded20')
 A=matrix(ZZ,x)
 if A.det()!=1:raise ValueError('SL3 determinant1 required')
 return A
def cocycle(A):
 out=[]
 for k,R in RS.items():
  j=key(R*A);h=R*A*RS[j].inverse();ph=gi*h*g
  assert all(x in ZZ for x in ph.list())and h[0,1]%2==0 and h[0,2]%2==0
  out.append((KS.index(j),matrix(ZZ,h),matrix(ZZ,ph)))
 return out
def boundary(simplex):return [(simplex[:i]+simplex[i+1:],(-1)**i)for i in range(len(simplex))]
def original_sign(ph):
 assert ph[1,0]%2==ph[2,0]%2==0
 V=[(1,0),(0,1),(1,1)];P=[V.index(tuple(int(x)%2 for x in ph[1:3,1:3]*vector(v)))for v in V]
 return (-1)**sum(P[i]>P[j]for i in range(3)for j in range(i+1,3))
def signed_matrix(c):
 M=matrix(ZZ,7,7)
 for i,(j,h,ph)in enumerate(c):M[i,j]=original_sign(ph)
 return M
def execute(d):
 if type(d)is not dict or set(d)!={'schema','gamma','delta','dimension'}or d['schema']!='BuildingChainsInput-v1':raise ValueError('Exact schema required')
 A,B=readmatrix(d['gamma']),readmatrix(d['delta']);dim=d['dimension']
 if type(dim)is not int or dim not in(0,1,2):raise ValueError('Building simplex dimension0..2')
 ca,cb,cab=cocycle(A),cocycle(B),cocycle(A*B)
 for i,(j,h,ph)in enumerate(ca):
  k,l,pl=cb[j];assert cab[i][0]==k and cab[i][1]==h*l and cab[i][2]==ph*pl
  assert original_sign(ph*pl)==original_sign(ph)*original_sign(pl)
 sa,sb,sab=map(signed_matrix,(ca,cb,cab));assert sab==sa*sb
 verts=[I,matrix.diagonal(ZZ,[2,1,1]),matrix.diagonal(ZZ,[2,2,1])][:dim+1]
 enc=lambda M:[[str(x)for x in row]for row in M.rows()]
 chain=[]
 for k,R in RS.items():
  image=[gi*R*L for L in verts];chain.append(dict(coset=k,ordered_vertices=[enc(x)for x in image],boundary=[dict(omit=i,sign=(-1)**i,ordered_vertices=[enc(x)for j,x in enumerate(image)if i!=j])for i in range(len(image))]if dim else[]))
 # Compare both formal alternating-boundary expressions, retaining coset tags and ordered vertices.
 def vk(M):return tuple(str(x)for x in M.list())
 lhs={};rhs={}
 if dim:
  for ci,R in enumerate(RS.values()):
   image=tuple(vk(gi*R*L)for L in verts)
   for face,sgn in boundary(image):lhs[(ci,face)]=lhs.get((ci,face),0)+sgn
  for face,sgn in boundary(verts):
   for ci,R in enumerate(RS.values()):
    image=tuple(vk(gi*R*L)for L in face);rhs[(ci,image)]=rhs.get((ci,image),0)+sgn
 assert lhs==rhs
 def cells(c):return[dict(target=j,h=enc(h),phi_h=enc(ph),transported_original_sign=original_sign(ph))for j,h,ph in c]
 return dict(schema='BuildingChainsResult-v1',status='checked',cosets=[dict(row_mod2=k,representative=enc(R))for k,R in RS.items()],gamma_cocycle=cells(ca),delta_cocycle=cells(cb),composition_cocycle=cells(cab),cocycle_equations_checked=7,chain=chain,boundary_commutes=True,integral_chain_multiplicities=True,coefficient_module='Direct sum over H\\Gamma of row Z3; right gamma sends (i,m) to (j,m phi(h_i(gamma))), with phi(h)=g^-1 h g integral.',original_sign_rank7=dict(variance='Right module induced from chiPrime on first-row H; chiPrime(h)=chi(g^-1 h g), with original chi on first-column g^-1 H g.',gamma=enc(sa),delta=enc(sb),composition=enc(sab),signed_composition_checked=True,coinvariant_chain_map='e_i tensor sigma maps to [g^-1 r_i sigma] in Z_chi tensor_{g^-1 H g} C(building). The relation e_i gamma tensor sigma = e_i tensor gamma sigma is respected by chiPrime(h)=chi(phi(h)).',normal_CP_channel=False),standard_Z3_direct_g_inverse_guard='g^-1 e1=e1/2, so direct standard coefficient transport requires Z[1/2] or a distinct integral lattice; induced module retains Z.',type_shift_mod3=-1,volume_shift=-1,source_complex_toric_framing_supplied=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit10000')
  z=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

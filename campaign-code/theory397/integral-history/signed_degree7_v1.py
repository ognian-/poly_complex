from pathlib import Path
from itertools import product,combinations
from collections import Counter
from sage.all import matrix,vector,ZZ
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
# A next actual degree6 signed syzygy and explicit multiplication maps fromdegree5.
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def ker(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
A5,K5=ker(6);A6,K6=ker(7);maps=[]
for u in mons(1):
 J=matrix.zero(ZZ,K6.nrows(),K5.nrows())
 for j,row in enumerate(K5.rows()):
  v=vector(ZZ,5*len(mons(5)))
  for ri in range(5):
   for h,m in enumerate(mons(4)):
    e,sg=pmul(u,m);v[ri*len(mons(5))+mons(5).index(e)]+=sg*row[ri*len(mons(4))+h]
  assert A6*v==0;J[:,j]=vector(ZZ,K6.row_module().coordinate_vector(v))
 maps.append(J)
T=matrix.block([maps]);S,U,V=T.smith_form();Tor=[abs(int(x))for x in S.diagonal()if abs(x)>1]
# Relations among degree5 multiplication generators are an actual next syzygy lattice, not just quotientdimensions.
Jker=T.right_kernel_matrix().row_module().basis_matrix();assert T*Jker.transpose()==0
out=dict(schema='Theory397SignedDegree7-v1',test=5,kernel_rank=K6.nrows(),image_rank=T.rank(),quotient_free=K6.nrows()-T.rank(),quotient_torsion=Tor,next_relation_rank=Jker.nrows(),multiplication_maps=[list(map(list,x.rows()))for x in maps],next_relation_basis=list(map(list,Jker.rows())),kernel_basis=list(map(list,K6.rows())),proof='All modules are saturated integral row lattices; literal signed monomial multiplication maps degree5 kernel into degree6 kernel. HNF coordinates form T, Smith gives quotient, and the saturated kernel of T is the next relation module with a literal zero composite.',cup_realization_obstruction='Any injective realization of this signed skew polynomial coefficient ring by ordinary integral cup classes of a common degree is impossible: odd degree requires2x²=0, even degree requires2xy=0 since xy=-yx. Both monomials have infinite order in the actual free monomial lattice. Noncommutative endomorphism actions on a chain complex are different data and remain possible.',guard='The exact next module and chain term are produced; no infinite resolution or a geometric realization of the old degree4 torsion/primitive class is claimed.',next='Compare the computed next relation module with degree5 relation generators and construct a geometric attaching realization preserving the degree4 observer.',automatic_promotions=0)
(D/'signed-degree7-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n');print('degree6',K6.nrows(),T.rank(),Tor,'nextrelations',Jker.nrows())

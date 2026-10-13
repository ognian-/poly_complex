from pathlib import Path
from itertools import product,combinations
from collections import Counter
from sage.all import matrix,vector,ZZ
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
label=C.top_labels()[0];phi=C.top_dual()[label];z=C.top_basis()[label]
# CW map to S3: collapse original2skeleton; send each3cell with degreephi(cell). This is continuous and cellular because every attaching S2 maps to the basepoint.
assert C.evaluate(phi,z)==1
other=('torus',(0,1,2));psi=C.top_dual()[other]
M=matrix(ZZ,[[C.evaluate(f,C.top_basis()[l])for l in C.top_labels()]for f in[phi,psi]])
assert M.rank()==2
out=dict(schema='Theory395PrimitiveRetainingCW-v1',tests=[2,3],source='Original periodic3 T4 three-skeleton',target='Three-skeleton of T3 x S3, with the T3 coordinate projection on axes0,1,2 and the sphere component formed by collapsing the original2skeleton.',primitive_label=str(label),sphere_cell_degrees=phi,marked_h3_matrix=list(map(list,M.rows())),marked_rank=2,primitive_survives=True,axis2_retained=True,all_signed_cell_faces='Coordinateprojection with chi3=1 is a chain map; S3component has trivial target character and is defined only with trivial coefficients. It must not be cast as a map into arbitrary local coefficients.',CW_proof='Each original closed3cell quotiented by its entire boundary is S3; choose its degree equal to the original integral cocyclephi. All boundaries map to the basepoint, so these maps glue. The product with coordinateprojection is continuous. Sincephi(z)=1, the old primitive class is now retained. The torus012 class is independently retained.',factorization_hostile='The axis3 three-edge loop is still killed. It and the empty path give two lifts of the target identity factorization. Retaining the axis2 loop and one primitive class therefore does not suffice for the original Conduche requirement.',capacity_guard='H3(target)=Z2, so at least82 of the original rank84 classes die. No identification of the original historical attaching word or95 geometric functions.',next='Retain the remaining axis3 generator and the full84 mark lattice using an explicit eligible historical target, then test path-factorization uniqueness rather than only chain squares.',automatic_promotions=0)
(D/'primitive-retaining-cw-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n')
# A next actual degree6 signed syzygy and explicit multiplication maps fromdegree5.
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def ker(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
A5,K5=ker(5);A6,K6=ker(6);maps=[]
for u in mons(1):
 J=matrix.zero(ZZ,K6.nrows(),K5.nrows())
 for j,row in enumerate(K5.rows()):
  v=vector(ZZ,5*len(mons(4)))
  for ri in range(5):
   for h,m in enumerate(mons(3)):
    e,sg=pmul(u,m);v[ri*len(mons(4))+mons(4).index(e)]+=sg*row[ri*len(mons(3))+h]
  assert A6*v==0;J[:,j]=vector(ZZ,K6.row_module().coordinate_vector(v))
 maps.append(J)
T=matrix.block([maps]);S,U,V=T.smith_form();Tor=[abs(int(x))for x in S.diagonal()if abs(x)>1]
# Relations among degree5 multiplication generators are an actual next syzygy lattice, not just quotientdimensions.
Jker=T.right_kernel_matrix().row_module().basis_matrix();assert T*Jker.transpose()==0
out=dict(schema='Theory395SignedDegree6-v1',test=5,kernel_rank=K6.nrows(),image_rank=T.rank(),quotient_free=K6.nrows()-T.rank(),quotient_torsion=Tor,next_relation_rank=Jker.nrows(),multiplication_maps=[list(map(list,x.rows()))for x in maps],next_relation_basis=list(map(list,Jker.rows())),kernel_basis=list(map(list,K6.rows())),proof='All modules are saturated integral row lattices; literal signed monomial multiplication maps degree5 kernel into degree6 kernel. HNF coordinates form T, Smith gives quotient, and the saturated kernel of T is the next relation module with a literal zero composite.',guard='The exact next module and chain term are produced; no infinite resolution or a geometric realization of the old degree4 torsion/primitive class is claimed.',next='Compare the computed next relation module with degree5 relation generators and construct a geometric attaching realization preserving the degree4 observer.',automatic_promotions=0)
(D/'signed-degree6-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n');print('degree6',K6.nrows(),T.rank(),Tor,'nextrelations',Jker.nrows())

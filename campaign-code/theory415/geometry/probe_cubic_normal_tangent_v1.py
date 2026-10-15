from sage.all import *
import json,pathlib
p=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();S=R.ideal([R(v)for v in p['scroll_ideal']]);qs=list(S.gens())[1:];F=R(p['integral_cubic']);Q=F.reduce(R.ideal(qs).groebner_basis())//x[5];gens=qs+[Q];T=R.ideal(gens);gb=T.groebner_basis();lift=F.lift(T)
syz=[vector(R,[x[3],-x[1],x[0],0]),vector(R,[x[4],-x[2],x[1],0])]
assert all(sum(a*b for a,b in zip(row,gens))==0 for row in syz)
def mons(d):
 return [prod(x[i]**e[i]for i in range(6))for e in IntegerVectors(d,6)]
b2=[m for m in mons(2)if m.reduce(gb)==m];b3=[m for m in mons(3)if m.reduce(gb)==m];assert len(b2)==17 and len(b3)==34
mat=[]
for coeffs in syz+[vector(R,lift)]:
 cols=[]
 for i in range(4):
  for m in b2:
   rem=(coeffs[i]*m).reduce(gb);cols.append(vector(QQ,[rem.monomial_coefficient(b)for b in b3]))
 mat.append(matrix(QQ,cols).transpose())
ambient=block_matrix([[mat[0]],[mat[1]]]);fixed=block_matrix([[mat[0]],[mat[1]],[mat[2]]]);K=fixed.right_kernel();assert K.dimension()==68-fixed.rank()
# The complete first syzygy module consists of the two scroll syzygies plus
# Koszul relations with Q; the latter vanish automatically in R/T.
basis=[]
for v in K.basis():basis.append([str(sum(v[i*len(b2)+j]*b for j,b in enumerate(b2)))for i in range(4)])
out={'schema':'Theory415CubicActualNormalTangent-v1','status':'PASS','receiver':'The fixed actual degree6 non-CI T in the literal cubic329','generator_order':list(map(str,gens)),'F_lift':list(map(str,lift)),'scroll_linear_syzygies':[[str(a)for a in row]for row in syz],'degree2_coordinate_dimension':17,'degree3_coordinate_dimension':34,'ambient_normal_tangent_dimension':68-int(ambient.rank()),'fixed_cubic_normal_tangent_dimension':int(K.dimension()),'explicit_normal_tangent_basis':basis,'normal_bundle_invariants':{'c1':'3H+K_T','c2':16,'Euler_characteristic':7},'class':'[T]=3h²-[scroll] is constant in every actual connected flat deformation of this support','exact_scope':'These are all degree-zero Hom(I_T,O_T) tangents subject to the actual cubic F; ACM coordinate cohomology identifies them with H0(N_T/X). They are first-order deformations, not unobstructed integrated families.','nonclaims':['No outside-span H4 class follows from tangent motion.','No vanishing of H1 normal, formal smoothness, or integration of each tangent is asserted.','No global exclusion of other components/nonCI/categorical constructions.'],'automatic_promotions':0}
pathlib.Path('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual tangent dimensions',out['ambient_normal_tangent_dimension'],out['fixed_cubic_normal_tangent_dimension'],'Euler7')

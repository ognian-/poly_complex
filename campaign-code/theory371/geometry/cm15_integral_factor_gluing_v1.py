import pathlib,json,hashlib
from sage.all import ZZ,QQ,matrix,PolynomialRing,lcm
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
S=matrix(ZZ,14,14)
for j in range(13):S[j+1,j]=1
for i in range(14):S[i,13]=-1
R=PolynomialRing(ZZ,'x');x=R.gen();I=matrix.identity(ZZ,14)
def ev(f):
 T=matrix(ZZ,14,14);V=I
 for c in f:T+=c*V;V=V*S
 return T
p=json.load(open(P/'CM15-factor-projectors-and-orbit-lattice-v1.json'));rows=[];bases=[]
for row in p['factor_projectors']:
 d=row['factor'];f=R.cyclotomic_polynomial(d);A=ev(f);B=A.right_kernel_matrix();assert B.nrows()==f.degree() and all(not a for a in (A*B.transpose()).list());assert B.smith_form(transformation=False).diagonal()==[1]*B.nrows()
 numerator=ev(R(row['integral_projector_numerator']));gmap=ev(R(row['integral_image_polynomial']));Dn=numerator.smith_form(transformation=False);Dg=gmap.smith_form(transformation=False);nsmith=[abs(int(a))for a in Dn.diagonal()if a];gsmith=[abs(int(a))for a in Dg.diagonal()if a]
 rows.append(dict(factor=d,integral_factor_lattice_basis=list(map(lambda r:list(map(int,r)),B)),lattice_definition='ker Phi_d(S) in actualZ^14; saturated',projector_numerator_smith=nsmith,image_polynomial_smith=gsmith,rank=B.nrows(),literal_kernel_check=True));bases.extend(B.rows())
G=matrix(ZZ,bases);assert G.rank()==14;D=G.smith_form(transformation=False);ds=[abs(int(a))for a in D.diagonal()];index=abs(int(G.det()));assert index==2025
out=dict(schema='Theory371CM15IntegralFactorGluing-v1',status='PASS',actual_marking='actual14 oriented adjacent branch basis, S companion of( t^15−1)/(t−1)',necessary_projector_source=pin(P/'CM15-factor-projectors-and-orbit-lattice-v1.json'),rotation_matrix=[list(map(int,row))for row in S],factor_lattices=rows,integral_sum_basis=[list(map(int,row))for row in G],factor_sum_smith=ds,finite_gluing_index=index,full_integral_product_decomposition=False,all_exceptional_cycle_claims_false=True,automatic_promotions=0)
(P/'CM15-integral-factor-gluing-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',factor_sum_smith=ds,index=index,raw_image_indices=[r['image_polynomial_smith']for r in rows])))

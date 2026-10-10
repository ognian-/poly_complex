import pathlib,json,hashlib,math
from sage.all import ZZ,matrix
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
x=json.load(open(P/'CM15-integral-factor-gluing-v1.json'));J=matrix(ZZ,14,14)
for i in range(13):J[i,i+1]=1;J[i+1,i]=-1
assert J.det()==1
rows=[]
for f in x['factor_lattices']:
 B=matrix(ZZ,f['integral_factor_lattice_basis']);G=B*J*B.transpose();D=G.smith_form(transformation=False);ds=[abs(int(a))for a in D.diagonal()];assert all(ds[i]==ds[i+1]for i in range(0,len(ds),2));types=ds[::2];delta=math.prod(types);assert abs(int(G.det()))==delta*delta
 rows.append(dict(factor=f['factor'],actual_restricted_polarization_Gram=[list(map(int,row))for row in G],symplectic_elementary_type=types,full_smith=ds,polarization_kernel_order=delta*delta,type_product=delta))
G=matrix(ZZ,x['integral_sum_basis']);W=G*J*G.transpose();ranks=[2,4,8];off=[];start=0
for n in ranks:
 for i in range(start,start+n):
  for j in range(14):
   if not start<=j<start+n:assert W[i,j]==0;off.append([i,j])
 start+=n
assert math.prod(r['type_product']for r in rows)==x['finite_gluing_index']==2025
out=dict(schema='Theory371ActualCM15RestrictedPolarizations-v1',status='PASS',necessary_physical_factor_bases=pin(P/'CM15-integral-factor-gluing-v1.json'),full_principal_polarization_Gram=[list(map(int,row))for row in J],factor_restrictions=rows,all_factor_cross_pairings_zero=True,orthogonality_check_count=len(off),product_of_polarization_types_equals_addition_isogeny_degree=2025,primitive_X15_polarization_not_principal=True,dual_isomorphism_without_kernel_claimed=False,automatic_promotions=0)
(P/'CM15-restricted-polarizations-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',types=[r['symplectic_elementary_type']for r in rows],kernel_orders=[r['polarization_kernel_order']for r in rows])))

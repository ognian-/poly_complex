from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json';hp='campaign-code/theory409/root/marking/integral40-coordinate-output-v1.json'
cat=read(cp);hd=read(hp);gens=cat['generators'];A=matrix(ZZ,[g['NS_coordinates']for g in gens]);R=matrix(ZZ,cat['basis_to_actual_generators']);assert R*A==identity_matrix(ZZ,18)
K=(identity_matrix(ZZ,174)-A*R).row_module().basis_matrix();assert K.nrows()==156 and K*A==0
blocks=[];ids=[]
for i,g in enumerate(gens):
    for j in range(2):
        v=vector(ZZ,40)
        for k in range(18):v[2+2*k+j]=A[i,k]
        blocks.append(v);ids.append(g['id']+'-F'+str(j+1))
for k,name in [(0,'fixed-point-times-A'),(1,'S-times-fixed-point')]:
    v=vector(ZZ,40);v[k]=1;blocks.append(v);ids.append(name)
for v,name in zip(hd['raw_W_sigmaW_in_Hodge40'],['raw-W','raw-sigmaW']):blocks.append(vector(ZZ,v));ids.append(name)
G=matrix(ZZ,blocks);assert G.nrows()==352 and G.rank()==40
rel=[]
for row in K:
    for j in range(2):
        v=vector(ZZ,352)
        for i in range(174):v[2*i+j]=row[i]
        rel.append(v)
L=matrix(ZZ,rel);assert L.rank()==312 and L*G==0
assert matrix(ZZ,[blocks[-2][-2:],blocks[-1][-2:]]).det()==1
# Exact marked relation and genuine principal function from opposite sheets.
P=PolynomialRing(QQ,names=('g','c','ii','rt2','zz3','t','u','z','V'));g,c,ii,rt2,zz3,t,u,z,V=P.gens();env=dict(zip(P.variable_names(),P.gens()));J=P.ideal([ii**2+1,rt2**2-2,zz3**2+zz3+1])
polys={i:[sage_eval(s,locals=env)for s in gens[i]['ideal_generators']]for i in [0,1,6,7]}
for a,b in [(0,6),(1,7)]:
    assert J.reduce(polys[a][0]-polys[b][0])==0
    assert J.reduce(polys[a][1]+polys[b][1]-2*V)==0
r=vector(ZZ,174);r[0]=r[6]=1;r[1]=r[7]=-1;assert r*A==0
assert J.reduce(polys[0][0]-polys[1][0])!=0
data=dict(schema='Theory410FixedCatalogChowData-v1',automatic_promotions=0,receiver='Theory409-fixed-K3-abelian-catalog352-v1',generator_ids=ids,generator_Hodge40=[list(map(int,row))for row in G],Hodge40_basis_integral134=hd['Hodge40_basis_integral134'],divisor_relations=list(map(lambda row:list(map(int,row)),K.rows())),raw_graph_transverse_determinant=1,divisor_relation_rank=156,product_relation_rank=312,catalog_generator_count=352,Hodge_rank=40,coefficient_bound=100000,proof=pin(str(D/'catalog-Chow-proof-v1.md')),input_pins=[pin(cp),pin(hp)])
(D/'catalog-Chow-data-v1.json').write_text(json.dumps(data,indent=2)+'\n')
out=dict(schema='Theory410CatalogChowProbe-v1',status='PASS',automatic_promotions=0,data=pin(str(D/'catalog-Chow-data-v1.json')),complete_relation_lattice_rank=312,principal_witness=dict(function='q_anti0/q_anti1',numerator=str(polys[0][0]),denominator=str(polys[1][0]),divisor={'anti-conic-0':1,'anti-conic-6':1,'anti-conic-1':-1,'anti-conic-7':-1},exact_opposite_sheet_polynomials_verified=True,full_NS_residual_zero=True,geometric_argument='Each plane conic pullback splits into its two certified smooth graph sheets with multiplicity1; ratio gives the displayed divisor. External product with either fixedF curve preserves the rational equivalence.'),limits=['The rank312 basis has a Picard/exponential proof of principal witnesses, not312 explicit functions.','Only fixed catalog and fixed points; arbitrary CH2 and composition remain outside this checker.'])
(D/'catalog-Chow-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS352-generator Chow domain;312relations; explicit four-conic principal witness',flush=True)

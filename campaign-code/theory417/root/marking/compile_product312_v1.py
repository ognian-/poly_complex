"""Execute the original product312 witness construction from actual functions."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
cp='campaign-code/theory410/root/marking/catalog-Chow-data-v1.json';fp='campaign-code/theory417/root/marking/principal174-compilation-v1.json';ep='campaign-code/theory403/geometry/equation-portfolio-v1.json'
c=json.loads((ROOT/cp).read_text());f=json.loads((ROOT/fp).read_text());e=json.loads((ROOT/ep).read_text())
K=matrix(ZZ,c['divisor_relations']);A=matrix(ZZ,f['NS_class_matrix']);H=matrix(ZZ,f['relation_basis']);J=K.augment(zero_matrix(ZZ,156,18));assert K.nrows()==156 and J*A==0
E=matrix(ZZ,J.matrix_from_columns(f['pivot_columns'])*matrix(QQ,f['pivot_matrix_inverse']));assert E*H==J
G=matrix(ZZ,c['generator_Hodge40']);L=zero_matrix(ZZ,312,352)
for i,row in enumerate(K):
 for factor in range(2):
  for j,a in enumerate(row):L[2*i+factor,2*j+factor]=a
assert L.row_module()==G.left_kernel() and L.rank()==312
assert G[-2:,-2:].det()==1
# Check all symbolic function divisor expansions; this is one shared family.
old=json.loads((ROOT/f['old114_compilation']['path']).read_text());sec=E[:,:90]*matrix(ZZ,old['old_relation_function_exponents']);cof24=E[:,90:114];cof60=E[:,114:]
restored=sec*matrix(ZZ,old['old_function_divisors'])+cof24*matrix(ZZ,old['new_function_divisors'])+cof60*matrix(ZZ,f['new60_divisors']);assert restored==J
weights=vector(ZZ,old['old_homogeneous_weights']);degrees=[]
for i in range(156):
 extra=4*sum(abs(a)for a in cof24[i])+sum(abs(a)*d for a,d in zip(cof60[i],f['new60_degrees']))
 n=sum(max(a,0)*w for a,w in zip(sec[i],weights))+extra;d=sum(max(-a,0)*w for a,w in zip(sec[i],weights))+extra;assert n==d;degrees.append(int(n))

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def rows(M):return [list(map(int,row))for row in M]
out=dict(schema='Theory417OriginalProduct312WitnessCompilation-v1',status='ALL312_ACTUAL_FUNCTION_WITNESS_RECIPES',automatic_promotions=0,
 inputs=[pin(ROOT/p)for p in [cp,fp,ep,'campaign-code/theory417/root/marking/product312-activation-v1.json']]+[pin(Path(__file__))],
 receiver=c['receiver'],original_generator_count=352,original_divisor_count=174,divisor_relation_rank=156,product_relation_rank=312,
 original_divisor_relation_basis=rows(K),principal174_coordinates=rows(E),all_divisor_functions_verified=True,full_product_kernel_equal=True,
 product_relation_recipe='For original divisor relation rowi and factorj=1,2, use coefficient rowi on catalog coordinates2k+j-1; other coordinateszero. On the integral threefold S×Fj use rationalfunction prS* f_i, with principal174coordinatesE[i]. Its Weildivisor is the requested original product cycle relation.',
 actual_F_ideals={'1':e['F1_ideal'],'2':e['F2_ideal']},ambient_ideal=e['ambient_ideal'],ambient=e['ambient'],variables=e['variables'],
 function_degrees_before_cancellation=degrees,max_basis_function_degree=max(degrees),min_basis_function_degree=min(degrees),
 guards=['Exact fixedpoints,F1,F2,rawgraphs and originalintegral134 marking only.','312witnesses use156shared functions; no312 independent trials.','ArbitraryhomologicallytrivialCH2, familytransport, generalChowcomposition and multiplicative/functorialsection remain open.','Geometricprimality,pullbackanddivisorproof plus independent review required for admission.'])
p=D/'product312-compilation-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print('PASS all312 witnesses; basis degrees',min(degrees),max(degrees))

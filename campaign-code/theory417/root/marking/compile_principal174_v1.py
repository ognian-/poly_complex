"""Compile the exact full192 relation kernel into174 actual function recipes."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
oldp=ROOT/'campaign-code/theory416/root/marking/principal114-compilation-v1.json';selp=D/'complete-relation-selection-v1.json';cofp=D/'cofactor-complete-v2.json'
old=json.loads(oldp.read_text());selection=json.loads(selp.read_text());cof=json.loads(cofp.read_text());assert cof['status']=='ALL60_NONZERO_MINORS_CERTIFIED'
A=matrix(ZZ,old['relation_basis']);B=matrix(ZZ,[r['vector']for r in selection['selected']]);H=A.stack(B);C=matrix(ZZ,old['NS_class_matrix']);assert H.nrows()==H.rank()==174 and H*C==0 and H.row_module()==C.left_kernel()
piv=H.pivots();inv=H.matrix_from_columns(piv).inverse()
def rows(M):return [list(map(int,row))for row in M]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417Principal174Compilation-v1',status='EXACT_FULL192_LINEAR_COMPILATION_PENDING_ROOT_ADMISSION',automatic_promotions=0,
 pins=[pin(p)for p in [oldp,selp,cofp,Path(__file__)]],relation_basis=rows(H),pivot_columns=list(map(int,piv)),pivot_matrix_inverse=[[str(x)for x in row]for row in inv],NS_class_matrix=rows(C),
 old114_compilation=pin(oldp),new60_divisors=rows(B),new60_cofactor_source=pin(cofp),new60_degrees=[r['weighted_section_degree']for r in selection['selected']],
 rank=174,full_relation_rank=174,full_integral_kernel_equal=True,free_residual_rank=0,
 guards=['Only the actual192catalog and declared places.','Geometric Picard/divisor proof and independent admission are separate from this linear compilation.','Original312 product correspondences, Chow composition and arbitrarycodimension2 inverse remain open.'])
p=D/'principal174-compilation-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print('PASS full174 exactintegral compiler',pin(p))

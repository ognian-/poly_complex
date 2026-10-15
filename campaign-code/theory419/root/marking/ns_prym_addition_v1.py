"""Execute source17703 norm/pullback duality on the actual five-factor tower."""
from sage.all import ZZ, QQ, matrix, identity_matrix, block_diagonal_matrix, prod
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
p=D/'ns-prym-tower-matrices-v1.json.gz';data=json.loads(gzip.decompress(p.read_bytes()))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(A):return [[int(x)for x in r]for r in A.rows()]
steps=[];artifacts=[];current=identity_matrix(ZZ,2);forms=[matrix(ZZ,data[0]['target_intersection'])]
for i,a in enumerate(data):
 F=matrix(ZZ,a['push']);JC=matrix(ZZ,a['source_intersection']);JB=matrix(ZZ,a['target_intersection']);L=matrix(ZZ,a['prym_basis']);P=(JC.inverse()*F.transpose()*JB).change_ring(ZZ);K=L.transpose()
 assert F*P==2*identity_matrix(ZZ,F.nrows())
 assert P.transpose()*JC*P==2*JB and P.transpose()*JC*K==0
 A=P.augment(K);ds=A.elementary_divisors();expected=2**(F.nrows()-sum(x==2 for x in F.elementary_divisors()))
 assert abs(A.det())==expected and all(x in[1,2]for x in ds)
 source_exact_kernel_rank=F.nrows()-sum(x==2 for x in F.elementary_divisors())
 assert sum(x==2 for x in ds)==source_exact_kernel_rank
 old=current;current=A*block_diagonal_matrix(old,identity_matrix(ZZ,K.ncols()))
 forms=[2*J for J in forms]+[K.transpose()*JC*K]
 E=block_diagonal_matrix(forms);assert current.transpose()*JC*current==E
 steps.append(dict(source_genus=F.ncols()//2,target_genus=F.nrows()//2,addition_degree=int(abs(A.det())),kernel_Z2_rank=source_exact_kernel_rank,pullback_norm_identity=True,pullback_prym_orthogonal=True))
 artifacts.append(dict(pullback=rows(P),prym_inclusion=rows(K),addition=rows(A),addition_smith=[int(x)for x in ds]))
Dsmith,U,V=current.smith_form();assert U*current*V==Dsmith and abs(U.det())==abs(V.det())==1
nontrivial=[i for i in range(current.nrows())if Dsmith[i,i]!=1]
generators=matrix(QQ,current.nrows(),len(nontrivial),lambda r,c:QQ(V[r,nontrivial[c]])/Dsmith[nontrivial[c],nontrivial[c]])
assert (current*generators).denominator()==1
assert (generators.transpose()*E*generators).denominator()==1
assert abs(current.det())==prod(s['addition_degree']for s in steps)
assert abs(E.det())==current.det()**2
assert abs(current.det())==2**86
smith=[int(Dsmith[i,i])for i in range(current.nrows())]
types=[int(x)for x in E.elementary_divisors()[::2]]
assert types==[2]*24+[4]*15+[8]*8+[16]*2
# Two hostile substitutions distinguish adjoint transfer from a bare transpose
# and the integer addition map from the rational averaging matrix.
assert any(matrix(ZZ,a['push'])*matrix(ZZ,a['push']).transpose()!=2*identity_matrix(ZZ,len(a['push']))for a in data)
assert current.inverse().denominator()>1
outpath=D/'ns-prym-addition-matrices-v1.json.gz'
obj=dict(steps=artifacts,total_addition=rows(current),pullback_polarization=rows(E),smith_diagonal=smith,smith_left=rows(U),smith_right=rows(V),kernel_generators=[[str(x)for x in row]for row in generators.rows()])
with gzip.GzipFile(filename=str(outpath),mode='wb',mtime=0)as f:f.write(json.dumps(obj,sort_keys=True,separators=(',',':')).encode())
out=dict(schema='Theory419ActualNSPrymAddition-v1',status='PASS-EXACT-SOURCE-IMPLEMENTATION',automatic_promotions=0,source='2609.17703v1-prym-polarization',source_span_lines=[2166,2268],inputs=[pin(p),pin(Path(__file__)),pin('../poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex')],steps=steps,domain_dimensions=[1,4,8,12,24],target_dimension=49,total_addition_degree=str(abs(current.det())),degree_power_of_two=86,kernel_invariant_multiplicities={str(x):smith.count(x)for x in sorted(set(smith))if x>1},pullback_polarization_type_multiplicities={str(x):types.count(x)for x in sorted(set(types))},kernel_generators_count=len(nontrivial),kernel_isotropic_for_pulled_polarization=True,rational_inverse_denominator=int(current.inverse().denominator()),artifact=pin(outpath),guards=['Actual smooth complex NS quotient curves and connected norm-kernel Pryms.','Complex orientation and the inherited algebraic cover identification are retained.','This is an algebraic isogeny with exact integral lattice and torsion-coordinate data, not an isomorphism of integral lattices or principally polarized products.','No polynomial equations for intermediate Pryms, numerical periods or original K3/Work2/octic comparison are supplied.'],remaining=['Explicit intermediate algebraic equations and period matrices','Original geometric marking and cochain/cup comparison','Effective realization of the finite gluing subgroup in algebraic torsion coordinates'])
(D/'ns-prym-addition-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in['inputs','artifact']},indent=2))

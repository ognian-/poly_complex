from sage.all import matrix,ZZ,QQ,identity_matrix,block_diagonal_matrix
from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2];M=ROOT/'campaign-code/theory419/root/marking'
def read(n):return json.loads(gzip.decompress((M/n).read_bytes()))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
data=read('ns-prym-tower-matrices-v1.json.gz');claimed=read('ns-prym-addition-matrices-v1.json.gz');haar=read('ns-cellular-haar-matrices-v1.json.gz');Ps=[];Ks=[];steps=[]
for a in data:
 F=matrix(ZZ,a['push']);J=matrix(ZZ,a['source_intersection']);B=matrix(ZZ,a['target_intersection']);K=matrix(ZZ,a['prym_basis']).transpose()
 assert abs(J.det())==abs(B.det())==1
 independent_kernel=F.right_kernel().basis_matrix();assert independent_kernel.row_module()==K.transpose().row_module()
 P=J.solve_right(F.transpose()*B).change_ring(ZZ)
 assert F*P==2*identity_matrix(ZZ,F.nrows())
 assert P.transpose()*J*K==0 and P.transpose()*J*P==2*B
 A=P.augment(K);smith=A.elementary_divisors();assert all(x in [1,2] for x in smith)
 steps.append(dict(source_genus=F.ncols()//2,target_genus=F.nrows()//2,degree=str(abs(A.det())),kernel_Z2_rank=sum(x==2 for x in smith),saturated_kernel_reconstructed=True))
 Ps.append(P);Ks.append(K)
# Transport each summand separately, independently of the producer's accumulated block recursion.
base=Ps[0]
for P in Ps[1:]:base=P*base
summands=[base]
for i,K in enumerate(Ks):
 W=K
 for P in Ps[i+1:]:W=P*W
 summands.append(W)
A=summands[0]
for W in summands[1:]:A=A.augment(W)
assert A==matrix(ZZ,claimed['total_addition'])
J=matrix(ZZ,data[-1]['source_intersection']);E=A.transpose()*J*A
expected=[16*matrix(ZZ,data[0]['target_intersection'])]+[2**(3-i)*(K.transpose()*matrix(ZZ,data[i]['source_intersection'])*K)for i,K in enumerate(Ks)]
assert E==block_diagonal_matrix(expected)==matrix(ZZ,claimed['pullback_polarization'])
smith=list(map(int,A.elementary_divisors()));kernel={str(k):smith.count(k)for k in sorted(set(smith))if k>1};assert kernel=={'2':25,'4':16,'8':7,'16':2}
assert abs(A.det())==2**86
pol=list(map(int,E.elementary_divisors()[::2]));poltypes={str(k):pol.count(k)for k in sorted(set(pol))};assert poltypes=={'2':24,'4':15,'8':8,'16':2}
# Orthogonal-projector construction uses only each cumulative geometric summand and the target cup form.
projs=[];B=None
for W,H in zip(summands,haar['H1_averages']):
 B=W if B is None else B.augment(W)
 Q=B*(B.transpose()*J*B).inverse()*B.transpose()*J
 assert Q==matrix(QQ,H) and Q*Q==Q and Q.transpose()*J==J*Q
 projs.append(dict(rank=int(Q.rank()),denominator=int(Q.denominator()),orthogonal_formula_equals_original_Haar=True))
# Retain all input lattice coordinates; independently verify exact kernel-generator order and isotropy.
U=matrix(ZZ,claimed['smith_left']);V=matrix(ZZ,claimed['smith_right']);S=U*A*V
assert S.is_diagonal() and [int(S[i,i])for i in range(98)]==smith and abs(U.det())==abs(V.det())==1
G=matrix(QQ,claimed['kernel_generators']);assert (A*G).denominator()==1 and (E*G).denominator()==1 and (G.transpose()*E*G).denominator()==1
for j,k in enumerate([x for x in smith if x>1]):assert G.column(j).denominator()==k
assert A.inverse().denominator()==16 and any((F:=matrix(ZZ,a['push']))*F.transpose()!=2*identity_matrix(ZZ,F.nrows())for a in data)
out=dict(schema='Theory419IndependentPrymAdditionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,inputs=[pin(M/n)for n in ['ns-prym-tower-matrices-v1.json.gz','ns-prym-addition-matrices-v1.json.gz','ns-cellular-haar-matrices-v1.json.gz']],source=pin(ROOT.parent/'poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex'),source_span_lines=[2166,2268],steps=steps,domain_dimensions=[1,4,8,12,24],target_dimension=49,kernel_invariants=kernel,degree='2^86',pullback_polarization_types=poltypes,projectors=projs,kernel_maximal_isotropic=True,independence='Recomputed saturated kernels and adjoints from the reviewed push/cup matrices; transported each summand directly; used cup-orthogonal projectors instead of the producer A D A^-1 formula.',geometric_interpretation='Conditional on the already independently reviewed smooth complex quotient covers and compatible H1/cup markings, norm duality identifies these adjoints with algebraic Jacobian pullbacks. Connected norm kernels are abelian subvarieties. Their addition map has invertible rational H1 matrix, hence is an algebraic isogeny; its finite complex-point kernel is the integral cokernel of A. The independently checked Haar equalities identify rational geometric summand projections on this carrier.',guards=['Underlying cells and cover identification were inputs from the separate independent mathematical review, not reconstructed here.','The kernel description is in retained integral homology/torsion coordinates, without polynomial equations for its points.','No integral direct product, principal product polarization, positive period metric, general RDIC operator, or original Work2/K3/octic marking comparison follows.'],new_source_to_execution_credit=0,effort_estimate=dict(substantive_agent_minutes=4.5,protected_source_to_execution_minutes=0,estimated=True,uncertainty='+/-30 percent',reason='Independent review and reconstruction of an already implemented source mechanism; no new source mechanism implementation credited.'))
(D/'prym-addition-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=out['status'],steps=steps,kernel=kernel,polarization=poltypes,projectors=projs),indent=2))

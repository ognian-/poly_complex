"""Exact local guard probes for newly discovered continuity misrouting.

These are four shared mathematical families, not 2,288 new experiments.
No original receiver map or atlas admission is inferred.
"""
from pathlib import Path
import json, hashlib
from sage.all import QQ, ZZ, GF, PolynomialRing, matrix, vector

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
def pin(path):
 p=ROOT/path;b=p.read_bytes()
 return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
picard_path='campaign-code/theory401/root/signed-picard-output-v1.json'
pic=json.loads((ROOT/picard_path).read_text())
T=matrix(GF(5),pic['covectors'])
ps=[matrix(QQ,p)for p in pic['signed_matrices']]
negative=[];unital=0;intertwining_defects=[]
for i,P in enumerate(ps):
 assert P.T*P==matrix.identity(QQ,6)
 A=P.apply_map(abs)
 assert all(a in (0,1)for a in A.list())
 assert A*vector(QQ,[1]*6)==vector(QQ,[1]*6)
 if P*vector(QQ,[1]*6)==vector(QQ,[1]*6):unital+=1
 if -1 in P.list():negative.append(i)
 # The diagonal-coordinate map's Choi matrix is diagonal with P[i,j]
 # on the (j,i) diagonal slot; a negative entry proves non-positivity.
 diag_choi=matrix.diagonal(QQ,[P[i,j]for j in range(6)for i in range(6)])
 assert min(diag_choi.diagonal())==min(P.list())
 # Amplitude conjugation Ad(P) has |vec(P)><vec(P)| as Choi matrix.
 vp=vector(QQ,[P[i,j]for j in range(6)for i in range(6)])
 C=vp.column()*vp.row();assert C.rank()==1 and C.trace()==6
 assert C*C==6*C
 defect=(A-P).change_ring(GF(5))*T
 if defect:intertwining_defects.append(dict(index=i,rank=defect.rank()))
assert negative and intertwining_defects
chosen=negative[0];P=ps[chosen];ii,jj=next((i,j)for i in range(6)for j in range(6)if P[i,j]==-1)
e=vector(QQ,[int(j==jj)for j in range(6)]);assert(P*e)[ii]==-1
cp=dict(actual_signed_matrices=len(ps),negative_coordinate_channels=len(negative),
 unital_coordinate_channels=unital,hostile=dict(matrix_index=chosen,positive_input_column=jj,negative_output_row=ii,output_value=-1),
 sign_erasure_covector_defects=intertwining_defects,
 amplitude_conjugation=dict(all120_CPTP=True,Choi_rank=1,Choi_nonzero_eigenvalue=6,trace_reference='normalized matrix trace on M6'),
 guards=['Ad(P) is a changed M6 receiver; its diagonal action is |P|, not the signed Picard action.',
 'The actual algebraic maps may separately act positively on function algebras; the failed cast concerns their additive signed Picard coordinates.',
 'No original81 normal state, expectation, Gamma core or initialized history comparison is constructed.',
 'A unital characteristic5 coefficient-ring map to C cannot exist: 5*1=0 would map to 5=0.'])

# Exact third jets and volume brackets on the actual analytic chart.
R=PolynomialRing(QQ,names=['x','y','z']);x,y,z=R.gens();K=R.fraction_field()
F=vector(K,[x/(1-x/7),y+x*x,z+x*y]);J=matrix(K,3,3,lambda i,j:F[i].derivative(R.gen(j)))
X,Y,Z=x,y,z;ix=7*X/(7+X)
G=vector(K,[ix,Y-ix*ix,Z-ix*(Y-ix*ix)])
p=vector(QQ,[QQ(1)/3,QQ(2)/5,QQ(1)/7]);v=vector(QQ,[1,2,3]);a=vector(QQ,[2,0,1]);b=vector(QQ,[0,1,1])
def ev(f,pt):return QQ(f(*pt))
def jet(H,pt,vv,aa,bb):
 j=matrix(QQ,3,3,lambda i,k:ev(H[i].derivative(R.gen(k)),pt))
 hv=vector(QQ,[sum(ev(H[i].derivative(R.gen(k)).derivative(R.gen(l)),pt)*vv[k]*vv[l]for k in range(3)for l in range(3))for i in range(3)])
 hva=vector(QQ,[sum(ev(H[i].derivative(R.gen(k)).derivative(R.gen(l)),pt)*vv[k]*aa[l]for k in range(3)for l in range(3))for i in range(3)])
 cv=vector(QQ,[sum(ev(H[i].derivative(R.gen(k)).derivative(R.gen(l)).derivative(R.gen(m)),pt)*vv[k]*vv[l]*vv[m]for k in range(3)for l in range(3)for m in range(3))for i in range(3)])
 return vector(QQ,[ev(f,pt)for f in H]),j*vv,j*aa+hv,j*bb+3*hva+cv
q,V,A,B=jet(F,p,v,a,b);back=jet(G,q,V,A,B)
assert list(back)==[p,v,a,b]
j=matrix(QQ,3,3,lambda i,k:ev(J[i,k],p));symbol_back=jet(G,q,V,j*a,j*b)
assert symbol_back[2]!=a and symbol_back[3]!=b
rho=J.det();assert rho==1/(1-x/7)**2
def bracket(f,g,h):return matrix(K,[[u.derivative(t)for t in (x,y,z)]for u in(f,g,h)]).det()
assert bracket(*F)==rho
normalized_inner=bracket(*F)/rho;assert normalized_inner==1
flat_nested=bracket(F[1],F[2],bracket(*F));assert flat_nested!=0
assert bracket(F[1],F[2],normalized_inner)/rho==0
# Pullback of the flat target connection: Gamma^k_ij=(J^-1)^k_l Hess(F_l)_ij.
Ji=J.inverse();Gamma=[matrix(K,3,3,lambda i,j:sum(Ji[k,l]*F[l].derivative(R.gen(i)).derivative(R.gen(j))for l in range(3)))for k in range(3)]
cov_a=a+vector(QQ,[sum(ev(Gamma[k][i,j],p)*v[i]*v[j]for i in range(3)for j in range(3))for k in range(3)])
assert j*cov_a==A
cov_b=b+vector(QQ,[sum(3*ev(Gamma[k][i,j],p)*v[i]*a[j]for i in range(3)for j in range(3))+sum(ev(Gamma[k][i,j].derivative(R.gen(m)),p)*v[m]*v[i]*v[j]for i in range(3)for j in range(3)for m in range(3))+sum(ev(Gamma[k][i,j]*Gamma[j][l,m],p)*v[i]*v[l]*v[m]for i in range(3)for j in range(3)for l in range(3)for m in range(3))for k in range(3)])
assert j*cov_b==B
jets=dict(chart=[str(f)for f in F],point=list(map(str,p)),third_jet_full_inverse=True,
 jacobian_only_inverse_second=list(map(str,symbol_back[2])),jacobian_only_inverse_third=list(map(str,symbol_back[3])),
 actual_second=list(map(str,a)),actual_third=list(map(str,b)),
 density=str(rho),normalized_triple_bracket=1,flat_nested_bracket=str(flat_nested),flat_nested_at_point=str(ev(flat_nested,p)),
 normalized_nested_bracket=0,pulled_flat_connection_covariant_second_and_third=True,
 guards=['This is a proved overlap and connection on the actual rational chart, not a global gluing or original signed cellular boundary map.',
 'The rank8 Schur determinant remains valid on its declared symbol quotient; it cannot replace the lower jet extension.'])

# Integral obstructions are tested at the literal degrees of new producers.
integral=[]
for degree,rank,name in [(3,6,'AS rank6 H1'),(6,8,'K3 rational E8 receiver')]:
 M=degree*matrix.identity(ZZ,rank);D=M.smith_form()[0]
 assert list(D.diagonal())==[degree]*rank
 integral.append(dict(receiver=name,degree=degree,transfer_composite='degree * identity',cokernel_invariants=list(map(int,D.diagonal())),integral_inverse=False,rational_inverse=True))
# Rational equality cannot distinguish (0,1) in Z plus Z/5 from zero.
torsion=dict(module='Z direct_sum Z/5',delta=[0,1],five_delta=[0,0],rationalization_delta=0,integral_delta_nonzero=True)
assert (5*1)%5==0 and 1%5!=0
coeff=dict(transfer_probes=integral,rational_equality_hostile=torsion,
 actual_picard_torsion_order=pic['divisor']['exact_order'],
 guards=['These elementary coefficient probes obstruct an unguarded cast, not the possibility of future integral geometric maps.',
 'The AS projectors are integral over Z_ell only for ell not 3; the displayed maps remain genuine degree3 maps.',
 'Rational CM11 Chow equality does not determine an integral or 5-primary difference.',
 'Original Fermat SNC maps still require their actual boundary matrices, Tate/weight filtrations, compact marks and extension classes.'])

# Raw branch identity on the actual N3 event inverse.
U=PolynomialRing(QQ,names=['u','aa','bb']);u,aa,bb=U.gens();t=aa*u+bb
f=10*t**3-15*t**4+6*t**5-u
assert f.coefficient({u:5})==6*aa**5
assert f.subs({aa:0}).degree(u)==1
machine=dict(raw_branch_polynomial=str(f),degree5_leading_coefficient='6 aa^5',constant_branch_degree=1,
 finite_branch_exact_roots_at_most=5,countably_many_finite_halting_branches='countable exact-agreement set for fixed auxiliaries',
 compact_D3_drift_exponents=[3,3,9],compact_bounded_equivariant_drift='zero by surjectivity and sup norm',
 PDE_zero_drift_requirement='For partial_t b + (b dot grad)b - nu Delta b + grad p = f, b=0 forces f=grad p (with the declared initial and boundary conditions). Any solenoidal forcing component survives as an obstruction.',
 hostile_force='On the flat periodic chart, f=(sin(2pi y),0,0) has nonzero curl and cannot equal a periodic pressure gradient; therefore b=0 cannot solve the prescribed forced equation.',
 guards=['Integer-pair encoded arithmetic and limit/approximation readouts remain eligible; the exact affine raw-output theorem does not exclude them.',
 'The group presentation asphericity concerns degree-one/two algebraic chains and supplies neither forcing nor initialized observation.',
 'A missing actual native evaluator or PDE observation remains an explicit original operand.'])
out=dict(schema='Theory401ContinuityApplicabilityProbes-v1',question_freeze=pin('campaign-code/theory401/continuity-review/applicability_question_freeze_v1.json'),
 inputs=[pin(picard_path),pin('campaign-code/theory401/analytic/metric_gamma_v1.py'),pin('campaign-code/theory401/integral-history/artin-schreier-elliptic-quotients-v1.json')],
 signed_picard_state=cp,full_jet_density=jets,integral_comparison=coeff,initialized_PDE=machine,
 shared_mathematical_families=4,independent_experiment_per_binding=False,root_adoption_required=True,automatic_promotions=0)
pout=OUT/'applicability-probes-output-v2.json';assert not pout.exists();pout.write_text(json.dumps(out,indent=2,default=lambda x: int(x))+'\n')
print('PASS actual signed Picard Choi probes; full actual chart third jets and connection; integral transfer/torsion hostiles; N3 affine output and prescribed-force guards')

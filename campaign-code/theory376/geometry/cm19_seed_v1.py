"""Exact K-cyclic one-seed reduction; no proper cross-cycle is supplied."""
from sage.all import *
import datetime,hashlib,json,pathlib,itertools
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2]
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):p=P/n;assert not p.exists();p.write_bytes(canon(x)+b'\n')
source=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/03-surface.tex')
write('CM19-local-source-before-constructor-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_proposal=pin(P/'question-proposal-seal-v1.json'),actual_written_query=pin(P/'cm19-current-query-v1.json'),primary_source=pin(source),literal_surface_criterion=source.read_text().splitlines()[9:144],construction_not_yet_executed=True,automatic_promotions=0))
E=CyclotomicField(19);zeta=E.gen();eta=zeta+zeta**7+zeta**11;K=NumberField(eta.minpoly(),'e');e=K.gen();embed=K.hom([eta],E)
a=e**3;mp=a.minpoly();assert mp.degree()==6
T=matrix(QQ,6,6,lambda i,j:(a*e**j).list()[i]);Pmat=matrix(QQ,6,6,lambda i,j:(a**j).list()[i]);assert Pmat.det()!=0
M=matrix(QQ,18,18,lambda i,j:(eta*zeta**j).list()[i]);assert all(x in ZZ for x in M.list());assert M.det()!=0
s=sum(kronecker(k,19)*zeta**k for k in range(1,19));sk=embed.preimage(s);tau=(1+sk)/2
Lbasis=matrix(QQ,6,6,lambda i,j:(e**(j//2)*(1 if j%2==0 else sk)).list()[i]);assert Lbasis.det()!=0
def matjson(m):return [[str(x)for x in r]for r in m.rows()]
tests=[]
for z in [K(1),e,e**2,1+e+e**4,sk,QQ(1)/3+e/5]:
 Mz=matrix(QQ,6,6,lambda i,j:(z*e**j).list()[i]);orb=matrix(QQ,6,6,lambda i,j:(z*a**j).list()[i]);assert orb==Mz*Pmat;assert orb.det()==z.norm()*Pmat.det()!=0
 coeff=[]
 for r in range(3):
  v=orb.solve_right(vector(QQ,(e**r).list()));assert sum(v[j]*a**j*z for j in range(6))==e**r;coeff.append([str(t)for t in v])
 tests.append(dict(seed_K_coordinates=[str(t)for t in z.list()],orbit_det=str(orb.det()),norm=str(z.norm()),three_target_coefficients=coeff))
# Exact projectors on cohomology, supplied by rational combinations of graphs.
R=PolynomialRing(QQ,'u');u=R.gen()
qC=prod((u-2**i)/(2-2**i)for i in [0,2]);qB=prod((u-2**i)/(8-2**i)for i in range(19)if i!=3)
assert [qC(2**i)for i in range(3)]==[0,1,0]
assert [qB(2**i)for i in range(19)]==[0,0,0,1]+[0]*15
# New independent Jacobi-sum quotient-type search, all nonzero triples modulo19.
phi={1,2,4,5,7,8,9,13,16};triples=[];types={}
for aa in range(1,19):
 for bb in range(1,19):
  cc=(-aa-bb)%19
  if cc==0:continue
  tp=frozenset(k for k in range(1,19)if (k*aa)%19+(k*bb)%19+(k*cc)%19==19)
  assert len(tp)==9;types.setdefault(tuple(sorted(tp)),[]).append([aa,bb,cc])
  if tp==phi:triples.append([aa,bb,cc])
galois_matches=[]
for scalar in range(1,19):
 t=tuple(sorted((scalar*x)%19 for x in phi))
 if t in types:galois_matches.append(dict(scalar=scalar,triples=types[t]))
# complete two-tensor sign test excludes cross divisors and makes mixed projector essential.
labels=[pow(2,j,19)for j in range(18)];v=[1 if k in phi else -1 for k in labels];chi=[(-1)**j for j in range(18)]
cross_divisor=[]
for ci in [0,1]:
 for bi in range(18):
  if all(chi[(j+ci)%18]+v[(j+bi)%18]==0 for j in range(18)):cross_divisor.append([ci,bi])
assert not cross_divisor
out=dict(schema='Theory376CM19OneSeedCyclicProducerReduction-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_first=pin(P/'CM19-local-source-before-constructor-v1.json'),inputs=[pin(ROOT/'campaign-code/theory374/geometry/primitive-CM19-polarization-Hodge-supports-v1.json'),pin(ROOT/'campaign-code/theory375/geometry/CM19-determinant-elliptic-reduction-v1.json'),pin(ROOT/'campaign-code/theory375/geometry/CM19-elliptic-cross-CH2-receiver-v1.json')],eta_minpoly=str(e.minpoly()),eta_cubed_minpoly=str(mp),K_degree=6,eta_norm=str(e.norm()),eta_cubed_norm=str(a.norm()),eta_power_basis_integral_endomorphism_matrix=matjson(M),eta_endomorphism_degree=str(M.det()),D_action='[eta]^*|D = multiplication by eta^3 because eta lies in K and D=det_K H1(B)',D_action_matrix=matjson(T),Krylov_change_of_basis=matjson(Pmat),Krylov_determinant=str(Pmat.det()),Krylov_inverse=matjson(Pmat.inverse()),L_basis=['1','eta','eta^2'],L_rational_basis_matrix=matjson(Lbasis),L_rational_basis_det=str(Lbasis.det()),quadratic_s_coordinates=[str(t)for t in sk.list()],tau_coordinates=[str(t)for t in tau.list()],universal_nondegeneracy='det([z,eta^3 z,...,eta^15 z])=Norm_K/Q(z)*det([1,eta^3,...,eta^15]); nonzero for every z in K^times',exact_seed_examples=tests,cohomological_projectors=dict(C_q1=str(qC),B_q3=str(qB),graph_operations_only=True,full_Chow_idempotence_not_claimed=True,nonzero_class_condition='(q1([2]_C^*) q3([2]_B^*)) cl(Gamma) != 0',all_divisor_products_rejected=True),Jacobi_sum_curve_type_probe=dict(modulus=19,triples_tested=18*17,distinct_types=len(types),all_types_and_triples=[dict(type=list(k),triples=v)for k,v in sorted(types.items())],literal_matches=triples,Galois_matches=galois_matches,scope='Direct cyclotomic degree19 three-branch cyclic Fermat quotient H1 factors only. Not all curves, covers, correspondences, higher Fermat powers or unrestricted constructions.'),cross_divisor_supports=cross_divisor,conditional_conclusion='One actual proper rational Gamma in CH2(C x B) with nonzero mixed (1,3) projection generates all six rational mixed H4 directions by eta-endomorphism pullbacks. Its exact marked z determines three rational combinations giving f_1,f_eta,f_eta2.',seed_cycle_supplied=False,actual_CH2_CxB=False,actual_CH3_B=False,physical_CM19_integral_marking_supplied=False,all15_hard_gates_open=True,automatic_promotions=0,native_ports=0,full_parent_closed=False)
write('CM19-one-seed-cyclic-producer-reduction-v1.json',out)
print(json.dumps(dict(status='PASS',eta_minpoly=str(e.minpoly()),eta_cubed_minpoly=str(mp),cyclic_determinant=str(Pmat.det()),isogeny_degree=str(M.det()),seed_examples=len(tests),Jacobi_types=len(types),Jacobi_Galois_matches=len(galois_matches),actual_CH2_seed=False)))

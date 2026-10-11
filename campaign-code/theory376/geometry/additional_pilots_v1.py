from sage.all import *
import pathlib,json,hashlib
P=pathlib.Path(__file__).resolve().parent
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert (P/'before-constructor-seal-v1.json').exists()
E=CyclotomicField(19);z=E.gen();eta=z+z**7+z**11;metric=eta*eta.conjugate();assert metric.minpoly().degree()==3
M=matrix(ZZ,18,18,lambda i,j:(eta*z**j).list()[i]);S=M.smith_form()[0];smith=[int(abs(S[i,i]))for i in range(18)];assert prod(smith)==343
order=matrix(GF(2),M).multiplicative_order()
R=PowerSeriesRing(ZZ,'x',default_prec=8);x=R.gen();f=x+x*x;inverse=R([0,1,-1,2,-5,14,-42,132]);assert f(inverse)==x+O(x**8)
jets=[]
for m in [-2,-1,2,3,7]:
 g=f(m*inverse);assert g[1]==m and g[2]==m*m-m and g[3]==2*m-2*m*m
 jets.append(dict(m=m,conjugated=str(g),linear_symbol=m,cubic_coefficient=int(g[3])))
out=dict(schema='Theory376GeometryAuxiliaryGuardPilots-v1',source_first=pin(P/'before-constructor-seal-v1.json'),CM19_eta=dict(kernel_abstract_abelian_Smith=smith,isogeny_degree=343,mod2_spin_torsor_linear_order=int(order),Rosati_eta_bar_eta_minpoly=str(metric.minpoly()),metric_similitude=False,explanation='For the actual CM polarization Rosati on E is conjugation. eta*eta_bar has degree3, so the isogeny is not a scalar metric similitude. Odd determinant makes its mod2 spin action invertible, but supplies no Floer branes or Hamiltonian correspondence.'),integral_cyclic_basis_guard=dict(index=391363,factorization=str(factor(391363)),scope='Index of Z[eta^3] powers in the eta power-basis lattice; not automatically the full ring of integers or physical cycle-image index.'),full_jet_coordinate_change=dict(chart='f(x)=x+x^2',formal_inverse=str(inverse),integer_chart_inverse=True,examples=jets,general_cubic='2m(1-m)',scope='One-dimensional formal coordinate change over Z through order7. Analytic chart/global metric/EML/Floer comparison not inferred.'),derived_limit_guard=dict(tower='Z <-times2- Z <-times2- ...',ordinary_limit=0,derived_lim1='Z_2/Z',proof='The product coboundary Delta(a)_n=a_n−2a_(n+1) has cokernel Z2/Z via sum2^n b_n modulo Z. Recursive division constructs the kernel/cokernel identification; surjectivity follows binary digits. The compatible limit is divisible by all powers2, hence0.',scope='Exact abelian-group tower. No filtered-prismatic, solid or native realization map is supplied.'),automatic_promotions=0,native_ports=0,full_parent_closed=False)
(P/'auxiliary-guard-pilots-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',metric_minpoly=str(metric.minpoly()),spin_order=int(order),kernel=smith,cyclic_index_factorization=str(factor(391363)))))

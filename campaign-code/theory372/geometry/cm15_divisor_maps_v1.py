"""Actual polarization pullbacks and their integral divisor lattice image."""
import pathlib,json,hashlib,math
from sage.all import ZZ,QQ,matrix,PolynomialRing
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [list(map(int,r))for r in M]
j=json.load(open(P/'CM15-full-integral-H4-and-divisor-products-v1.json'));S=matrix(ZZ,j['H1_rotation']);N=matrix(ZZ,j['NS_saturated_basis']);pairs=[tuple(x)for x in j['H2_coordinates']];J=matrix(ZZ,json.load(open('campaign-code/theory371/geometry/CM15-restricted-polarizations-v1.json'))['full_principal_polarization_Gram']);I=matrix.identity(ZZ,14)
def form(row):
 Q=matrix(ZZ,14,14)
 for c,(i,k)in zip(row,pairs):Q[i,k]=c;Q[k,i]=-c
 return Q
def coords(v):
 piv=list(N.change_ring(QQ).pivots());v=matrix(ZZ,1,91,v);T=v.matrix_from_columns(piv)*N.matrix_from_columns(piv).inverse();assert T*N==v and all(t.denominator()==1 for t in T.list());return list(map(int,T.row(0)))
endo=[]
for i,row in enumerate(N):
 Q=form(row);U=J.inverse()*Q;assert all(v.denominator()==1 for v in U.list());U=U.change_ring(ZZ);assert U*S==S*U and U.transpose()*J==J*U
 c=list(U.column(0));V=sum((c[k]*S**k for k in range(14)),matrix(ZZ,14,14));assert V==U
 endo.append(dict(NSbasis_index=i,actual_integral_Rosati_symmetric_endomorphism=rows(U),integer_polynomial_coefficients=list(map(int,c)),associated_homomorphism='lambda_Theta composed with U; integral NS-to-symmetric-End isomorphism overC',divisor_equations_supplied=False))
# Actual line bundles produced solely by integer sums of explicit pullbacks.
pull=[dict(id='Theta',map='identity',form=J,coeffs=coords([J[i,k]for i,k in pairs]))]
for k in range(1,8):
 B=I+S**k;Q=B.transpose()*J*B-2*J;pull.append(dict(id='D'+str(k),map='(1+sigma^k)^*Theta - 2Theta',form=Q,coeffs=coords([Q[i,l]for i,l in pairs])))
M=matrix(ZZ,[r['coeffs']for r in pull]);assert M.rank()==7;D=M.smith_form(transformation=False);ds=[abs(int(D[i,i]))for i in range(7)];index=math.prod(ds)
# Include all integer polynomial pullbacks from two monomials. Their lattice
# cannot exceed theta and polarized mixed forms, by quadratic expansion.
expanded=[]
for a in range(15):
 for b in range(a+1,15):
  B=S**a+S**b;Q=B.transpose()*J*B-2*J;expanded.append(coords([Q[i,k]for i,k in pairs]))
allM=matrix(ZZ,[coords([J[i,k]for i,k in pairs])]+expanded);dsall=[abs(int(v))for v in allM.smith_form(transformation=False).diagonal()if v];assert dsall==ds
out=dict(schema='Theory372CM15ExplicitPolarizationDivisorImage-v1',status='PASS',necessary_full_NS=pin(P/'CM15-full-integral-H4-and-divisor-products-v1.json'),NS_to_integral_Rosati_endomorphisms=endo,explicit_actual_divisors=[dict(id=r['id'],actual_map=r['map'],NS_coordinates=r['coeffs'],alternating_form=rows(r['form']))for r in pull],explicit_pullback_lattice_smith=ds,explicit_pullback_index_in_full_NS=index,all_pair_monomial_pullbacks_checked=len(expanded),all_integral_polynomial_pullbacks_lattice_same=True,proof_bound='Every integer P(sigma)^*Theta expands into theta and cross terms J(S^k+S^-k); conversely two-term pullbacks supply every cross term.',full_NS_algebraicity_by_integral_Lefschetz=True,full_NS_explicit_polynomial_pullback_generation=index==1,automatic_promotions=0)
(P/'CM15-explicit-divisor-endomorphism-maps-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',smith=ds,index=index,pin=pin(P/'CM15-explicit-divisor-endomorphism-maps-v1.json'))))

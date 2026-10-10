"""NEW full integral H4, integral NS products, and exceptional gluing."""
import pathlib,json,itertools,hashlib,math,datetime
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ram(k):return {1:1,3:-2,5:-4,15:8}[math.gcd(k,15)]
def asrows(M):return [list(map(int,r))for r in M]
def transform(M,B):
 piv=list(B.change_ring(QQ).pivots());T=M.matrix_from_columns(piv)*B.matrix_from_columns(piv).inverse();assert T*B==M;return T
def saturation(M):
 B=M.row_module().saturation().basis_matrix();D=B.smith_form(transformation=False);assert [abs(int(D[i,i]))for i in range(B.nrows())]==[1]*B.nrows();T=transform(M,B);assert all(a.denominator()==1 for a in T.list());return B,T
def lattice_index(M,B):
 T=transform(M,B);assert all(a.denominator()==1 for a in T.list());D=T.change_ring(ZZ).smith_form(transformation=False);ds=[abs(int(D[i,i]))for i in range(B.nrows())];assert all(ds);return ds,math.prod(ds)
pairs=list(itertools.combinations(range(14),2));fours=list(itertools.combinations(range(14),4));pidx={p:i for i,p in enumerate(pairs)}
# Trace rows in the inherited Betti marking.  H2 invariants have opposite pairs.
raw=[];rawmeta=[]
for a in [1,3,5]:
 b=15-a
 for k in range(1,8):
  r=[ram(k+a*i+b*j)-ram(k+a*j+b*i)for i,j in pairs]
  if any(r):raw.append(r);rawmeta.append(dict(label_pair=[a,b],coefficient_power=k))
R=matrix(ZZ,raw);assert R.rank()==7
N,Ncoef=saturation(R)
print('Actual integral NS lattice rank7 saturated in91 coordinates',flush=True)
# Wedge all seven integral divisor classes, retaining squares and orientation.
products=[];product_labels=[]
def wedge(a,b):
 out=[]
 for i,j,k,l in fours:
  v=a[pidx[i,j]]*b[pidx[k,l]]-a[pidx[i,k]]*b[pidx[j,l]]+a[pidx[i,l]]*b[pidx[j,k]]+a[pidx[k,l]]*b[pidx[i,j]]-a[pidx[j,l]]*b[pidx[i,k]]+a[pidx[j,k]]*b[pidx[i,l]]
  out.append(v)
 return out
for i in range(7):
 for j in range(i,7):products.append(wedge(N.row(i),N.row(j)));product_labels.append([i,j])
D=matrix(ZZ,products);assert D.rank()==21
Ds,Dcoef=saturation(D);dd,di=lattice_index(D,Ds)
# Integral divided-square classes are numerical controls, NOT automatically cycles.
sq=[matrix(ZZ,1,1001,products[product_labels.index([i,i])]).row(0)/2 for i in range(7)]
assert all(v.denominator()==1 for row in sq for v in row)
Ddiv=matrix(ZZ,list(D.rows())+sq);divsmith,divindex=lattice_index(Ddiv,Ds)
print('Divisor product rank21 index',di,'adding divided squares index',divindex,flush=True)
exc=json.load(open('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'));E=matrix(ZZ,exc['joint_saturated_exceptional_basis']);assert E.rank()==12
M=matrix(ZZ,list(Ds.rows())+list(E.rows()));assert M.rank()==33
H,Hcoef=saturation(M);hs,hi=lattice_index(M,H)
ordinary=matrix(ZZ,list(D.rows())+list(E.rows()));os,oi=lattice_index(ordinary,H)
print('Whole rank33 saturation; divisor-vs-exceptional joint gluing index',hi,'ordinary product+exceptionals',oi,flush=True)
# Every full-lattice row remains fixed by S's induced exterior action.  Verify
# without materializing a1001-by1001 matrix: companion columns are sparse.
S=matrix(ZZ,14,14)
for j in range(13):S[j+1,j]=1
for i in range(14):S[i,13]=-1
def exterior_pull(row,degree,coordinates):
 idx={c:i for i,c in enumerate(coordinates)};out=[]
 for c in coordinates:
  opts=[[(i,int(S[i,j]))for i in range(14)if S[i,j]]for j in c];value=0
  for term in itertools.product(*opts):
   iseq=[i for i,v in term]
   if len(set(iseq))<degree:continue
   sign=(-1)**sum(iseq[a]>iseq[b]for a in range(degree)for b in range(a+1,degree));value+=sign*math.prod(v for i,v in term)*row[idx[tuple(sorted(iseq))]]
  out.append(value)
 return out
assert all(exterior_pull(row,2,pairs)==list(row)for row in N)
assert all(exterior_pull(row,4,fours)==list(row)for row in H)
# Theta in this actual principal-polarization marking has adjacent skew Gram.
pol=json.load(open('campaign-code/theory371/geometry/CM15-restricted-polarizations-v1.json'));J=matrix(ZZ,pol['full_principal_polarization_Gram']);theta=matrix(ZZ,1,91,[J[i,j]for i,j in pairs]);tc=transform(theta,N);assert all(v.denominator()==1 for v in tc.list())
theta2=matrix(ZZ,1,1001,wedge(theta.row(0),theta.row(0)));td=theta2/2;assert all(v.denominator()==1 for v in td.list());tcoord=transform(td,Ds);assert all(v.denominator()==1 for v in tcoord.list())
# Exact backward rational maps and integer forward maps provide saturation proofs.
out=dict(schema='Theory372CM15FullIntegralHodgeAndDivisorLattices-v1',status='PASS',before_constructor=pin(P/'before-constructor-seal-v1.json'),time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),actual_carrier='A15=Jac(y^2=x^15-1), genus7, inherited physical integral14-cycle basis',H1_rotation=asrows(S),H2_coordinates=[list(x)for x in pairs],H4_coordinates=[list(x)for x in fours],NS_raw_traces=raw,NS_raw_trace_parameters=rawmeta,NS_rank=7,NS_saturated_basis=asrows(N),NS_raw_to_saturated=asrows(Ncoef),NS_saturated_to_raw=[[str(v)for v in row]for row in transform(N,R.row_module().basis_matrix())],NS_authority='Integral Hodge(1,1) lattice; integral Lefschetz(1,1) supplies existence of actual line bundles overC, not explicit equations',divisor_product_labels=product_labels,all28_divisor_products=asrows(D),divisor_product_rank=21,divisor_saturated_basis=asrows(Ds),divisor_product_to_saturation=asrows(Dcoef),divisor_product_smith=dd,divisor_product_saturation_index=di,divided_square_lattice_smith=divsmith,divided_square_lattice_index=divindex,divided_square_rows=asrows(matrix(ZZ,sq)),divided_squares_automatically_algebraic=False,exceptional_necessary_input=pin('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'),joint_divisor_exceptional_raw_basis=asrows(M),joint_gluing_smith=hs,joint_gluing_index=hi,whole_integral_H4_rank=33,whole_saturated_H4_basis=asrows(H),joint_to_whole=asrows(Hcoef),whole_to_joint=[[str(v)for v in row]for row in transform(H,M)],ordinary_products_plus_saturated_exceptionals_smith=os,ordinary_products_plus_saturated_exceptionals_index=oi,theta_NS_coordinates=[str(v)for v in tc.row(0)],theta_divided_square_in_divisor_saturation=[str(v)for v in tcoord.row(0)],theta2_half_integral=True,theta2_half_cycle_not_supplied=True,all_NS_and_H4_rows_S_invariant_exact=True,exceptional_CH2_cycles_supplied=False,standing_Hodge_gate_discharged=False,automatic_promotions=0)
(P/'CM15-full-integral-H4-and-divisor-products-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='PASS',NSrank=7,divisor_rank=21,H4rank=33,divisor_product_index=di,divided_square_index=divindex,joint_gluing_index=hi,ordinary_plus_exceptional_index=oi,pin=pin(P/'CM15-full-integral-H4-and-divisor-products-v1.json'))))

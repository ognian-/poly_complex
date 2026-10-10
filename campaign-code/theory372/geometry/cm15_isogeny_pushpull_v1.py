"""Actual integral H4 pullback/transfer along factor addition, full lattice."""
import pathlib,json,itertools,hashlib,math,datetime
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [list(map(int,r))for r in M]
def coeffs(V,B):
 piv=list(B.change_ring(QQ).pivots());T=V.matrix_from_columns(piv)*B.matrix_from_columns(piv).inverse();assert T*B==V;return T
j=json.load(open(P/'CM15-full-integral-H4-and-divisor-products-v1.json'));H=matrix(ZZ,j['whole_saturated_H4_basis']);G=matrix(ZZ,json.load(open('campaign-code/theory371/geometry/CM15-integral-factor-gluing-v1.json'))['integral_sum_basis']);degree=abs(int(G.det()));assert degree==2025
coords=[tuple(c)for c in j['H4_coordinates']];ci={c:i for i,c in enumerate(coords)}
def exterior_action(B):
 # B has columns the target H1-coordinate pullbacks.  Wedge their entries
 # using incremental oriented dictionaries, independent of determinant minors.
 opts=[[(a,B[a,k])for a in range(14)if B[a,k]]for k in range(14)];out=matrix(B.base_ring(),1001,1001)
 for i,c in enumerate(coords):
  terms={():B.base_ring()(1)}
  for k in c:
   nxt={}
   for old,v in terms.items():
    for a,b in opts[k]:
     if a in old:continue
     key=tuple(sorted(old+(a,)));sg=(-1)**sum(t>a for t in old);nxt[key]=nxt.get(key,0)+sg*v*b
   terms={q:v for q,v in nxt.items()if v}
  for q,v in terms.items():out[i,ci[q]]=v
 return out
# Pullback a covector along H1 inclusion G^t is G times its column.
C=exterior_action(G);V=H*C;assert V.rank()==33
B=V.row_module().saturation().basis_matrix();assert B.nrows()==33
pull=coeffs(V,B);assert all(v.denominator()==1 for v in pull.list());pull=pull.change_ring(ZZ)
print('actual integral factor H4 lattice and pullback built',flush=True)
Cback=exterior_action(G.inverse());transfer=degree*Cback;assert all(v.denominator()==1 for v in transfer.list());transfer=transfer.change_ring(ZZ)
# Checking all1001 basis composition entries is legitimate new proof input,
# not a trust replay. Use sparse exact multiplication.
assert C*transfer==degree*matrix.identity(ZZ,1001)
W=B*transfer;push=coeffs(W,H);assert all(v.denominator()==1 for v in push.list());push=push.change_ring(ZZ)
assert pull*push==degree*matrix.identity(ZZ,33) and push*pull==degree*matrix.identity(ZZ,33)
pds=[abs(int(v))for v in pull.smith_form(transformation=False).diagonal()];qds=[abs(int(v))for v in push.smith_form(transformation=False).diagonal()]
# Literal determinant-minor reconstruction on preselected sparse+dense columns.
checks=[]
for i,k in [(0,0),(0,15),(111,247),(352,649),(500,899),(1000,1000)]:
 value=G.matrix_from_rows_and_columns(coords[k],coords[i]).det();assert value==C[i,k]
 back=degree*G.inverse().matrix_from_rows_and_columns(coords[k],coords[i]).det();assert back==transfer[i,k]
 checks.append(dict(old_coordinate=i,new_coordinate=k,pullback=int(value),transfer=int(back)))
full=matrix(QQ,j['whole_to_joint']);ix=next(i for i,r in enumerate(full)if any(v.denominator()>1 for v in r));r=full.row(ix);assert math.lcm(*(int(v.denominator())for v in r))==5
out=dict(schema='Theory372ActualCM15FullH4IsogenyPushPull-v1',status='PASS',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),necessary_whole_lattice=pin(P/'CM15-full-integral-H4-and-divisor-products-v1.json'),actual_addition_map='f:X3 times X5 times X15 -> A15; factors are saturated connected actual abelian subvarieties',homology_source_to_target=rows(G.transpose()),actual_degree=degree,pullback_H4_rows_on_factor_product=rows(V),factor_product_saturated_H4_basis=rows(B),full_H4_pullback_matrix=rows(pull),full_H4_pushforward_matrix=rows(push),pullback_smith=pds,pushforward_smith=qds,pullback_integral_index=math.prod(pds),pushforward_integral_index=math.prod(qds),exact_push_pull_identity='pull*push=push*pull=2025I33; entire exterior1001-dimensional integral matrices C*transfer=2025I1001',independent_selected_minor_checks=checks,explicit_cross_piece_Z5_generator=dict(whole_basis_index=ix,actual_integral_1001_coordinates=j['whole_saturated_H4_basis'][ix],five_times_generator_in_divisor_plus_exceptional_basis=[int(5*v)for v in r],whole_to_joint_coefficients=[str(v)for v in r],divisor_coordinates=len(j['divisor_saturated_basis']),exceptional_coordinates=12,cycle_algebraicity_not_supplied=True),pushforward_variance='degree4 cohomological finite-cover transfer, same degree codimension2 Chow push for dimension7 source and target',pullback_variance='cohomological pullback and flat Chow pullback, degree4 retained',polarization_types=[[5],[3,3],[1,1,3,15]],integral_dual_inverse_claimed=False,native_standing_target_map=False,automatic_promotions=0)
(P/'CM15-full-H4-isogeny-pushpull-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',degree=degree,pullback_smith=pds,pushforward_smith=qds,pin=pin(P/'CM15-full-H4-isogeny-pushpull-v1.json'))))

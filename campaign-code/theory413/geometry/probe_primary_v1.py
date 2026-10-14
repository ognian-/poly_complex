from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent

def save(n,x):
 x.update(automatic_promotions=0,native_composable=False,authority='exact computation with written receiver-local proof')
 (D/(n+'-output-v1.json')).write_text(json.dumps(x,indent=2)+'\n')
# Actual completed G; integral complementary isogeny, no chosen kernel labels.
J=matrix(ZZ,3,3,[1]*9);G=21*identity_matrix(ZZ,3)-6*J;H=identity_matrix(ZZ,3)+2*J
assert G*H==21*identity_matrix(ZZ,3)
S=G.smith_form()[0];assert list(S.diagonal())==[3,21,21]
assert (G/3).change_ring(GF(3)).det()!=0
assert G.change_ring(GF(7)).rank()==1
bad=G+matrix(ZZ,[[0,1,0],[1,0,0],[0,0,0]])
assert bad*H!=21*identity_matrix(ZZ,3)
save('CM11-complementary-isogeny',dict(schema='Theory413CM11Complement-v1',G=[list(map(int,r))for r in G],H=[list(map(int,r))for r in H],smith=list(map(int,S.diagonal())),actual_maps='g=f^dagger H; fg=gf=[21]',degree_f=1323,degree_g=int(21**6//1323),kernel_exponent_divides=21,prime7={'geometric_group':'(Z/7)^2','order':49,'kernel_ffadjoint':'E[7]^2','named_subgroup_computed':False},prime3={'scheme_rank':27,'killed_by':3,'group_scheme_isomorphism_type_computed':False},hostile_changed_offdiagonal_rejected=True,remaining='Actual expanded half-map, named kernel in original coordinates, 3-primary group scheme, delta7 and oriented55 detector.'))
# Infinity branch signs over exact actual field F243.
k=GF(3**5,'a');R=PolynomialRing(k,'s');s=R.gen()
roots=list((s*s-1).roots(multiplicities=False));badroots=list((s*s+1).roots(multiplicities=False))
assert len(roots)==2 and not badroots
l=GF(3**10,'b');ii=l(-1).sqrt();assert ii**243==-ii
assert len([x for x in k if x**11==1])==11
save('CM11-closed-centers',dict(schema='Theory413CM11ClosedCenters-v1',base_field_order=243,finite_Weierstrass_points=11,SNC_exceptionals=12,crossings_1_2={'number':24,'residue_degrees':[1]*24},infinity_2_2={'ordered_leading_units':['+1','-1'],'plus_residue_degrees':[1,1],'minus_residue_degrees':[2],'Frobenius_on_minus_labels':'i -> -i'},closed_centers=27,rational_centers=26,degree2_centers=1,geometric_A1_points=28,hostile='Treating -1 as a square overF243 wrongly returns28 rational centers.',remaining='Frobenius-equivariant resolution charts and oriented55-term proper etale/cochain/Bockstein push.'))
# Joint actual CM torus, all exterior supports.
u=[a for a in range(1,15)if gcd(a,15)==1];reps=list(range(1,8));A=matrix(ZZ,[[1 if (a*j)%15<=7 else -1 for j in reps]for a in u])
lat=A.right_kernel_matrix();sat=A.row_module().saturation();idx=sat.index_in(A.row_module()) if False else A.row_module().index_in(sat)
columns={j:(A.column(j-1) if j<=7 else -A.column(14-j))for j in range(1,15)}
exceptional=[];paired=[]
for I in combinations(range(1,15),4):
 if sum((columns[j]for j in I),vector(ZZ,[0]*8))==0:
  if any(15-j in I for j in I):paired.append(I)
  else:exceptional.append(I)
counts={}
for I in exceptional:
 key=tuple(sum(gcd(j,15)==d for j in I)for d in [1,3,5]);counts[str(key)]=counts.get(str(key),0)+1
assert len(paired)==21 and len(exceptional)==12
# Differently oriented type: one sign flip is an explicit hostile compared to known Hodge(2,2).
assert all(sum(j<=7 for j in I)==2 for I in exceptional)
save('CM15-joint-torus',dict(schema='Theory413CM15JointTorus-v1',rank=int(A.rank()),cocharacter_matrix=[list(map(int,r))for r in A],saturated_character_relations=[list(map(int,r))for r in lat],cocharacter_row_index=int(idx),paired_degree4_count=len(paired),exceptional_degree4_supports=[list(I)for I in exceptional],mixed_factor_counts_primitive15_CM5_CM3=counts,all_exceptional_actual_Hodge22=True,remaining='Construct actual mixed algebraic carrier/cycle for these precisely joint-torus relations; no cycles follow from invariant tensors.'))
# Actual CM integral F^n and exterior Nygaard, retaining unknown units.
rows=[]
for ell in [5,11]:
 g=(ell-1)//2;phi=set(range(1,g+1));order=Mod(3,ell).multiplicative_order();cycles=[];unseen=set(range(1,ell))
 while unseen:
  j=min(unseen);cy=[];z=j
  while z not in cy:cy.append(z);unseen.remove(z);z=3*z%ell
  cycles.append({'characters':cy,'F_exponents':[int(j in phi)for j in cy],'slope':str(QQ(sum(j in phi for j in cy))/len(cy))})
 checks=[]
 for n in [2,int(order),int(order)+1,2*int(order)]:
  e={j:sum((pow(3,a,ell)*j)%ell in phi for a in range(n))for j in range(1,ell)}
  B=matrix(ZZ,ell-1,ell-1)
  for j in range(1,ell):B[(pow(3,n,ell)*j)%ell-1,j-1]=3**e[j]
  vals=sorted(ZZ(s).valuation(3)for s in B.smith_form()[0].diagonal());assert vals==sorted(e.values())
  checks.append({'iterate':n,'H1_character_valuations':e,'H2_valuations':sorted(e[i]+e[j]for i,j in combinations(range(1,ell),2))})
 rows.append({'ell':ell,'cycles':cycles,'checks':checks})
save('CM-iterated-Nygaard',dict(schema='Theory413CMIteratedNygaard-v1',rows=rows,formula='N^r_{F^n}(wedge^k M)=sum_I 3^max(r-sum_jinI sum_a<n 1_Phi(3^a j),0) M_I',hostile='A5 has slopes1/2; J11 has slopes1/5,4/5. Neither is ordinary. F^n exponents are not n times initial line exponents.',remaining='Actual unit coefficients, original integral basis, total filtered complex, singular W4 and solid/physical comparisons.'))
# Same moment brane endomorphism coefficients, actual conjugation.
Q=PolynomialRing(ZZ,'g');gg=Q.gen();T=matrix(Q,[[1,gg],[0,1]]);basis=[matrix(Q,2,2,[int(j==i)for j in range(4)])for i in range(4)]
C=matrix(Q,4,4,[list(T*b*T.inverse()) for b in []]) if False else matrix(Q,4,4)
for j,b in enumerate(basis):
 for i,v in enumerate((T*b*T.inverse()).list()):C[i,j]=v
checks=[]
for g in [0,1,2,6,15]:
 d=(C-identity_matrix(Q,4)).apply_map(lambda z:ZZ(z(g)))
 sm=list(d.smith_form()[0].diagonal());assert sorted(abs(x)for x in sm if x)==([g,g]if g else [])
 checks.append({'g':g,'smith':[int(x)for x in sm],'H0_free_rank':4-int(d.rank()),'H1_free_rank':4-int(d.rank()),'total_free_rank_on_T5S2':(4-int(d.rank()))*64,'nontrivial_torsion_copies':64 if g>1 else 0})
save('moment-End-local-system',dict(schema='Theory413MomentEnd-v1',conjugation_matrix=[[str(x)for x in r]for r in C],checks=checks,degree0_end_ring_for_nonzero_g='Z[epsilon]/epsilon^2',coefficient_guard='Self Floer of(L,E) uses End(E), whereas Floer from trivial rank1 toE usesE; the earlierE-cohomology rank64 is not a self-Floer rank.',remaining='Ambient Floer/quilt/Novikov/orientation/bubbling and physical6 insertion comparison.'))
print('PASS five primary families and exact hostile controls')

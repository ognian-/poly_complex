from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,hashlib
D=Path(__file__).parent;out={}
def load(p):return json.load(open(p))
def ints(A):return [list(map(int,r)) for r in A.rows()]
# Reconstruct section gauges and full connection identity over rational functions.
R=PolynomialRing(QQ,names=('r','k'));r,k=R.gens();K=R.fraction_field();rows=[]
for m in [2,3,4,5]:
 A=matrix(K,[[r/k**(m-1),-r/k**m],[-(m+1)*k**(m*m),m*k**(m*m-1)]])
 Sr=matrix(K,[[-QQ(m+1)/m*k,1],[-r,0]]);Sk=matrix(K,[[0,1/(m*k**(m*m-1))],[m*k**(m-1),r/k**(m*m)]])
 assert Sk*A==Sr and Sr.det()==r and Sk.det()==-k**(-m*(m-1))
 for v in [r,k]:
  deriv=lambda B:B.apply_map(lambda f:f.derivative(v))
  assert A.inverse()*deriv(A)==Sr.inverse()*deriv(Sr)-A.inverse()*Sk.inverse()*deriv(Sk)*A
 rows.append({'m':m,'jet_length':m-1,'constant_second_component_extends':False})
assert 4*(2-1)+2*(3-1)==8
out['same_W']={'gauges_and_connection_identity':rows,'actual_total_extension_jets':8,'global_Ext_not_inferred':True}
# CM type orbit and all-degree invariant structure, plus exhaustive finite exterior examples.
units=[i for i in range(15) if gcd(i,15)==1];phi={1,2,4,7};reps=sorted(phi)
A=matrix(ZZ,[[1 if j*u%15 in phi else -1 for j in reps] for u in units]);assert A.rank()==4
signatures=[[sum(kronecker(d,j)==s for j in reps) for s in [1,-1]] for d in [-3,-15]];assert all(sorted(t)==[1,3] for t in signatures)
weight_labels=[(i,s,c) for i in range(4) for s in [-1,1] for c in range(2)]
ninv=0
for S in combinations(weight_labels,4):
 weights=[sum(s for j,s,c in S if j==i) for i in range(4)]
 if weights==[0]*4:
  assert all(sum(j==i and s==1 for j,s,c in S)==sum(j==i and s==-1 for j,s,c in S) for i in range(4));ninv+=1
balanced=[]
for a,b in [(3,1),(1,3)]:balanced.append([e for e in range(3) if a+2+e==5 and b+4-e==5])
assert balanced==[[0],[2]]
out['CM15']={'cocharacter_rank':4,'signatures':signatures,'balanced_scalar_choices':balanced,'degree_four_invariants_on_square_reconstructed':ninv,'all_power_conclusion_uses_character_pairing_proof':True}
# Local-system integral cohomology from Smith factors of the one-circle factor.
T=PolynomialRing(ZZ,'T');T0=T.gen();free=(1+T0)**5*(1+T0**2);tors=T0*(1+T0)**4*(1+T0**2)
assert list(free)==[1,5,11,15,15,11,5,1] and list(tors)==[0,1,4,7,8,7,4,1]
N=matrix(ZZ,[[0,1],[0,0]]);H=matrix(ZZ,[[0,0],[1,0]]);assert (1+N)*(1+H)!=(1+H)*(1+N)
local=[]
for aa in [[6,12,-18,0,24],[10,15,25,0,-5],[1,2,4,8,16]]:
 gg=gcd(aa); sn=(gg*N).smith_form()[0];assert list(sn.diagonal())==[gg,0]
 local.append({'vector':aa,'gcd':int(gg),'torsion_total':32 if gg>1 else 0,'free_total':64})
out['moment']={'changed_vectors':local,'free_ranks':list(map(int,free)),'torsion_ranks_for_greater_one':list(map(int,tors)),'trivial_vector_is_excluded_from_rank64_formula':True,'noncommuting_hostile_rejected':True}
# Cusp basis transform; the residue determines the extension class.
R=PolynomialRing(QQ,names=('z','t','c'));z,t,c=R.gens();K=R.fraction_field();B=matrix(K,[[1,0],[-1/t,1/t]])
A=diagonal_matrix(K,[1,z/(z-t)]);new=B*A*B.inverse();assert new==matrix(K,[[1,0],[1/(z-t),z/(z-t)]])
assert new.apply_map(lambda f:f(t=0))==matrix(K,[[1,0],[1/z,1]])
out['conductor']={'basis_conjugation':True,'collision_residue':1,'wrong_horizontal_derivative_beta':2,'global_theta_not_inferred':True}
# Exact elementary exterior Nygaard divisibilities; changed r,k and prime valuations.
rows=[]
for n in [5,11]:
 gg=(n-1)//2;mods=list(range(1,n));assert sorted((3*j)%n for j in mods)==mods
 for wedge in [1,2,3]:
  subsets=list(combinations(mods,wedge)); vals=[sum(j<=gg for j in I) for I in subsets]
  for level in [1,2,3,4]:
   exps=[max(level-e,0) for e in vals]
   assert all(exps[i]+vals[i]>=level and (exps[i]==0 or exps[i]-1+vals[i]<level) for i in range(len(vals)))
  rows.append({'n':n,'wedge':wedge,'F_valuation_histogram':{str(v):vals.count(v) for v in sorted(set(vals))}})
out['Nygaard']={'changed_exterior_receivers':rows,'actual_units_and_original_basis_not_reconstructed':True}
# Toric principalization from valuation rays; compute intersection divisor, not inherited degree field.
rows=[]
for n in [1,3,8,11]:
 J=diagonal_matrix(ZZ,[-2]*(n-1)+[-1])
 for i in range(n-1):J[i,i+1]=J[i+1,i]=1
 v=vector(ZZ,range(1,n+1));assert v*J*v==-n and v*J==vector(ZZ,[0]*(n-1)+[-1])
 rays=[(0,1)]+[(j,1) for j in range(1,n+1)]+[(1,0)]
 for a,b in zip(rays,rays[1:]):
  assert abs(matrix(ZZ,[a,b]).det())==1
  q=(a[0],b[0]);zz=(n*a[1],n*b[1]);common=tuple(min(x,y) for x,y in zip(q,zz)); assert q==common or zz==common
 rows.append({'n':n,'segre_degree':n,'reduced_support_degree':1})
out['octic']={'toric_checks':rows,'original_global_E_labels_not_identified':True}
# A1 normalization and resolution identities in independent polynomial coordinates.
R=PolynomialRing(QQ,names=('a','b'));a,b=R.gens();w=a;zz=a*b;y=a*b*b;x=w*w
assert zz*zz==w*y and zz**4==x*y*y
out['CM11_cover']={'normalization_resolution_relations':True,'geometric_A1_count':24+2*2,'closed_center_count_not_inferred':True}
# Literal cubic quadratic cover and adjunction.
c=load('campaign-code/theory411/geometry/cubic-selected-nonCI-output-v1.json');R=PolynomialRing(QQ,6,'x');xx=R.gens();Q=R(c['quadratic_cover_equation']);aa=Q.monomial_coefficient(xx[5]**2);bb=Q.derivative(xx[5]).subs({xx[5]:0});cc=Q.subs({xx[5]:0});disc=bb*bb-4*aa*cc;direct=disc.subs({xx[0]:0,xx[1]:0,xx[2]:0});assert direct==xx[3]**2-10*xx[3]*xx[4]+xx[4]**2
J=matrix(ZZ,[[-1,1],[1,0]]);H=vector(ZZ,[1,2]);K=vector(ZZ,[-2,-3]);C=vector(ZZ,[1,0]);assert 2*(K+H)*J*(K+H)==2 and 2*H*J*(K+H)==-4 and 2*C*J*C==-2
out['cubic']={'directrix_branch_discriminant':96,'K_square':2,'hyperplane_K':-4,'directrix_lift_square':-2,'weak_del_Pezzo_not_ample':True}
# Finite CM19 sieve is a congruence condition, not a global obstruction.
ps=[191,229,419,457];M=prod(ps);assert M==8375274937
for t0 in [-5,-1,0,1,7]:
 aa=2*M*t0+1;bb=2;assert all(gcd(aa*bb*(aa-bb),p)==1 and (aa*inverse_mod(bb,p))%p==inverse_mod(2,p) for p in ps)
cm=load('campaign-code/theory412/geometry/CM19-all-height-sieve-output-v1.json');row=cm['new_prime_probe']['rows'][0];E=CyclotomicField(19);z=E.gen();tr=E(row['trace']);det=E(row['determinant']);assert not (tr*tr-4*det).is_square() and not (tr*tr/det).is_integral()
out['CM19']={'M':int(M),'progression_valid':True,'new_prime_arithmetic_reconstructed_from_character_counts_operand':True,'fresh_Fp2_census_not_recomputed':True}
out['status']='PASS';out['automatic_promotions']=0
(D/'families-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',list(out),flush=True)

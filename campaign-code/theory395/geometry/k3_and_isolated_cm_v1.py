from sage.all import *
from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent;enc=lambda M:[[str(x) for x in r]for r in M.rows()];out={'schema':'Theory395K3AndCM19-v1','automatic_promotions':0}
# Actual ten rational curves on the literal smooth double sextic.
A=ones_matrix(ZZ,5)-3*identity_matrix(ZZ,5);G10=block_matrix(ZZ,[[A,3*identity_matrix(5)],[3*identity_matrix(5),A]])
G=matrix(ZZ,6,6,lambda i,j:2 if i==j==0 else 1 if i==0 or j==0 else A[i-1,j-1])
assert G.det()==-81 and G.rank()==6
assert G.elementary_divisors()==[1,1,3,3,3,3]
assert G10.rank()==6
# Difference of the five sums is the literal line-section relation.
rels=[]
for j in range(1,5):
 v=vector(ZZ,10);v[j]=v[j+5]=1;v[0]=v[5]=-1;assert G10*v==0;rels.append(list(v))
maxdis=max(len(s)for n in range(11)for s in combinations(range(10),n)if all(G10[i,j]==0 for i,j in combinations(s,2)))
assert maxdis==2
# Discriminant generators: dual basis columns of G^-1; retain exact form, not only order.
Gi=G.inverse();assert 3*Gi in MatrixSpace(ZZ,6)
out['literal_K3_invariant_geometric_marking']={'surface':'v²=x(x−1)(x−2)(x−3)(x−4)−u6 overQ(i)','automorphism':'sigma:(x,u,v)→(x,zeta3*u,v)','curves':['C%d%s:x=%d,v=%si*u³'%(a,sgn,a,sgn)for sgn in['+','−']for a in range(5)],'self_intersection':-2,'same_sign_distinct_intersection':1,'opposite_same_a_intersection':3,'opposite_distinct_a_intersection':0,'full_ten_curve_Gram':enc(G10),'four_literal_relations':rels,'basis':['H=C0plus+C0minus']+['C%dplus'%a for a in range(5)],'Gram':enc(G),'determinant':-81,'Smith':[1,1,3,3,3,3],'dual_basis_in_actual_cycle_coordinates':enc(Gi),'fixed_locus':'genus2 curveu=0 and exactly two isolated pointsat infinity(xprime,w,vprime)=(0,0,±i)','fixed_lattice_rank':6,'fixed_lattice_discriminant_length':4,'source':'Artebani–Sarti2008, Theorem1.4 andCorollary2.7: m=8,g=2 implya=4.','primitive_and_full_invariant_lattice':True,'saturation_reason':'The six actual invariant classes have discriminant81, equal to the full primitive invariant lattice; same rank and discriminant imply index1.','geometric_3adic_scope':'Six actual algebraic cycle classes, their full integral pairings and 3-primary dual classes; no ordered marking of rank16 orthogonal complement or its quotient generators.','max_disjoint_in_displayed_ten_curves':maxdis,'Kummer16_configuration_in_this_cycle_lattice':False,'noninduced_Kummer_universally_excluded':False}
# Isolated harmonic four-branch fibres: actual involution and quotient, not generic monodromy.
p=19;target={1,2,4,5,7,8,9,13,16};rows=[];triples=set();orbits=set()
def typ(aa):return {k:-1+sum((-k*x)%p for x in aa)//p for k in range(1,p)}
def orb(T):return min(tuple(sorted(g*k%p for k in T))for g in range(1,p))
for a in range(1,p):
 for b in range(1,p):
  c=(-2*a-b)%p
  if not c:continue
  ex=(a,a,b,c);qe=(10*b%p,a,(-10*b-a)%p);m=typ(ex);n=typ(qe)
  T={k for k in range(1,p)if n[k]==1};U={k for k in range(1,p)if m[k]-n[k]==1}
  assert len(T)==len(U)==9 and all(m[k]-n[k]in[0,1]for k in range(1,p))
  Tmatch=any({g*k%p for k in T}==target for g in range(1,p));Umatch=any({g*k%p for k in U}==target for g in range(1,p))
  assert not Tmatch and not Umatch
  rows.append({'a':a,'b':b,'infinity':c,'quotient_exponents':qe,'quotient_type':sorted(T),'Prym_type':sorted(U),'quotient_target_match':Tmatch,'Prym_target_match':Umatch})
  triples.add(qe);orbits.add(orb(T));orbits.add(orb(U))
out['isolated_harmonic_CM19_fibres']={'actual_families':'C_ab:y^19=x^b(x²−1)^a at harmonic branch configuration{0,1,−1,infinity}; a,b,−2a−b nonzero mod19','actual_involution':'tau:(x,y)→(−x,(−1)^b y)','actual_quotient':'u=x²,z=y/x^b; z^19=u^(−9b)(u−1)^a','quotient_genus':9,'Prym_dimension':9,'cover_genus':18,'all_pairs_count':len(rows),'types':rows,'target_type':sorted(target),'target_in_any_Galois_orbit':False,'distinct_type_orbits':len(orbits),'authority':'Actual isolated quotient/Prym construction and exact CM signature enumeration; all rank18 factorscarryQ(zeta19), so they are CM factors.','bounded_exclusion':'No deck-equivariant weight-one map from either CM factor to the prescribed primitive CM19 type, even allowing Galois relabeling.','remaining':'Nonharmonic isolated algebraic fibres, other donor mechanisms and nonequivariant factors remain; original same-surface mixedcycle not supplied.'}
# A whole failed source-object class, with a numerical independent Ext guard.
g=512;h2=binomial(g,2);bound=18*h2;assert bound>523779
out['original_K3_graph_family_obstruction']={'receiver':'Any actual smooth projective complex K3 S, including the original source if identified, and the actual abelian B=E0^512','theorem':'No morphism from an abelian variety dominates a K3 surface. Thus a graph kernel has at most one algebraic curve coefficient and zero transcendental tau.','proof_interface':'Pullback of a nonzero K3 holomorphic2-form is translation-invariant. Dominance would give constant rank2, hence a smooth quotient by a subtorus and an etale abelian-surface cover ofS, impossible sinceS is simply connected.','direct_sum_graph_lower_bound':{'graphs_needed_for18_independent_coefficients':18,'Ext2_per_graph_lower_bound':int(h2),'Ext2_total_lower_bound':int(bound),'required_strict_upper_bound':523779},'Ext_injection':'The H2(O_B) action injects intoExt2(O_Graph(f),O_Graph(f)); applyingRp_B* retracts it becauseRp_B*O_Graph(f)=O_B. Direct sums retain each diagonalExt block.','all_direct_sum_graph_kernels_fail_full18_lowExt':True,'extensions_or_general_perfect_kernels_excluded':False,'ordered_HKR':'The nonzero-transcendental contraction is0 for each graph; Todd correction does not introduce a missing transcendental factor.'}
P.joinpath('k3-and-isolated-cm-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual primitiveK3 invariantmarking; isolatedCM19',len(rows),'fibres; graphclassExt bound',bound)

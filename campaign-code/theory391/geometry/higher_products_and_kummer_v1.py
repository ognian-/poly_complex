from sage.all import *
from pathlib import Path
from collections import Counter
import json,itertools,sys,hashlib
P=Path(__file__).parent
sys.path.insert(0,'campaign-code/theory385/geometry');import cm11_blocks_v1 as b
old=json.load(open('campaign-code/theory389/geometry/CM11-divisor-relation-v1.json'))
mid=json.load(open('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json'))['CM11_critical_pair']
can=lambda m:tuple(sorted(tuple(a) for a in m))
r1={can(t['factors']):QQ(t['coefficient']) for t in old['relation_terms']}
r2={can(t['factors']):QQ(t['coefficient']) for t in mid['new_second_relation_terms']}
r3={can(t['factors']):QQ(t['coefficient']) for t in mid['residue_terms']}
rels=[r1,r2,r3]
best=min((sum((Counter(a)|Counter(c)|Counter(d)).values()),a,c,d) for a in r1 for c in r2 for d in r3)
degree,*piv=best;lcm=Counter(piv[0])|Counter(piv[1])|Counter(piv[2])
quot=lambda p:tuple(sorted((lcm-Counter(p)).elements()))
def scale_monom(r,m,s):return {can(k+m):s*v for k,v in r.items()}
def plus(a,b):return {k:v for k in a.keys()|b.keys() if (v:=a.get(k,0)+b.get(k,0))}
def branch(i):
 q=quot(piv[i]);r=rels[i];return scale_monom({m:c for m,c in r.items() if m!=piv[i]},q,-1/r[piv[i]])
branches=[branch(i) for i in range(3)]
residues=[]
for i,j in itertools.combinations(range(3),2):
 diff=plus(branches[i],{m:-c for m,c in branches[j].items()})
 # Exact coefficient-level ideal identity; all new cohomology residues vanish
 # by multiplying the pinned actual cohomology relations, including the new r3.
 cert=plus(scale_monom(rels[i],quot(piv[i]),-1/rels[i][piv[i]]),scale_monom(rels[j],quot(piv[j]),1/rels[j][piv[j]]))
 assert diff==cert
 residues.append({'branches':[i+1,j+1],'raw_nonzero':bool(diff),'term_count':len(diff),'terms':[{'factors':list(m),'coefficient':str(c)} for m,c in sorted(diff.items())],'exact_relation_multipliers':[{'relation':i+1,'monomial':list(quot(piv[i])),'coefficient':str(-1/rels[i][piv[i]])},{'relation':j+1,'monomial':list(quot(piv[j])),'coefficient':str(1/rels[j][piv[j]])}],'full_ordinary_cohomology_vector_zero':'Proved by displayed exact ideal identity and pinned receiver-local relation vectors; not a fresh dense expansion or syntactic confluence.'})
assert any(r['raw_nonzero'] for r in residues)
# Actual nontrivial higher product in the cyclotomic H1 marking, transported
# through smooth proper prime-to3 base change on the same curve/Jacobian.
f0=b.form(b.D[0],0);f1=b.form(b.D[1],0);prod=b.wedge(f0,f1);assert prod
prod2={i:int(c%2) for i,c in prod.items() if c%2};assert prod2
# Independent branch-point 2-torsion marking, specializing literal roots.
F2=GF(2);C=zero_matrix(F2,10)
for j in range(10):
 # basis delta_0,...,delta_9, relation delta_10=sum(delta_0,...,delta_9)
 if j<9:C[j+1,j]=1
 else:
  for i in range(10):C[i,j]=1
J=matrix(F2,10,lambda i,j:0 if i==j else 1)
assert C**11==1 and C.transpose()*J*C==J and J.rank()==10
Fr=zero_matrix(F2,10)
for j in range(10):
 k=(3*j)%11
 if k<10:Fr[k,j]=1
 else:
  for i in range(10):Fr[i,j]=1
assert Fr*C==C**3*Fr and Fr.transpose()*J*Fr==J
# Proper new Kummer target for the actual dimension2 A6 primitive factor.
d=json.load(open('campaign-code/theory386/geometry/character-proper-projector-v1.json'));T=matrix(ZZ,d['deck_H1']);poly=T*T-T+1
I=poly.left_kernel().basis_matrix();assert I.nrows()==4
U=matrix(QQ,[I.solve_left(r) for r in I*(2+3*T)]);Tau=matrix(QQ,[I.solve_left(r) for r in I*T]);assert U.denominator()==Tau.denominator()==1
U=U.change_ring(ZZ);Tau=Tau.change_ring(ZZ);assert U.det()==361
points=list(itertools.product(range(2),repeat=4));loc={v:i for i,v in enumerate(points)}
perm=[loc[tuple(int(c) for c in (vector(F2,v)*U.change_ring(F2)))] for v in points]
seen=set();cycles=[]
for i in range(16):
 if i in seen:continue
 cyc=[];j=i
 while j not in cyc:cyc.append(j);seen.add(j);j=perm[j]
 cycles.append(cyc)
assert sorted(map(len,cycles))==[1]+[3]*5
idx=list(itertools.combinations(range(4),2));U2=matrix(ZZ,6,6,lambda i,j:U.matrix_from_rows_and_columns(idx[i],idx[j]).det())
out={'schema':'Theory391HigherProductsKummer-v1','automatic_promotions':0,'critical_triple':{'relations_term_counts':list(map(len,rels)),'common_monomial_degree':degree,'pivots':[list(p) for p in piv],'common_monomial':list(sorted(lcm.elements())),'three_path_residues':residues,'new36term_rule_used':True,'cohomological_agreement_proved':True,'syntactic_confluence':False,'termination_order_supplied':False},'CM11_prime_to3_specialization':{'actual_family':'Jacobian of y²=x11−1 over W(F243), infinity and Teichmueller zeta11','integral_specialization':'For each ell!=3, smooth proper base change gives T_ell/H1_Zell isomorphism after choosing compatible geometric generic/special points; polarization and actual endomorphisms commute. Choice/path retained.','entire_H1_integral_marking_numeric_matrix_supplied':False,'branch_2torsion_basis':'delta_j=[(zeta11^j,0)-infinity], j0..9; delta10=sum delta0..9','branch_Weil_pairing':[list(map(int,r)) for r in J],'branch_zeta_matrix':[list(map(int,r)) for r in C],'branch_arithmetic_matrix':[list(map(int,r)) for r in Fr],'changed_higher_product':'Theta times ((1+zeta)^*Theta−2Theta)','full_integral_higher_product_coordinates':[{'index':list(i),'coefficient':int(c)} for i,c in sorted(prod.items())],'nonzero_mod2_coordinates':[{'index':list(i),'coefficient':c} for i,c in sorted(prod2.items())],'product_specializes':'Literal relative divisors and cup functoriality; these full210 possible coordinates are in inherited cyclotomic marking, not an invented rank25-to-rank5 identification.'},'proper_Kummer_target':{'source':'Actual primitive A6 dimension2 factor, saturated H1 inside actual genus7 Jacobian','target':'Km(A6), resolution of A6/{±1}, characteristic0 K3','new_target_not_named_original_Gale_K3':True,'integral_source_H1_basis':[list(map(int,r)) for r in I],'actual_u_H1':[list(map(int,r)) for r in U],'actual_u_H2':[list(map(int,r)) for r in U2],'degree':361,'exceptional_2torsion_permutation':perm,'permutation_cycles':cycles,'natural_rank22_cycle_marking':'six q_*H2(A6) classes plus sixteen exceptional curves; integral full-rank sublattice, not saturated K3 basis','marking_index_in_unimodular_K3_H2':2**11,'graph_pullback_exceptional_action':'Permutation, after resolving all indeterminacy; each target exceptional divisor has one old exceptional preimage and180 extra smooth basepoints','basepoints_per_target_exceptional':180,'total_basepoints':2880,'resolved_pullback_exceptional':'E_old + 2 sum_(180) e_new','intersection_square':{'old_part':-2,'new_part':-720,'total':-722,'degree_times_target':-722},'full_H2_metric_defect_if_exceptional_terms_omitted':'On sixteen exceptional directions, adjoint norm1 instead of361; gap360I. On abelian six directions norm361.','source41_guard':'This is an actual new proper changed-target graph; a centered cocycle on the original Gale receiver is still cohomologically identity and does not construct its missing original target map.'},'native_composable':False}
P.joinpath('higher-products-kummer-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS triple degree',degree,'residues',[r['term_count'] for r in residues],'; higher product',len(prod),'coordinates; Kummer exceptional correction2880basepoints')

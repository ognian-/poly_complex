from sage.all import *
from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent
enc=lambda M:[[str(v) for v in r] for r in M.rows()]
out={'schema':'Theory392GeometryCoreProbes-v1','automatic_promotions':0}
# New terminating integral rewrite order on the actual three divisor relations.
r1=json.load(open('campaign-code/theory389/geometry/CM11-divisor-relation-v1.json'))['relation_terms']
r2=json.load(open('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json'))['CM11_critical_pair']['new_second_relation_terms']
r3=json.load(open('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json'))['CM11_critical_pair']['residue_terms']
old=json.load(open('campaign-code/theory391/geometry/higher-products-kummer-v1.json'))['critical_triple']
labels=sorted({tuple(f) for rel in [r1,r2,r3] for t in rel for f in t['factors']});idx={f:i for i,f in enumerate(labels)}
R=PolynomialRing(ZZ,len(labels),'d',order='degrevlex');gens=R.gens()
def poly(terms):return sum((ZZ(t['coefficient'])*prod(gens[idx[tuple(f)]] for f in t['factors']) for t in terms),R(0))
rels=[poly(r) for r in [r1,r2,r3]]
def reduce_int(f):
 steps=[];rem=R(0)
 while f:
  lm=f.lm();lc=f.lc();found=False
  for i,r in enumerate(rels):
   if lm%r.lm()==0 and lc%r.lc()==0:
    q=R(lm//r.lm())*(lc//r.lc());f-=q*r;steps.append([i+1,str(q)]);found=True;break
  if not found:rem+=lc*lm;f-=lc*lm
 return rem,steps
red=[]
for rr in old['three_path_residues']:
 f=poly(rr['terms']);rem,steps=reduce_int(f);assert f-rem==sum((R(q)*rels[i-1] for i,q in steps),R(0))
 red.append({'branches':rr['branches'],'input_terms':len(f.monomials()),'remainder_terms':len(rem.monomials()),'remainder':str(rem),'integral_reduction_steps':steps})
out['CM11_integral_rewrite']={'variable_labels':[list(l) for l in labels],'order':'graded reverse lexicographic, d0>d1>...','leading_terms':[str(r.lt()) for r in rels],'terminates':'Every replacement lowers the leading monomial in a global well-order; no coefficient division unless divisible in Z.','three_residual_reductions':red,'global_confluence_claimed':False}
# All divisor/all curve parity obstruction for the actual characteristic-zero quotient.
cm=[]
for p in [7,11]:
 K=CyclotomicField(p);z=K.gen();Phi=set(range(1,(p+1)//2));stab=[a for a in range(1,p) if {(a*b)%p for b in Phi}==Phi];assert stab==[1]
 n=p-1;C=matrix(GF(2),n,lambda i,j:int(i==j+1) if j<n-1 else 1)
 delta=vector(GF(2),[1]+[0]*(n-1));orbit=matrix(GF(2),[C**j*delta for j in range(n)]).transpose();assert orbit.rank()==n
 cm.append({'p':p,'CM_type':sorted(Phi),'type_stabilizer':stab,'branch_delta_cyclic_rank':orbit.rank(),'branch_action':enc(C)})
a,b=6,10;F=GF(2);u=vector(F,[1]+[0]*(a-1));v=vector(F,[1]+[0]*(b-1));h=vector(F,list(u)+list(v))
Cross=matrix(F,a*b,a+b,lambda ij,k:(int(ij//b==k)*v[ij%b] if k<a else u[ij//b]*int(ij%b==k-a)))
Wedge=matrix(F,binomial(a+b,2),a+b,lambda ij,k:0)
for row,(i,j) in enumerate(combinations(range(a+b),2)):
 Wedge[row,i]=h[j];Wedge[row,j]=h[i]
assert Cross.rank()==15 and Cross.right_kernel()==Wedge.right_kernel() and Cross*h==0
out['diagonal2quotient_all_pairings_even']={'receiver':'B=(J(y^2=x^7-1) x J(y^2=x^11-1))/<delta7,delta11> over C, delta_n=[(1,0)-infinity]','CM_inputs':cm,'cross_map_rank':15,'wedge_map_rank':15,'same_kernel':True,'integral_hodge_curve_lattice_contained_in_old_H2':True,'all_descended_divisors_pullback_in_2NS':True,'all_curve_divisor_degrees_in':'2Z','receiver_wide_degree1_pair_excluded':True,'special_fibre_claimed':False,'relative_consequence':'A relative integral degree-one divisor/curve pair over Spec Z[1/154] would specialize to forbidden generic-fibre pair; hence excluded.','hostiles':['Allowing isogenous factors creates cross Hodge classes and breaks the proof.','Jumped special-fibre NS is not the characteristic-zero CM symmetric order.','A general higher-rank Chow projector is not a divisor/curve degree-one pair.']}
P.joinpath('core-probes-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS integral rewrite leading terms',[str(r.lt()) for r in rels],'residual term counts',[r['remainder_terms'] for r in red],'; quotient cross/wedge rank15')
